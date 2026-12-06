---
id: selfindex-results-confound-checks
title: SELF-INDEX 的領先經得起計分對照：把 SPIKE 換成同一套計分，差距反而拉大；但 DCI 對照要打折
type_hint: 發現
context_type: bound_to_source
sources:
- article: self-index
  article_title: "檢索索引能自己診斷、自己修嗎？拆解 SELF-INDEX 的亮點與盲點"
  url: https://datasciocean.com/paper-intro/self-index/
  sections:
  - 論文速覽與整體評價
  - 解法，一句話
  - Index key 是什麼
  - 挑戰一：沒有一種優化策略能通吃
  - 檢索效能
  - 下游：搜尋 agent 與記憶系統
  - DCI 對照組：數字要打折看
  - 迭代動態與成本
  - 貢獻拆解：排除計分方式這個混淆變因
  - 結論
  first_appearance: true
parent: null
related:
  - selfindex-diagnose-revise-loop
  - selfindex-validation-gate
  - query-abstraction-bottleneck
  - stateful-and-budget-matched-controls
status: active
---

## 主張

```yaml
claims:
- id: c1
  role: thesis
  text: SELF-INDEX 在 BRIGHT、表格檢索、BrowseComp-Plus 與 LongMemEval-V2 上都有穩定的提升，且論文主動把 SPIKE 換成同一套計分方式，排除了「贏在計分方式」這個疑慮；但 DCI 的比較條件沒有完全對齊
  source_quotes:
  - "在 BRIGHT、表格檢索、BrowseComp-Plus 與 LongMemEval-V2 上都有穩定的提升。消融實驗顯示驗證閘門是整套機制成立的前提，表 7 的對照也排除了「贏在計分方式」這個疑慮。"
  - "DCI 的比較條件也沒有完全對齊。"
  anchor_type: 部落格判斷
  qualifiers:
  - text: 附錄的案例研究全是精選的成功案例（作者自己承認），沒有失敗案例分析
    source_quote: "附錄的案例研究全是精選的成功案例（作者自己在附錄開頭承認），沒有失敗案例分析"
  importance: 1
  status: normal
- id: c2
  role: context
  text: SELF-INDEX 是讓一個稱為 Optimizer 的 LLM 自己診斷檢索索引的缺陷、只修有問題的部分、驗證修訂有效才套用的方法，不需要人工介入、也不必重處理整個索引；索引不是文件本身，而是文件的「代表」：每篇文件被賦予一組 index key，檢索器拿查詢跟這些 key 比對；主要評測集 BRIGHT 有 12 個資料集，分成自然語言、程式碼、數學三類語料，指標是衡量前 10 名排序品質的 nDCG@10
  source_quotes:
  - "一個稱為 Optimizer 的 LLM 負責三件事：診斷索引的缺陷、只修有問題的部分、驗證修訂有效才套用。"
  - "不需要人工介入，也不必重處理整個索引。"
  - "索引不是文件本身，而是文件的「代表」。語料庫裡每篇文件 \\(d\\) 會被賦予一組 **index key**，記作 \\(K(d)\\)，檢索器實際拿去跟查詢比對的是這些 key。"
  - "**BRIGHT**：論文的主要檢索評測集，共 12 個資料集，分成自然語言、程式碼、數學三類語料。"
  - "**nDCG@10**：衡量前 10 名檢索結果排序品質的指標，越高越好。"
  anchor_type: 設計參數
  numeric_kind: non_comparative
  numeric_reason: 計數
  importance: 2
  status: normal
- id: c3
  role: context
  text: 主要對照組 Doc2Query 與 SPIKE 是既有的索引優化方法：Doc2Query 用 LLM 為文件生成可能被問到的查詢，SPIKE 為文件生成情境式的 key，並一次性對整個語料庫建構
  source_quotes:
  - "**Doc2Query、SPIKE**：兩個既有的索引優化方法，Doc2Query 用 LLM 為文件生成可能被問到的查詢，SPIKE 則為文件生成情境式的 key，並一次性對整個語料庫建構。"
  anchor_type: 背景說明
  importance: 3
  status: normal
- id: c4
  role: evidence
  text: BRIGHT 上三種語料類型（自然語言、程式碼、數學）乘三種檢索器（BM25、BGE、Qwen3-Embedding）的九種組合，SELF-INDEX 全部拿下最高分；表格檢索（Spider2、FIBEN、BEAVER）也是三個檢索器全贏
  source_quotes:
  - "在 BRIGHT 的三種語料類型（自然語言、程式碼、數學）乘上三種檢索器（BM25、BGE、Qwen3-Embedding），九種組合 SELF-INDEX 全部拿下最高分"
  - "表格檢索（Spider2、FIBEN、BEAVER）也是三個檢索器全贏。"
  anchor_type: 實驗結果
  comparison_target: 同一檢索器下的其他索引優化方法（Doc2Query、SPIKE 等）與未優化的原始索引
  qualifiers:
  - text: 數字是三次執行的平均
    source_quote: "表 1 — BRIGHT 上的檢索效能（三次執行的平均）。"
    source: figure_caption
  figures:
  - file: figures/self-index/table1.png
    article: self-index
    src: table1.png
    caption: 表 1 — BRIGHT 上的檢索效能（三次執行的平均）。（來源：原始論文 Table 1。）
    sha256: 7c36507c8ce3e571d1d6b43db734a9eccb6513eaf8266985bca67c03e160647e
  importance: 2
  status: normal
- id: c4b
  role: evidence
  text: blog 寫九種組合的相對提升從 +38.8% 到 +57.0% 不等
  source_quotes:
  - "九種組合 SELF-INDEX 全部拿下最高分，相對提升從 +38.8% 到 +57.0% 不等。"
  anchor_type: 實驗結果
  comparison_target: 同一檢索器、未做索引優化的原始索引
  importance: 4
  status: pending_author_confirmation
- id: c5
  role: evidence
  text: 對照組表現不穩定：Doc2Query 在密集檢索器上是負提升（BRIGHT 搭 BGE -6.2%，表格檢索搭 BGE -3.2%、搭 Qwen3-Embedding -7.1%），同一方法在表格檢索搭 BM25 卻有 +37.2%；blog 認為這印證了寫死一套 key 生成規則到處套用行不通
  source_quotes:
  - "對照組表現不穩定，Doc2Query 在密集檢索器上甚至是負提升：BRIGHT 上搭配 BGE 是 -6.2%，表格檢索上搭配 BGE 是 -3.2%、搭配 Qwen3-Embedding 是 -7.1%；同一個方法在表格檢索搭配 BM25，卻有 +37.2%。同一個方法換個檢索器就從大賺變成倒扣，正好印證前面講的「沒有一種策略能通吃」"
  - "寫死一套 key 生成規則然後到處套用，行不通。"
  anchor_type: 實驗結果
  comparison_target: 同一檢索器、未做索引優化的原始索引
  importance: 3
  status: normal
- id: c6
  role: evidence
  text: BrowseComp-Plus 的端到端 agent 任務上，四種 agent backbone（GPT-OSS-120B、GPT-5.4-nano、Gemini-3.7-Flash、Kimi-K2.5）搭兩種檢索器，SELF-INDEX 全部提升答案準確率，同時減少搜尋次數；最高的是 GPT-OSS-120B 搭 BM25，從 31.08 升到 58.92（+89.53%）
  source_quotes:
  - "四種 agent backbone（GPT-OSS-120B、GPT-5.4-nano、Gemini-3.7-Flash、Kimi-K2.5）搭配兩種檢索器，SELF-INDEX 全部提升答案準確率，最高的是 GPT-OSS-120B 搭 BM25，從 31.08 升到 58.92（+89.53%），同時減少搜尋次數、通常也降低成本。"
  anchor_type: 實驗結果
  comparison_target: 同一 backbone 與檢索器、未加索引優化的原始設定
  figures:
  - file: figures/self-index/table3.png
    article: self-index
    src: table3.png
    caption: 表 3 — BrowseComp-Plus 上的端到端 agent 表現。（來源：原始論文 Table 3。）
    sha256: 35268bf69eed9d95ce41e49bd80dc0b807cb265a533df077f549471805809e9b
  importance: 2
  status: normal
- id: c7
  role: evidence
  text: 換到 agent memory（LongMemEval-V2），三種記憶系統設計（Query→Slice、Query→Slice+Notes、AgentRunbook-R）套用 SELF-INDEX 後準確率都提升 9% 到 14%；blog 認為機制可以遷移到記憶檢索這種更廣的場景
  source_quotes:
  - "表 4 換到 agent memory（LongMemEval-V2）上，三種記憶系統設計（Query→Slice、Query→Slice+Notes、AgentRunbook-R）套用 SELF-INDEX 後，準確率都提升 9% 到 14%。這說明機制不只對文件檢索有效，對「記憶檢索」這種更廣的場景也能遷移。"
  anchor_type: 實驗結果
  comparison_target: 同一記憶系統設計未套用 SELF-INDEX
  importance: 3
  status: normal
- id: c8
  role: evidence
  text: SPIKE 原本用調過的權重合併原文分數與情境 key 最高分（原文 0.7、情境 0.3），SELF-INDEX 直接取最大值；論文把 SPIKE 也換成取最大值後，SPIKE 自己的分數反而下降（BM25 15.1→14.1、BGE-Large 15.3→14.7、Qwen3-Embedding-8B 21.2→19.6），對 SELF-INDEX（20.4、21.8、26.1）的差距從約 5 到 6 分擴大到 6 到 7 分
  source_quotes:
  - "SPIKE 原本把「原文分數」與「情境 key 的最高分」用調過的權重合併（原文 0.7、情境 0.3），SELF-INDEX 則是直接取原文與所有生成 key 的最大值"
  - "| BM25 | 15.1 | 14.1 | 20.4 |"
  - "| BGE-Large | 15.3 | 14.7 | 21.8 |"
  - "| Qwen3-Embedding-8B | 21.2 | 19.6 | 26.1 |"
  - "跟 SELF-INDEX 的差距不但沒縮小，反而拉大（原本約 5 到 6 分，換成同一套計分後擴大到 6 到 7 分）。"
  anchor_type: 實驗結果
  comparison_target: SPIKE（原本的加權合併與換成取最大值兩種計分），BRIGHT 三種語料類型平均的 nDCG@10
  figures:
  - file: figures/self-index/table19.png
    article: self-index
    src: table19.png
    caption: 表 7 — 統一計分方式後，SPIKE 與 SELF-INDEX 在 BRIGHT 上的比較。（來源：原始論文 Table 19。）
    sha256: 59ce3d4872813bc8f4b71f3c2af0203a5f596632ecb9cf6779358afacc098425
  importance: 2
  status: normal
- id: c9
  role: evaluation
  text: blog 的結論是 SELF-INDEX 贏的是 key 本身的品質，不是計分取巧；這個對照本來可以不做，而且結果顯示原本的比較某種程度上對 SELF-INDEX 有利，論文也老實攤出來，是作者自己把方法功勞與其他變因拆開的具體示範
  source_quotes:
  - "結論是 SELF-INDEX 贏的是 key 本身的品質，不是計分取巧。"
  - "這個對照本來可以輕易不做，而且結果中 SPIKE 換算法後分數下滑，代表原本的比較某種程度上對 SELF-INDEX 有利，論文也老實攤出來了。這是作者自己把方法功勞與其他變因拆開的具體示範"
  anchor_type: 部落格判斷
  importance: 2
  status: normal
- id: c10
  role: evidence
  text: 成本上，SPIKE 是一次性全語料建構、成本一開始就砸下去，SELF-INDEX 逐步疊加、早期成本很低；在三個代表性資料集（Biology、Robotics、TheoremQA-Theorem）上，SELF-INDEX 在早期幾輪就超越 SPIKE，累積成本在多數檢查點都低於 SPIKE
  source_quotes:
  - "論文挑了三個代表性資料集（Biology、Robotics、TheoremQA-Theorem）來看迭代過程。SELF-INDEX 在早期幾輪就超越 SPIKE，累積成本在多數檢查點都低於 SPIKE：SPIKE 是一次性全語料建構，成本一開始就砸下去，SELF-INDEX 則是逐步疊加，早期成本很低。"
  anchor_type: 實驗結果
  qualifiers:
  - text: 成本是估計的 LLM 成本，檢索表現是用 BGE-Large 量的
    source_quote: "表 6 — 估計的 LLM 成本與 BGE-Large 在 BRIGHT 上的檢索表現。"
    source: figure_caption
  figures:
  - file: figures/self-index/table20.png
    article: self-index
    src: table20.png
    caption: 表 6 — 估計的 LLM 成本與 BGE-Large 在 BRIGHT 上的檢索表現。（來源：原始論文 Table 20。）
    sha256: e917433bef11420324a5bf30f25def6c65f4afde6cc65fe2ccc6ee1772f34a81
  importance: 3
  status: normal
- id: c11
  role: context
  text: DCI（Direct Corpus Interaction）是不建索引、讓 agent 直接跟整個語料庫互動的方法，已被證明在 BrowseComp-Plus 上打贏既有基於索引的 search agent；論文拿它當對照，是想證明基於索引的做法也能追上
  source_quotes:
  - "DCI（Direct Corpus Interaction，出自 Li et al. 2026）是一種不建索引、讓 agent 直接跟整個語料庫互動的方法，已被證明在 BrowseComp-Plus 上打贏既有基於索引的 search agent。論文拿它當對照組，是想證明基於索引的做法也能追上不建索引的做法。"
  anchor_type: 外部研究引用
  importance: 3
  status: normal
- id: c12
  role: evidence
  text: 對 DCI 的比較：GPT-5.4-nano 搭 BM25 加 SELF-INDEX 準確率可追平相同 backbone 的 DCI，散佈圖顯示 DCI 成本比 SELF-INDEX 高出 231.2%、準確率反而低 3.2%；語料從 10 萬擴到 40 萬篇時，DCI 準確率暴跌 48%、成本暴漲近 3 倍，SELF-INDEX 準確率 +0.6%、成本反而降 3.0%
  source_quotes:
  - "GPT-5.4-nano 搭 BM25 加 SELF-INDEX，準確率可追平相同 backbone 的 DCI。"
  - "散佈圖顯示 DCI 成本比 SELF-INDEX 高出 231.2%，準確率反而低 3.2%。"
  - "語料從 10 萬擴到 40 萬篇時，DCI 準確率暴跌 48%、成本暴漲近 3 倍，SELF-INDEX 幾乎不受影響（準確率 +0.6%，成本反而降 3.0%）。"
  anchor_type: 實驗結果
  comparison_target: DCI 對 SELF-INDEX 的成本與準確率；規模擴展的變化是各方法相對於自己 10 萬篇基準線
  qualifiers:
  - text: DCI 的數字全是引用原論文、不是公平重現；兩處引用的 DCI 版本與題目集不一致，所以論文自己只比較各方法相對於自己 10 萬篇基準線的相對變化
    source_quote: "DCI 的數字全是引用原論文，不像 SPIKE、Doc2Query 等對照組有「用官方實作與相同 backbone 公平重現」。兩處引用的 DCI 版本與題目集也不一致，所以論文自己限定只比較各方法相對於自己 10 萬篇基準線的相對變化，不比較跨方法的絕對準確率或成本。"
  importance: 3
  status: normal
- id: c13
  role: evaluation
  text: blog 判斷「SELF-INDEX 打贏 DCI」這個方向大致可信（不建索引的方法隨語料擴大會吃力，符合直覺），但具體數字大小要打折扣，因為評測條件沒有完全對齊
  source_quotes:
  - "整體來看，「SELF-INDEX 打贏 DCI」這個方向大致可信（不建索引的方法隨語料擴大會吃力，符合直覺），但具體數字大小要打折扣，因為評測條件沒有完全對齊。"
  anchor_type: 部落格判斷
  importance: 2
  status: normal
```
