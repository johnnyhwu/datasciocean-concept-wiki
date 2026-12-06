---
id: corpusmap-results-gain-source
title: CorpusMap 四個模型整體品質都最高、token 少 34% 到 57%，但領先是穩定不是碾壓，增益有一部分來自「找得到」而不是「答得好」
type_hint: 發現
context_type: bound_to_source
sources:
- article: corpusmap
  article_title: "AI Agent 搜文件庫，需要先畫好地圖嗎？拆解 CorpusMap"
  url: https://datasciocean.com/paper-intro/corpusmap/
  sections:
  - 前言
  - 三個基準與文件庫
  - 指標
  - Overall Quality 與 Rel. Tok. 怎麼算
  - 比較對象（baseline）
  - 主結果
  - 其餘實驗
  - 結論
  first_appearance: true
parent: null
related:
  - corpusmap-entity-map-method
  - corpusmap-build-reuse-incremental
  - retrieval-recall-not-answer-quality
status: active
---

## 主張

```yaml
claims:
- id: c1
  role: thesis
  text: CorpusMap 在四個 GPT 模型的整體品質都最高，同時平均 token 較低；但領先幅度是「穩定」而不是「碾壓」，且集中在兩個基準，增益有一部分來自「找得到」而不是「答得好」
  source_quotes:
  - "CorpusMap 在四個 GPT 模型的整體品質都最高，同時平均 token 較低。但領先幅度是「穩定」而不是「碾壓」，且集中在兩個基準。"
  - "增益有一部分來自「找得到」而不是「答得好」"
  anchor_type: 部落格判斷
  qualifiers:
  - text: 實驗文件庫只有約 2.8k 到 6.4k 份（最大放大到約 2 萬份），遠小於真實的企業語料
    source_quote: "實驗文件庫只有約 2.8k 到 6.4k 份（最大放大到約 2 萬份）"
  - text: HERB 這類瓶頸不在檢索的基準幾乎沒有好處
    source_quote: "HERB 這類瓶頸不在檢索的基準幾乎沒有好處"
  importance: 1
  status: normal
- id: c2
  role: context
  text: 實驗在三個基準上做，只取「答案標註至少兩份 gold 文件」（gold 文件指回答該題真正需要的文件）的題目，共 397 題：EnterpriseRAG-Bench 80 題（文件庫 2,819 份）、WixQA 79 題（6,221 篇客服知識庫文章）、HERB 238 題（6,365 份模擬軟體公司的 Slack、會議逐字稿等）；模型是 GPT-5.5 與 GPT-5.6 的 Luna、Terra、Sol，建構導航層與作答用同一個 LLM
  source_quotes:
  - "gold 文件是基準標註的、回答該題真正需要的文件。"
  - "| EnterpriseRAG-Bench | 80 題（Project Related 40、Conflicting Info 20、Completeness 20） | 2,819 份 |"
  - "| WixQA | 79 題（ExpertWritten 52、Simulated 27） | 6,221 篇 | 完整的客服知識庫文章 |"
  - "| HERB | 238 題（內容型問題） | 6,365 份 | 模擬軟體公司的 Slack、會議逐字稿、文件、PR 等"
  - "選題標準是只取「答案標註至少兩份 gold 文件」的題目。"
  - "共 397 題。"
  - "實驗用的四個模型是 GPT-5.5，以及 GPT-5.6 的 Luna、Terra、Sol 三個版本。"
  - "建構導航層與作答用同一個 LLM（GPT-5.5 建的地圖由 GPT-5.5 來答），跨模型重用另外測。"
  anchor_type: 設計參數
  numeric_kind: non_comparative
  numeric_reason: 計數
  importance: 2
  status: normal
- id: c3
  role: context
  text: 頭條指標 Overall Quality 是三個基準分數的平均，每個基準的分數是該基準所有品質指標的平均；Rel. Tok. 是各基準「該方法的輸入 token ÷ 同模型下 Raw Corpus（不加任何導航層、直接搜原始文件）的 token」的幾何平均
  source_quotes:
  - "其中 \\(Q_b\\) 是基準 \\(b\\) 上，該基準所有品質指標的平均"
  - "\\(r_b\\) 是該方法在基準 \\(b\\) 的 token，除以同一模型下 Raw Corpus 在 \\(b\\) 的 token。取幾何平均"
  - "| Raw Corpus | 無 | 不加任何導航層，agent 直接搜原始文件 |"
  - "| Tokens | 全部 | 一題中，agent 所有 LLM 呼叫的輸入 token 加總 | 成本 |"
  anchor_type: 設計參數
  importance: 3
  status: normal
- id: c4
  role: context
  text: 六種方法的差別只有導航層用什麼單位組織語料，原始文件都保留、agent 都用同一套 shell 指令：Raw Corpus（無）、Document Page（每份文件一頁重點）、Group Page（語料自帶的分組合併成一頁）、LLM Wiki（LLM 自由寫出互相連結的頁面）、Corpus2Skill（分群成主題樹）、CorpusMap（實體）；另有只把 gold 文件直接給模型的 Oracle，論文自己說它是不可比的上限
  source_quotes:
  - "六種方法的差別只有一個：導航層用什麼單位組織語料。原始文件在每種方法裡都保留，agent 也都用同一套 shell 指令操作。"
  - "| Document Page | 每份文件 | LLM 替每份文件寫一頁重點事實 |"
  - "| Group Page | 語料自帶的分組（例如資料夾） | 把同一組的文件合併成一頁 |"
  - "| 由 LLM 自己決定 | LLM 自由寫出互相連結的頁面 |"
  - "| 主題階層 | 把文件分群、每群由 LLM 摘要，形成樹狀結構讓 agent 往下走 |"
  - "| Gold Documents（Oracle） | 不適用 | 只把 gold 文件直接給模型，代表理想檢索下的能力上限 |"
  - "Oracle 不是對手，論文自己說它是「不可比的」上限"
  anchor_type: 設計參數
  importance: 3
  status: normal
- id: c5
  role: evidence
  text: CorpusMap 對 Raw Corpus 的 Overall Quality 增益是 +6.44、+11.73、+6.76、+6.99（GPT-5.5、Luna、Terra、Sol），四個模型都是最高；論文的 paired bootstrap 顯著性檢定給出的 95% 信賴區間全在 0 以上（例如 GPT-5.5 為 [4.30, 8.62]）
  source_quotes:
  - "CorpusMap 四個模型的 Overall Quality 都最高。對 Raw Corpus 的增益是 +6.44、+11.73、+6.76、+6.99（表中數字相減）。"
  - "論文的顯著性檢定表（paired bootstrap，以題目為單位重抽樣 100,000 次，Holm–Bonferroni 校正）給的數字是 +6.45、+11.74、+6.76、+7.00，95% 信賴區間全在 0 以上，例如 GPT-5.5 為 [4.30, 8.62]。"
  anchor_type: 實驗結果
  comparison_target: 同一模型下的 Raw Corpus（Overall Quality 66.11、53.85、65.75、67.69）
  qualifiers:
  - text: 重抽樣的單位是題目，不是獨立重跑整套實驗
    source_quote: "重抽樣的單位是題目，不是獨立重跑整套實驗。"
  figures:
  - file: figures/corpusmap/table1.png
    article: corpusmap
    src: table1.png
    caption: 表 3 — 主結果：三個基準、四個模型下各方法的各項指標，為三次執行的平均與標準差。（來源：原始論文 Table 1。）
    sha256: 775801af16844a2134a011db5405a992c26924d5e1ac4be865af39140353e685
  importance: 2
  status: normal
- id: c6
  role: evaluation
  text: 論文只寫「品質指標」，但 Overall Quality 其實把兩個召回率指標（找證據的 Doc. Rec. 與 Ctx. Rec.）也算進去了；用 GPT-5.5 的數字只算答案類指標，CorpusMap 對 Raw Corpus 的差距從 +6.44 縮成 +4.82，增益縮小約四分之一
  source_quotes:
  - "論文只寫「品質指標」，Overall Quality 其實把兩個召回率指標也算進去了（用主結果表的數字反推才對得上）。只看答案類指標（Correct.、Complete.、Fact.、Content）時，增益縮小約四分之一。也就是說，頭條增益有一部分來自「找得到」，而不是「答得好」。"
  - "下表是用主結果表的 GPT-5.5 數字自己算的："
  - "| 差距 | +6.44 | +4.82 |"
  anchor_type: 部落格考證
  comparison_target: GPT-5.5 的 Raw Corpus（含召回率 66.11、只算答案類 65.81）
  importance: 2
  status: normal
- id: c7
  role: evidence
  text: 增益集中在兩個基準：GPT-5.5 下 CorpusMap 對 Raw Corpus 在 EnterpriseRAG-Bench +11.00、WixQA +6.28，HERB 是 +2.06
  source_quotes:
  - "增益集中在兩個基準（GPT-5.5，每格是該基準所有品質指標的平均，題數 80、79、238）："
  - "| EnterpriseRAG-Bench | 65.60 | 76.60 | +11.00 | 89.36 | 12.76 |"
  - "| WixQA | 70.41 | 76.69 | +6.28 | 82.60 | 5.91 |"
  - "| HERB | 62.31 | 64.37 | +2.06 | 66.90 | 2.53 |"
  anchor_type: 部落格考證
  comparison_target: GPT-5.5 的 Raw Corpus（EnterpriseRAG-Bench 65.60、WixQA 70.41、HERB 62.31）
  importance: 2
  status: normal
- id: c8
  role: evaluation
  text: HERB 的上限本身就低（Oracle 直接拿到 gold 文件也只有 66.90），blog 推論這個基準的瓶頸不在「找得到」，所以導航層能幫的空間小；論文沒有分析這一點
  source_quotes:
  - "HERB 的上限本身就低（Oracle 直接拿到 gold 文件也只有 66.90），這個基準的瓶頸看起來不在「找得到」，所以導航層能幫的空間小。論文沒有分析這一點。"
  anchor_type: 部落格推論
  comparison_target: 無比較，66.90 是 GPT-5.5 下 Oracle 在 HERB 的分數（上限）
  importance: 3
  status: normal
- id: c9
  role: evidence
  text: 其他四種導航層沒有穩定贏過 Raw Corpus：Document Page 四個模型中只贏兩個（GPT-5.5、Luna），LLM Wiki 只贏一個（Luna，+0.54），Group Page 與 Corpus2Skill 四個都輸；論文自己的結論是，加一層導航層不保證有幫助
  source_quotes:
  - "**其他導航層**：沒有穩定贏過 Raw Corpus。Document Page 四個模型中只贏兩個（GPT-5.5、Luna），LLM Wiki 只贏一個（Luna，+0.54），Group Page 與 Corpus2Skill 四個都輸。論文自己的結論是：加一層導航層不保證有幫助。"
  anchor_type: 實驗結果
  comparison_target: 同一模型下的 Raw Corpus
  importance: 2
  status: normal
- id: c10
  role: evaluation
  text: 領先不是碾壓：CorpusMap 對每個模型最強的 baseline 領先 +6.14、+9.85、+6.76、+6.99，離 Oracle 上限仍差 7.07、14.42、7.39、5.01；論文自己的說法是「縮小與 Oracle 的差距」，不是超越
  source_quotes:
  - "對每個模型最強的 baseline 領先約 6 到 10 分（+6.14、+9.85、+6.76、+6.99），離 Oracle 上限仍差 5 到 14 分（7.07、14.42、7.39、5.01）。"
  - "論文自己的說法是「縮小與 Oracle 的差距」，這個描述準確，不是超越。"
  anchor_type: 部落格考證
  comparison_target: 各模型（GPT-5.5、Luna、Terra、Sol）中最強的 baseline，以及 Oracle（79.62、80.00、79.90、79.69）
  importance: 3
  status: normal
- id: c11
  role: evidence
  text: 成本上，CorpusMap 的 Rel. Tok. 是 0.43、0.65、0.66、0.43（GPT-5.5、Luna、Terra、Sol），也就是輸入 token 少 34% 到 57%，省最多的是最貴的兩個模型（GPT-5.5 與 Sol）
  source_quotes:
  - "**成本**：Rel. Tok. 是 0.43、0.65、0.66、0.43，也就是輸入 token 少 34% 到 57%，省最多的是最貴的兩個模型（GPT-5.5 與 Sol）。"
  anchor_type: 實驗結果
  comparison_target: 同一模型下的 Raw Corpus（Rel. Tok. 定義為 1.00）
  qualifiers:
  - text: 逐格看不是全面更省：CorpusMap 在 Luna 的 HERB 用的 token 比 Raw Corpus 多（254.2k 對 219.4k）
    source_quote: "CorpusMap 在 Luna 的 HERB 用的 token 比 Raw Corpus 多（254.2k 對 219.4k）"
  importance: 2
  status: normal
- id: c12
  role: qualifier
  text: 成本逐格看也不是全面更低：Corpus2Skill 在 GPT-5.5 上更省（0.31× 對 CorpusMap 的 0.43×，但品質只有 45.49）；CorpusMap 在 Luna 的 HERB 用的 token 比 Raw Corpus 多（254.2k 對 219.4k）；換到 MAI-Thinking-1 時 token 反而增加，「更省 token」不是每個模型都成立
  source_quotes:
  - "成本逐格看也不是全面更低：Corpus2Skill 在 GPT-5.5 上更省（0.31× 對 0.43×，但品質只有 45.49），CorpusMap 在 Luna 的 HERB 用的 token 比 Raw Corpus 多（254.2k 對 219.4k）。"
  - "MAI-Thinking-1 的 token 反而增加（129.6k 到 158.8k），所以「更省 token」不是每個模型都成立。"
  anchor_type: 部落格考證
  comparison_target: Corpus2Skill 對 CorpusMap 是同在 GPT-5.5 下的 Rel. Tok.；Luna HERB 的 token 是對同模型的 Raw Corpus
  importance: 3
  status: normal
- id: c13
  role: evidence
  text: 對比傳統檢索式方法（BM25、dense、HippoRAG、GraphRAG），它們都低於 CorpusMap；論文的解釋是檢索式只能用「那一次取回的內容」作答，agent 則可以繼續補證據
  source_quotes:
  - "BM25、dense、HippoRAG、[GraphRAG](../ragu/) 都低於 CorpusMap。GPT-5.5 上最強的檢索式方法 65.05，CorpusMap 76.60，Luna 上最強 61.74，CorpusMap 73.20。論文的解釋是，檢索式只能用「那一次取回的內容」作答，agent 則可以繼續補證據。"
  anchor_type: 實驗結果
  comparison_target: 同一模型下的傳統檢索式方法（BM25、dense、HippoRAG、GraphRAG）
  importance: 3
  status: normal
- id: c14
  role: qualifier
  text: 論文動機是數十萬份文件的企業語料，實驗文件庫卻只有 2.8k 到 6.4k 份（語料放大實驗到約 2 萬份）；EnterpriseRAG-Bench 的干擾文件取自與 gold 有連結的那一圈，應該比隨機干擾難，但仍比真實公司語料小而乾淨，論文沒有討論這一點
  source_quotes:
  - "論文動機是數十萬份文件的企業語料，實驗文件庫卻只有 2.8k 到 6.4k 份（語料放大實驗到約 2 萬份）。EnterpriseRAG-Bench 的干擾文件取自與 gold 有連結的那一圈，應該比隨機干擾難，但仍比真實公司語料小而乾淨。論文沒有討論這一點。"
  anchor_type: 部落格推論
  numeric_kind: non_comparative
  numeric_reason: 計數
  importance: 3
  status: normal
- id: c15
  role: qualifier
  text: LLM Wiki 原本只是一份概念性的 gist，沒有標準實作，表中是作者自己的版本；它輸給 CorpusMap，只能證明「這個版本」輸
  source_quotes:
  - "LLM Wiki 原本只是一份概念性的 gist，沒有標準實作，表中是作者自己的版本。它輸給 CorpusMap，只能證明「這個版本」輸。"
  anchor_type: 部落格推論
  importance: 4
  status: normal
- id: c16
  role: evidence
  text: 換成 DeepSeek-V4-Pro 當評審重評，CorpusMap 仍是五個 LLM 評分指標中最高；兩位評審的方法排序在 Correct.、Complete.、Content 完全一致（Kendall's τ 為 1.00），Fact. 為 0.83，WixQA 的 Ctx. Rec. 只有 0.47
  source_quotes:
  - "換成 DeepSeek-V4-Pro 當評審，CorpusMap 仍是五個 LLM 評分指標中最高。"
  - "1 代表排序完全一致：Correct.、Complete.、Content 為 1.00，Fact. 為 0.83，WixQA 的 Ctx. Rec. 只有 0.47。"
  - "所有 LLM 評審的指標，評審模型都是 GPT-5.6 Sol。"
  anchor_type: 實驗結果
  comparison_target: 原評審 GPT-5.6 Sol 給出的方法排序
  importance: 4
  status: normal
```
