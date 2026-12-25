---
id: activesaddler-curriculum-overview-results
title: 選題本身就是外殼優化的一個維度：只換課程，GAIA2 與 TB2 多 4.4、7.5 pp
type_hint: 發現
context_type: bound_to_source
sources:
  - article: active-saddler
    article_title: "ActiveSaddler 是什麼？Agent Harness 優化該先修哪道題：用 Bandit 課程學習動態選題"
    url: https://datasciocean.com/paper-intro/active-saddler/
    sections:
      - 兩個切開來看的模組：怎麼改外殼、拿哪些題目改
      - 固定排程在有限預算下的兩種浪費
      - 為什麼不能直接搬傳統的自動課程學習
      - 和 AutoSaddler 的分工
      - 一輪迴圈的六個步驟
      - 實驗設定：兩個性格迥異的基準
      - 主成績
      - 再跑一次還成立嗎
      - 換一個優化器還有效嗎
      - 限制與還沒回答的問題
      - 本文額外指出的盲點
      - 結論
    first_appearance: true
parent: null
related:
  - activesaddler-failure-pattern-arms
  - activesaddler-llm-arm-scoring
  - activesaddler-explore-pull-draw
  - activesaddler-cost-per-patch-vs-accuracy
  - harness2-two-level-recursion
  - harness-tuning-controlled-experiment
  - skillopt-batch-evidence-minibatch
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 外殼一演化，題目的價值就跟著變；ActiveSaddler 只換掉選題，就在同一個優化器、同一份 rollout 預算下，比固定隨機順序多拿 4.4 pp（GAIA2）與 7.5 pp（TB2），選題本身就是一個優化維度
    source_quotes:
      - "選題本身就是一個優化維度。外殼一演化，題目的價值就跟著變；固定順序（包括事先量好難度的先易後難課程）幾乎贏不了隨機順序，ActiveSaddler 只換掉選題，就在同一個優化器、同一份預算下多拿 4.4 pp（GAIA2）與 7.5 pp（TB2）。"
    anchor_type: 實驗結果
    comparison_target: 同一個 AutoSaddler 優化器、同一份 rollout 預算下的固定隨機順序（GAIA2 55.4%、TB2 72.5%）
    qualifiers:
      - text: TB2 測試集只有 40 題，每一題佔 2.5 pp；結論的可信度主要應建立在 300 題、分布外切分的 GAIA2 上
        source_quote: "TB2 的測試集只有 40 題，每一題就佔 2.5 pp，GEPA 與 Meta-Harness 的標準差更高達 5.2。GAIA2 有 300 題且是 OOD 切分，結論的可信度主要應該建立在 GAIA2 上。"
    importance: 1
    status: normal

  - id: c2
    role: context
    text: 論文把離線的外殼（Prompt、工具介面與控制邏輯）優化拆成兩個正交模組：外殼優化器決定拿到執行紀錄後怎麼更新外殼，課程策略決定每一輪該跑哪一批訓練題；論文把優化器與它的候選評估流程固定住，只研究課程策略
    source_quotes:
      - "論文先把離線外殼優化拆成兩個正交的模組。外殼優化器"
      - "決定拿到執行紀錄後怎麼更新外殼；課程策略"
      - "決定每一輪該跑哪一批訓練題"
      - "（可以包含 Prompt、工具介面與控制邏輯）"
      - "與它的候選評估流程固定住，只研究"
    anchor_type: 原作者解讀
    importance: 2
    status: normal

  - id: c3
    role: context
    text: ActiveSaddler 完全不動底層的外殼優化器 AutoSaddler（負責診斷失敗、產生候選補丁、驗收並合成下一版外殼），只在最外層換掉課程策略，加了三個課程零件：失敗模式抽取器、臂優先排序器與探索控制器；因為只換最外層，論文也把它套到 GEPA 上驗證
    source_quotes:
      - "AutoSaddler（2026 年 8 月發表，作者名單與本篇大幅重疊）是底層的外殼優化器"
      - "診斷失敗、產生候選補丁、在 mini-batch 與"
      - "ActiveSaddler 完全不動這個修殼引擎，只在最外層換掉課程策略"
      - "作者在 AutoSaddler 上加了三個課程零件：失敗模式抽取器（Failure-Pattern Extractor）、臂優先排序器（Arm Prioritizer）與探索控制器（Exploration Controller）"
      - "因為只換最外層，這套課程也能接到別的離線優化器上，論文就把它套到 GEPA 上做了驗證"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c4
    role: mechanism
    text: 每一輪先由探索控制器決定 DRAW（從還沒跑過的題池無放回抽題）或 PULL（排序器替每個已長出來的失敗模式臂打分、用 Softmax 抽一個目標臂，再從它的支援題目取批次）；跑完交給固定的優化器產出新外殼與失敗紀錄，再由抽取器把失敗正規化成臂；迴圈跑到 rollout 預算用完，依驗證集表現選出最終外殼，每輪最多跑 3 道題
    source_quotes:
      - "探索控制器決定本輪要探索未見題目（DRAW）還是修補已知臂（PULL）。"
      - "無放回抽題組成批次"
      - "替"
      - "裡每一個臂打分，用 Softmax 抽出一個目標臂"
      - "再從它的支援題目裡取出批次"
      - "交給固定的優化器"
      - "失敗模式抽取器把"
      - "抽象、正規化進模式註冊表"
      - "迴圈一直跑到 rollout 預算用完，最後依"
      - "表現選出最終外殼。所有方法每輪最多跑 3 道題（與 AutoSaddler 一致）。"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 規格上限
    importance: 2
    status: normal

  - id: c5
    role: mechanism
    text: 固定排程在有限預算下會漏財兩次：一是還沒修好就換題、已修好的卻還在佔預算（很多外殼缺陷要回頭再修一次）；二是看不見「回頭修已知失敗」與「去跑沒見過的題目找新弱點」之間的轉折，事前寫死的排程沒辦法隨之調整
    source_quotes:
      - "還沒修好就換題，已經修好的卻還在佔預算。很多外殼缺陷沒辦法一次補到位，需要回頭再修一次"
      - "看不見「修舊傷」與「探新雷」之間的轉折。"
      - "事前寫死的排程沒辦法隨著這個比例調整。"
      - "這兩種浪費在 rollout 預算有限時特別貴"
    anchor_type: 原作者解讀
    importance: 3
    status: normal

  - id: c6
    role: context
    text: 傳統的自動課程學習不能直接搬來用，兩者有兩個本質差異：一道訓練題在跑之前不會告訴你它暴露哪個弱點，同一題在不同階段可能爆出不同錯誤，同一個缺陷又可能出現在好幾道題裡；而且沒有可直接讀的數值進度訊號，題目重跑過關可能只是運氣好
    source_quotes:
      - "優化目標是隱式而且多對多的。"
      - "一道訓練題在實際跑之前，不會告訴你它暴露的是哪個弱點；外殼演化之後，同一道題可能在不同階段爆出完全不同的錯誤；同一個底層缺陷"
      - "又可能同時出現在好幾道題裡。"
      - "沒有可以直接讀的數值進度訊號。"
      - "某道題重跑過關，到底是弱點真的被根治、只是這次運氣好，還是根本沒下補丁？"
    anchor_type: 原作者解讀
    importance: 3
    status: normal

  - id: c7
    role: evidence
    text: 作者自建、花 5 次全量評估排出的「先易後難」課程，幾乎沒贏過隨機順序（GAIA2 上 55.9 與 55.7 對 55.4；TB2 上類別排序 70.8 甚至輸給隨機的 72.5）；ActiveSaddler 比這兩種先易後難課程，GAIA2 高 3.9 與 4.1 pp、TB2 高 9.2 與 6.7 pp
    source_quotes:
      - "比兩種先易後難課程，GAIA2 上高 3.9 與 4.1 pp，TB2 上高 9.2 與 6.7 pp。更有意思的是，花了 5 次全量評估建立的先易後難課程，幾乎沒贏過隨機順序（GAIA2 上 55.9 與 55.7 對 55.4；TB2 上類別排序 70.8 甚至輸給隨機的 72.5）。"
    anchor_type: 實驗結果
    comparison_target: AutoSaddler 固定隨機順序（GAIA2 55.4、TB2 72.5）；ActiveSaddler 的領先幅度則對比類別準確率排序與題目準確率排序兩種先易後難課程
    qualifiers:
      - text: TB2 測試集只有 40 題，每一題佔 2.5 pp
        source_quote: "TB2 的測試集只有 40 題，每一題就佔 2.5 pp"
    importance: 2
    status: normal

  - id: c8
    role: evaluation
    text: 先易後難課程幾乎贏不了隨機順序，直接支持論文的出發點：外殼一演化，事先量好的難度就過時了
    source_quotes:
      - "這直接支持了論文的出發點：外殼一演化，事先量好的難度就過時了。"
    anchor_type: 部落格判斷
    importance: 3
    status: normal

  - id: c9
    role: evidence
    text: 消融顯示三個零件都必要：拿掉臂優先排序器或探索控制器，幾乎就退回固定排程的水準；把失敗模式臂換成類別臂或單題臂，則依基準不同，可能還留一點增益，也可能比固定排程更差
    source_quotes:
      - "所以比較精確的說法是：三個零件都是必要的，拿掉排序器或探索控制器幾乎就退回固定排程；換掉臂的粒度則依基準不同，可能還留一點增益，也可能比固定排程更差。"
    anchor_type: 部落格考證
    importance: 3
    status: normal

  - id: c10
    role: evidence
    text: GAIA2 上第二次獨立優化，ActiveSaddler 平均達 61.6%；兩次都在每一個測試 Universe 上贏過所有固定順序基線，領先幅度第一次是 3.9 到 4.4 pp、第二次是 5.0 到 5.7 pp
    source_quotes:
      - "第二次的 ActiveSaddler 平均達到 61.6%，兩次都在每一個測試 Universe 上贏過所有固定順序的基線；領先固定順序基線的幅度，第一次是 3.9 到 4.4 pp，第二次是 5.0 到 5.7 pp。"
    anchor_type: 實驗結果
    comparison_target: 同一次優化中的固定順序基線（AutoSaddler 隨機順序、類別準確率排序、題目準確率排序）
    qualifiers:
      - text: 這個穩健性驗證只在 GAIA2 上做，TB2 沒有第二次
        source_quote: "這個穩健性驗證只在 GAIA2 上做，TB2 沒有第二次。"
    importance: 3
    status: normal

  - id: c11
    role: evidence
    text: 把同一套課程接到另一個優化器 GEPA 上，GAIA2 平均 Pass@1 從 54.2% 升到 57.2%（+3.0 pp），三個 Universe 都進步，標準差從 2.2 縮到 0.4，支持「訓練端的動態選題」可以獨立於優化器
    source_quotes:
      - "平均 Pass@1 從 54.2% 提升到 57.2%（+3.0 pp），三個 Universe 都有進步，而且標準差從 2.2 縮到 0.4。這支持「訓練端的動態選題」是一個可以獨立於優化器的改進維度。"
    anchor_type: 實驗結果
    comparison_target: 單獨使用 GEPA（GAIA2 平均 54.2%）
    qualifiers:
      - text: 這組實驗只在 GAIA2 上做
        source_quote: "不過這組實驗也只在 GAIA2 上做。"
    importance: 3
    status: normal

  - id: c12
    role: anchor
    text: TB2 測試集上 ActiveSaddler 的 80.0%，也高於 KRAFTON AI 與 Ludo Robotics 人工打造的 TB2 外殼 Terminus-KIRA 的 69.2%
    source_quotes:
      - "Terminus-KIRA（人工） | — | 69.2 ± 3.8"
      - "ActiveSaddler | 59.8 ± 1.0 | 80.0 ± 2.5"
      - "Terminus-KIRA，KRAFTON AI 與 Ludo Robotics 人工打造的 TB2 外殼。"
    anchor_type: 實驗結果
    comparison_target: 人工打造的 TB2 外殼 Terminus-KIRA（69.2%）
    qualifiers:
      - text: TB2 測試集只有 40 題，每一題佔 2.5 pp
        source_quote: "TB2 的測試集只有 40 題，每一題就佔 2.5 pp"
    importance: 4
    status: normal

  - id: c13
    role: context
    text: 實驗在兩個基準上進行：GAIA2（模擬手機環境的通用助理，測試集 300 題來自完全沒看過的 Universe，屬分布外評估）與 Terminal-Bench 2.0（89 個真實命令列任務，只能隨機切，測試集 40 題）；任務 Agent 與優化器都用 gpt-5.5，測試回報三次執行的 Pass@1 平均
    source_quotes:
      - "GAIA2：在模擬手機環境裡評估通用助理能力"
      - "Terminal-Bench 2.0（TB2）：89 個真實的命令列任務"
      - "GAIA2 的測試集來自完全沒看過的 Universe，屬於分布外（OOD）評估；TB2 只有 89 題、橫跨異質領域，找不到自然的切分軸，只能隨機切。"
      - "Universe 21、22、27，共 300 題"
      - "TB2 | 隨機切分 | 30 題 | 19 題 | 40 題 | 490"
      - "任務 Agent 與優化器都用 gpt-5.5"
      - "每個優化好的外殼在測試集上跑三次，回報 Pass@1 的平均與標準差。"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 3
    status: normal

  - id: c14
    role: evaluation
    text: 論文自己承認實驗全在基準環境，沒有獨立的安全機制，也沒有偵測 reward hacking 與 specification gaming 的機制；它的上線建議中最關鍵的一句是：ActiveSaddler 自動接受或晉升一個更新，本身不構成上線核准
    source_quotes:
      - "實驗全在基準環境"
      - "沒有獨立的安全機制：沒有評估 Agent 濫用等不安全部署情境，也沒有偵測 reward hacking 與 specification gaming（把分數做上去卻沒滿足任務真正意圖）的機制。"
      - "最關鍵的一句是：ActiveSaddler 自動接受或晉升一個更新，本身不構成上線核准。"
    anchor_type: 原作者解讀
    importance: 3
    status: normal

  - id: c15
    role: evaluation
    text: 讀數字時要保留一點保守：三個課程零件都仰賴 gpt-5.5（xhigh）的推理，換成輕量或開源模型會不會崩壞論文沒有實驗；程式碼也尚未公開
    source_quotes:
      - "重度依賴頂規模型。三個課程零件都靠 gpt-5.5（xhigh）的推理能力。換成輕量或開源模型時，四軸評分與 PULL／DRAW 判斷會不會崩壞，論文沒有任何實驗。"
      - "但程式碼標示為「之後會公開」"
    anchor_type: 部落格判斷
    numeric_kind: non_comparative
    numeric_reason: 名稱
    importance: 4
    status: normal
```

## 名詞補充（通用知識，非 blog 內容）

- rollout：讓 Agent 實際把一道任務從頭跑完一次；rollout 預算即允許的任務執行總次數。
