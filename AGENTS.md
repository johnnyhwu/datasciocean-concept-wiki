# AGENTS.md

本 repo 是 **Stage 1（Truth & Graph Layer）**：把 DataSci Ocean（datasciocean.com）的繁體中文 AI 文章提煉成**觀念卡**，累積成可重用的觀念庫與知識圖譜。進入專案先讀完這份；**同一條規則只寫在一處**，這裡只放原則、紅線與去處，細節在下方「要做什麼就讀什麼」指到的文件。

```
blog 文章（blog/ submodule，唯讀）──[Stage 1：distill-article]──> wiki/（觀念卡＋附圖＋index.md＋clusters.md）
                                                                    │（下游以 submodule 唯讀取用）
                                                                    ├──> datasciocean-social-media（IG 輪播／Threads 串文）
                                                                    └──> datasciocean-video（YouTube 長片／Short）
```

## 誰負責什麼

| 角色 | 負責 | 不做 |
|---|---|---|
| **本 Repo Agent**（你） | 提煉文章、寫卡、派審查、跑驗證與測試、更新本 repo 文件；在自己的 worktree 分支 commit、push、開 PR | 不改上下游 repo，也不改 `blog/` 內任何檔案；不 merge PR；不刪 worktree 或分支；不做跨 repo 分發、回補、綜述彙整 |
| **Root Main Agent**（工作區根目錄） | 派工與開 worktree、跨 repo 交接、合併把關、合併後收尾（清 worktree 與分支） | 不代寫本 repo 的卡或程式 |
| **人** | 裁決高風險問題、確認 `author_confirmed`、維護 `config/background-terms.md`、決定要不要修 blog | |

- **commit／push／開 PR 只在當次指示（使用者，或 Root Main Agent 的派工簡報）有要求時做**；沒要求就把成果留在工作樹，交完成報告。
- 發現上下游的問題，寫進完成報告交給 Root Main Agent，不要自己跨過去改。

## 每次開始前

1. **在獨立 worktree 工作**（`.worktrees/<task>`，從 `origin/main` 開），不在主 clone 開發、切分支或 pull。
2. **初始化 blog**：提煉或重審文章時跑 `git submodule update --init --remote blog`（取最新文章，submodule 指標的變更隨同一個 PR 提交）；只改程式或文件時跑 `git submodule update --init blog`（維持釘住的版本）。
3. **環境**：缺環境才跑 `uv sync`（worktree 內可設 `UV_CACHE_DIR` 共用主 clone 的 `.uv-cache`）。**禁止安裝任何套件到全域**；腳本一律從 repo 根目錄用 `uv run python <script>` 執行。
4. **讀 blog 用路徑讀，不要 `cd` 進 `blog/`**（會載入 blog repo 自己的規則與流程）。

## 核心品質標準（四者並重）

1. **觀念拆解精準有洞見**：抓出值得帶走的核心論點、因果機制、增益來源與工程取捨；不照 blog 小節機械切分，不湊張數。
2. **對下游高可用**：一句話論點精煉有力、主張自然可讀且自足、`importance` 排序清楚（看前幾條就能成篇）、只附真正有幫助的圖；不為躲避審查寫防禦性長句。
3. **事實 100% 忠實**：零幻覺、零腦補；引文逐字存在、數字有比較對象並經 Python 驗算、錨點歸屬正確、關鍵限定條件確實綁定。
4. **高效收斂**：能用程式檢查的交給腳本；審查聚焦會實質誤導下游的事實與理解問題，不為無害改寫反覆拉扯。

## 不可違反的紅線

1. **blog 是唯一的真相來源。** 不讀原論文，不用模型背景知識補主張；blog 沉默不等於「論文沒做」。唯一例外：教科書級的通用基礎詞（如 temperature、recall）可放在卡 YAML 區塊外的 `## 名詞補充（通用知識，非 blog 內容）`，它不是主張，不得當成 blog 的說法引用。
2. **不提煉綜述回流文章。** front matter 含 `synthesis: true` 的文章是由本 wiki 反向綜述而來，一律跳過（`validate_card.py` 強制擋下），避免知識自我回授污染圖譜。
3. **觀念卡嚴守 `docs/card-format.md` 契約**，不放任何貼文、影音腳本、系列、發布狀態或視覺設計欄位。
4. **引文只取 blog 的 Markdown 正文。** shortcode 的參數與 `{{< widget >}}` 的 JS 內部數據（例如 `{{< kpi >}}` 的參數）不是引文來源；圖說只能在限定條件標 `source: figure_caption` 時交代範圍、資料集、設定。
5. **每個比較性數字必有 `comparison_target`；`anchor_type` 必須標對。** 「官方宣稱」標錯會直接誤導下游的主詞規則，必擋。
6. **關鍵限定條件綁在主張上（`qualifiers`）。** 只綁「沒講會誤導用法」的實質條件，不堆砌同義字句。
7. **圖是參考，不是證據。** 主張的 `text` 與 `source_quotes` 永遠來自 blog 文字；圖從 blog 原樣複製，不自行生成或改圖。
8. **能用程式強制的規則就用程式**（`scripts/`），不浪費 LLM token，也不以 subagent 的口頭摘要代替腳本結果。
9. **審查必須獨立、嚴格、分清輕重。** 由全新 subagent 執行，看不到撰寫者的推理；有實質 blocker 必修，輪數用完仍有 blocker 就停下來交給人，絕不降標放行。
10. **挑好文章後一路做到寫入 wiki。** 中低風險判斷由撰寫者自主決定並寫進報告，只有高風險問題停下來問人（清單見 `distill-article/SKILL.md`「誰做決定」）。
11. **不外洩憑證。** 本 repo 的流程不需要任何憑證；遇到 `.env`、`secrets/`、API key 或 token，不讀、不印、不 commit。

