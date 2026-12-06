# AGENTS.md

本 repo 是 **Stage 1：把 DataSci Ocean（datasciocean.com）的繁體中文 AI 論文解析與工程概念文章，提煉成觀念卡**，累積為可重用的觀念庫（concept wiki）。進入專案後先讀完這份。

```
blog 文章（blog/ submodule）──[Stage 1：提煉觀念]──> wiki/concepts/（觀念卡 + clusters.md）
                                                          │ （被 submodule 進下游 repo，唯讀）
                                                          ├──> datasciocean-social-media（IG 輪播 / Threads 串文）
                                                          └──> datasciocean-video（YouTube 長片動畫 / Short）
```

- 本 repo 定位為 **Truth & Graph Layer**（事實正確性把關＋跨文章知識圖譜），只做 Stage 1。**Presentation Layer 在下游 repo**（`datasciocean-social-media`、`datasciocean-video`），本 repo 不放任何貼文、影音腳本、系列、發布狀態或視覺設計欄位。
- 若部落格文章為「由本 wiki 反向綜述多篇論文」產出（front matter 含 `synthesis: true`），Stage 1 一律跳過不提煉（`validate_card.py` 程式強制阻擋），避免知識自我回授污染圖譜。
- 上下游交接契約以 [`docs/card-format.md`](docs/card-format.md) 與根目錄 `docs/contracts.md` 為準。

## 每次開始前

1. 確認 `blog/` submodule 為最新（若在獨立 `.worktrees/` 開工，先跑 `git submodule update --init --remote blog`；切勿修改 `blog/` 內任何檔案）。
2. 缺環境才跑 `uv sync`（在 worktree 內可設 `UV_CACHE_DIR` 共用主 clone 快取）。環境全在 repo 內（`.venv/`、`.uv-cache/`，設定於 `pyproject.toml`），**禁止安裝任何套件到全域**。所有腳本一律用 `uv run python <script>` 執行。
3. 讀 blog 一律從 repo 根目錄用路徑讀取，**不要 `cd` 進 `blog/`**（避免載入 blog repo 自己的規則與流程）。
4. **新版 Blog Shortcodes 處理原則**：引文只取 Markdown 正文（`{{< kpi >}}` 參數與 `{{< widget >}}` JS 內部數據不當逐字引文來源）；附圖支援 `{{< image >}}` 與 `{{< diagram >}}`；每次建卡完成後必跑 `build_index.py` 與 `build_clusters.py` 同步知識圖譜。

## 核心品質標準（四者並重）

1. **觀念拆解精準有洞見**：抓出真正值得帶走的核心論點、因果機制、增益來源與工程取捨；不照 blog 小節機械切分，不為了湊張數硬拆。
2. **對下游（post / video）高可用**：一句話論點（`title`）精煉有力、主張自然可讀且自足、`importance` 排序清楚（看前幾條就能成篇）、只附真正有幫助的參考圖；拒絕為躲避審查而寫出冗長堆砌的防禦性長句。
3. **事實 100% 忠實**：零幻覺、零腦補；引文逐字存在、數字必有比較對象並經 Python 驗算、錨點歸屬正確、會改變用法的關鍵限定條件確實綁定。
4. **高效收斂、拒絕無效重審**：能用程式檢查的一律交給腳本；審查聚焦「會實質誤導下游的事實與理解問題」，不為無害改寫或字眼潔癖反覆拉扯。

## 不可違反的紅線

1. **blog 是唯一的真相來源。** 不讀原論文，不用模型背景知識補主張。blog 沉默不等於「論文沒做」。唯一例外：教科書級的通用基礎詞（如 temperature、recall）可放在卡 YAML 區塊外的 `## 名詞補充（通用知識，非 blog 內容）`，它不是主張，不當 blog 說法引用。
2. **觀念卡嚴守契約，不放發布格式欄位。** 所有欄位結構必須完全符合 `docs/card-format.md`。
3. **能用程式強制的規則就用程式，不浪費 LLM token。** 結構驗證、引文逐字比對、數字比較對象、附圖雜湊與圖說、跨卡錨點一致性全由 `scripts/` 檢查。
4. **每個比較性數字必有 `comparison_target`；`anchor_type` 必須標對。** 特別是「官方宣稱」標錯會直接誤導下游主詞規則，必擋。
5. **關鍵限定條件綁在主張上（`qualifiers`）。** 下游取用一條主張就會帶出它的限定條件；只綁「沒講會誤導用法」的實質條件，不重複堆砌同義字句。
6. **圖是參考，不是證據。** 主張的 `text` 與 `source_quotes` 永遠來自 blog 文字；圖說只在 `source: figure_caption` 時用於交代範圍／資料集／設定；圖從 blog 原樣複製，不自行生成或改圖。
7. **審查必須獨立、嚴格、但分清輕重。** 審查由全新 subagent 執行，看不到撰寫者推理；有實質事實／理解 blocker 必修，輪數用完仍有 blocker 寧可暫停升級給人，絕不降標放行。
8. **挑好文章後一路做到寫入 wiki；中低風險判斷由撰寫者自主決定並寫進報告，僅高風險問題停下來問人。** 決策邊界見 `.agents/skills/distill-article/SKILL.md`「誰做決定」。

## 要做什麼就讀什麼

| 要做的事 | 讀 |
|---|---|
| 提煉文章、建卡、審查、放行 | `.agents/skills/distill-article/SKILL.md`（主流程入口） |
| 觀念卡欄位契約與驗證規則 | `docs/card-format.md`（Stage 1 / Stage 2 共用契約） |
| 可調參數（主張數範圍、錨點清單、豁免規則） | `config/params.yaml` |
| 背景詞清單（人維護，預設讀者已知） | `config/background-terms.md` |
| 目前觀念庫狀態與 token 紀錄 | `docs/status.md`、`docs/stage1-token-usage.md` |

## 目錄與權責

```
AGENTS.md
.agents/skills/distill-article/   Stage 1 流程（SKILL.md）、指引與審查提示詞（references/）、驗證腳本（scripts/）
.claude/skills                    指向 ../.agents/skills 的 symlink（保持勿刪）
docs/                             card-format.md（契約）、status.md、stage1-token-usage.md
config/                           params.yaml、background-terms.md
wiki/                             index.md、clusters.md（程式產生）、concepts/<id>.md、figures/<article>/
blog/                             blog submodule（唯讀）
tests/                            test_stage1_programs.py、fixtures/concepts/
```

## 與下游 repo 及版本控制的規則

- 下游以 submodule 讀取 `wiki/` 與 `docs/card-format.md`。**除非使用者在當次指示中明確授權，否則不要自行 `git commit` 或 `git push`**。
- 改動 `docs/card-format.md` 的欄位、狀態語意或新增 `anchor_type` 屬於契約變更，必須先停下來提醒人同步更新所有下游 repo（`datasciocean-social-media` 的 `cardlib.py`／`anchor-writing-rules.md` 與 `datasciocean-video` 的 `lib/cards.py`），並記錄在 `docs/status.md`。
- 修改任何腳本、skill 或契約後，必須在同一 PR 同步更新本檔 `AGENTS.md`，並跑 `uv run python tests/test_stage1_programs.py`；新增程式檢查時要同時補上「故意做壞（擋下）」與「正確（放行）」測試。
- 完整範例卡參考：`tests/fixtures/concepts/confound-three-questions.md`。
