# 雙軌獨立審查迴圈（高準度 × 低耗損）

卡寫完並通過 `validate_card.py <cards...> --claim-count`（0 ERROR）之後，進入**雙軌獨立審查**。**審查開始後不再併卡。**

```
[Round 1：並行派發 2 個全新 subagent]
  ├── Track A：統合對證與全文審查者（1 個 subagent 讀整篇 blog + 全部卡 + 附圖）
  └── Track B：批次獨立讀者與可用性審查者（1 個 subagent 依序冷讀全部 reader.md）
            │
            ├── 皆 0 blocker ──> 直接進入放行（總計 2 個 subagent！）
            │
            └── 有 blocker ──> 撰寫者一次集中修完 + validate_card.py
                                 └──> [Round 2：增量補審，最多 1 輪]
                                        ├── 對改動主張派 1 個增量對證 subagent（--only）
                                        └── 僅在改動主軸／脈絡／名詞時，重跑該卡讀者
```

## 為什麼是雙軌統合，而非舊版三關 × N 張卡？

- 每個 subagent 約有 40k token 固定啟動成本；舊版「每張卡派對證者＋每張卡派讀者＋全文審查＋多次單條補審」動輒消耗 13～22 個 subagent、80～136 萬 token，且看不到全文的單卡對證者常與全文審查互相矛盾。
- 新架構讓 **Track A 一次讀完整篇 blog 與全部卡（含看圖與 Python 驗算）**，同時消滅「單卡瞎子摸象」與「重複派發成本」；**Track B 用 1 個 subagent 批次冷讀全部讀者版卡**，確保每張卡獨立自足且對下游（post / video）好用。
- 實務目標：每篇文章 **2～3 個 subagent、約 18～35 萬 token** 即可完成高品質收斂。

## 審查獨立性與防弊機制

| 機制 | 做法 |
|---|---|
| 全新獨立 subagent | 每輪都派全新 subagent，不附撰寫者推理、不附上一輪審查結果 |
| 程式驗證審查輸出 | Track A 必跑 `verify_final_audit.py --check-figures`；Track B 必跑 `verify_reader.py`；增量補審必跑 `verify_audit.py`。捏造引用會被腳本直接標記無效 |
| 指紋防漏審 | 送審前用 `make_auditor_copy.py` 產生指紋快照，通過的卡用 `claim_fingerprints.py save --snapshot` 存檔；改卡後用 `claim_fingerprints.py diff` 精準找出改動主張 |
| 只指出問題、不代寫 | 審查者只附逐字引文指出問題，不替撰寫者改寫主張 |
| `pending` 主張不擋 | `status: pending_author_confirmation` 的主張已知有 blog 矛盾，其問題只記錄、不擋通過 |
| 硬上限不降標 | Round 2 增量補審後仍有未解 blocker → **停止並升級給人**，絕不自動放行 |

## 嚴重度分級：Blocker vs. Minor（戒掉字眼潔癖）

| 等級 | 涵蓋項目 | 處置 |
|---|---|---|
| **Blocker（必修）** | **事實不符**（主張與原文矛盾或無依據）、**數字對不上**（Python 驗算不符或比較對象錯）、**斷章取義**（同段或別段上下文改變原意）、**實質限定條件掉了**（漏掉會實質誤導下游用法或結論的範圍／版本／例外／反駁）、**官方宣稱標錯**（錨點標 `官方宣稱` 但其實不是）、**附圖問題**（矛盾／不相關／看不清／漏核／未填位置與讀值）、**讀者擋住理解**（主軸三題無法從卡引用、或未定義名詞 `blocks_core: true`） | 必須修正並經增量補審 |
| **裁決（撰寫者處理）** | **跨卡矛盾**、**blog 內部矛盾**（`verify_final_audit.py` exit 2） | 照 `card-writing.md` §9 分類處理（真矛盾標 pending／刪錯數字；措辭張力用精簡限定條件或保守寫法 resolve），寫進完成報告 |
| **Minor（只記錄，不擋卡）** | 無害的流暢改寫（語意與範圍未變）、限定條件用自然語句概括引文（未加新事實）、非 `官方宣稱` 的相鄰錨點邊界爭議、卡漏掉次要背景、下游可用性風格建議（`usability_notes`）、審查者引用錯誤 | 可順手修（切勿為了單一 minor 單獨派 45k 補審 subagent！） |

