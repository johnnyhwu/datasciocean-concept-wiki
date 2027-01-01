---
id: compaction-savings-assumed-discount
title: "「短視窗省 4 到 8 倍」靠的是假設打兩折，照現行 API 價可能只省 1.3 倍甚至更貴"
type_hint: 發現
context_type: bound_to_source
sources:
  - article: no-need-long-context
    article_title: "你真的需要超長 Context 嗎？NVIDIA 論文拆解交接單壓縮與「省 4–8 倍」帳單真相"
    url: https://datasciocean.com/paper-intro/no-need-long-context/
    sections:
      - "長 Context 為什麼貴？從 KV Cache 到 GPU 吞吐量"
      - "Context Compaction 是什麼？三種歷史管理機制對比"
      - "短視窗壓縮的準確度真的沒掉嗎？13 個基準實測拆解"
      - "「省 4 到 8 倍」是真的嗎？現行 API 帳單與前綴快取實算"
      - "拆開「打兩折」公式：省下來的不是 Token，是假設折扣"
      - "論文漏算的一筆帳：前綴快取的寫入溢價"
      - "論文沒回答的限制與工程落地建議"
    first_appearance: true
parent: null
related:
  - short-window-accuracy-two-conditions
  - six-field-handoff-note
  - long-docs-selective-reading
  - agent-cost-cache-read-dominates
  - context-edit-cost-by-position
  - compaction-threshold-escape-valve
  - jev-speedup-claims-confounds
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: "論文宣稱短視窗省 4 到 8 倍，在現行商業 API 下不成立：倍數幾乎全來自假設 16K 視窗打兩折，照官方價實算，Opus 4.5 省 1.3 倍，GPT 5.6 Sol 反而貴 21%"
    source_quotes:
      - "在現行商業 API 下不是真的。SWE-bench Verified 的 16K/12K 設定按官方價實算，Opus 4.5 只從 $420 降到 $312.65（省 1.3 倍），GPT 5.6 Sol 甚至從 $167.68 漲到 $203.12（貴 21%）；論文宣稱的 6.7 倍與 4.1 倍，幾乎全來自「假設 16K 視窗打兩折」。"
      - "**別把「省 4 到 8 倍」寫進 API 預算**"
    anchor_type: 部落格考證
    comparison_target: "同模型保留完整歷史（不壓縮）的官方價成本"
    qualifiers:
      - text: "實付數字取自 SWE-bench Verified 的 16K/12K 設定"
        source_quote: "SWE-bench Verified 的 16K/12K 設定按官方價實算"
    importance: 1
    status: normal

  - id: c2
    role: context
    text: "出處是 NVIDIA 論文《You don't need long context》：把 Agent 的視窗縮短，對話快滿時做壓縮（compaction），也就是寫下交接狀態、丟棄舊歷史並開啟新對話。設定寫成「總上限/交接門檻」，超過門檻就交接，寫到總上限仍沒寫完則終止該段對話"
    source_quotes:
      - "Context compaction 是讓模型在對話快滿時寫下交接狀態、丟棄舊歷史並開啟新對話的機制。"
      - "超過門檻（如 `32K/24K` 的 24K）時寫交接單並開新對話 | 若寫到總上限 32K 仍未寫完，該段對話直接終止"
      - "SWE-bench Verified 的 16K/12K 設定"
    anchor_type: 背景說明
    importance: 2
    status: normal

  - id: c3
    role: anchor
    text: "SWE-bench Verified 的 16K/12K 設定下，照官方價，Claude Opus 4.5 的帳單從 420 美元降到 312.65 美元，GPT 5.6 Sol 則從 167.68 美元升到 203.12 美元；論文圖表卻分別宣稱省 6.7 倍與 4.1 倍"
    source_quotes:
      - "Opus 4.5 只從 $420 降到 $312.65"
      - "把 SWE-bench Verified（16K/12K）的官方價帳單跟圖表倍數並排"
      - "Claude Opus 4.5 | $420.00 → $312.65 | 便宜 1.3 倍 | 6.7 倍"
      - "GPT 5.6 Sol | $167.68 → $203.12 | **反貴約 21%** | 4.1 倍"
    anchor_type: 部落格考證
    comparison_target: "同模型全程記錄對照組的官方價成本"
    importance: 2
    status: normal

  - id: c4
    role: mechanism
    text: "兩折的由來：作者取三個開源模型在 256K 與 16K 視窗的吞吐量比值（0.2772、0.1777、0.1439），平均取整成 0.20，再直接套到閉源模型的價格上"
    source_quotes:
      - "作者先拿圖 1 三個開源模型在 256K 與 16K 的吞吐量比值"
      - "（GLM 0.2772、Kimi 0.1777、Qwen 0.1439），平均取整得到折扣率 \\(r = 0.20\\)，接著直接套到閉源模型上做線性內插"
    anchor_type: 設計參數
    comparison_target: "各模型在 16K 視窗的吞吐量"
    qualifiers:
      - text: "這是論文依假設折扣算出的估計，不是實付帳單"
        source_quote: "圖 4 與圖 5 下排的**成本節省倍數卻是假設性估算**"
    importance: 2
    status: normal

  - id: c5
    role: evidence
    text: "把折扣拿掉就看得到落差：Opus 的 312.65 美元打兩折約 62.53 美元，420 除以它約 6.7；GPT 的 203.12 美元打兩折約 40.62 美元，167.68 除以它約 4.1"
    source_quotes:
      - "Opus 的 $312.65 打兩折約 $62.53，\\(420 / 62.53 \\approx 6.7\\)；GPT 的 $203.12 打兩折約 $40.62，\\(167.68 / 40.62 \\approx 4.1\\)。"
    anchor_type: 數學推導
    comparison_target: "同模型全程記錄對照組的官方價成本"
    importance: 3
    status: normal

  - id: c6
    role: evaluation
    text: "這組倍數要成立得同時滿足三個前提：供應商依視窗分級定價（現行並無）、閉源模型的成本曲線跟三款開源模型一致（未公開驗證）、對照組按最大視窗計價（但對照組多數題目本來就很短）"
    source_quotes:
      - "這組漂亮的倍數要成立，必須同時滿足三個前提：供應商依視窗分級定價（現行並無）、閉源模型成本曲線跟三款開源模型一致（未公開驗證）、以及對照組一律按最大視窗計價（但對照組多數題目本來就很短）。"
    anchor_type: 部落格判斷
    importance: 2
    status: normal

  - id: c7
    role: evidence
    text: "短視窗的硬體紅利是實測出來的：H100 上用 vLLM 跑三個開源模型，視窗從 256K 縮到 16K，輸出吞吐量放大 3.6 到 7 倍"
    source_quotes:
      - "在 H100 上用 vLLM 實測三個開源模型，視窗從 256K 縮到 16K，輸出吞吐量立刻放大 3.6 倍到 7 倍。"
    anchor_type: 實驗結果
    comparison_target: "同模型在 256K 視窗的輸出吞吐量"
    figures:
      - file: figures/no-need-long-context/fig1-throughput-vs-window.png
        article: no-need-long-context
        src: fig1-throughput-vs-window.png
        caption: "圖 1｜視窗開得越大，GPU 每秒吐字越慢。從 256K 縮到 16K，三款模型吞吐量分別提升 3.6×、5.6× 與 7.0×。（來源：原始論文 Figure 4）"
        sha256: d751022781cba8bad129068f2a3e9471f12ff39aa432886f5c9fe89b74220733
    importance: 2
    status: normal

  - id: c8
    role: mechanism
    text: "長 context 貴在兩處：每生成一個新 token 要重讀先前的 KV cache（為先前 token 預先算好、留著重用的資料）；視窗越大，每個請求預留的記憶體越多，同一張 GPU 能併發的請求就變少"
    source_quotes:
      - "模型每吐出一個新 token，attention 機制都必須回頭讀取前面所有 token 預先算好的 **KV cache**。"
      - "視窗開得越大，每個請求得預留的 KV cache 記憶體越多，同一張 GPU 能同時塞進去的併發請求變少"
    anchor_type: 背景說明
    importance: 3
    status: normal

  - id: c9
    role: evaluation
    text: "真正吃得到這個紅利的，是自架模型、自付 GPU、而且能把最大序列長度鎖死的團隊"
    source_quotes:
      - "唯一真正吃得到這個紅利的，是**自架模型、自付 GPU 且能把最大序列長度鎖死**的團隊。"
    anchor_type: 部落格判斷
    importance: 2
    status: normal

  - id: c10
    role: mechanism
    text: "壓縮會破壞前綴快取：prompt 開頭一致才能以低價讀取快取，一旦換上全新的交接單，變動點之後的內容就得重新寫入"
    source_quotes:
      - "壓縮會破壞**前綴快取（Prefix Caching）**。只要 prompt 開頭一致，就能以極低價讀取快取；一旦交接換上全新的交接單，變動點之後的全部內容都得重新寫入快取"
    anchor_type: 背景說明
    importance: 2
    status: normal

  - id: c11
    role: evidence
    text: "用量數據看得到快取流失：Opus 4.5 跑 SWE-bench Verified，壓縮後命中快取的輸入從 420.0M 降到 127.3M token，未命中、價格較高的新輸入反而從 20.0M 增到 28.3M"
    source_quotes:
      - "Token 類別（Opus 4.5, SWE-bench Verified） | 全程記錄（FHA） | 壓縮（16K/12K）"
      - "快取命中的輸入（$0.5/M） | 420.0M | 127.3M"
      - "未命中的新輸入（$5/M） | 20.0M | **28.3M**"
      - "壓縮後低價快取輸入大減，高價新輸入反而增加。"
    anchor_type: 實驗結果
    comparison_target: "Opus 4.5 全程記錄（不壓縮）的 token 用量"
    importance: 3
    status: normal

  - id: c12
    role: evidence
    text: "論文沒計入快取寫入溢價（寫入快取的單價比基本輸入價高）；blog 以 Anthropic 定價推算，Opus 的優勢在 5 分鐘快取下仍約 1.3 倍（348 對 445 美元），在 1 小時快取下縮到約 1.1 倍（454 對 520 美元）"
    source_quotes:
      - "論文只用了 $5/M 與 $0.5/M 兩種輸入價，完全沒有計入寫入溢價。"
      - "在 5 分鐘快取（每百萬 token 多 $1.25）下，Opus 壓縮組從 $313 升到 $348，對比對照組 $445 仍維持約 1.3 倍優勢；但在 1 小時快取（每百萬 token 多 $5）下，壓縮組跳到 $454，對比對照組 $520，節省倍率被擠壓到只剩約 1.1 倍。"
      - "快取讀取只要基本輸入價的 0.1 倍，但 5 分鐘快取寫入要 1.25 倍，1 小時快取寫入更是高達 2 倍。"
      - "以 [Anthropic 官方定價](https://platform.claude.com/docs/en/about-claude/pricing)為例"
    anchor_type: 部落格考證
    comparison_target: "計入同樣寫入溢價的全程記錄對照組"
    qualifiers:
      - text: "這是上限推算，假設新輸入全是快取寫入"
        source_quote: "如果我們取上限推算（假設所有新輸入都是快取寫入）"
    importance: 3
    status: normal

  - id: c13
    role: qualifier
    text: "走商業 API 的團隊，先用自家流量把前綴快取的寫入溢價算進去，再決定要不要為了省錢做壓縮"
    source_quotes:
      - "走商業 API 的話，請先用自家流量把前綴快取寫入溢價算進去再拍板。"
    anchor_type: 部落格判斷
    importance: 3
    status: normal
```

## 名詞補充（通用知識，非 blog 內容）

- vLLM：開源的大型語言模型推論服務框架
- H100：NVIDIA 的資料中心 GPU
- SWE-bench Verified：用真實開源專案的問題單測試 coding agent 的基準
