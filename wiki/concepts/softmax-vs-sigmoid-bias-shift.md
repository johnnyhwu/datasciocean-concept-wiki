---
id: softmax-vs-sigmoid-bias-shift
title: 互斥選一個用 softmax、各自判是非用 sigmoid；整體平移分數只會改變 sigmoid
type_hint: 可遷移原則
context_type: standalone_classic
sources:
  - article: videojev
    article_title: "VideoJev 論文：影片理解不逐字生成答案，改用候選打分快上百倍？"
    url: https://datasciocean.com/paper-intro/videojev/
    sections:
      - 影片模型不必逐字寫答案：VideoJev 改成對候選打分
      - 輸入版型與打分頭：影片前綴只算一次，只讀兩個位置
      - 讀完帶得走的三件事
      - logit、sigmoid 與 softmax 的關係：互斥、獨立與偏差平移
    first_appearance: true
parent: null
related:
  - videojev-candidate-scoring
  - soft-iou-surrogate-interval-loss
  - verifier-expected-value-vs-argmax
  - videojev-speedup-vs-thinking
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: sigmoid 與 softmax 都是把分數轉成機率，差別在候選之間是否互相競爭；所有分數同加一個常數對 softmax 毫無影響，對各自獨立判斷的 sigmoid 卻等於平移門檻
    source_quotes:
      - "sigmoid 與 softmax 則是兩種把分數轉成機率的方式，差別在於候選之間**是否互相競爭**。"
      - "所有分數同加一個常數 \\( b \\) 對 softmax 毫無影響；但對各自獨立判斷的 sigmoid 而言，加常數等於平移門檻。"
    anchor_type: 背景說明
    importance: 1
    status: normal

  - id: c2
    role: context
    text: 分數（logit）是模型輸出、還沒轉成機率的原始實數；sigmoid 把單一分數壓成 0 到 1 的機率，softmax 把一組分數轉成總和為 1 的機率分佈
    source_quotes:
      - "分數（logit）是模型輸出的原始實數"
      - "**sigmoid**（把實數壓到 0 到 1 之間的機率）"
      - "**softmax**（把一組分數轉成總和為 1 的機率分佈）"
    anchor_type: 背景說明
    numeric_kind: non_comparative
    numeric_reason: 定義
    importance: 2
    status: normal

  - id: c3
    role: mechanism
    text: 從統一視角看，sigmoid 其實就是只有兩個類別、且另一類別分數固定為 0 的 softmax
    source_quotes:
      - "從統一視角看，sigmoid 其實就是只有兩個類別、且另一類別分數固定為 0 的 softmax"
    anchor_type: 數學推導
    numeric_kind: non_comparative
    numeric_reason: 定義
    importance: 3
    status: normal

  - id: c4
    role: mechanism
    text: softmax 對平移不變，是因為分子與分母同乘同一個指數因子會直接約掉；實作 softmax 時也正是利用這個性質，先減掉最大值避免指數溢位
    source_quotes:
      - "因為 softmax 的分子與分母同乘"
      - "會直接約掉"
      - "實作 softmax 時也正是利用「同加常數不變」的性質，先減掉最大值避免指數溢位"
    anchor_type: 數學推導
    importance: 3
    status: normal

  - id: c5
    role: anchor
    text: 三選項基礎分數 9.00、7.61、7.03，把偏差從 0 改成 −8：softmax 始終是 72.0%、17.9%、10.0%；sigmoid 則從 99.99%、99.95%、99.91%（合計約 300%）變成 73.1%、40.4%、27.5%（合計約 141%）
    source_quotes:
      - "假設三選項的基礎分數是 9.00、7.61、7.03"
      - "把 \\( b \\) 從 0 改成 \\( -8 \\)，softmax 那一欄完全不動，sigmoid 那一欄整個改變"
      - "0 | 9.00、7.61、7.03 | 72.0%、17.9%、10.0%（合計 100%） | 99.99%、99.95%、99.91%（合計約 300%）"
      - "−8 | 1.00、−0.39、−0.97 | 72.0%、17.9%、10.0%（合計 100%） | 73.1%、40.4%、27.5%（合計約 141%）"
    anchor_type: 部落格舉例
    comparison_target: 偏差為 0 時的同一組分數
    importance: 2
    status: normal

  - id: c6
    role: evidence
    text: 放到逐格獨立判斷的時間定位也一樣：三格基礎分數 9、5、1，偏差為 0 時三格機率全超過 0.5；偏差調成 −6 後機率變成 0.953、0.269、0.007，只剩第一格超過 0.5
    source_quotes:
      - "放到時間定位也一樣：假設三格 cosine 分別為 0.9、0.5、0.1（基礎分數 9、5、1）"
      - "時三格機率全超過 0.5；把"
      - "調成 \\( -6 \\) 後，機率變成 0.953、0.269、0.007，只剩第一格超過 0.5"
    anchor_type: 部落格舉例
    comparison_target: 偏差為 0 時的同三格
    importance: 4
    status: normal

  - id: c7
    role: evaluation
    text: 選用判準：恰好一個答案（單標籤）用 softmax 配 cross-entropy，機率總和固定為 1、項目彼此競爭；每項獨立是或否（多標籤）用 sigmoid 配 BCE，機率不必加總為 1；要設門檻、加總或融合多個訊號，直接在 logit 空間做，門檻先換算成 log(τ/(1−τ))；偏差或整體平移只會影響 sigmoid
    source_quotes:
      - "恰好一個答案（單標籤）→ softmax 配 cross-entropy，機率總和固定為 1、項目彼此競爭。"
      - "每項獨立是或否（多標籤）→ sigmoid 配 BCE，機率不必加總為 1。"
      - "要設門檻、加總或融合多個訊號 → 直接在 logit 空間做，門檻先換算成"
      - "偏差或整體平移 → 只會影響 sigmoid，不影響 softmax。"
    anchor_type: 部落格判斷
    numeric_kind: non_comparative
    numeric_reason: 定義
    importance: 2
    status: normal

  - id: c8
    role: mechanism
    text: logit 公式 log(p/(1−p)) 就是從 sigmoid 反解出來的反函數：p/(1−p) 叫勝算，取對數就是對數勝算；例如分數 −1.10 對應機率 0.25（勝算 1 比 3），分數 2.2 對應機率 0.900（勝算 9 比 1）
    source_quotes:
      - "其實就是從 sigmoid 反解出來的反函數"
      - "叫勝算（odds，發生機會對不發生機會之比），取對數就是對數勝算（log-odds）"
      - "−1.10 | 0.25 | 0.333（1 比 3） | −1.10"
      - "2.2 | 0.900 | 9（9 比 1） | 2.20"
    anchor_type: 數學推導
    numeric_kind: non_comparative
    numeric_reason: 示範題
    importance: 4
    status: normal

  - id: c9
    role: mechanism
    text: 模型輸出之所以表現得像對數勝算，是因為先規定用 sigmoid 轉機率、配 BCE 訓練，逼著模型照這個尺度輸出（一般知識）
    source_quotes:
      - "模型輸出之所以表現得像對數勝算，是因為我們先規定用 sigmoid 轉機率、配 BCE 訓練，逼著模型照這個尺度輸出"
      - "機器學習把它放寬成還沒轉成機率的原始分數（一般知識）"
    anchor_type: 背景說明
    importance: 5
    status: normal

  - id: c10
    role: mechanism
    text: softmax 的每項分數等於對數機率加上一個共同常數：拿分數 9.00、7.61、7.03 驗證，機率約 0.72、0.18、0.10，每項分數減對數機率都約等於 9.33，這正是 softmax 對平移不變的根本原因
    source_quotes:
      - "softmax 的輸出關係不同：\\( s_i = \\log p_i + c \\)"
      - "拿前述假設分數 \\( (9.00, 7.61, 7.03) \\) 驗證，機率約 \\( (0.72, 0.18, 0.10) \\)"
      - "每項的分數減對數機率都約等於 9.33，這正是 softmax 對平移不變的根本原因。"
    anchor_type: 數學推導
    numeric_kind: non_comparative
    numeric_reason: 示範題
    importance: 5
    status: normal

  - id: c11
    role: evidence
    text: VideoJev 的打分頭公式裡有一個單一可學習偏差，它只對時間定位的 sigmoid 有作用，對選擇題的 softmax 會直接約掉
    source_quotes:
      - "再加上單一可學習偏差"
      - "只對時間定位的 sigmoid 有作用，對選擇題的 softmax 會直接約掉"
    anchor_type: 數學推導
    importance: 3
    status: normal
```
