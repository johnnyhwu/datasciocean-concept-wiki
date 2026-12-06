---
id: query-abstraction-bottleneck
title: 想讓合成查詢不照抄原文，就把原文藏起來：先抽象成一句問題描述，再讓不看原文的呼叫寫查詢
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
- article: self-index
  article_title: "檢索索引能自己診斷、自己修嗎？拆解 SELF-INDEX 的亮點與盲點"
  url: https://datasciocean.com/paper-intro/self-index/
  sections:
  - 挑戰三：只能被動反應
  - Query Simulator：主動探索沒被問過的查詢
  - 兩階段生成：先抽象化，再寫查詢
  - Algorithm 3：完整流程
  - Answerability：文件真的答得出這個查詢嗎
  - 為什麼用 Jaccard，不用 embedding cosine
  - 補充：Jaccard similarity
  - 元件消融
  - 查詢來源：Query Simulator 值不值得
  - 這篇論文自己的貢獻
  - 脫離這篇論文也成立的四個心法
  first_appearance: true
parent: null
related:
  - selfindex-diagnose-revise-loop
  - selfindex-validation-gate
  - selfindex-results-confound-checks
status: active
---

## 主張

```yaml
claims:
- id: c1
  role: thesis
  text: 用抽象化當資訊瓶頸，避免生成內容照抄原文用詞：刻意把原文從生成那一步藏起來，只留一層抽象描述，逼內容在通過窄通道時被重新表達；可推廣到生成測試案例、訓練用查詢、paraphrase 等合成資料任務
  source_quotes:
  - "**第四，用抽象化當資訊瓶頸，避免生成內容照抄原文用詞。**"
  - "可以推廣到任何「不想讓生成內容太像原文」的合成資料任務：生成測試案例、生成訓練用查詢、做 paraphrase，或任何需要「站在不知情者角度重新表達」的場景。做法是刻意把原文從生成那一步藏起來，只留一層抽象描述，逼內容在通過窄通道時被重新表達。"
  anchor_type: 部落格判斷
  importance: 1
  status: normal
- id: c2
  role: context
  text: 這個設計來自 SELF-INDEX 的 Query Simulator：讓 LLM 自我優化檢索索引的系統若只對已收到的查詢做反應，從沒出現過的問法對應的索引缺陷就永遠不會被發現；Query Simulator 抽樣文件、生成模擬查詢、過濾重複，把通過篩選的查詢跟真實查詢一視同仁送去優化
  source_quotes:
  - "Optimizer 仍然只能對「已經收到的查詢」做反應。如果某種問法從來沒出現過，索引在這個面向上有缺陷，Optimizer 也完全不會發現。"
  - "它執行的動作叫 Self-Exploration：抽樣文件、生成模擬查詢、過濾重複，把通過篩選的查詢送進 Optimizer，跟真實查詢一視同仁。"
  anchor_type: 設計參數
  importance: 2
  status: normal
- id: c3
  role: mechanism
  text: 兩階段生成：第一次呼叫看文件原文，要求用白話講出這篇文件解決了讀者的什麼困惑，不能提到專有名詞、實體名稱或標題，只輸出一句問題描述；第二次呼叫完全不給原文，只給這句描述，請 LLM 扮演不懂術語的人，用論壇發文提問的口吻寫出 m 個問題
  source_quotes:
  - "給 LLM 看文件原文，要求用白話講出這篇文件解決了讀者的什麼困惑，而且不能提到專有名詞、實體名稱或標題，輸出只是一句問題描述（`problem` 欄位）。"
  - "完全不給 LLM 看原文，只給它那句問題描述，請它扮演還沒讀過任何資料、不懂術語的人，用像在論壇發文提問的口吻寫出 \\(m\\) 個問題。"
  anchor_type: 設計參數
  importance: 2
  status: normal
- id: c4
  role: mechanism
  text: 論文的說法是抽象化描述降低對原文措辭的直接複製；blog 的解釋是同一次呼叫既看原文又寫查詢，LLM 很容易不自覺照抄原文用詞與句型，寫出的「查詢」只是原文改寫版，跟真實使用者的口語措辭差很遠
  source_quotes:
  - "論文的說法是抽象化描述作為 `{problem}` 傳進查詢撰寫階段，降低對原文措辭的直接複製。如果同一次呼叫既看原文又要寫查詢，LLM 很容易不自覺照抄原文的用詞與句型，寫出來的「查詢」只是原文改寫版，跟真實使用者的口語措辭差很遠。"
  anchor_type: 原作者解讀
  importance: 2
  status: normal
- id: c5
  role: mechanism
  text: 不看原文的第二次呼叫難免飄得太遠，所以每個候選查詢要先過 Answerability：被抽樣的文件要真的答得出它，跟 Faithfulness 幾乎同一套 0 到 3 分評分、≥ 2 才通過，一個文件配一個查詢單獨呼叫
  source_quotes:
  - "第二次 LLM 呼叫完全沒看過原文，純靠抽象描述去發散聯想，難免飄得太遠，所以要確認這篇被抽樣的文件真的能回答候選查詢。做法對照論文附錄 Table 10：跟 Faithfulness 幾乎同一套 0 到 3 分的評分邏輯，通過門檻同樣是 ≥ 2。"
  - "Answerability 則是一個文件配一個查詢，一對一單獨呼叫"
  anchor_type: 設計參數
  comparison_target: 無比較；0 到 3 分是 Answerability 的評分量尺，≥ 2 是通過門檻
  qualifiers:
  - text: Answerability 的裁判同樣是與生成者共用的那顆 backbone，同一顆模型當裁判的可信度疑慮也適用
    source_quote: "裁判同樣是共用的那顆 backbone，前面討論過的可信度疑慮在這裡也適用。"
  importance: 3
  status: normal
- id: c6
  role: mechanism
  text: 通過 Answerability 後再過 Dissimilarity：用 Jaccard 相似度跟先前輪次用過的查詢、以及這次已收進的查詢比對，低於門檻 τ = 0.8 才收；兩個檢查依序短路執行，門檻沿用資料去重領域的做法，不是論文自己調的
  source_quotes:
  - "以及相似度門檻 \\(\\tau\\)（實驗設 \\(\\tau = 0.8\\)），相似度用的是 Jaccard"
  - "Dissimilarity 的比較對象不只有 \\(Q_{\\text{used}}\\)，還包含這次呼叫裡已經被接受進 \\(Q_{\\text{sim}}\\) 的查詢"
  - "兩個檢查是依序執行、短路生效的"
  - "門檻值也不是論文自己調的：論文說沿用資料去重領域的做法，設 \\(\\tau = 0.8\\)"
  anchor_type: 設計參數
  numeric_kind: non_comparative
  numeric_reason: 規格上限
  importance: 3
  status: normal
- id: c7
  role: evaluation
  text: 論文沒有解釋為什麼用 Jaccard 而不用 embedding cosine；blog 推論是 BM25 也在測試範圍內，字面重疊比語意相似更貼近「兩個查詢對檢索器是不是等價輸入」，另外 Jaccard 是純 CPU 的輕量運算、不必呼叫 embedding 模型
  source_quotes:
  - "論文完全沒有解釋這個選擇，這是一個空白。"
  - "**推論一：BM25 也在測試範圍內。**"
  - "所以 Jaccard 量的字面重疊，比 cosine 量的語意相似，更貼近「這兩個查詢對檢索器是不是等價輸入」。"
  - "**推論二：計算成本。** Jaccard 只要斷詞後做集合的交集與聯集，純 CPU 的輕量運算；cosine 要額外呼叫 embedding 模型取向量。"
  anchor_type: 部落格推論
  importance: 4
  status: normal
- id: c8
  role: evidence
  text: 把整個 Query Simulator 換成既有的 ReasonIR HQ 合成查詢集，效果仍比基礎索引好，證明 Optimizer 不靠 Query Simulator 也能運作；但每個語料類型下，Query Simulator 生成的查詢都帶來更大的提升，blog 判斷主動探索沒被問過的角度確實有加分
  source_quotes:
  - "把整個 Query Simulator 換成既有的 ReasonIR HQ 合成查詢集，效果仍然比基礎索引好，這證明 Optimizer 本身不靠 Query Simulator 也能運作。但每個語料類型下，Query Simulator 生成的查詢都帶來更大的提升"
  - "可見「主動探索沒被問過的角度」確實有加分，不是裝飾。"
  anchor_type: 實驗結果
  qualifiers:
  - text: 分數是各檢索器平均的 nDCG@10
    source_quote: "圖 5 — 優化所用查詢來源的影響，分數為各檢索器平均的 nDCG@10。"
    source: figure_caption
  figures:
  - file: figures/self-index/figure5.png
    article: self-index
    src: figure5.png
    caption: 圖 5 — 優化所用查詢來源的影響，分數為各檢索器平均的 nDCG@10。（來源：原始論文 Figure 5。）
    sha256: af55ca19988a0b098afb92624b05afd063c141dfa3f9bf5dc530b6b79b4ce3a6
  importance: 2
  status: normal
- id: c9
  role: evidence
  text: blog 說 Query Simulator 相對 ReasonIR HQ 的差距約 2.7 到 2.9 個百分點
  source_quotes:
  - "差距約 2.7 到 2.9 個百分點"
  anchor_type: 部落格考證
  comparison_target: 以 ReasonIR HQ 合成查詢集取代 Query Simulator 的版本
  importance: 4
  status: pending_author_confirmation
- id: c10
  role: evidence
  text: 拿掉 Query Simulator 的 Dissimilarity filter，BRIGHT 上 nDCG@10 在自然語言、程式碼、數學分別掉 4.4、3.6、2.4
  source_quotes:
  - "| Dissimilarity filter（Query Simulator） | -4.4 | -3.6 | -2.4 |"
  anchor_type: 實驗結果
  comparison_target: 完整 SELF-INDEX 在同一語料類型的平均 nDCG@10
  figures:
  - file: figures/self-index/table5.png
    article: self-index
    src: table5.png
    caption: 表 5 — BRIGHT 上的消融結果。（來源：原始論文 Table 5。）
    sha256: e1726e7339347240a46f7da514d9f190b96118e987bc7b82ac78957737e8d857
  importance: 3
  status: normal
- id: c11
  role: evaluation
  text: 合成查詢本身不是新東西：Doc2Query（2019）就在做類似的事，去重用的 Jaccard 更是直接搬資料去重領域的慣例；blog 認為去重本來就不必重新發明輪子
  source_quotes:
  - "Query Simulator 的合成查詢，Doc2Query（2019）就在做類似的事；去重用的 Jaccard 更是直接搬資料去重領域的慣例。"
  - "去重本來就不必重新發明輪子"
  anchor_type: 部落格判斷
  numeric_kind: non_comparative
  numeric_reason: 日期
  importance: 4
  status: normal
```

## 名詞補充（通用知識，非 blog 內容）

- **Jaccard 相似度**：兩個集合的交集大小除以聯集大小，介於 0 到 1，越大越相似。
- **nDCG@10**：衡量檢索結果前 10 名排序品質的指標，越高越好。
