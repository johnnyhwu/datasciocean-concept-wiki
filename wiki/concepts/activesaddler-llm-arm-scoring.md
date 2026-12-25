---
id: activesaddler-llm-arm-scoring
title: 只看「上一輪過了沒」分不出真修好與運氣好：讓 LLM 讀證據替弱點四軸評分
type_hint: 方法
context_type: evidence_from_single_source
sources:
  - article: active-saddler
    article_title: "ActiveSaddler 是什麼？Agent Harness 優化該先修哪道題：用 Bandit 課程學習動態選題"
    url: https://datasciocean.com/paper-intro/active-saddler/
    sections:
      - 為什麼不看「上一輪過了沒」就好
      - 四軸評分與 Softmax 抽樣
      - Prompt 裡的幾條關鍵規則
      - 兩個對照案例：P3 修好就降，P8 沒修就留
      - 放大到整個臂池：機率怎麼流動
      - 主成績
      - 換成不用 LLM 的課程行不行
      - 結論
    first_appearance: true
parent: null
related:
  - activesaddler-curriculum-overview-results
  - activesaddler-failure-pattern-arms
  - activesaddler-explore-pull-draw
  - activesaddler-cost-per-patch-vs-accuracy
  - adaptive-data-reuse-winners-curse
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 只看殘餘失敗率決定優先度，會把「沒下補丁的隨機過關」與「修好了卻因驗證集退化被回滾」都誤判成不用再修；ActiveSaddler 改讓 LLM 讀完整證據替每個失敗模式臂評分，分得出真修好與運氣好，再用低溫 Softmax 聚焦但不貪婪地分配修補預算
    source_quotes:
      - "最省事的做法是看殘餘失敗率：上一輪這個臂的題目過關了，就降低優先度。"
      - "只看數字，這兩種情況都會被誤判成「不用再修」。所以 ActiveSaddler 讓 LLM 讀完整的證據自己判斷。"
      - "LLM 四軸評分加上低溫 Softmax，分得出「真修好」與「運氣好」，而且聚焦但不貪婪"
    anchor_type: 原作者解讀
    importance: 1
    status: normal

  - id: c2
    role: context
    text: 這是 ActiveSaddler（套在外殼自動優化器外面的動態選題課程）的臂優先排序器：失敗模式臂把隱式、多對多的外殼弱點變成可追蹤的目標，探索控制器決定這輪要回頭修已知弱點（PULL）之後，排序器決定這次投資哪一個已知臂
    source_quotes:
      - "失敗模式臂把隱式、多對多的弱點變成可追蹤的目標"
      - "探索控制器決定 PULL 之後，臂優先排序器要決定這次投資哪一個已知臂。"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c3
    role: mechanism
    text: 看過關率會出錯的兩種情況：某個臂的題目重跑剛好過關，但根本沒下過針對它的補丁，弱點還在；某個補丁修好了 mini-batch，卻因為讓驗證集退化而被回滾，外殼裡其實沒有這個修復
    source_quotes:
      - "某個臂的題目重跑剛好過關，但根本沒下過針對它的補丁。這只是運氣好，弱點還在。"
      - "某個補丁修好了 mini-batch，卻因為讓"
      - "退化而被回滾。題目看起來修過，外殼裡其實沒有這個修復。"
    anchor_type: 原作者解讀
    importance: 2
    status: normal

  - id: c4
    role: mechanism
    text: 排序器是一個唯讀的分析 Session：先讀懂最新外殼改了什麼、調閱各臂的歷史，再替池裡每個臂在 0 到 1 之間評四個維度——嚴重度（在目前外殼下是否仍活躍）、可修復性（能不能靠外殼介入修好）、泛化廣度（修好後效益擴及多廣）、副作用風險（造成回歸的風險，越高越糟）
    source_quotes:
      - "排序器是一個唯讀的分析 Session。它先用 evo-dag show 與 git diff 讀懂最新外殼"
      - "再用 pattern history、pattern show 調閱各臂的歷史"
      - "[0, 1]"
      - "區間評出四個維度"
      - "嚴重度（Severity，"
      - "這個失敗模式在目前的外殼下是否仍然活躍。"
      - "可修復性（Fixability，"
      - "看起來能不能靠外殼介入修好。"
      - "泛化廣度（Breadth，"
      - "修好之後效益可能擴及多廣。"
      - "副作用風險（Side-effect Risk，"
      - "這次介入造成回歸的風險，越高越糟。"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 定義
    importance: 2
    status: normal

  - id: c5
    role: mechanism
    text: 四軸等權平均（風險取反向）得到學習進度分數；排序器不貪婪地挑最高分，而是以溫度 0.15 做 Softmax 隨機抽樣：溫度越低越集中在高分臂，但只要溫度不為零，低分臂始終保有被抽到的機會；分數只在 PULL 的輪次重新計算
    source_quotes:
      - "四個維度等權平均（風險取反向），得到這個臂的學習進度分數"
      - "排序器不是貪婪地（greedy）挑最高分，而是做 Softmax 隨機抽樣，溫度"
      - "溫度越低，抽樣越集中在高分臂；只要"
      - "不為零，低分臂就始終保有被抽到的機會。另外要注意，臂的分數只在 PULL 的輪次重新計算"
      - "= 0.15"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 定義
    importance: 2
    status: normal

  - id: c6
    role: anchor
    text: 用說明用的數值算一次：臂 X 分數 0.80、臂 Y 分數 0.35，分數差 0.45 在溫度 0.15 下被放大成約 20 倍的機率比，臂 X 約 95.3%、臂 Y 約 4.7%；絕大多數預算投向臂 X，臂 Y 仍保有將近 5% 的機會被抽回來複檢，即論文所說的「聚焦但不貪婪」
    source_quotes:
      - "= 0.80"
      - "= 0.35"
      - "95.3"
      - "4.7"
      - "分數差 0.45 在"
      - "= 0.15"
      - "下被放大成約 20 倍的機率比，絕大多數預算會投向臂 X，但臂 Y 仍保有將近 5% 的機會被抽回來複檢。這就是論文所說的「聚焦但不貪婪」（focused but non-greedy）。"
    anchor_type: 數學推導
    comparison_target: 臂 Y（分數 0.35）的抽樣機率
    qualifiers:
      - text: 這組各軸數值純屬說明用，論文沒有公布任何臂的分項分數
        source_quote: "以下各軸數值純屬說明用，論文沒有公布任何臂的分項分數"
    importance: 3
    status: normal

  - id: c7
    role: mechanism
    text: 評分 Prompt 的關鍵規則：不准把已過關的臂硬壓成零分，保留 Softmax 的低機率尾巴，讓修好的臂偶爾被抽回來檢查有沒有被後續補丁改壞；沒評分的臂視為最低優先；被回滾的修復不算修好，只有題目真的解決、或不可能在不傷驗證集的前提下修好，分數才該低
    source_quotes:
      - "不准把已過關的臂硬壓成 0 分。這保留了 Softmax 的低機率尾巴，讓修好的臂偶爾還會被抽回來檢查有沒有被後續補丁改壞。"
      - "沒評分的臂視為低優先（0.0 分）。"
      - "被回滾的修復不算修好。"
      - "只有題目真的解決了，或是不可能在不傷驗證集的前提下修好，分數才應該低。"
    anchor_type: 設計參數
    importance: 3
    status: normal

  - id: c8
    role: qualifier
    text: 論文自己沒對齊的地方：評分 Prompt 提到抽樣器有「最低機率下限」會重新檢查低分臂，但正文的 Softmax 公式與演算法都沒有任何下限機制，低分臂的機會完全來自 Softmax 本身的尾巴，重現時得自己決定要不要加
    source_quotes:
      - "評分 Prompt 提到抽樣器有「最低機率下限」（minimum-probability floor）會重新檢查低分臂，但正文的 Softmax 公式與演算法裡都沒有任何下限機制。依公式來看，低分臂的機會完全來自 Softmax 本身的尾巴。重現時得自己決定要不要加。"
    anchor_type: 部落格考證
    importance: 4
    status: normal

  - id: c9
    role: evidence
    text: GAIA2 的 P3（正面回覆信件格式未正規化）第一次被抽中就產生被接受的補丁，優先度隨即驟降；之後一次複檢發現所有支援題目都通過、不需要新補丁，等於多一筆「真的修好了」的證據，優先度就一直留在低檔，預算轉去其他弱點
    source_quotes:
      - "P3 就是前面 tnxtee 的那個臂（正面回覆信件格式未正規化）"
      - "第一次被抽中就產生了被接受的補丁，優先度隨即驟降；之後一次複檢發現所有支援題目都通過，不需要新補丁，等於多了一筆「真的修好了」的證據，優先度就一直留在低檔，預算轉去其他弱點。"
    anchor_type: 實驗結果
    importance: 3
    status: normal

  - id: c10
    role: evidence
    text: GAIA2 的 P8（跨 App 彙整前來源列舉不完整）前三次被抽中時題目重跑都剛好過關、沒有產生補丁，排序器卻看懂這種暫時的成功證據力很弱（執行本來就隨機、也沒有補丁直接處理它），持續給它高優先度；之後同一模式出現在更多題目上，P8 再次被選中，補丁被接受，把最佳驗證集準確率從 61.5% 推升到 63.1%
    source_quotes:
      - "P8 前三次被抽中時，相關題目重跑都剛好過關，所以沒有產生補丁。但排序器看懂了這種暫時的成功證據力很弱：Agent 執行本來就有隨機性，而且到目前為止根本沒有任何補丁直接處理這個失敗模式。所以它持續給 P8 相當高的優先度。接著，同一個失敗模式出現在更多題目上"
      - "P8 最終再次被選中，產生的補丁被接受，把最佳驗證集準確率從 61.5% 推升到 63.1%。"
    anchor_type: 實驗結果
    comparison_target: 這個補丁被接受之前的最佳驗證集準確率（61.5%）
    figures:
    - file: figures/active-saddler/fig10-p8-recurring.png
      article: active-saddler
      src: fig10-p8-recurring.png
      caption: 圖 6｜反覆出現的弱點案例：GAIA2 的 P8 臂，叉號代表新加入這個模式的題目。（原始論文 Figure 10）
      sha256: a9811aee9290d441dc8572aa7904ce8fd5fee7e49268047890241698f9ec2da3
    importance: 2
    status: normal

  - id: c11
    role: evidence
    text: 放大到整個臂池：GAIA2 到第 51 輪時的 35 個臂中，24 個「已解決」臂佔數量 68.6%，卻只拿到 26.2% 的抽樣機率（均勻份額的 0.38 倍）；11 個「未解決」臂佔 31.4%，拿到 73.8%（2.35 倍），預算確實往還沒修好的弱點集中
    source_quotes:
      - "到第 51 輪時，35 個臂可以分成兩群"
      - "已解決 | 24（68.6%） | 68.6% | 26.2% | 0.38 倍"
      - "未解決 | 11（31.4%） | 31.4% | 73.8% | 2.35 倍"
      - "已解決的臂佔了三分之二以上的數量，卻只拿到約四分之一的機率，預算確實往還沒修好的弱點集中。"
      - "24 個臂的支援題目在綁上這個臂之後都重新評估過、而且最近一次都成功（以下稱「已解決」）；其餘 11 個臂至少還有一道支援題目之後沒有成功過（「未解決」）"
    anchor_type: 實驗結果
    comparison_target: 均勻分配時各臂群依臂數應得的份額（已解決 68.6%、未解決 31.4%）
    importance: 3
    status: normal

  - id: c12
    role: evidence
    text: 反方向也成立：既有臂 P8、P10 在新題目上又被觀察到、支援集擴大時，P8 的抽樣機率平均上升 4.8 pp，P10 上升 9.4 pp；34 次 PULL 一共抽到 35 個臂裡的 19 個，被抽中臂的優先度排名中位數是第三名，最遠抽到過第 20 名
    source_quotes:
      - "當既有臂 P8、P10 在新題目上又被觀察到、支援集擴大時，P8 的抽樣機率平均上升 4.8 pp，P10 則上升 9.4 pp。"
      - "34 次 PULL 一共抽到了 35 個臂裡的 19 個。被抽中的臂優先度排名中位數是第三名"
      - "但最遠也抽到過第 20 名。"
    anchor_type: 實驗結果
    comparison_target: 支援集擴大之前該臂的抽樣機率
    importance: 4
    status: normal

  - id: c13
    role: evidence
    text: 訓練中觀察到失敗的題目，最終被優化後外殼轉為成功的比例：ActiveSaddler 在 GAIA2 為 50.0%、TB2 為 75.0%；拿掉臂優先排序器（失敗模式臂改均勻抽）為 30.0% 與 36.4%；固定順序的 AutoSaddler 為 21.7% 與 33.3%
    source_quotes:
      - "訓練中觀察到失敗的題目，最終被優化後外殼轉為成功的比例"
      - "ActiveSaddler | 50.0% | 75.0%"
      - "拿掉臂優先排序器 | 30.0% | 36.4%"
      - "AutoSaddler（固定順序） | 21.7% | 33.3%"
      - "拿掉臂優先排序器的版本介於中間，表示「有失敗模式臂但均勻抽」已經比固定順序好"
    anchor_type: 實驗結果
    comparison_target: 拿掉臂優先排序器的版本與固定順序的 AutoSaddler
    figures:
    - file: figures/active-saddler/fig3-adaptive-arm-scoring.png
      article: active-saddler
      src: fig3-adaptive-arm-scoring.png
      caption: 圖 7｜自適應評分的效果：(a) GAIA2 上 PULL 機率質量的演變；(b) 訓練中觀察到的失敗被轉為成功的比例。（原始論文 Figure 3）
      sha256: 0cde5c19d4947f87a2ee0c1b25894e0e4888f2db5f1b59939e2a19b740b4d040
    importance: 2
    status: normal

  - id: c14
    role: evidence
    text: 測試集消融：拿掉臂優先排序器（每個臂給一樣的分數、其他流程不變，在 Softmax 下等於均勻抽），GAIA2 掉 4.5 pp、TB2 掉 7.5 pp，幾乎打回 AutoSaddler 的水準
    source_quotes:
      - "拿掉臂優先排序器（每個臂給一樣的分數，其他流程不變，在 Softmax 下等於均勻抽）：GAIA2 掉 4.5 pp、TB2 掉 7.5 pp，幾乎打回 AutoSaddler 的水準。"
    anchor_type: 實驗結果
    comparison_target: 完整 ActiveSaddler（GAIA2 59.8、TB2 80.0 的測試 Pass@1）
    qualifiers:
      - text: TB2 測試集只有 40 題，每一題佔 2.5 pp
        source_quote: "TB2 的測試集只有 40 題，每一題就佔 2.5 pp"
    importance: 2
    status: normal

  - id: c15
    role: evidence
    text: 改用非 LLM 的 EMA 評分（用指數移動平均追蹤每個臂的殘餘失敗率）取代排序器，GAIA2 平均 56.7%，比完全拿掉排序器好 1.4 pp，但仍落後完整版 3.1 pp
    source_quotes:
      - "EMA 評分：取代臂優先排序器，用指數移動平均追蹤每個臂的殘餘失敗率"
      - "ActiveSaddler + EMA 評分 | 57.9 ± 2.5 | 53.0 ± 3.4 | 60.1 ± 0.7 | 56.7 ± 1.5"
      - "EMA 評分比完全拿掉排序器好 1.4 pp，但仍落後完整版 3.1 pp"
    anchor_type: 實驗結果
    comparison_target: 拿掉臂優先排序器（55.3%）與完整 ActiveSaddler（59.8%）
    qualifiers:
      - text: 這組非 LLM 替代品只在 GAIA2 上測
        source_quote: "論文在 GAIA2 上測了兩種非 LLM 的替代品"
    importance: 3
    status: normal

  - id: c16
    role: evaluation
    text: EMA 落後的合理解讀與 P8 案例同一個道理：EMA 只看「過了沒」，分不出「沒下補丁的隨機過關」與「真的修好」
    source_quotes:
      - "合理的解讀和前面 P8 的案例是同一個道理：EMA 只看「過了沒」，分不出「沒下補丁的隨機過關」與「真的修好」"
    anchor_type: 部落格推論
    importance: 3
    status: normal
```
