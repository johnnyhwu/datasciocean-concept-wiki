---
name: distill-article
description: 把 DataSci Ocean 的一篇 blog 文章提煉成觀念卡（Stage 1）並寫進 wiki/。使用者要「處理一篇文章」「提煉觀念」「建觀念卡」「審卡」「blog 改了要重審」時使用。涵蓋洞見拆解、提案定案、寫卡（含主張附圖）、程式防火牆驗證、雙軌獨立審查、去重與放行。不處理 IG 或 Threads 貼文（那是另一個 repo：datasciocean-social-media）。
---

# distill-article：blog 文章 → 高可用觀念卡

輸入一篇 blog 文章（`blog/content/posts/*/<slug>/index.zh-tw.md`），輸出 `wiki/concepts/<id>.md` 的一到數張觀念卡（張數紀律見 `mining-and-filtering.md` M5）。紅線、權責與環境準備以 repo 根目錄 `AGENTS.md` 為準，這裡不重複。

## 開始前

1. 做完 `AGENTS.md`「每次開始前」（worktree、更新 `blog/`、環境）。
2. 必讀契約與現況：`docs/card-format.md`、`wiki/index.md`、`config/background-terms.md`、`config/params.yaml`。
3. 確認目標文章：人只說「挑下一篇」時，挑 `blog/content/posts/` 裡尚未建卡、front matter 沒有 `synthesis: true` 的文章中 `date` 最新的一篇，並在完成報告註明。人指定的文章若標了 `synthesis: true`，不提煉，回報原因。

## 流程（7 步）

| 步驟 | 核心任務 | 細節文件 |
|---|---|---|
| 1 | 讀整篇 blog，建精簡的 `limits.md`（只記會改變用法的關鍵限制） | `references/card-writing.md` §1 |
| 2 | 依洞見與「所以呢」挖候選，**先併再寫**，提案定案（記進報告，不等人確認） | `references/mining-and-filtering.md` |
| 3 | 寫卡：直接寫在 `wiki/concepts/<id>.md`；附圖用 `copy_figure.py` | `references/card-writing.md` |
| 4 | `validate_card.py <cards...> --claim-count` 到 0 ERROR，逐條確認 HINT | `references/card-writing.md` §10、`docs/card-format.md` §8 |
| 5 | Round 1 雙軌並行獨立審查（共 2 個全新 subagent）：Track A 統合對證與全文審查、Track B 批次獨立讀者 | `references/review-loop.md`、`references/dispatch-templates.md` |
| 6 | 有 blocker 才做：集中修正＋最多 1 輪增量補審；仍有 blocker 就停下來交給人 | `references/review-loop.md`「Round 2」 |
| 7 | 去重、設 `related`、全庫驗證、重建 `index.md` 與 `clusters.md`、更新紀錄、完成報告 | `references/release.md` |

- **併卡一律在步驟 5 之前完成**，審查開始後不再併卡。
- 卡檔在步驟 3 就位於 `wiki/concepts/`（`validate_card.py` 要在這裡查 `related` 與孤兒圖）；審查全過並做完步驟 7 才算「寫入 wiki」。
- blog 更新了已建卡的文章：走 `references/release.md` §4，不必重跑 7 步。

## 誰做決定

挑好文章後，撰寫者**一路自主完成到寫入 wiki**，把所有重要決定寫進完成報告供人事後推翻；只有「高風險問題」才停下來問人。

**撰寫者自主決定（依預設做法執行並寫入報告）：**

| 事項 | 預設做法 |
|---|---|
| 提案（拆卡、併卡、淘汰） | 依 `mining-and-filtering.md` 定案直接寫卡，提案摘要放報告 |
| 去重與 `related` | 依 `release.md` §1：同篇互設 `related`，與既有卡只加 `related` |
| blog 內部矛盾（含圖文不符） | 依 `card-writing.md` §9：真矛盾（數字／算式／事實衝突）標 `pending_author_confirmation`；措辭張力用 1 條精準限定條件或保守寫法 resolve |
| 基礎名詞 vs 非基礎概念 | 教科書級基礎詞補在卡尾 `## 名詞補充`；非基礎詞不自己腦補，改寫避開、取 blog 原話或不收 |
| 審查爭議 | 審查者有明確引文且屬實質風險 → 採保守寫法修正、刪除或標 pending；若審查者引用捏造／明顯誤讀原文（被腳本抓出或原文反證）或純屬無害改寫的字眼偏好 → 記進報告不盲從堆砌 |

**高風險問題（停下來問人）：**

- 審查達上限（Round 2 增量補審後）仍有未解 blocker（不降標放行）。
- 主軸（`thesis`）本身要標 `pending_author_confirmation`，或 blog 錯誤大到整張卡撐不住。
- 判為「重複」、需要修改**其他文章的既有卡**之主張（只加 `related` 不算）。
- 任何要標 `author_confirmed` 的條目（只能由作者本人確認）。
- 需要改動契約（`docs/card-format.md`）、`config/background-terms.md` 或驗證腳本才走得下去。

要不要 commit、push、開 PR 看當次指示，見 `AGENTS.md`「誰負責什麼」。

## 腳本一覽

都在 `.agents/skills/distill-article/scripts/`，從 repo 根目錄用 `uv run python .agents/skills/distill-article/scripts/<name>.py` 執行（各文件為求簡短常只寫檔名）；參數細節見各腳本檔頭。

| 腳本 | 用途 |
|---|---|
| `validate_card.py` | 結構驗證、引文逐字比對、附圖檢查、跨卡同引文錨點一致性（不給參數則驗全庫＋孤兒圖）；`--claim-count` 查主張數 |
| `copy_figure.py` | 複製 blog 圖到 `wiki/figures/<article>/`，輸出對齊縮排的 `figures` YAML（`--indent N`） |
| `verify_final_audit.py` | 驗證 Track A（統合對證與全文審查）JSON：引用逐字、嚴重度分級；加 `--check-figures` 驗證所有附圖的 `figure_checks` |
| `make_reader_copy.py` | 產生 Track B 讀者版卡（移除引用、來源、附圖，保留 `## 名詞補充`） |
| `verify_reader.py` | 驗證 Track B 獨立讀者 JSON（主軸三題引用、擋住理解的名詞） |
| `make_auditor_copy.py` | 產生增量補審副本（`--only c1,c3`），同時寫出指紋快照 `<out>.fp.json` |
| `claim_fingerprints.py` | 主張指紋：`save --snapshot` 存已通過版本、`diff` 找出改動主張 |
| `verify_audit.py` | 驗證增量補審（`auditor-prompt.md`）JSON |
| `add_related.py` | 雙向寫入 `related`（`--mesh` 兩兩互設，或 `<hub> <id>...`） |
| `build_index.py` | 重建 `wiki/index.md`（不手改） |
| `build_clusters.py` | 掃描 `parent` 與 `related` 圖譜，重建 `wiki/clusters.md`（跨文章聚落與樞紐地圖，不手改） |
| `wikilib.py` | 共用解析、blog 載入、正規化與逐字比對 |

修改任何腳本或驗證邏輯後，照 `references/regression-tests.md` 跑回歸測試。