## 要做什麼就讀什麼

| 要做的事 | 讀（唯一真相來源） |
|---|---|
| 提煉文章、建卡、審查、放行；blog 更新後重審 | `.agents/skills/distill-article/SKILL.md`（主流程入口，細節由它指到 `references/`） |
| 觀念卡欄位、`status` 語意、錨點定義、驗證規則 | `docs/card-format.md`（上下游契約） |
| 可調參數（主張數範圍、錨點清單、數字豁免、附圖限制） | `config/params.yaml` |
| 背景詞（預設讀者已知；人維護，Agent 不改） | `config/background-terms.md` |
| 已有哪些觀念、跨文章聚落 | `wiki/index.md`、`wiki/clusters.md`（程式產生，不手改） |
| 各次實跑紀錄（pending、矛盾、未採納意見）與審查成本 | `docs/status.md`、`docs/stage1-token-usage.md`（只追加，開工不必讀） |
| 改腳本或檢查規則 | `.agents/skills/distill-article/references/regression-tests.md` |

跨 repo 契約（`synthesis: true` 等）的 SSOT 在**工作區根目錄**的 `docs/contracts.md`（在本 repo 之外）；本 repo 只實作，不改它。

## 目錄

```
.agents/skills/distill-article/   SKILL.md（流程）、references/（指引與審查提示詞）、scripts/（驗證與產生腳本）
.claude/skills                    指向 ../.agents/skills 的 symlink（保持勿刪）
docs/                             card-format.md、status.md、stage1-token-usage.md
config/                           params.yaml、background-terms.md
wiki/                             index.md、clusters.md、concepts/<id>.md、figures/<article>/
blog/                             blog submodule（唯讀）
tests/                            test_stage1_programs.py、fixtures/concepts/（範例卡，例如 confound-three-questions.md）
```

## 改規則與開 PR

- **契約變更要先停下來問人**：改 `docs/card-format.md` 的欄位或 `status` 語意、新增 `anchor_type`，都會影響下游。人同意後在 `docs/status.md` 記一筆，並在完成報告列出要同步的下游檔案，由 Root Main Agent 派工：
  - `datasciocean-social-media`：`make-social-post` skill 的 `scripts/cardlib.py`、`references/anchor-writing-rules.md`
  - `datasciocean-video`：`lib/cards.py`、`rules/card-format.md`、`rules/from-social-media/anchor-writing-rules.md`
- 新增 `anchor_type` 時，本 repo 內要一起改：`config/params.yaml`、`docs/card-format.md` §6，以及 `distill-article/references/` 的 `final-audit-prompt.md`、`auditor-prompt.md`（審查者讀不到其他檔案，清單必須寫在提示詞裡）。
- **改腳本、skill 或契約時**，在同一個 PR 同步更新受影響的文件（含本檔）；新增程式檢查要同時補「故意做壞（擋下）」與「正確（放行）」的測試。
- **開 PR 前**依序做完：
  1. 逐檔 `git add` 後 commit；不要加入軟連結（`.venv`、`.env` 等）、暫存審查檔或未版控的大檔。
  2. `git fetch origin && git merge origin/main`；若合併動到 `wiki/`，重跑 `build_index.py` 與 `build_clusters.py`（兩檔有衝突時直接重建，不手動解）並 commit。
  3. `uv run python tests/test_stage1_programs.py` 全部通過。
  4. `uv run python .agents/skills/distill-article/scripts/validate_card.py`（不帶參數，驗全庫）0 ERROR；有修正就再 commit。
- `gh pr create` 後回報 PR URL 就結束；合併與收尾交給 Root Main Agent。
