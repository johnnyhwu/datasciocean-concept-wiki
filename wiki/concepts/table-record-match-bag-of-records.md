---
id: table-record-match-bag-of-records
title: 評表格不能把表頭當普通格子：把表格看成「以表頭為 key 的一袋記錄」，表頭對調會被重罰、欄位重排不扣分
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
  - article: parsebench
    article_title: "PDF 解析排行榜能信嗎？拆解 ParseBench 的評分設計"
    url: https://datasciocean.com/paper-intro/parsebench/
    sections:
      - 兩個舊指標：TEDS 與 GriTS
      - TableRecordMatch：把表格看成一袋記錄
      - TRM 的實作細節與 GTRM
      - 附錄的兩個對照例子
      - TRM 失效的兩種表格
      - 可以帶走的三個技巧
    first_appearance: true
parent: null
related:
  - parsebench-semantic-correctness-dimensions
  - rule-eval-two-level-average-paired-tests
  - retrieval-recall-not-answer-quality
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: TableRecordMatch（TRM）把表格從「格子的排列」重新理解成「以表頭為 key 的一袋記錄」：袋子無序，列、欄怎麼排都不影響；表頭一旦掉了或錯位，每個值的 key 都變了，整袋記錄就對不上。這是 ParseBench 全篇唯一真正新的看事情方式
    source_quotes:
      - "TableRecordMatch 的概念轉換，把表格從「格子的排列」重新理解成「以表頭為 key 的一袋記錄」。"
      - "這是全篇唯一一個真正新的看事情的方式，不只是新的算法。"
      - "「一袋」的意思是無序的，不管列怎麼排、欄怎麼排，袋子裡的內容都一樣——這就是它對排列不敏感的原因。反過來，表頭一旦掉了或錯位，每個值的 key 都變了，整袋記錄會全部對不上，這正是它想要的懲罰。"
    anchor_type: 部落格判斷
    qualifiers:
      - text: TRM 的前提是「一列等於一筆記錄、key 來自上方的欄表頭」，前提破了（有分區標題列、或同時有上方與左方表頭）就會失效
        source_quote: "TRM 也不是萬用的，它整個前提是「一列等於一筆記錄，key 來自上方的欄表頭」，這個前提一旦破了就會失效。"
    importance: 1
    status: normal
  - id: c2
    role: context
    text: TEDS（Tree Edit Distance based Similarity）把表格看成一棵樹，問「把預測的樹改成正確的樹最少要付多少代價」：插入或刪除節點代價 1，標籤不同的替換代價 1，只是文字內容不同時，替換代價是兩段文字的正規化編輯距離（0 到 1 之間）；分數是 1 減去編輯距離除以最大節點數
    source_quotes:
      - "TEDS（Tree Edit Distance based Similarity）出自 PubTabNet 論文，世界觀是把表格看成一棵樹"
      - "它問的問題是「把預測的樹改成正確的樹，最少要付多少代價」——插入或刪除一個節點代價是 1，替換節點如果標籤不同代價也是 1，如果只是文字內容不同，代價則是兩段文字的正規化編輯距離（0 到 1 之間）。"
    anchor_type: 背景說明
    numeric_kind: non_comparative
    numeric_reason: 定義
    importance: 2
    status: normal
  - id: c3
    role: context
    text: GriTS（Grid Table Similarity）把表格看成矩陣，找出同時保持行順序與列順序的最佳對應，再逐對比對格子，用類似 F-score 的公式計分、分母是兩邊格子數的和，任何一邊多出來的格子都會稀釋分數；「保持順序」的限制讓它即使欄位重排完全不改變意思也會重罰
    source_quotes:
      - "GriTS（Grid Table Similarity）出自微軟 Table Transformer 團隊，世界觀是把表格看成一個矩陣，找出「同時保持行順序、也保持列順序」的最佳對應關係，再比對對齊上的每一對格子。計分套一個類似 F-score 的公式，分母是兩邊格子數的和，所以任何一邊多出來的格子都會稀釋分數。注意「保持順序」這個限制——這正是它會重罰欄位重排的原因，即使重排完全不改變表格的意思。"
    anchor_type: 背景說明
    importance: 2
    status: normal
  - id: c4
    role: mechanism
    text: TEDS 與 GriTS 的共同盲點是把表頭格和資料格一視同仁：表頭對它們只是「另一個格子」，沒有「表頭定義了整欄資料意義」這個概念
    source_quotes:
      - "這兩個指標有一個共同的盲點：它們把表頭格和資料格一視同仁，對它們來說表頭只是「另一個格子」，沒有「表頭定義了整欄資料意義」這個概念。"
    anchor_type: 部落格判斷
    importance: 2
    status: normal
  - id: c5
    role: mechanism
    text: TRM 的做法是一列變成一筆記錄、記錄裡每個值用它所在欄的表頭當 key；先把正確答案那袋記錄 G 與預測那袋 P 找出最佳配對，再逐對算 RecordSim（兩邊都有、值也相等的欄位數除以兩邊欄位的聯集數），加總後除以兩袋記錄數的最大值。概念來自關聯式資料庫，數學形式是 Jaccard 相似度的變形
    source_quotes:
      - "一列變成一筆記錄，記錄裡每個值都用它所在欄的表頭當 key。"
      - "這個概念其實來自關聯式資料庫（一列就是一筆有欄位名的記錄），數學形式是 Jaccard 相似度的變形。"
      - "兩邊都有、值也相等的欄位數"
      - "兩邊欄位的聯集數"
      - "是正確答案那袋記錄"
      - "是預測出來那袋，兩者先找出最佳配對，再逐對算"
    anchor_type: 設計參數
    figures:
      - file: figures/parsebench/figure2.png
        article: parsebench
        src: figure2.png
        caption: 圖 2 — TableRecordMatch 指標示意：預測出來的記錄跟欄位，先跟正確答案配對，再用格子層級的一致性打分。（來源：原始論文）
        sha256: b5c58c67237fd3677f753f86f96bfc1b017b95bfce7e352c2a3d471910eb53c2
    importance: 2
    status: normal
  - id: c6
    role: evidence
    text: 算例：正確答案有 Acme、Beta、Gamma 三筆記錄（Company／Revenue／YoY% 三欄），預測出四筆，多了一個 Region 欄、多冒出一筆不存在的 Delta，且 Beta 的 YoY% 從 8% 錯寫成 6%；配上的三對分數是 0.75、0.50、0.75（都被多出的 Region 欄稀釋），Delta 配不到貢獻 0，總和除以 4，TRM 只有 0.50
    source_quotes:
      - "正確答案有三筆記錄（Acme、Beta、Gamma，各有 Company／Revenue／YoY% 三個欄位），預測出來的四筆記錄裡多了一個 Region 欄，還多冒出一筆憑空出現的 Delta，而且 Beta 的 YoY% 從 8% 錯寫成 6%。逐筆比對後，配上的三對分數分別是 0.75、0.50、0.75（都因為多出的 Region 欄被聯集稀釋），配不到任何正確答案的 Delta 那筆貢獻 0 分。"
      - "最後 TRM 只有 0.50。"
    anchor_type: 數學推導
    comparison_target: 示範算例中預測表與正確答案表的逐筆比對
    figures:
      - file: figures/parsebench/figure2.png
        article: parsebench
        src: figure2.png
        caption: 圖 2 — TableRecordMatch 指標示意：預測出來的記錄跟欄位，先跟正確答案配對，再用格子層級的一致性打分。（來源：原始論文）
        sha256: b5c58c67237fd3677f753f86f96bfc1b017b95bfce7e352c2a3d471910eb53c2
    importance: 3
    status: normal
  - id: c7
    role: mechanism
    text: TRM 有兩種懲罰，各自可以單獨借用：欄位層級用聯集當分母，對稱地懲罰多出或少掉的欄位（表頭被丟掉就是走「少了一欄」這條路）；記錄層級用兩邊記錄數的最大值當分母，多餘的記錄白佔一個位置卻沒有分子貢獻
    source_quotes:
      - "這個算例同時示範了兩種懲罰：欄位層級的懲罰（聯集分母對稱地懲罰多出或少掉的欄位，表頭被丟掉正是走「少了一欄」這條路），跟記錄層級的懲罰"
      - "拆開來看有兩個設計技巧可以單獨用：分母用聯集，同時懲罰多出來跟缺少的欄位；分母用兩邊記錄數的最大值，懲罰多餘的記錄。"
    anchor_type: 部落格判斷
    importance: 2
    status: normal
  - id: c8
    role: evidence
    text: 論文附錄的兩個對照例子：(a) 表頭被對調、所有數字都掛錯年份，GriTS 給 0.998、TEDS 給 0.999，TRM 只給 0.480；(b) 欄位順序重排、語意完全等價，GriTS 給 0.740、TEDS 給 0.716，TRM 給滿分 1.000。這兩組數字讓「既有指標有問題」從主張變成事實
    source_quotes:
      - "(a) 表頭被對調，所有數字都掛錯年份，GriTS 給 0.998、TEDS 給 0.999，TRM 只給 0.480。(b) 欄位順序重排，語意完全等價，GriTS 卻給 0.740、TEDS 給 0.716，TRM 給滿分 1.000。這兩個數字讓「既有指標有問題」從主張變成事實，是全篇最值得記住的證據。"
    anchor_type: 實驗結果
    comparison_target: 同一對照案例下 GriTS、TEDS 與 TRM 三個指標的分數
    figures:
      - file: figures/parsebench/figure13.png
        article: parsebench
        src: figure13.png
        caption: 圖 13 — 兩個對照案例：(a) 表頭對調造成語意全錯，GriTS/TEDS 仍給高分；(b) 欄位重排但語意不變，GriTS/TEDS 卻重罰。TRM 兩邊都判對。（來源：原始論文）
        sha256: 1f19299be6a0ffa14d19c5e803540bfe1b346c8fcd7e0a78d9851ed85f778519
    importance: 2
    status: normal
  - id: c9
    role: evidence
    text: 表頭對調能拿到 TEDS 0.999，是因為被對調的「Year ended December 31, 2003」與「Year ended December 31, 2004」28 個字元只差 1 個：每個替換代價約 1/28 ≈ 0.036，兩個約 0.071，那張表大概 60 到 70 個節點，算下來約 0.999。語意上每個數字都掛到錯的年份，數學上只是 0.07 的編輯距離；而且論文先把表頭儲存格降級成一般資料格，這已是對 TEDS 有利的調整結果
    source_quotes:
      - "因為被對調的兩個表頭是「Year ended December 31, 2003」跟「Year ended December 31, 2004」，28 個字元只差 1 個。每個替換的代價約"
      - "兩個加起來約 0.071，而那張表大概有 60 到 70 個節點，算下來"
      - "語意上，整張財報每個數字都掛到錯的年份；數學上，這只是 0.07 刀的編輯距離。順帶一提，論文其實對 TEDS 做了對它有利的調整（先把表頭儲存格降級成一般資料格，因為 TEDS 預設不比對表頭內容），所以「0.999」還是調整過的結果，不調整只會更寬鬆。"
    anchor_type: 部落格考證
    comparison_target: 依 TEDS 定義估算的分數（對照論文報告的 0.999）
    qualifiers:
      - text: 這段拆解是 blog 根據 TEDS 定義推算的，論文只給了 0.999 這個結果
        source_quote: "這段拆解是我根據 TEDS 定義推算的，論文只給了 0.999 這個結果"
    importance: 4
    status: normal
  - id: c10
    role: evaluation
    text: 主結果表的「Tables」一欄報的不是純 TRM，而是 GTRM =（GriTS + TRM）/ 2，不加權各佔 50%；論文花一整段論證 GriTS／TEDS 不適合現代生產環境，卻把會給出 0.998 錯誤高分的 GriTS 以 50% 權重放進最終分數，對此只有一句「we combine both perspectives into a single score」
    source_quotes:
      - "主結果表裡「Tables」那一欄報的其實不是純 TRM，而是 GTRM"
      - "不加權，各佔 50%。矛盾的是，論文花了一整段篇幅論證 GriTS／TEDS 不適合現代生產環境，附錄還給了實例坐實這個批評，結果卻把這個「會給出 0.998 錯誤高分」的指標，以 50% 權重放進最終分數裡。論文對這個決定的全部說明只有一句「we combine both perspectives into a single score」，沒有解釋為什麼要合併、為什麼是 50/50。"
    anchor_type: 部落格判斷
    comparison_target: GTRM 中 GriTS 與 TRM 各自的權重
    importance: 3
    status: normal
  - id: c11
    role: evaluation
    text: 論文給的是 TRM 的評分哲學，不是可複現的規格：配對要優化什麼目標函數、用什麼演算法求解、欄位 key 是嚴格字串相等還是允許模糊比對，三者都沒交代。若是嚴格字串相等，parser 只要在表頭多帶一個單位符號整張表就掛了，別人獨立實作也不見得能複現論文的數字
    source_quotes:
      - "如果你想自己實作 TRM，論文給的是評分哲學，不是可複現的規格。有三個關鍵細節從頭到尾沒交代：配對演算法要優化什麼目標函數、用什麼演算法求解"
      - "以及欄位 key 怎麼比對——是要求表頭字串完全相符，還是允許模糊比對"
      - "如果是嚴格字串相等，parser 只要在表頭多帶一個單位符號，整張表就掛了。這也代表別人若獨立實作 TRM，不見得能複現論文表格裡的數字。"
    anchor_type: 部落格判斷
    importance: 3
    status: normal
  - id: c12
    role: evaluation
    text: 表格中間插入不連續的分區標題列（例如按地區分組）時，TRM 會把分區標題當成一筆普通記錄，「屬於北美」這類資訊就消失；若兩個地區剛好有數字一樣的公司，兩筆記錄還會完全無法區分，因為 TRM 是無序的一袋、不看前後順序
    source_quotes:
      - "第一種情況是表格中間插入不連續的分區標題列（例如按地區分組），TRM 會把分區標題也當成一筆普通記錄，原本「屬於北美」這個資訊就整個消失了，如果剛好有兩個地區的公司數字一樣，兩筆記錄還會完全無法區分——因為 TRM 是無序的一袋，連前後順序都不看。"
    anchor_type: 部落格推論
    importance: 3
    status: normal
  - id: c13
    role: evaluation
    text: 同時有上方與左方兩種表頭的表格（例如列是 Revenue／Cost、欄是 Q1／Q2／Q3），每個值需要兩個表頭才能定義，但 TRM 只認欄表頭，列表頭會被降級成普通的值；而這種表格轉置後語意完全等價，整組 key 卻都換了，TRM 反而可能給接近 0 分，「對排列不敏感」在這類表格上恰好失效
    source_quotes:
      - "第二種情況是表格同時有上方跟左方兩種表頭（例如列是 Revenue／Cost，欄是 Q1／Q2／Q3），這種表格的每個值需要兩個表頭才能定義，但 TRM 只認欄表頭，會讓列表頭被降級成一個普通的值。這裡還有個蠻諷刺的推論：這種表格轉置後語意完全等價，但轉置後整組 key 都換了，TRM 反而會給接近 0 分——它最引以為傲的「對排列不敏感」，在這類表格上恰好失效。"
    anchor_type: 部落格推論
    comparison_target: 同一張表轉置前（語意等價）的 TRM 分數
    importance: 3
    status: normal
  - id: c14
    role: evaluation
    text: 論文對這兩類表格的處理是人工審查標記、一律改報 GriTS，做法一致也算誠實，但沒說這類表格佔多少比例，所以主表「Tables」一欄有多少分數其實是純 GriTS 貢獻的無從得知
    source_quotes:
      - "論文對這兩類案例的處理是人工審查標記、一律改報 GriTS，做法一致也算誠實，但沒說這類表格佔多少比例，所以主表「Tables」那一欄裡有多少分數其實是純 GriTS 貢獻的，無從得知。"
    anchor_type: 部落格判斷
    importance: 4
    status: normal
  - id: c15
    role: evaluation
    text: TEDS／GriTS 的失效是「指標跟任務不匹配」的好教材，但它們不是爛指標：它們是為「表格結構辨識」設計的，那個任務關心的就是格線在哪、合併儲存格對不對，在那個脈絡下很合理；問題出在任務換了，不是指標本身錯了
    source_quotes:
      - "TEDS／GriTS 的失效模式（表頭對調拿 0.999、語意等價的欄位重排卻只有 0.740）是「指標跟任務不匹配」的一個好教材。但要公平地說，TEDS 跟 GriTS 不是爛指標，它們是為「表格結構辨識」設計的，那個任務關心的就是格線在哪、合併儲存格對不對，在那個脈絡下它們很合理。問題出在任務換了，不是指標本身錯了。"
    anchor_type: 部落格判斷
    importance: 3
    status: normal
```
