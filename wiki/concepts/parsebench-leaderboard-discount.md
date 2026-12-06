---
id: parsebench-leaderboard-discount
title: ParseBench 的 84.9% 第一名要打三個折扣；只看大家都有做的三個維度，領先從 13.9 分縮到 5.4 分
type_hint: 判斷
context_type: bound_to_source
sources:
  - article: parsebench
    article_title: "PDF 解析排行榜能信嗎？拆解 ParseBench 的評分設計"
    url: https://datasciocean.com/paper-intro/parsebench/
    sections:
      - 前言
      - 開不開源？評分方法送你，得分的產品要付錢
      - 排行榜數字：84.9% 這個第一名，要打多少折
      - 可以帶走的三個技巧
      - 結論
    first_appearance: true
parent: null
related:
  - parsebench-semantic-correctness-dimensions
  - baseline-who-built-it
  - jev-speedup-claims-confounds
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: LlamaParse Agentic 在 ParseBench 以 84.9% 居冠，但這個第一名要打折：這是廠商自家出題的 benchmark、拿 agent pipeline 打單次呼叫，而 Overall 是五維未加權平均；只看大家都真的有在做的三個維度，領先從 13.9 分縮到 5.4 分，領先仍是真的，只是沒有排行榜看起來那麼誇張
    source_quotes:
      - "至於排行榜上 84.9% 這個第一名，記得它是廠商自家出題、拿 agent pipeline 打單次呼叫"
      - "Overall 是五個維度未加權平均"
      - "如果只看三個大家都真的有在做的維度（表格、內容正確性、視覺定位）"
      - "差距從五維的 13.9 分縮到 5.4 分"
      - "領先仍然是真的，只是沒有排行榜看起來那麼誇張。"
    anchor_type: 部落格考證
    comparison_target: LlamaParse Agentic 對最佳外部競品（五維平均為 Gemini 3 Flash，三維平均為 Azure DI）
    importance: 1
    status: normal
  - id: c2
    role: context
    text: ParseBench 是 LlamaIndex／LlamaParse 團隊提出、評 PDF 解析品質的基準，分表格、圖表、內容正確性、格式、視覺定位五個維度；論文宣稱的結果是自家 LlamaParse Agentic 以 84.9% 居冠，最強的外部競品是 Gemini 3 Flash（71.0%）與 Reducto（67.8%）
    source_quotes:
      - "作者來自 LlamaIndex／LlamaParse 團隊，論文裡也拿自家的 LlamaParse 打了個第一名"
      - "論文宣稱的結果是 LlamaParse Agentic 以 84.9% 居冠，最強的外部競品是 Gemini 3 Flash（71.0%）跟 Reducto（67.8%）。"
    anchor_type: 實驗結果
    comparison_target: ParseBench 五維 Overall 分數下的各家 provider
    qualifiers:
      - text: 這是廠商自家的 benchmark，出題與評分標準都由 LlamaParse 團隊自己決定
        source_quote: "第一，這是廠商自家的 benchmark，作者信箱清一色是 `@runllama.ai`——自己出題、自己訂評分標準、自己拿第一名。"
    figures:
      - file: figures/parsebench/table5.png
        article: parsebench
        src: table5.png
        caption: 表 5 — ParseBench 主要結果，LlamaParse Agentic 以 84.9% 排名第一。（來源：原始論文）
        sha256: 450236c34d03de38abe01188b0475ba8ec45312bd2ed16885962fb2219b5bffb
    importance: 2
    status: normal
  - id: c3
    role: evaluation
    text: 第一個折扣：這是廠商自家的 benchmark，作者信箱清一色是 @runllama.ai，自己出題、自己訂評分標準、自己拿第一名。論文寫了「鼓勵獨立複現，外部得到更強結果會證實這個 benchmark 有用」，寫得漂亮，但不改變評分規則裡每個設計選擇都是他們自己做的事實
    source_quotes:
      - "第一，這是廠商自家的 benchmark，作者信箱清一色是 `@runllama.ai`——自己出題、自己訂評分標準、自己拿第一名。論文有意識到這點，寫了一句「我們鼓勵獨立複現，外部得到更強結果會證實這個 benchmark 有用，而不是削弱它」，這句話寫得很漂亮，但不改變評分規則裡每一個設計選擇都是他們自己做的這個事實。"
    anchor_type: 部落格判斷
    importance: 2
    status: normal
  - id: c4
    role: evaluation
    text: 第二個折扣：比較對象不對等。競品的 VLM 用單一 prompt 呼叫一次、商用 parser 用預設設定，自家系統卻是多步驟、帶工具、會迭代精修的 agent pipeline；這不是模型能力的比較，而是「系統 vs 單次呼叫」的比較
    source_quotes:
      - "第二，比較對象根本不對等：競品的 VLM 是用單一 prompt 呼叫一次，商用 parser 是用預設設定，自家系統卻是多步驟、帶工具、會迭代精修的 agent pipeline。拿 agent pipeline 去比單次推論，贏了並不奇怪——這不是模型能力的比較，是「系統 vs 單次呼叫」的比較。"
    anchor_type: 部落格判斷
    importance: 2
    status: normal
  - id: c5
    role: evidence
    text: 論文自己就提供了佐證：另一家競品切換成 agentic 模式後，整體多了 5 分、表格多 10 分、圖表多 16 分；光是「換成 agentic」這個動作本身就值不少分，跟是誰做的沒關係
    source_quotes:
      - "論文自己也提供了佐證：另一家競品切換成 agentic 模式後，整體多了 5 分，表格多 10 分，圖表多 16 分。光是「換成 agentic」這個動作本身就值不少分，跟是誰做的沒關係。"
    anchor_type: 實驗結果
    comparison_target: 同一家競品切換前的非 agentic 模式
    importance: 3
    status: normal
  - id: c6
    role: evaluation
    text: 第三個折扣：Overall 是五個維度的未加權平均，而某些傳統 parser 的 charts 只有 1 到 6 分；blog 認為這不是能力差距，是「有沒有做這個功能」的差距，傳統 IDP（文件處理）產品從來沒打算把圖表轉成資料表
    source_quotes:
      - "第三，Overall 是五個維度未加權平均"
      - "某些傳統 parser 的 charts 只有 1 到 6 分"
      - "這不是能力差距，是「有沒有做這個功能」的差距——傳統 IDP 產品從來沒打算把圖表轉成資料表。"
    anchor_type: 部落格判斷
    comparison_target: ParseBench charts 維度的各家 provider 分數
    importance: 2
    status: normal
  - id: c6b
    role: evaluation
    text: blog 稱 charts 與 semantic formatting（格式）兩個維度大多數競品接近 0 分
    source_quotes:
      - "charts 跟 semantic formatting 這兩個維度，大多數競品接近 0 分"
    anchor_type: 部落格考證
    comparison_target: ParseBench charts 與 semantic formatting 維度的各家 provider 分數
    importance: 5
    status: pending_author_confirmation
  - id: c7
    role: evidence
    text: 只看大家都真的有在做的三個維度（表格、內容正確性、視覺定位），LlamaParse Agentic 的三維平均是 87.0，最佳外部競品換成 Azure DI，是 81.6；差距從五維的 13.9 分縮到 5.4 分
    source_quotes:
      - "如果只看三個大家都真的有在做的維度（表格、內容正確性、視覺定位），LlamaParse Agentic 的三維平均是 87.0，最佳外部競品（這裡換成 Azure DI）是 81.6，差距從五維的 13.9 分縮到 5.4 分，而且最強競品的身分還換了人。"
    anchor_type: 部落格考證
    comparison_target: 三維平均下的最佳外部競品 Azure DI（五維平均下為 Gemini 3 Flash）
    figures:
      - file: figures/parsebench/table5.png
        article: parsebench
        src: table5.png
        caption: 表 5 — ParseBench 主要結果，LlamaParse Agentic 以 84.9% 排名第一。（來源：原始論文）
        sha256: 450236c34d03de38abe01188b0475ba8ec45312bd2ed16885962fb2219b5bffb
    importance: 2
    status: normal
  - id: c8
    role: evaluation
    text: 成本前緣圖也要保留：論文自己的成本是內部數字，拿去跟別人公開標價比，不是同一種東西
    source_quotes:
      - "成本前緣圖（上面那張圖 5）也一樣要保留：論文自己的成本是內部數字，跟別人公開標價比，不是同一種東西，圖看看就好。"
    anchor_type: 部落格判斷
    importance: 4
    status: normal
  - id: c9
    role: evidence
    text: 排名之外更該放在心上的現象：論文提到 VLM 擅長內容層級的理解，專用 parser 擅長結構跟版面感知的抽取，而下游的 document agent 兩者都需要
    source_quotes:
      - "排名之外，論文其實提到一個更該放在心上的現象：VLM 擅長內容層級的理解，專用 parser 擅長結構跟版面感知的抽取，而下游的 document agent 兩者都需要。"
    anchor_type: 原作者解讀
    importance: 3
    status: normal
  - id: c10
    role: evidence
    text: 單次呼叫的 VLM 在視覺定位上有的只拿 6 分；原因不是框畫歪了一點，而是它們輸出的是頁面級的粗略大區塊，根本沒做元素級的分解
    source_quotes:
      - "有的只拿 6 分，原因不是框畫歪了一點，而是它們輸出的是「頁面級的粗略大區塊」，根本沒在做元素級的分解。"
    anchor_type: 原作者解讀
    comparison_target: ParseBench 視覺定位維度的各家 provider 分數
    importance: 4
    status: normal
  - id: c11
    role: evaluation
    text: 開不開源要分三層：評分方法（公式）論文寫得清楚，可自己實作；資料集加評測程式碼論文宣稱開源在 HuggingFace 與 GitHub；拿第一名的 LlamaParse 不開源，是付費 API
    source_quotes:
      - "評分方法（也就是上面那些公式）論文裡寫得清清楚楚，公開的，可以自己實作，不需要任何授權；資料集加評測程式碼，論文宣稱開源在 HuggingFace 跟 GitHub，可以拿來跑自己的 parser"
      - "至於拿到第一名的 LlamaParse 本人，不開源，是要付費的 API。"
    anchor_type: 部落格考證
    qualifiers:
      - text: 實際 repo 狀態與授權條款 blog 沒有查證，開源是論文自己的宣稱
        source_quote: "但實際 repo 狀態跟授權條款我沒有查證，這是論文自己的宣稱"
    importance: 4
    status: normal
  - id: c12
    role: evaluation
    text: 論文提出的「方法」是評分方法，不是解析方法，完全沒告訴你怎麼把 PDF 解得更好；對自家系統只有一句話（多步驟 pipeline、編排 VLM、搭配專用工具、迭代精修），沒有實作細節、架構圖或 prompt，附錄卻把所有競品的 prompt 全文貼出來。評分規則是送你的，得分的產品要你付錢
    source_quotes:
      - "這篇論文提出的「方法」是評分方法，不是解析方法，它完全沒告訴你怎麼把 PDF 解得更好。論文對自家系統的描述只有一句話——多步驟 pipeline、編排 VLM、搭配專用工具、迭代精修，沒有任何實作細節、沒有架構圖、沒有 prompt。附錄反而把所有競品的 prompt 全文貼出來了，自己的一個字都沒有。說白了，評分規則是送你的，但得分的產品要你付錢。"
    anchor_type: 部落格判斷
    importance: 3
    status: normal
  - id: c13
    role: evaluation
    text: 排行榜數字、LlamaParse 自己的做法、成本前緣圖與那些拍板決定的常數都不用太當真，要用都得自己重新校準；這篇論文研究價值偏低、工程價值偏高，而高在評分設計的思路，不在排行榜的數字
    source_quotes:
      - "至於排行榜數字、LlamaParse 自己的做法（論文一個字都沒寫）、成本前緣圖、還有那一堆拍板決定的常數，這些就不用太當真了，要用都得自己重新校準。"
      - "這篇論文研究價值偏低，工程價值偏高，而且高在「評分設計的思路」，不在排行榜的數字。"
    anchor_type: 部落格判斷
    importance: 3
    status: normal
```

## 名詞補充（通用知識，非 blog 內容）

- VLM：vision-language model，能同時讀圖與文字的模型。
