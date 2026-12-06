---
id: corpusmap-build-reuse-incremental
title: 文件地圖可以用便宜模型建一次給貴模型重用、只重渲染變動的頁面，三個階段還能換成現成工具
type_hint: 判斷
context_type: bound_to_source
sources:
- article: corpusmap
  article_title: "AI Agent 搜文件庫，需要先畫好地圖嗎？拆解 CorpusMap"
  url: https://datasciocean.com/paper-intro/corpusmap/
  sections:
  - 前言
  - 階段 1：編目（Cataloging）
  - 三個基準與文件庫
  - 比較對象（baseline）
  - 階段 4：渲染（Rendering）
  - 四個階段串起來
  - 其餘實驗
  - 結論
  first_appearance: true
parent: null
related:
  - corpusmap-entity-map-method
  - corpusmap-results-gain-source
status: active
---

## 主張

```yaml
claims:
- id: c1
  role: thesis
  text: CorpusMap 工程上比較實用的訊息是：地圖全部離線建、可以增量更新、可以用便宜模型建一次給貴模型重用，甚至把抽取、解析、渲染三階段換成現成工具而不用 LLM
  source_quotes:
  - "工程上比較實用的訊息是：地圖可以增量更新、可以用便宜模型建一次給貴模型重用，甚至把抽取、解析、渲染換成現成工具而不用 LLM。"
  - "**工程價值**：全部離線建、可增量更新、可用便宜模型建一次再給貴模型用，其中抽取、解析、渲染三階段也可以換成現成工具而不用 LLM。"
  anchor_type: 部落格判斷
  qualifiers:
  - text: 幾乎所有延伸實驗（含地圖重用、增量更新、語料放大）都只在 EnterpriseRAG-Bench 上做
    source_quote: "**共同限制**：幾乎所有延伸實驗都只在 EnterpriseRAG-Bench 上做。"
  - text: 實驗文件庫遠小於真實的企業語料
    source_quote: "實驗文件庫遠小於真實的企業語料"
  importance: 1
  status: normal
- id: c2
  role: context
  text: CorpusMap 是一個幫 agent 搜文件庫的導航層：離線把文件中反覆出現的實體（人、專案、事件）解析出來，每個實體寫成一頁 Entity Page，連到所有提到它的文件；建構分編目、抽取、解析、渲染四階段：編目全語料只做一次，抽取每份文件各一次，渲染每個保留實體各一次 LLM call
  source_quotes:
  - "離線把文件中反覆出現的實體解析出來，每個實體做成一頁 Entity Page（事實逐條標出處），連到所有提到它的文件"
  - "把反覆出現的人、專案、事件解析成實體"
  - "| 1 編目 | 抽樣文件 | 歸納實體類型 | 類型目錄 \\(C\\) | 全語料只做一次 | 論文沒說可換 |"
  - "| 2 抽取 | 單份文件加 \\(C\\) | 標出實體、貼類型、同文件內歸併 | 文件內實體，貼不上的進 unresolved | 每份文件各一次 | 可以 |"
  - "每個保留的實體各一次 LLM call。"
  anchor_type: 設計參數
  importance: 2
  status: normal
- id: c3
  role: evidence
  text: 地圖跨模型重用：用最便宜的 Luna 建的地圖，四個答題模型在 EnterpriseRAG-Bench 上都贏過 Raw Corpus（不加導航層、直接搜原始文件），增益 +7.99、+5.14、+9.89、+2.88
  source_quotes:
  - "**地圖跨模型重用**（表 4，以下數字都是 EnterpriseRAG-Bench 上的結果，增益是相對 Raw Corpus）："
  - "用最便宜的 Luna 建的地圖，四個答題模型都贏過 Raw Corpus（+7.99、+5.14、+9.89、+2.88）。"
  - "| Raw Corpus | 無 | 不加任何導航層，agent 直接搜原始文件 |"
  anchor_type: 實驗結果
  comparison_target: 同一答題模型下的 Raw Corpus
  figures:
  - file: figures/corpusmap/table4.png
    article: corpusmap
    src: table4.png
    caption: 表 4 — 地圖跨模型重用（僅 EnterpriseRAG-Bench）：列為建圖模型，欄為作答模型，成本為一次性建構成本。（來源：原始論文 Table 4。）
    sha256: d6b9c8c4f936cb53c973cf0339e622e58dc8a0702ae5d187213482cc8b813449
  importance: 2
  status: normal
- id: c4
  role: evidence
  text: Luna 建圖的一次性建構成本上限 74.65 美元，約為 GPT-5.5 建圖（上限 4,732.14 美元）的 1.6%；代價是 GPT-5.5 用 Luna 的地圖得 73.59，用自己建的得 76.60，差 3.01
  source_quotes:
  - "建構成本上限 74.65 美元，約為 GPT-5.5 建圖（上限 4,732.14 美元）的 1.6%。"
  - "GPT-5.5 用 Luna 的地圖得 73.59，用自己建的得 76.60，差 3.01。"
  anchor_type: 實驗結果
  comparison_target: 成本比的是 GPT-5.5 建圖的成本上限；分數比的是 GPT-5.5 答題時用自己建的地圖（76.60）
  qualifiers:
  - text: 數字只在 EnterpriseRAG-Bench 上
    source_quote: "以下數字都是 EnterpriseRAG-Bench 上的結果"
  figures:
  - file: figures/corpusmap/table4.png
    article: corpusmap
    src: table4.png
    caption: 表 4 — 地圖跨模型重用（僅 EnterpriseRAG-Bench）：列為建圖模型，欄為作答模型，成本為一次性建構成本。（來源：原始論文 Table 4。）
    sha256: d6b9c8c4f936cb53c973cf0339e622e58dc8a0702ae5d187213482cc8b813449
  importance: 2
  status: normal
- id: c5
  role: qualifier
  text: 地圖重用表沒有標準差，格子間的差距常在 1 分左右，所以「誰建得最好」的排序不要看太重
  source_quotes:
  - "這張表沒有標準差，格子間的差距常在 1 分左右，所以「誰建得最好」的排序不要看太重。"
  anchor_type: 部落格判斷
  comparison_target: 地圖重用表內不同建圖模型的格子之間
  importance: 3
  status: normal
- id: c6
  role: mechanism
  text: 增量更新的做法是依時間順序加入新文件，只重新渲染連結文件有變動的 Entity Page
  source_quotes:
  - "依時間順序加入新文件，只重新渲染連結文件有變動的 Entity Page。"
  anchor_type: 設計參數
  importance: 2
  status: normal
- id: c7
  role: evidence
  text: 三次增量更新分別省下完整重建建構 token 的 34%、69%、71%，最終品質與完整重建相當
  source_quotes:
  - "三次增量更新分別省下完整重建建構 token 的 34%、69%、71%，最終品質與完整重建相當。"
  anchor_type: 實驗結果
  comparison_target: 完整重建地圖的建構 token 與品質
  qualifiers:
  - text: 只用 GPT-5.5、在 EnterpriseRAG-Bench 上測
    source_quote: "只用 GPT-5.5、EnterpriseRAG-Bench 測。"
  figures:
  - file: figures/corpusmap/figure3.png
    article: corpusmap
    src: figure3.png
    caption: 圖 3 — 增量更新（GPT-5.5，EnterpriseRAG-Bench）：(a) 省下的 token，(b) 各狀態的品質，(c) 新涵蓋題目的正確率。（來源：原始論文 Figure 3。）
    sha256: db8a5d555377dd62834ed244d531bce301d78f6b30af649682b46ae9d202470e
  importance: 2
  status: normal
- id: c8
  role: evidence
  text: 被增量更新納入的題目，在更新後變好，即使這些文件原本就能在原始語料裡搜到
  source_quotes:
  - "被更新納入的題目在更新後變好，即使這些文件原本就能在原始語料裡搜到。"
  anchor_type: 實驗結果
  comparison_target: 同一批題目在該次更新前的表現
  qualifiers:
  - text: 只用 GPT-5.5、在 EnterpriseRAG-Bench 上測
    source_quote: "只用 GPT-5.5、EnterpriseRAG-Bench 測。"
  importance: 3
  status: normal
- id: c9
  role: evidence
  text: 抽取、解析、渲染三階段可以改用現成工具（GLinker 搭配開源 GLiNER 模型這類實體連結與辨識工具，頁面直接由抽取證據產生，不用 LLM）；語料放大實驗顯示效果與 LLM 版相近、成本更低
  source_quotes:
  - "抽取、解析、渲染三階段也可以改用現成工具（GLinker 搭配開源 GLiNER 模型這類現成的實體連結與辨識工具，頁面直接由抽取證據產生，不用 LLM）。後面的語料放大實驗顯示效果與 LLM 版相近、成本更低，論文沒有說明作法細節。"
  anchor_type: 實驗結果
  comparison_target: LLM 建構的 CorpusMap
  qualifiers:
  - text: 論文沒有說明現成工具版的作法細節
    source_quote: "論文沒有說明作法細節。"
  - text: 編目階段論文沒說可以換成現成工具
    source_quote: "| 1 編目 | 抽樣文件 | 歸納實體類型 | 類型目錄 \\(C\\) | 全語料只做一次 | 論文沒說可換 |"
  importance: 2
  status: normal
- id: c10
  role: evidence
  text: 語料放大：加入干擾文件並保留所有 gold 文件（回答該題真正需要的文件），文件庫放大到 2.8k、10k、20k 份，CorpusMap 每個規模都贏 Raw Corpus 且用更少 token；開源的 Qwen3.8-27B 用同一份 GLinker 建的地圖，每個指標與規模也都改善
  source_quotes:
  - "加入干擾文件並保留所有 gold 文件，文件庫放大到 2.8k、10k、20k 份，CorpusMap 每個規模都贏 Raw Corpus 且用更少 token。開源的 Qwen3.8-27B 用同一份（GLinker 建的）地圖，每個指標與規模也都改善。"
  - "gold 文件是基準標註的、回答該題真正需要的文件。"
  anchor_type: 實驗結果
  comparison_target: 同一規模、同一模型下的 Raw Corpus
  qualifiers:
  - text: 語料放大是在 EnterpriseRAG-Bench 上、用 GPT-5.6 Luna 與 Qwen3.8-27B 測
    source_quote: "圖 4 — 語料放大：EnterpriseRAG-Bench 上用 GPT-5.6 Luna 與 Qwen3.8-27B 的結果。"
    source: figure_caption
  figures:
  - file: figures/corpusmap/figure4.png
    article: corpusmap
    src: figure4.png
    caption: 圖 4 — 語料放大：EnterpriseRAG-Bench 上用 GPT-5.6 Luna 與 Qwen3.8-27B 的結果。（來源：原始論文 Figure 4。）
    sha256: 8f2c39fae00a3498bea189aeadda49630451d478f820403d3320c0fff3972e2a
  importance: 3
  status: normal
- id: c11
  role: evaluation
  text: blog 推論：編目只看一小份抽樣（blog 的自編例子是 10 萬份裡抽 200 份），成本與語料大小幾乎無關；真正隨文件數線性增長的，是後面對每份文件跑的抽取與解析。論文沒有分階段的成本數字
  source_quotes:
  - "編目只看 200 份抽樣，成本與語料大小幾乎無關。真正隨文件數線性增長的，是後面對每份文件跑的抽取與解析。論文沒有分階段的成本數字。"
  - "**具體例子：假設公司有 10 萬份文件。** 以下流程骨架來自論文，所有數字與文件內容都是自編。"
  anchor_type: 部落格推論
  numeric_kind: non_comparative
  numeric_reason: 假設題設
  importance: 4
  status: normal
- id: c12
  role: evaluation
  text: 部署要先想清楚權限：一頁 Entity Page 把分散的資訊集中，可能讓沒有權限看原文件的人透過實體頁看到摘要；論文（Ethics Statement）建議依權限等級分開建地圖，沒有做實驗驗證
  source_quotes:
  - "部署提醒（論文 Ethics Statement）：一頁把分散的資訊集中，可能讓沒有權限看原文件的人，透過實體頁看到摘要。論文建議依權限等級分開建地圖，沒有做實驗驗證。"
  anchor_type: 原作者解讀
  importance: 3
  status: normal
```
