---
id: activesaddler-explore-pull-draw
title: 修舊傷還是探新雷，要看還剩多少未解決弱點，而不是固定每幾輪探索一次
type_hint: 方法
context_type: evidence_from_single_source
sources:
  - article: active-saddler
    article_title: "ActiveSaddler 是什麼？Agent Harness 優化該先修哪道題：用 Bandit 課程學習動態選題"
    url: https://datasciocean.com/paper-intro/active-saddler/
    sections:
      - 固定排程在有限預算下的兩種浪費
      - 和 AutoSaddler 的分工
      - 一輪迴圈的六個步驟
      - 修舊傷還是探新雷
      - 退化再發現：從沒失敗過的題目也要回頭看
      - 主成績
      - 換成不用 LLM 的課程行不行
      - 用失敗模式註冊表取代單純的通過率
    first_appearance: true
parent: null
related:
  - activesaddler-curriculum-overview-results
  - activesaddler-failure-pattern-arms
  - activesaddler-llm-arm-scoring
  - activesaddler-cost-per-patch-vs-accuracy
  - skillopt-epoch-level-control
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 探索控制器依未解決弱點的多寡切換修補與探索：弱點多時傾向回頭修（PULL）、弱點少時傾向探新題（DRAW）；做 PULL 決策時臂池裡的未解決臂數，是做 DRAW 決策時的 2.0 倍（GAIA2）與 6.9 倍（TB2），固定每 5 輪探索一次的排程則為 0.8 與 1.3 倍，幾乎與還剩多少弱點無關
    source_quotes:
      - "ActiveSaddler 則是在弱點多時傾向修、弱點少時傾向探。"
      - "ActiveSaddler | GAIA2 | 1.62 | 0.81 | 2.0 倍"
      - "ActiveSaddler | TB2 | 0.76 | 0.11 | 6.9 倍"
      - "固定每 5 輪探索一次 | GAIA2 | 0.21 | 0.25 | 0.8 倍"
      - "固定每 5 輪探索一次 | TB2 | 1.14 | 0.86 | 1.3 倍"
      - "固定排程的比值接近 1，表示它的 PULL 和 DRAW 跟還剩多少弱點幾乎無關"
    anchor_type: 實驗結果
    comparison_target: 同方法做 DRAW 決策時的未解決臂數；並對比固定每 5 輪探索一次的排程
    importance: 1
    status: normal

  - id: c2
    role: context
    text: 這是 ActiveSaddler（套在外殼自動優化器外、只換掉選題的課程）每輪最上游的決策：手上還有多個明確、可修的弱點時，回頭重訪已知失敗最划算；已知失敗大多解決、或反覆嘗試都沒進展時，就該去跑沒見過的題目找新弱點，事前寫死的排程沒辦法隨著這個比例調整
    source_quotes:
      - "ActiveSaddler 完全不動這個修殼引擎，只在最外層換掉課程策略"
      - "每輪最上游的決策是 PULL 還是 DRAW。"
      - "手上還有多個明確、可修的弱點時，回頭重訪已知失敗（exploitation）最划算；當已知失敗大多解決，或反覆嘗試都沒進展，就該去跑沒見過的題目找新弱點（exploration）。事前寫死的排程沒辦法隨著這個比例調整。"
    anchor_type: 原作者解讀
    importance: 2
    status: normal

  - id: c3
    role: context
    text: DRAW 是從還沒跑過的訓練題池無放回抽題，抽到的題目移出題池；PULL 是由臂優先排序器替每個已長出來的失敗模式臂（從失敗紀錄抽象出的弱點）打分、抽出一個目標臂，再從它的支援題目取批次
    source_quotes:
      - "若選 DRAW，從"
      - "無放回抽題組成批次"
      - "並把抽到的題目移出"
      - "若選 PULL，臂優先排序器讀取"
      - "裡每一個臂打分，用 Softmax 抽出一個目標臂"
      - "再從它的支援題目裡取出批次"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c4
    role: mechanism
    text: 探索控制器是唯讀 Session，沿兩把尺綜合判斷：手上還有沒有明顯值得修、尚未解決的已知模式？目前對整個失敗面的掌握夠不夠？Prompt 刻意不給公式或門檻，不要只看臂數、未見題數或任何單一統計量機械式地決定，並提醒後期有強力修復可做時不要過度探索、前期失敗面還沒摸清時不要過度利用
    source_quotes:
      - "探索控制器同樣是一個唯讀 Session"
      - "沿著兩把尺綜合判斷：(1) 手上還有沒有明顯值得修、尚未解決的已知模式？(2) 目前對整個失敗面的掌握夠不夠？"
      - "Prompt 刻意不給公式：「沒有固定的公式或門檻」，不要只看臂數、未見題數、Activity 或任何單一統計量機械式地決定；並提醒「後期有強力修復可做時不要過度探索，前期失敗面還沒摸清楚時不要過度利用」。"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c5
    role: mechanism
    text: 不是每輪都交給 LLM 決策：臂集合是空的而還有未見題目時強制 DRAW，未見題目用完而還有臂時強制 PULL，兩者都空就結束；第 1 輪的臂集合必然是空的，所以一定是 DRAW，作用等於初始播種
    source_quotes:
      - "不是每輪都真的交給 LLM 決策。"
      - "時強制 DRAW；未見題目用完而還有臂"
      - "時強制 PULL；兩者都空就結束迴圈。第 1 輪的臂集合必然是空的，所以一定是 DRAW，作用等於初始播種。"
      - "臂集合是空的而還有未見題目"
    anchor_type: 設計參數
    importance: 4
    status: normal

  - id: c6
    role: evidence
    text: GAIA2 的一段真實軌跡：第 2 輪池中只有 2 個臂且來自同一道題、失敗面幾乎沒摸清，選 DRAW；第 7 輪已累積 8 個臂、多個嚴重可修的弱點，選 PULL；第 24 輪先前的執行器修復已涵蓋大多數抽過的臂、臂池幾乎枯竭，轉 DRAW；第 30 輪剛冒出一個全新、嚴重、有完整軌跡的臂，選 PULL
    source_quotes:
      - "第 2 輪 | DRAW | 池中 2 個臂、剩 72 道未見題 | 兩個臂都來自同一道題，失敗面幾乎還沒摸清，探索價值最高"
      - "第 7 輪 | PULL | 8 個臂、剩 60 道 | 已累積多個嚴重、看起來可修、影響面廣的弱點，再 DRAW 只會延後已診斷清楚的修復"
      - "第 24 輪 | DRAW | 16 個臂、剩 45 道 | 先前驗證有效的執行器修復已涵蓋大多數抽過的臂，臂池幾乎枯竭，轉去找新題"
      - "第 30 輪 | PULL | 24 個臂、剩 33 道 | 剛冒出一個全新、嚴重、有完整軌跡的臂"
    anchor_type: 實驗結果
    numeric_kind: non_comparative
    numeric_reason: 計數
    figures:
    - file: figures/active-saddler/fig4-adaptive-exploration.png
      article: active-saddler
      src: fig4-adaptive-exploration.png
      caption: 圖 9｜探索控制器在 GAIA2 優化過程中的自適應決策。（原始論文 Figure 4）
      sha256: e7f360df8b8b231d289eda4d9a66b98d70da3aeed4e4b312c9003f063cfc44cc
    importance: 3
    status: normal

  - id: c7
    role: evidence
    text: GAIA2 前半段（臂還少的時候）DRAW 比例是 44%，後半段（臂池變大）自動降到 20%
    source_quotes:
      - "GAIA2 前半段（臂還少的時候）DRAW 比例是 44%，後半段（臂池變大）自動降到 20%。"
    anchor_type: 實驗結果
    comparison_target: 同一場 GAIA2 優化的前半段與後半段
    importance: 3
    status: normal

  - id: c8
    role: evidence
    text: 測試集消融：拿掉探索控制器、改成固定每 5 輪探索一次，GAIA2 掉 4.5 pp、TB2 掉 8.3 pp，回到固定排程的水準
    source_quotes:
      - "拿掉探索控制器（改成固定每 5 輪探索一次）：GAIA2 掉 4.5 pp、TB2 掉 8.3 pp，同樣回到固定排程的水準。"
    anchor_type: 實驗結果
    comparison_target: 完整 ActiveSaddler（GAIA2 59.8、TB2 80.0 的測試 Pass@1）
    qualifiers:
      - text: TB2 測試集只有 40 題，每一題佔 2.5 pp
        source_quote: "TB2 的測試集只有 40 題，每一題就佔 2.5 pp"
    importance: 2
    status: normal

  - id: c9
    role: evidence
    text: 改用不看優化狀態、只看累計執行次數與臂數的 UCB-AIR 計數規則（手上的臂數跟不上累積的執行量時就去探索新題）取代探索控制器，GAIA2 平均 55.6%，只比固定每 5 輪探索好 0.3 pp，落後完整版 4.2 pp
    source_quotes:
      - "手上的臂數跟不上累積的執行量時，就去探索新題。它只看次數與臂數，完全不看目前的優化狀態。"
      - "ActiveSaddler + UCB-AIR 控制器 | 57.9 ± 3.4 | 50.9 ± 1.5 | 58.8 ± 3.1 | 55.6 ± 1.4"
      - "UCB-AIR 只比「拿掉探索控制器（固定每 5 輪探索）」好 0.3 pp，落後完整版 4.2 pp"
    anchor_type: 實驗結果
    comparison_target: 拿掉探索控制器、固定每 5 輪探索一次（55.3%）與完整 ActiveSaddler（59.8%）
    qualifiers:
      - text: 這組非 LLM 替代品只在 GAIA2 上測
        source_quote: "論文在 GAIA2 上測了兩種非 LLM 的替代品"
    importance: 3
    status: normal

  - id: c10
    role: evaluation
    text: 計數規則落後的合理解讀是它只看數量，看不到臂的品質
    source_quotes:
      - "計數規則只看數量，看不到臂的品質。"
    anchor_type: 部落格推論
    importance: 4
    status: normal

  - id: c11
    role: mechanism
    text: 還有一種漏網之魚：第一次跑就過關、從來沒長出臂的題目，PULL 永遠抽不到，DRAW 又是無放回、跑過一次就不在池裡；之後若有補丁把它們改壞，系統就完全看不到
    source_quotes:
      - "第一次跑就過關、從來沒長出臂的題目。它們不在任何臂底下，PULL 永遠抽不到；DRAW 又是從未見題池無放回地抽，跑過一次就不在池裡了。如果之後某個補丁把它們改壞，系統就完全看不到。"
    anchor_type: 原作者解讀
    importance: 2
    status: normal

  - id: c12
    role: mechanism
    text: 退化再發現：當所有離線訓練題都探索過、且之後每個既有臂都至少被重訪過一次，這批「過去成功、但沒長出臂」的題目就重新具備進入 DRAW 的資格（相當於再跑一個 epoch），現在失敗的就照常交給失敗模式抽取器；不必每次改殼都全量重跑過去的成功題，論文把它定位為補強、而非取代底層優化器自身的回歸檢查
    source_quotes:
      - "ActiveSaddler 的做法是退化再發現（Regression Rediscovery），這條規則由探索控制器處理，只改變哪些題目有資格進入 DRAW 分支，不另外新增一種課程動作：當所有離線訓練題都探索過"
      - "而且之後每個既有臂都至少被重訪過一次，這批「過去成功、但沒有長出臂」的題目就重新具備被探索的資格，相當於傳統離線訓練裡對看過的資料再跑一個 epoch。如果其中某題現在失敗了，就照常交給失敗模式抽取器處理。這樣不需要每次改殼後都把所有過去的成功題全量重跑，也能把退化找回來。論文對這個機制的定位是「補強底層優化器自身的回歸與泛化檢查」，不是取代它們。"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c13
    role: evaluation
    text: 和「已修臂不壓成零分」的評分規則放在一起，可歸納出兩條互補的抽檢路徑：曾經失敗、後來修好的題目靠臂池的 Softmax 尾巴低頻複檢；從沒失敗過的題目靠退化再發現在 DRAW 階段重新抽檢
    source_quotes:
      - "可以歸納出兩條互補的抽檢路徑：曾經失敗、後來修好的題目，靠臂池裡的 Softmax 尾巴低頻複檢；從沒失敗過的題目，靠退化再發現在 DRAW 階段重新抽檢。"
    anchor_type: 部落格考證
    qualifiers:
      - text: 兩條路徑都是機率性的：Softmax 尾巴不保證每個修好的臂都會被抽回來，退化再發現要等所有題目探索完、每個臂都重訪過才觸發；論文沒有宣稱能全面覆蓋
        source_quote: "要注意這兩條路徑都是機率性的：Softmax 尾巴不保證每個修好的臂都會被抽回來，退化再發現也要等到所有題目探索完、每個臂都重訪過才會觸發。它們提高了發現沉默退化的機會，但論文並沒有宣稱能做到全面覆蓋。"
    importance: 3
    status: normal

  - id: c14
    role: evaluation
    text: 維護 Agent 評測集時可以直接借用兩個便宜的防退化動作：已修好的模式留在池裡做低頻抽檢，從沒失敗過的案例定期輪巡，就不必每次改動都全量重跑
    source_quotes:
      - "再搭配兩個便宜的防退化動作：已修好的模式留在池裡做低頻抽檢，從沒失敗過的案例定期輪巡，就不必每次改動都全量重跑。"
    anchor_type: 部落格判斷
    importance: 3
    status: normal
```