**遇到審查者誤判怎麼辦？**
- 凡屬**真實的事實模糊或風險**：一律採保守寫法修正、刪除或標 pending，不與審查者硬辯。
- 若審查者**捏造引文、明顯漏讀同段原文、或把無害改寫硬報成 blocker**：撰寫者以 blog 原文為準維持原句（避免為了迎合誤判而把卡寫成防禦性法條），並在完成報告清楚註記「未採納某審查意見與原文依據」供人覆核。

## Track A：統合對證與全文審查（Round 1）

1. 先為每張卡存下送審基準快照（供 Round 2 算 diff）：
   `make_auditor_copy.py <card.md> S/<card>/r1-snap.md`（只需產出 `<out>.fp.json` 快照）。
2. 派發 **1 個**全新 subagent，依 `final-audit-prompt.md` 讀完整篇 `BLOG_PATH`、這篇所有 `CARD_PATHS` 與所有附圖（用 Read 看圖），寫出 `S/final/round1-final.json`。
3. 執行程式驗證：
   `uv run python .agents/skills/distill-article/scripts/verify_final_audit.py S/final/round1-final.json <card1.md> <card2.md> ... --check-figures`
   - exit 0：通過（0 blocker、0 裁決）。
   - exit 2：0 blocker，有跨卡／blog 內部矛盾待撰寫者裁決。
   - exit 1：有 blocker，進入集中修正與 Round 2。
4. 記錄每張卡通過的主張指紋：`claim_fingerprints.py save S/<card>/accepted.json <card.md> --snapshot S/<card>/r1-snap.md.fp.json [--blockers <被擋 claim_id>]`。

## Track B：批次獨立讀者與可用性審查（Round 1，與 Track A 並行）

1. 為每張卡產生讀者版（移除引文、來源、附圖，保留 `## 名詞補充`）：
   `make_reader_copy.py <card.md> S/<card>/reader.md`
2. 派發 **1 個**全新 subagent，依 `reader-prompt.md` **依序、互相獨立地**審完這篇所有 `reader.md`，各自寫出 `S/<card>/round1-reader.json`（不需手動出 25 題陷阱題）。
3. 對每張卡跑程式驗證：
   `uv run python .agents/skills/distill-article/scripts/verify_reader.py S/<card>/reader.md S/<card>/round1-reader.json`
4. 檢視各卡的 `usability_notes`（下游貼文／影音可用性建議）：若本來就要進 Round 2 修 blocker，可順手把好的建議（例如過長 title、排序不順）一併修掉。

## Round 2：集中修正與增量補審（僅在有 blocker 時執行，最多 1 輪）

1. 把 Track A 的所有 blocker、裁決項目，與 Track B 的所有退回項目**一次改完**。
2. 跑 `validate_card.py <cards...> --claim-count` 確認 0 ERROR。
3. 用 `claim_fingerprints.py diff S/<card>/accepted.json <card.md>` 列出每張卡真正改過或新增的主張 id。
4. **合併派發 1 個增量補審 subagent**（見 `dispatch-templates.md` §3）：
   - 只針對改動過的主張產生 `make_auditor_copy.py <card.md> S/<card>/aud-r2.md --only <ids>`，全部交給**同一個** subagent 依 `auditor-prompt.md` 審查。
   - 逐份跑 `verify_audit.py <card.md> S/<card>/round2-auditor.json --copy S/<card>/aud-r2.md --only <ids>`。
5. **何時重跑讀者**：
   - 只改 `qualifiers`、`figures`、`anchor_type` 或 `status` → **不重跑讀者**。
   - 只有在改動了 `thesis`／`context`／新增或刪改主要名詞定義時，才對**那幾張卡**併成 1 個 subagent 重跑 `reader-prompt.md`。
6. Round 2 全部通過 → 進入 `release.md` 放行。若 Round 2 仍有未解 blocker → **停止並升級給人**，不跑第 3 輪空轉。
