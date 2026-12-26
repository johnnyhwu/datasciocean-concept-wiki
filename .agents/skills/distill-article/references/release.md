# 去重、關係、放行與報告

## 1. 去重與關係

審查全數通過後、放行前，比對 `wiki/index.md`，為每張新卡決定關係：

| 關係 | 做法 |
|---|---|
| **重複** | 不新建卡，改為把新來源追加到既有卡的 `sources`（因會改動其他文章的既有卡，屬於高風險，停下來問人） |
| **實例** | 新建卡並設 `parent`（由下往上長：同類累積兩三個實例後才建上層觀念） |
| **相關** | 設 `related`（無方向、雙向各寫一邊） |
| **全新** | 新建卡，不設關係 |

- 拿不準是否重複時，取「相關」或「全新」，不要汙染既有卡。
- 同篇文章提煉出的卡之間：互設 `related`、不設 `parent`；若有核心／概覽卡，以它為 hub 與其餘各卡互設，其餘視關聯加設。
- 一律用腳本寫 `related`，不手改：
  - `uv run python .agents/skills/distill-article/scripts/add_related.py --mesh <id1> <id2> ...`
  - `uv run python .agents/skills/distill-article/scripts/add_related.py <hub> <id1> <id2> ...`

## 2. 放行與寫入

1. 確認沒有 `SKILL.md`「誰做決定」中的高風險問題（若有，停下來列清單問人，確認後再寫入）。
2. 全庫驗證（不帶參數，會連同孤兒圖與跨卡錨點一致性一起查）：
   `uv run python .agents/skills/distill-article/scripts/validate_card.py`
3. 重建索引：
   `uv run python .agents/skills/distill-article/scripts/build_index.py`
   `uv run python .agents/skills/distill-article/scripts/build_clusters.py`
4. 更新 `docs/status.md`（新增一筆實跑紀錄）與 `docs/stage1-token-usage.md`（記下各 Track 的 subagent 個數與 token 用量）。
5. `config/background-terms.md` 由人維護，撰寫者不改；若建議新增某詞，寫進完成報告即可。
6. 當次指示要求開 PR 時，照 `AGENTS.md`「改規則與開 PR」的順序做；沒要求就停在這裡，交完成報告。

## 3. 完成報告（簡潔、給人審閱與推翻用）

人只需要看**新卡本身**與這份簡短報告：

- **提案定案**：新增哪些卡（`id`、一句話論點、主張數）、哪些候選被合併或淘汰及理由。
- **關聯與去重**：同篇與跨篇設了哪些 `related`。
- **雙軌審查摘要**：Round 1 Track A / Track B 結果、是否進 Round 2 增量補審、修了哪些 blocker、有無未採納的誤判審查意見（附原文依據）。
- **pending 與 blog 矛盾**：所有 `pending_author_confirmation` 主張與 blog 內部矛盾清單（含用 qualifier resolve 的措辭張力），供人決定要不要修 blog 或推翻。
- **附圖與名詞補充**：每張附圖掛在哪條主張及價值；若建議把某詞加進 `config/background-terms.md` 也列在此處。
- **審查成本**：Track A、Track B、Round 2 增量補審各自的 subagent 個數與 token 數（同步記進 `docs/stage1-token-usage.md`）。

## 4. blog 更新後的重審流程

更新 `blog/` submodule 後，已建卡的文章若有改動：
1. 找出受影響的卡：用 `git -C blog diff --name-only <舊指標> <新指標> -- content/posts` 列出改過的文章（舊指標＝`git rev-parse origin/main:blog`），對照卡的 `sources[].article`。讀過文章的 diff（引文還在、但別段新增反例的情況程式抓不到），再對這些卡跑 `validate_card.py`：引文不再逐字出現、或原圖 `sha256` 改變的主張會被直接擋下。
2. 原圖變更 → 重跑 `copy_figure.py <article> <src>` 取得新圖與新 `sha256`，看圖確認無誤後更新 `figures`；原圖被刪除或改名 → 移除 `figures` 與孤兒圖檔。
3. 受影響主張 ＝ 第 1 步被擋下的主張＋這次為此改過的主張（用 `git diff` 對照；上次審查的 `accepted.json` 不進 repo，通常已不在，還在才能用 `claim_fingerprints.py diff`）。用 `make_auditor_copy.py --only` 產生副本，交由 1 個增量對證 subagent 重審；若 blog 實質改寫了結論或限制，改跑 1 次 Track A 統合全文審查。
4. 通過後照 §2 全庫驗證、重建索引、更新紀錄。

提煉新文章時，若更新 `blog/` 讓**其他文章的既有卡**驗證失敗，需要改到那些卡的主張，屬於高風險問題：停下來列出受影響的卡問人，不要略過全庫驗證。
