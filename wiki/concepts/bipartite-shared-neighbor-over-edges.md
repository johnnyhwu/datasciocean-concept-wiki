---
id: bipartite-shared-neighbor-over-edges
title: 兩個同類節點的關係，用「共同鄰居」表達就夠；CorpusMap 另外加實體—實體邊，召回幾乎沒變，頁面卻變大
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
- article: corpusmap
  article_title: "AI Agent 搜文件庫，需要先畫好地圖嗎？拆解 CorpusMap"
  url: https://datasciocean.com/paper-intro/corpusmap/
  sections:
  - 地圖的結構
  - 為什麼地圖裡沒有實體—實體的邊
  - 二部圖（bipartite graph，也譯二分圖）
  first_appearance: true
parent: null
related:
  - corpusmap-entity-map-method
  - multi-document-vs-multi-hop
  - graph-vs-vector-clustering-modularity
status: active
---

## 主張

```yaml
claims:
- id: c1
  role: thesis
  text: 二部圖裡兩個同類節點的關係，用「共同鄰居」表達就夠了：兩個實體相關，就是它們連到的文件有交集；CorpusMap 另外加上實體之間直接的邊，文件召回率幾乎沒變，頁面卻明顯變大
  source_quotes:
  - "**兩個同類節點的關係，用「共同鄰居」表達就夠了。** 兩個實體相關，就是它們的文件鄰域"
  - "有交集。前面實體—實體邊的實驗佐證了這點：另外加直接的邊，文件召回率幾乎沒變，頁面卻明顯變大。"
  anchor_type: 部落格判斷
  qualifiers:
  - text: 邊實驗的數字來自 EnterpriseRAG-Bench，該段沒有明寫所用模型
    source_quote: "（以上來自 EnterpriseRAG-Bench，該段沒有明寫所用模型。）"
  importance: 1
  status: normal
- id: c2
  role: context
  text: 二部圖（bipartite graph，也譯二分圖）的節點分成兩種，連線只出現在不同種的節點之間；同一種的兩個節點之間不能直接連線，它們靠共同連到的另一種節點間接相關
  source_quotes:
  - "一句話版本：節點分成兩種（兩「部」），連線只出現在不同種的節點之間。同一種的兩個節點之間不能直接連線，它們靠共同連到的另一種節點間接相關。"
  anchor_type: 背景說明
  importance: 2
  status: normal
- id: c3
  role: context
  text: CorpusMap 是幫 agent 搜文件庫的導航層，它的地圖就是一張二部圖：一邊是實體（人、專案這類反覆出現的東西），一邊是文件，連線表示「這份文件有提到這個實體」；它的登記簿是一份扁平的實體名冊，沒有「Atlas 的負責人是 J. Chen」這類關係欄位
  source_quotes:
  - "地圖是一張二部圖：一邊是實體，一邊是文件，連線只出現在實體與文件之間。"
  - "對應到 CorpusMap：學生是實體（Atlas、J. Chen），社團是文件（Status Report、Standup），「加入」是「這份文件有提到這個實體」。"
  - "登記簿是一份扁平的實體名冊，不是圖。"
  - "沒有「Atlas 的負責人是 J. Chen」這類關係欄位。"
  anchor_type: 設計參數
  importance: 2
  status: normal
- id: c4
  role: mechanism
  text: 兩個實體間接相關的方式只靠共用文件：Atlas 與 J. Chen 的文件鄰域交集是 Q3 Status Report，所以有路徑 Atlas → Status Report → J. Chen
  source_quotes:
  - "兩個實體間接相關的方式，只靠共用文件"
  - "的交集是 {Q3 Status Report}，所以有路徑 Atlas → Status Report → J. Chen。"
  anchor_type: 部落格舉例
  numeric_kind: non_comparative
  numeric_reason: 名稱
  importance: 3
  status: normal
- id: c5
  role: context
  text: 論文測過加實體—實體邊（Appendix B.4）：試了兩種加法並把邊列在 Entity Page（每個實體一頁的摘要頁）上，一種是 LLM 抽取出的關係（例如「RRB-17 的 workaround 會刪除 installer-rollback-lock」），一種是共用同一份文件的實體配對
  source_quotes:
  - "論文刻意沒加實體—實體邊，而且測過（Appendix B.4）。他們試了兩種加法，並把這些邊列在 Entity Page 上：一種是 LLM 抽取出的關係（例如「RRB-17 的 workaround 會刪除 installer-rollback-lock」），一種是共用同一份文件的實體配對。"
  anchor_type: 設計參數
  numeric_kind: non_comparative
  numeric_reason: 名稱
  figures:
  - file: figures/corpusmap/table9.png
    article: corpusmap
    src: table9.png
    caption: 表 2 — 實體—實體邊的案例研究，藍框是文件，橘框是 Entity Page。（來源：原始論文 Table 9。）
    sha256: a0ac2f5cf78375a9453649f3eacc5609efdbab2b3c8fc653e18b1bdf3f3d9a55
  importance: 3
  status: normal
- id: c6
  role: mechanism
  text: 這種邊不會讓新頁面變得可到達：兩個實體本來就共用一份文件，邊只是把「實體 → 文件 → 實體」縮短成「實體 → 實體」
  source_quotes:
  - "這種邊不會讓新頁面變得可到達。兩個實體本來就共用一份文件，邊只是把"
  anchor_type: 實驗結果
  importance: 2
  status: normal
- id: c7
  role: evidence
  text: 沒有邊時，agent 新開的 Entity Page 有 86% 到 90% 是靠搜尋找到的，因為頁面文字本身會提到其他實體
  source_quotes:
  - "沒有邊時，agent 新開的 Entity Page 有 86% 到 90% 是靠搜尋找到的，因為頁面文字本身會提到其他實體。"
  anchor_type: 實驗結果
  comparison_target: 無比較，是沒有邊時 agent 新開 Entity Page 的來源比例
  qualifiers:
  - text: 數字來自 EnterpriseRAG-Bench，該段沒有明寫所用模型
    source_quote: "（以上來自 EnterpriseRAG-Bench，該段沒有明寫所用模型。）"
  importance: 3
  status: normal
- id: c8
  role: evidence
  text: 有邊可用時，agent 只在 11% 到 19% 的題目裡跟著邊走，這些移動有 71% 沒帶來尚未找到的 gold 文件（回答該題真正需要的文件）；透過邊第一次到達的 gold 文件，有 79% 在沒有邊時同一題也找到了
  source_quotes:
  - "有邊可用時，agent 只在 11% 到 19% 的題目裡跟著邊走，這些移動有 71% 沒帶來尚未找到的 gold 文件（gold 文件指基準標註、回答該題真正需要的文件）。透過邊第一次到達的 gold 文件，有 79% 在沒有邊時同一題也找到了。"
  anchor_type: 實驗結果
  comparison_target: 79% 是對照同一題在沒有邊時的結果；11% 到 19% 與 71% 是有邊設定下的比例
  qualifiers:
  - text: 數字來自 EnterpriseRAG-Bench，該段沒有明寫所用模型
    source_quote: "（以上來自 EnterpriseRAG-Bench，該段沒有明寫所用模型。）"
  importance: 2
  status: normal
- id: c9
  role: evidence
  text: 加了邊，文件召回率只變動 −2.6 到 +0.2 個百分點，Entity Page 卻變大 27% 到 52%，輸入 token 最多增加 28%；邊幾乎沒帶來新的路，卻讓頁面變大、token 變多，所以論文不加
  source_quotes:
  - "文件召回率只變動 −2.6 到 +0.2 個百分點，Entity Page 卻變大 27% 到 52%，輸入 token 最多增加 28%。（以上來自 EnterpriseRAG-Bench，該段沒有明寫所用模型。）"
  - "整理起來：邊幾乎沒帶來新的路，卻讓頁面變大、token 變多，所以論文不加。"
  anchor_type: 實驗結果
  comparison_target: 不加實體—實體邊的 CorpusMap
  qualifiers:
  - text: 數字來自 EnterpriseRAG-Bench，該段沒有明寫所用模型
    source_quote: "（以上來自 EnterpriseRAG-Bench，該段沒有明寫所用模型。）"
  importance: 2
  status: normal
- id: c10
  role: evidence
  text: 論文的對照案例是「列出所有關於 RRB-17 的內部討論串」：RRB-17 的 Entity Page 連到五份 gold 文件中的四份，剩下的一份會議逐字稿由另一條連結到達；論文的結論是二部圖已涵蓋這些邊會帶來的連線
  source_quotes:
  - "論文的結論是二部圖已涵蓋這些邊會帶來的連線。論文用下面這題做對照，問題是列出所有關於 RRB-17 的內部討論串。RRB-17 的 Entity Page 連到五份 gold 文件中的四份，剩下的一份是會議逐字稿，由另一條連結到達。"
  anchor_type: 原作者解讀
  numeric_kind: non_comparative
  numeric_reason: 計數
  figures:
  - file: figures/corpusmap/table9.png
    article: corpusmap
    src: table9.png
    caption: 表 2 — 實體—實體邊的案例研究，藍框是文件，橘框是 Entity Page。（來源：原始論文 Table 9。）
    sha256: a0ac2f5cf78375a9453649f3eacc5609efdbab2b3c8fc653e18b1bdf3f3d9a55
  importance: 3
  status: normal
- id: c11
  role: mechanism
  text: 實體之間的關係被留在頁面文字裡（例如 Atlas 頁寫著 Owner：J. Chen），agent 想跳過去時用 grep 搜就好，不需要結構化的邊
  source_quotes:
  - "實體之間的關係被留在頁面文字裡（例如 Atlas 頁寫著 Owner: J. Chen），agent 想跳過去時用 grep 搜就好，不需要結構化的邊。"
  anchor_type: 部落格推論
  importance: 3
  status: normal
- id: c12
  role: context
  text: 二部圖在檢索裡其實很常見：倒排索引就是「詞 ↔ 文件」的二部圖，推薦系統是「使用者 ↔ 商品」，作者與論文是「作者 ↔ 論文」；CorpusMap 的新意是把「詞」換成「解析過的實體」，同一個東西的不同寫法會併在一起
  source_quotes:
  - "**它在檢索裡其實很常見。**【推論】 倒排索引就是「詞 ↔ 文件」的二部圖，推薦系統是「使用者 ↔ 商品」，作者與論文是「作者 ↔ 論文」。CorpusMap 的新意，是把「詞」換成「解析過的實體」，同一個東西的不同寫法會併在一起。"
  anchor_type: 部落格推論
  importance: 3
  status: normal
- id: c13
  role: evaluation
  text: 選擇法則：如果關係只是「提到、屬於」這種成員關係，細節可以寫在頁面文字裡，二部圖就夠、成本最低；如果需要把「負責人是誰」這類有型別的關係當成查詢條件去篩選，才需要考慮帶型別的邊，那時要另外證明值得
  source_quotes:
  - "**選擇法則。**【推論】如果關係只是「提到、屬於」這種成員關係，細節可以寫在頁面文字裡，二部圖就夠，成本最低。如果需要把「負責人是誰」這類有型別的關係當成查詢條件去篩選，才需要考慮帶型別的邊，那時要另外證明值得。"
  anchor_type: 部落格推論
  qualifiers:
  - text: 本篇只驗證了前半（成員關係用二部圖就夠），帶型別的邊值不值得沒有驗證
    source_quote: "本篇只驗證了前半。"
  importance: 2
  status: normal
- id: c14
  role: evidence
  text: 自編類比：學生與社團。連線是「加入」（小明 — 攝影社），沒有「小明 — 小華」也沒有「攝影社 — 桌遊社」的線，但小明和小華都加入攝影社，就透過攝影社間接相連；快速檢查法是看任何一條線，兩端一定是「一個實體、一個文件」，出現「實體 — 實體」的線就不是二部圖了
  source_quotes:
  - "自編類比：學生與社團。"
  - "沒有「小明 — 小華」的線，也沒有「攝影社 — 桌遊社」的線。但如果小明和小華都加入攝影社，他們就透過攝影社間接相連。"
  - "| 連線 | 「加入」：小明 — 攝影社 |"
  - "快速檢查的口訣是，看任何一條線，兩端一定是「一個實體、一個文件」，出現「實體 — 實體」的線，就不是二部圖了。"
  anchor_type: 部落格舉例
  importance: 4
  status: normal
```
