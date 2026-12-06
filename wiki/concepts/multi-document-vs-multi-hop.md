---
id: multi-document-vs-multi-hop
title: multi-document 問「答案要合併幾份文件」，multi-hop 問「是否得先讀完上一份才知道下一份找什麼」，兩者要分開評估
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
- article: corpusmap
  article_title: "AI Agent 搜文件庫，需要先畫好地圖嗎？拆解 CorpusMap"
  url: https://datasciocean.com/paper-intro/corpusmap/
  sections:
  - 問題與挑戰
  - 地圖的結構
  - 三個基準與文件庫
  - multi-document 與 multi-hop 是兩種不同的問題
  first_appearance: true
parent: null
related:
  - corpusmap-entity-map-method
  - bipartite-shared-neighbor-over-edges
  - multihop-vector-vs-graphrag-pain-points
status: active
---

## 主張

```yaml
claims:
- id: c1
  role: thesis
  text: multi-document 與 multi-hop 是兩種不同的問題：multi-document 問的是「答案要合併幾份文件」，multi-hop 問的是「是否必須先讀完上一份，才知道下一份要找什麼」
  source_quotes:
  - "一句話版本：multi-document 問的是「答案要合併幾份文件」，multi-hop 問的是「是否必須先讀完上一份，才知道下一份要找什麼」。"
  anchor_type: 背景說明
  qualifiers:
  - text: 兩者不是互斥：multi-hop（鏈式）屬於 multi-document 的一種，multi-document 範圍較大，包含鏈式與並列兩種
    source_quote: "| 關係 | 屬於 multi-document 的一種 | 範圍較大，包含鏈式與並列兩種 |"
  importance: 1
  status: normal
- id: c2
  role: context
  text: 這組區分出自 blog 對 CorpusMap 論文的拆解。CorpusMap 是幫 agent 在大型文件庫裡找答案的導航層，論文鎖定的任務是 multi-document 問答：答案要合併至少兩份文件的證據
  source_quotes:
  - "論文鎖定的任務是 multi-document 問答：答案要合併至少兩份文件的證據。"
  anchor_type: 設計參數
  importance: 2
  status: normal
- id: c3
  role: mechanism
  text: 兩者的差別在證據之間有沒有依賴：multi-hop（鏈式）有依賴，先讀 A 才知道要找 B；multi-document 不一定有依賴，只要求合併至少兩份。multi-hop 屬於 multi-document 的一種，multi-document 範圍較大，包含鏈式與並列兩種
  source_quotes:
  - "| 證據之間 | 有依賴：先讀 A 才知道要找 B | 不一定有依賴，只要求合併至少兩份 |"
  - "| 關係 | 屬於 multi-document 的一種 | 範圍較大，包含鏈式與並列兩種 |"
  anchor_type: 背景說明
  importance: 2
  status: normal
- id: c4
  role: evidence
  text: 鏈式的例子：問題提到 Atlas，agent 從 Project Atlas 的頁面進到 Status Report 才讀到負責人是 J. Chen，再跳到 J. Chen 連到的 Nov 6 Standup 找到答案；並列的例子：「列出所有關於 RRB-17 的討論串」，要的是把一組文件撈齊
  source_quotes:
  - "| 例子（本篇） | Atlas → J. Chen → Standup | 「列出所有關於 RRB-17 的討論串」（表 2 的問題） |"
  - "問題提到 Atlas，先打開 Project Atlas 頁。"
  - "從頁面進到 Status Report，讀到「Atlas owner: J. Chen」。"
  - "J. Chen 頁列出 Nov 6 Standup，裡面寫著「blocked on J. Chen's infra review」，答案到手。"
  anchor_type: 部落格舉例
  numeric_kind: non_comparative
  numeric_reason: 名稱
  importance: 3
  status: normal
- id: c5
  role: evidence
  text: 論文自己用的詞是 multi-document，選題標準也看得出來：EnterpriseRAG-Bench 只取「每題標註至少兩份 gold 文件」（回答該題真正需要的文件）的類別，其中 Conflicting Info（版本比對）、Completeness（蒐集齊全）未必是鏈式推理
  source_quotes:
  - "論文自己用的詞是 multi-document。選題標準也看得出來：EnterpriseRAG-Bench 只取「每題標註至少兩份 gold 文件」的類別，其中 Conflicting Info（版本比對）、Completeness（蒐集齊全）未必是鏈式推理。"
  - "gold 文件是基準標註的、回答該題真正需要的文件。"
  anchor_type: 部落格考證
  importance: 3
  status: normal
- id: c6
  role: mechanism
  text: 判斷法則是問自己「讀第一份之前，我能不能就知道第二份該找什麼？」不能，就是鏈式，必須逐步找；可以，就是並列蒐集，重點在一次撈齊
  source_quotes:
  - "判斷法則是問自己「讀第一份之前，我能不能就知道第二份該找什麼？」不能，就是鏈式，必須逐步找。可以，就是並列蒐集，重點在一次撈齊。"
  anchor_type: 部落格推論
  importance: 2
  status: normal
- id: c7
  role: evaluation
  text: 這對方法選擇有影響：鏈式需要 agent 迴圈（讀了才決定下一步），並列蒐集的瓶頸是召回，用夠好的索引或實體連結就能一次抓到一組
  source_quotes:
  - "這對方法選擇有影響：鏈式需要 agent 迴圈（讀了才決定下一步），並列蒐集的瓶頸是召回，用夠好的索引或實體連結就能一次抓到一組。"
  anchor_type: 部落格推論
  importance: 2
  status: normal
- id: c8
  role: evaluation
  text: CorpusMap 的實體—文件結構兩種都處理：Atlas 的例子靠實體當橋把鏈式縮短，RRB-17 的例子靠實體一次連到一組文件
  source_quotes:
  - "本篇的 Atlas 例子靠實體當橋把鏈式縮短，RRB-17 的例子靠實體一次連到一組文件，兩種都被同一個結構處理。"
  anchor_type: 部落格推論
  numeric_kind: non_comparative
  numeric_reason: 名稱
  importance: 3
  status: normal
- id: c9
  role: evaluation
  text: 這對評估也有影響：評估一個方法時，要先確認基準裡的題目是哪一種，否則會把「撈得齊」與「推得下去」兩種能力混為一談
  source_quotes:
  - "對評估也有影響：評估一個方法時，要先確認基準裡的題目是哪一種，否則會把「撈得齊」與「推得下去」兩種能力混為一談。"
  anchor_type: 部落格推論
  importance: 2
  status: normal
- id: c10
  role: evidence
  text: CorpusMap 的實驗只取「答案標註至少兩份 gold 文件」（回答該題真正需要的文件）的題目：EnterpriseRAG-Bench 其他類別有單一或沒有 gold 文件，WixQA 則排除只依據單一文章的題目，共 397 題
  source_quotes:
  - "選題標準是只取「答案標註至少兩份 gold 文件」的題目。EnterpriseRAG-Bench 其他類別有單一或沒有 gold 文件，WixQA 則排除只依據單一文章的題目，共 397 題。"
  - "gold 文件是基準標註的、回答該題真正需要的文件。"
  anchor_type: 設計參數
  numeric_kind: non_comparative
  numeric_reason: 計數
  importance: 3
  status: normal
```
