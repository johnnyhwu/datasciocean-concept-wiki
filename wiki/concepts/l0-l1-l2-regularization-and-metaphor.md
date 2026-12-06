---
id: l0-l1-l2-regularization-and-metaphor
title: L0 數非零參數、L1 把不重要的參數壓到 0、L2 讓參數一起縮小；借名詞不會繼承這些性質
type_hint: 可遷移原則
context_type: standalone_classic
sources:
- article: rrsi
  article_title: "會自我進化的 AI Agent，只是在背考題？Google RRSI 的護欄設計"
  url: https://datasciocean.com/paper-intro/rrsi/
  sections:
  - 前言
  - 為什麼叫「正則化」，以及為什麼不是傳統的正則化
  - 概念三：正則化，以及 L0、L1、L2 各自在做什麼
  first_appearance: true
parent: null
related:
  - rrsi-proposal-acceptance-guardrails
status: active
---

## 主張

```yaml
claims:
- id: c1
  role: thesis
  text: 正則化是在最佳化目標裡加一項複雜度懲罰；懲罰取 L0、L1、L2 範數，分別是限制非零參數的個數、把不重要的參數壓到剛好 0（Lasso）、讓所有參數一起縮小但很少變成 0（Ridge）。RRSI 借用這三個名字只是比喻，名詞不會帶來稀疏或收縮的性質
  source_quotes:
  - "正則化的做法是在最佳化目標裡多加一項複雜度懲罰"
  - "L0 範數 | L0 正則化 | 直接數「開了幾個旋鈕」，限制非零參數的個數"
  - "把不重要的參數壓到剛好 0，得到稀疏的模型"
  - "讓所有參數一起縮小，但很少變成剛好 0"
  - "論文把 A 稱為 L0 風格、G 稱為 L1 風格、F 稱為 L2 風格，這只是比喻，名詞不會帶來稀疏或收縮的性質"
  anchor_type: 背景說明
  numeric_kind: non_comparative
  numeric_reason: 定義
  importance: 1
  status: normal
- id: c2
  role: context
  text: 訓練資料只有有限筆、模型又太靈活時，會連資料裡的雜訊都背起來，訓練誤差很低、換一批資料就很差；正則化的目標函數是「訓練誤差（n 筆誤差的平均）＋ λ × 複雜度懲罰 R(θ)」，θ 是模型參數，λ 越大越偏好簡單的模型
  source_quotes:
  - "訓練資料只有有限的 \\( n \\) 筆，模型太靈活的話，會連資料裡的雜訊都背起來，訓練誤差很低，換一批資料就很差。"
  - "\\( \\frac{1}{n} \\) 乘上加總，就是對 \\( n \\) 筆誤差取平均，也就是訓練誤差。"
  - "\\( R(\\theta) \\)：複雜度懲罰，例如「旋鈕總共轉多大」。"
  - "\\( \\lambda \\)（大於等於 0）：懲罰強度，越大越偏好簡單的模型。"
  anchor_type: 背景說明
  importance: 2
  status: normal
- id: c3
  role: anchor
  text: 自編例子（λ = 0.1）：模型 A 訓練誤差 0.0、複雜度 10，總分 1.0；模型 B 訓練誤差 0.5、複雜度 3，總分 0.8；總分越低越好，所以選 B，A 雖然把訓練資料背得滿分，但太複雜被懲罰扣掉了
  source_quotes:
  - "自編數字例子：\\( \\lambda = 0.1 \\)。模型 A 的訓練誤差 0.0、複雜度 \\( R = 10 \\)，總分 \\( 0.0 + 0.1 \\times 10 = 1.0 \\)。模型 B 的訓練誤差 0.5、複雜度 \\( R = 3 \\)，總分 \\( 0.5 + 0.1 \\times 3 = 0.8 \\)。總分越低越好，所以選 B：A 雖然把訓練資料背得滿分，但太複雜，被懲罰扣掉了。"
  anchor_type: 部落格舉例
  comparison_target: 模型 A 對模型 B 的總分（自編例子）
  importance: 3
  status: normal
- id: c4
  role: mechanism
  text: 傳統正則化的兩個關鍵：懲罰的對象是模型本身的參數，作用的位置是最佳化的目標函數，也就是「限制假設空間」（所有可能模型的集合）
  source_quotes:
  - "注意兩個關鍵：懲罰的對象是「模型本身的參數 \\( \\theta \\)」，作用的位置是「最佳化的目標函數」。這就是「限制假設空間」，假設空間（hypothesis space）指所有可能的模型的集合。"
  anchor_type: 背景說明
  importance: 2
  status: normal
- id: c5
  role: mechanism
  text: 範數是量一個向量有多大的方法：L0 是不等於零的參數有幾個，L1 是每個參數的絕對值加總，L2 的平方是每個參數的平方加總；自編例子 θ = (3, 0, −1, 0)，L0 是 2、L1 是 4、L2 的平方是 10
  source_quotes:
  - "範數（norm）是「量一個向量有多大」的方法。"
  - "第一式是不等於零的參數有幾個，第二式是每個參數的絕對值加總，第三式是每個參數的平方加總。"
  - "自編例子：\\( \\theta = (3, 0, -1, 0) \\)。L0 是 2（兩個非零），L1 是 \\( 3 + 0 + 1 + 0 = 4 \\)，L2 的平方是 \\( 9 + 0 + 1 + 0 = 10 \\)。"
  anchor_type: 背景說明
  numeric_kind: non_comparative
  numeric_reason: 示範題
  importance: 3
  status: normal
- id: c6
  role: mechanism
  text: L0 正則化直接數「開了幾個旋鈕」，但「數個數」沒辦法用梯度下降，最佳化困難、實務少見；L1（Lasso）兼具選擇變數的效果；L2 的平方（Ridge）在 ML 裡最常見，weight decay 本質上就是它
  source_quotes:
  - "「數個數」沒辦法用梯度下降，最佳化困難，實務少見"
  - "兼具選擇變數的效果"
  - "在 ML 裡最常見，weight decay 本質上就是它"
  anchor_type: 背景說明
  importance: 3
  status: normal
- id: c7
  role: mechanism
  text: Lasso 會歸零、Ridge 不會，差在斜率：參數從 0.1 降到 0，L1 的懲罰少掉 0.1，L2 只少掉 0.01；|θ| 的斜率永遠是 1，一路把參數推到 0，θ² 的斜率是 2θ，越靠近 0 推力越小，到不了 0
  source_quotes:
  - "為什麼 Lasso 會歸零，Ridge 不會？看斜率。把一個參數從 0.1 降到 0，L1 的懲罰少掉 0.1，L2 的懲罰只少掉 0.1 的平方，也就是 0.01。"
  - "的斜率永遠是 1，所以一路把參數推到 0。\\( \\theta^2 \\) 的斜率是 \\( 2\\theta \\)，越靠近 0 推力越小，到不了 0。"
  anchor_type: 數學推導
  numeric_kind: non_comparative
  numeric_reason: 示範題
  importance: 2
  status: normal
- id: c8
  role: context
  text: RRSI 是 Google 讓 LLM 反覆修改 agent harness（模型以外的提示詞、控制流程、工具介面、記憶與 context 管理）的方法；它沒辦法做傳統正則化：harness 的候選空間是異質的（一個改 prompt、一個新增 subagent、一個改控制流程），放不進同一個參數向量，也就無法定義「參數有多大」，所以改成限制搜尋怎麼一步步走：不動假設空間，只管提案規則和接受規則
  source_quotes:
  - "讓一個 LLM 自動修改 agent 的 harness（模型以外的提示詞、控制流程、工具介面、記憶與 context 管理）"
  - "RRSI 沒辦法這樣做：harness 的候選空間是異質的，一個候選改 prompt，另一個新增 subagent，第三個改控制流程，這些東西放不進同一個參數向量，也就無法定義「參數有多大」。"
  - "所以 RRSI 改成限制搜尋「怎麼一步步走」：不動假設空間，只管提案規則和接受規則。"
  anchor_type: 原作者解讀
  importance: 2
  status: normal
- id: c9
  role: evaluation
  text: RRSI 的三個名字對應程度不一：L0 對應「一個候選最多綁幾個修改」的編輯預算，形式對得上，但它是硬性上限不是懲罰項；L1 對應把近期沒有正增益的元件列為刪除目標的結構剪枝，只有「稀疏化」的意圖相同，機制更接近神經網路壓縮裡的 pruning；L2 對應「多花的 token 要有分數增益來抵」的成本門檻，沒有平方、沒有收縮，對應最弱
  source_quotes:
  - "一個候選最多綁 \\( b_t \\) 個修改，形式上是個數上限 | 形式對得上，但它是硬性上限不是懲罰項，把「L0」拿掉資訊沒有損失"
  - "近期沒有正增益的元件，列為刪除目標 | 只有「稀疏化」的意圖相同，機制更接近神經網路壓縮裡的 pruning"
  - "多花的 token 要有分數增益來抵 | 是一個成本效益門檻，沒有平方、沒有收縮，對應最弱"
  anchor_type: 部落格判斷
  importance: 2
  status: normal
- id: c10
  role: evaluation
  text: 論文在 Appendix C 也承認這是功能上的類比，不是最佳化任何範數懲罰的目標函數；看到「L1 風格」時，只需要理解成「剪掉沒貢獻的東西」
  source_quotes:
  - "論文在 Appendix C 也承認這是功能上的類比，不是最佳化任何範數懲罰的目標函數。所以這些名詞不會讓 RRSI 繼承 L1 的稀疏性或 L2 的收縮性，看到「L1 風格」時，只需要理解成「剪掉沒貢獻的東西」。"
  anchor_type: 原作者解讀
  importance: 3
  status: normal
- id: c11
  role: evaluation
  text: 論文的圖 2 把成本規則標成 L1、結構剪枝標成 L0，與正文（編輯預算是 L0、結構剪枝是 L1、成本規則是 L2）不一致；blog 判斷是筆誤，論文沒有明說
  source_quotes:
  - "另外，圖 2 把 F 標成 L1、G 標成 L0，與正文（A 是 L0、G 是 L1、F 是 L2）不一致，我判斷是筆誤（推論，論文沒有明說）。"
  anchor_type: 部落格推論
  numeric_kind: non_comparative
  numeric_reason: 名稱
  importance: 4
  status: normal
  figures:
  - file: figures/rrsi/figure2.png
    article: rrsi
    src: figure2.png
    caption: 圖 2 — RRSI 總覽。左邊是提案端 A、B、C，右邊是篩選端 D、E、F、G，中間是把兩邊串起來的轉移規則。（來源：原始論文。）
    sha256: e4b219e977c97470184e1d3218aa32e2a3270f9a752b58b6ff3a33bdece10b7a
```

## 名詞補充（通用知識，非 blog 內容）

- 梯度下降（gradient descent）：沿著目標函數斜率的反方向一步步調整參數，以降低目標值的最佳化方法。
