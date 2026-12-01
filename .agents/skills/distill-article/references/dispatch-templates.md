# 派發 subagent 的訊息範本

共通原則：
- 一律派發**全新** subagent（不帶撰寫者推理、不帶上一輪審查結果）；訊息只給提示詞路徑與變數，不貼提示詞全文。
- 提示詞檔位於 `<repo>/.agents/skills/distill-article/references/`；訊息中所有路徑一律用**絕對路徑**。
- 下方 `S` 代表本次工作的暫存目錄 `review/`（不進 repo）：
  - `S/limits.md`：關鍵限制表
  - `S/final/round1-final.json`：Track A 統合對證與全文審查輸出
  - `S/<card>/r1-snap.md`（與 `.fp.json`）、`accepted.json`：指紋基準
  - `S/<card>/reader.md`、`round1-reader.json`：Track B 讀者版與輸出
  - `S/<card>/aud-r2.md`、`round2-auditor.json`：Round 2 增量補審副本與輸出
- **永遠以腳本驗證為準**（`verify_final_audit.py`、`verify_reader.py`、`verify_audit.py`），不直接採信 subagent 的口頭摘要。
- **節省固定成本**：Round 1 全篇只需 **2 個並行 subagent**（Track A + Track B）；Round 2 增量補審把所有改動卡併成 **1 個 subagent**。

## 1. Round 1 Track A：統合對證與全文審查（1 個 subagent，與 §2 並行）

```
請先讀取提示詞檔 <repo>/.agents/skills/distill-article/references/final-audit-prompt.md，依「---」線以下內容執行統合對證與全文審查任務。變數：
- BLOG_PATH = <repo>/blog/content/posts/<section>/<slug>/index.zh-tw.md
- CARD_PATHS =
  <repo>/wiki/concepts/<card-1>.md
  <repo>/wiki/concepts/<card-2>.md
- OUT_PATH = S/final/round1-final.json
- article 欄位填 <slug>
- <有附圖> 凡主張含 figures，請用 Read 看 <repo>/wiki/<file> 並填寫 figure_checks（必填 location 與 read）。
- <無附圖> 本篇所有卡皆無附圖，figure_checks 給空陣列。
除提示詞檔、BLOG_PATH、CARD_PATHS 與上述附圖外，不准讀其他檔案。
```

驗證：
```
uv run python .agents/skills/distill-article/scripts/verify_final_audit.py S/final/round1-final.json <repo>/wiki/concepts/<card-1>.md <repo>/wiki/concepts/<card-2>.md --check-figures
```

## 2. Round 1 Track B：批次獨立讀者與可用性審查（1 個 subagent，與 §1 並行）

先為每張卡跑 `make_reader_copy.py <card.md> S/<card>/reader.md`。

```
請先讀取提示詞檔 <repo>/.agents/skills/distill-article/references/reader-prompt.md，依「---」線以下內容執行批次獨立讀者任務。每張卡必須各自獨立評估（假裝沒讀過其他張），各自寫出對應的 JSON。變數：
- BACKGROUND_TERMS_PATH = <repo>/config/background-terms.md
- READER_COPIES_AND_OUTS：
  1. READER_COPY = S/<card-1>/reader.md → OUT_PATH = S/<card-1>/round1-reader.json
  2. READER_COPY = S/<card-2>/reader.md → OUT_PATH = S/<card-2>/round1-reader.json
除提示詞檔、BACKGROUND_TERMS_PATH 與上述 READER_COPY 外，不准讀其他檔案。
```

逐卡驗證：
```
uv run python .agents/skills/distill-article/scripts/verify_reader.py S/<card-1>/reader.md S/<card-1>/round1-reader.json
```

## 3. Round 2 增量補審（多張卡合併成 1 個 subagent）

先用 `claim_fingerprints.py diff` 找出改動主張，再用 `make_auditor_copy.py <card.md> S/<card>/aud-r2.md --only <ids>` 產生各卡補審副本（**派發前務必確認哪些受審主張有附圖，不要憑印象寫**）。

```
請先讀取提示詞檔 <repo>/.agents/skills/distill-article/references/auditor-prompt.md，依「---」線以下內容執行增量對證任務。請依序審完以下 N 份副本，各寫各的 JSON，不要把一份的原文拿去支持另一份。每份只審 ONLY_CLAIMS 列出的主張（其餘已通過，只供互核）。凡受審主張副本內有列「參考圖」者，務必用 Read 看圖並寫 figure_checks；無附圖者 figure_checks 給空陣列。

1. AUDITOR_COPY = S/<card-a>/aud-r2.md；OUT_PATH = S/<card-a>/round2-auditor.json；ONLY_CLAIMS = c3, c7
2. AUDITOR_COPY = S/<card-b>/aud-r2.md；OUT_PATH = S/<card-b>/round2-auditor.json；ONLY_CLAIMS = c1
除提示詞檔、上述 AUDITOR_COPY 與副本中列出的參考圖檔外，不准讀其他檔案。
```

逐份驗證：
```
uv run python .agents/skills/distill-article/scripts/verify_audit.py <repo>/wiki/concepts/<card-a>.md S/<card-a>/round2-auditor.json --copy S/<card-a>/aud-r2.md --only c3,c7
```
