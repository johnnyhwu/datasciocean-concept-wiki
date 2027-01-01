---
id: long-docs-selective-reading
title: "超長文件改放檔案讓 Agent 挑著讀，可省 token 又不掉分，但短文件未必划算"
type_hint: 發現
context_type: evidence_from_single_source
sources:
  - article: no-need-long-context
    article_title: "你真的需要超長 Context 嗎？NVIDIA 論文拆解交接單壓縮與「省 4–8 倍」帳單真相"
    url: https://datasciocean.com/paper-intro/no-need-long-context/
    sections:
      - "長 Context 為什麼貴？從 KV Cache 到 GPU 吞吐量"
      - "挑著讀真的比整份塞進 Context 更好嗎？"
      - "短視窗壓縮的準確度真的沒掉嗎？13 個基準實測拆解"
      - "RQ2 長輸入：贏在挑著讀，而且別把找針型成績當成常態"
      - "論文沒回答的限制與工程落地建議"
    first_appearance: true
parent: null
related:
  - short-window-accuracy-two-conditions
  - six-field-handoff-note
  - compaction-savings-assumed-discount
  - intermediate-results-out-of-context
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: "超長文件不必整份塞進 context：改放檔案，讓 Agent 先搜尋再讀小窗口，在真實長文件基準上準確度大致持平或更好；但文件不長時，來回查詢可能讓總對話比原文還長"
    source_quotes:
      - "對超長文件確實更好，但在短文件上可能反而不划算。"
      - "在 LOONG 與 AA-LCR 準確度持平或大漲，但 10K–100K 短文件常因來回查詢讓總對話比原文還長。"
      - "LongBench v2 | −0.4／+1.8"
    anchor_type: 部落格判斷
    qualifiers:
      - text: "實測用的是 Claude Opus 4.5 與 GPT 5.6 Sol"
        source_quote: "主力實驗在 Claude Opus 4.5 與 GPT 5.6 Sol 上跑了 13 個基準。"
    importance: 1
    status: normal

  - id: c2
    role: context
    text: "NVIDIA 論文《You don't need long context》把長輸入任務化約成長流程任務：長文件不貼進對話，而是放進檔案系統，配給 Agent 挑著讀的工具，讀大文件就變成一連串短動作"
    source_quotes:
      - "這篇論文最關鍵的結構轉換，是**把 LCW2 化約成 LCW1**：長文件不再貼進對話，而是放進檔案系統，配給 agent 挑著讀的工具，於是「讀大文件」就變成一連串短動作。"
      - "LCW2 | 長輸入任務（Long-Input）"
      - "LCW1 | 長流程任務（Long-Horizon）"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c3
    role: anchor
    text: "翻譯一句 Kalamang 語時附上約 100 萬字元、18,830 行的文法書：Agent 先用 grep 找到命中行，再讀周圍 36 行就作答，讀進來的窗口約占全書行數的 0.2%"
    source_quotes:
      - "把一句 Kalamang 語翻成英文，附帶一本約 100 萬字元、18,830 行的文法書。Agent 先用 `grep` 找 `kademor` 命中第 3840 行，再用 `doc-read` 讀第 3835 到 3870 行（共 36 行），確認資訊足夠就作答；不夠才換詞重搜。"
      - "真正吃掉 token 的只有命中行加上 36 行窗口，僅占全書行數的 0.2%。"
    anchor_type: 實驗結果
    comparison_target: "整本文法書的 18,830 行"
    importance: 2
    status: normal

  - id: c4
    role: mechanism
    text: "挑著讀不是模型天生會做的事，要靠雙重護欄逼出來：工具層對單次讀取設字元硬上限，系統提示詞則明確要求先搜尋、讀需要的段落、不要倒出整份文件"
    source_quotes:
      - "「挑著讀」不是模型天生會做的事，必須靠**雙重護欄**逼出來：工具層設下 8,000 字元硬上限讓它灌不爆 context，同時在系統提示詞明確下令「只讀需要的段落、不要倒出整份文件、先搜實體再讀周圍驗證」。"
    anchor_type: 部落格判斷
    importance: 2
    status: normal

  - id: c5
    role: mechanism
    text: "讀取工具 doc-read 每次回傳有硬上限的文字窗口，並告訴 Agent 下一段怎麼讀；另外三個輕量工具負責列出文件、查行數大小、產生搜尋詞的同義詞與變化形"
    source_quotes:
      - "讀取有硬上限的文字窗口：預設 6,000 字元、硬上限 8,000 字元，並回傳「下一段怎麼讀」"
      - "列出環境中有哪些可用文件"
      - "查詢文件行數與大小"
      - "協助產生搜尋詞的同義詞與變化形"
      - "論文新增的四個輕量工具"
    anchor_type: 設計參數
    importance: 3
    status: normal

  - id: c6
    role: evidence
    text: "真實文件基準的表現：LongBench v2 準確度 Opus −0.4、GPT +1.8 pp；LOONG 是 Opus 約 +10、GPT +3 到 +5 pp；跨文件推理的 AA-LCR 是 Opus +15 到 +19、GPT +1 pp"
    source_quotes:
      - "類型 | 基準名稱 | \\(\\Delta\\) 準確度（Opus／GPT，pp）"
      - "真實文件 | LongBench v2 | −0.4／+1.8"
      - "真實文件 | LOONG（多份財報、論文） | 約 +10／+3 到 +5"
      - "真實文件 | AA-LCR（跨文件推理） | +15 到 +19／+1"
    anchor_type: 實驗結果
    comparison_target: "同模型把整份文件貼進對話的對照組"
    importance: 2
    status: normal

  - id: c7
    role: evidence
    text: "用官方價換算，LOONG 約省 2.6 到 4.4 倍、AA-LCR 約省 1.8 到 3.5 倍；例外是 LongBench v2，Opus 省 1.5 倍，GPT 反而貴 14%"
    source_quotes:
      - "換算出不帶任何折扣假設的**官方價實付倍率**"
      - "LongBench v2 | −0.4／+1.8 | Opus 省 1.5 倍；GPT 反而貴 14%"
      - "LOONG（多份財報、論文） | 約 +10／+3 到 +5 | 約 2.6 到 4.4 倍"
      - "AA-LCR（跨文件推理） | +15 到 +19／+1 | 約 1.8 到 3.5 倍"
    anchor_type: 部落格考證
    comparison_target: "同模型把整份文件貼進對話的對照組，依官方價計算的成本"
    importance: 2
    status: normal

  - id: c8
    role: mechanism
    text: "長輸入實驗的差距幾乎都來自挑著讀，而不是壓縮（對話快滿時寫交接單、換新對話）：多數設定下，實驗組交接次數的中位數幾乎是零"
    source_quotes:
      - "長輸入組在多數設定把上限鎖在 16K，實驗組中位數的交接次數幾乎都是 0（Appendix F），所以圖 5 的差距幾乎全數來自「挑著讀」而非「壓縮」"
    anchor_type: 部落格推論
    importance: 3
    status: normal

  - id: c9
    role: evidence
    text: "LOONG 的 1,600 題（Opus 4.5）裡，原文在 10K 到 100K 的較短區間，不少題目挑著讀累積出來的對話比原文還長"
    source_quotes:
      - "論文用 Opus 4.5 在 LOONG（48K/40K 設定，1,600 題）上畫出了「挑著讀累積的對話長度」與「原始文件長度」的散布圖"
      - "可以看到在 10K 到 100K 較短的文件區間裡，不少點落在虛線上方——也就是挑著讀來回搜尋累積出來的對話，反而比直接貼進原文還長。"
    anchor_type: 實驗結果
    comparison_target: "原始文件長度（直接貼進對話）"
    figures:
      - file: figures/no-need-long-context/fig5-loong-conversation-length.png
        article: no-need-long-context
        src: fig5-loong-conversation-length.png
        caption: "圖 3｜LOONG 任務中，挑著讀累積的對話長度與原始文件長度對比。在 10K–100K 的較短文件區間，大量資料點落在 y = x 虛線上方。（來源：原始論文 Figure 8）"
        sha256: 7d136da061944fef51e64eb2a3a3228b831becfb18f8d82d9f23e56be7a41b33
    importance: 2
    status: normal

  - id: c10
    role: qualifier
    text: "文件夠短時，直接貼進對話往往更省事也更省 token；長文件才輪得到挑著讀發揮威力"
    source_quotes:
      - "文件夠短時直接貼進去往往更省事也更省 token；長文件才輪得到挑著讀發揮威力。"
    anchor_type: 部落格判斷
    importance: 3
    status: pending_author_confirmation

  - id: c11
    role: evaluation
    text: "合成找針型基準上 +4.6 到 +40 pp、省約 5 到 70 倍的成績最不該拿來外推：把關鍵句藏在無關雜訊裡，正好是 grep 的強項"
    source_quotes:
      - "找針型（合成） | NIAH、RULER、Counting-Stars、BABILong | +4.6 到 +40 | 約 5 到 70 倍"
      - "**最不該拿來外推**：把關鍵句藏在無關雜訊裡，`grep` 天生降維打擊"
    anchor_type: 部落格判斷
    comparison_target: "把整份文件貼進對話的對照組"
    qualifiers:
      - text: "部分找針文件已超過 Opus 的 200K 視窗，論文沒交代對照組是否被截斷，領先可能有一部分是截斷紅利"
        source_quote: "NIAH、RULER、BABILong 文件長達 50 萬到 100 萬 token，已超過 Opus 200K 視窗，論文卻未交代對照組是否被直接截斷…若對照組根本沒看到答案所在段落，大幅領先就有一部分只是截斷紅利。"
    importance: 3
    status: normal
```

## 名詞補充（通用知識，非 blog 內容）

- grep：在檔案裡搜尋文字的指令
- pp：百分點（percentage point），兩個百分比相減的差
- LongBench v2、LOONG、AA-LCR：測試模型處理長文件能力的公開基準
