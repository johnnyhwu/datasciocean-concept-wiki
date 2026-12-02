---
id: skillzip-results-compression-vs-fidelity
title: SkillZip 平均壓掉 31.2%、不跑任何任務、比 SkillReducer 快 3.5 倍，但九個設定裡有四個退步
type_hint: 發現
context_type: bound_to_source
sources:
  - article: skillzip
    article_title: "AI Agent 的技能檔案越演化越肥？拆解 SkillZip 不跑任務也能瘦身的做法"
    url: https://datasciocean.com/paper-intro/skillzip/
    sections:
      - 前言
      - 兩種「長」不是同一種問題
      - RQ1：Skill 在自我演化中膨脹多少
      - RQ2：SkillZip 能不能保住保真度（最重要的結果表格）
      - RQ3：壓縮成本，整篇論文最紮實的優勢
      - 結論
    first_appearance: true
parent: null
related:
  - skillzip-typed-contract-coverage-constraint
  - skillzip-zip-on-write-prevent-redundancy
  - relevance-vs-redundancy-compression
  - clm-results-tight-budget-not-across-the-board
  - skillstate-results-cost-vs-accuracy
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: SkillZip 平均壓縮率 31.2%、整體準確率持平甚至略升、壓縮速度比 SkillReducer 快 3.5 倍，且不用任何 task rollout；但九個測試設定裡有四個其實是退步的，最差的案例（Kimi-K2.6 在 BFCL-V4）從 0.772 掉到 0.747，相對跌幅約 3.2%
    source_quotes:
      - "實測數字相當紮實：平均壓縮率 31.2%、整體準確率持平甚至略升、壓縮速度比對手快 3.5 倍、且不用任何 task rollout。"
      - "九個測試設定裡有四個其實是退步的，最差的案例掉了 3.2%，論文沒有進一步分析"
      - "最差的案例是 Kimi-K2.6 在 BFCL-V4 上，從 0.772 掉到 0.747，掉了 0.025（絕對值），相對跌幅約 3.2%"
    anchor_type: 實驗結果
    comparison_target: 壓縮率與速度比 SkillReducer；準確率比未壓縮的 evolved skill
    qualifiers:
      - text: 跟 SkillReducer 的比較某種程度上是不同賽道，兩者設計目標鎖定的冗餘類型本來就不同
        source_quote: "跟 SkillReducer 的比較某種程度上是不同賽道的比較，因為兩者設計目標鎖定的冗餘類型本來就不同"
    importance: 1
    status: normal

  - id: c2
    role: context
    text: SkillZip 幫自我演化 agent 越長越大的 skill 檔案瘦身，瘦身過程完全不用跑任何一次任務去驗證「壓縮完好不好用」，論文稱這個特性為 evaluation-free
    source_quotes:
      - "自我演化（self-evolving）的 AI agent 有一個共通的副作用：用來記錄行為準則的 skill 檔案，會隨著使用不斷被追加內容、越滾越大"
      - "做的事情就是幫這份檔案瘦身，而且瘦身過程完全不用跑任何一次任務去驗證「壓縮完好不好用」，論文自己稱這個特性為 evaluation-free。"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c3
    role: context
    text: 主要比較是 3 個模型（Qwen-3.7-Max、Qwen-3.6-Plus、Kimi-K2.6）乘上 3 個 benchmark（BFCL-V4、LiveMath、SpreadsheetBench），共 9 個設定；對手 SkillReducer 用 delta debugging 去蕪存菁、搭配任務驗證
    source_quotes:
      - "論文的 Table I 比較了 3 個模型（Qwen-3.7-Max、Qwen-3.6-Plus、Kimi-K2.6）乘上 3 個 benchmark（BFCL-V4、LiveMath、SpreadsheetBench），共 9 個設定。"
      - "用 delta debugging 去蕪存菁，搭配任務驗證。"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 2
    status: normal

  - id: c4
    role: evidence
    text: 膨脹問題是真的：用 SkillOpt 自我演化跑到第 5 輪，skill 長度在 BFCL-V4、LiveMath、SpreadsheetBench 上分別膨脹到約 5.6 倍、3.1 倍、6.7 倍；另一個方法 Memento-Skills 也有同樣的膨脹問題
    source_quotes:
      - "用 [SkillOpt](../skillopt/) 跑到第 5 輪，skill 長度在 BFCL-V4、LiveMath、SpreadsheetBench 上分別膨脹到約 5.6 倍、3.1 倍、6.7 倍"
      - "整體來說，兩種既有的自我演化方法都有同樣的膨脹問題，不是 SkillOpt 特有的現象。"
    anchor_type: 實驗結果
    comparison_target: 自我演化開始前的初始 skill 長度
    qualifiers:
      - text: 論文正文只針對 SkillOpt 給出具體倍數，Memento-Skills 只有圖上的曲線
        source_quote: "圖裡另外畫了 Memento-Skills 這個方法的膨脹曲線做對比，但論文正文只針對 SkillOpt 給出具體倍數。"
    figures:
      - file: figures/skillzip/figure4.png
        article: skillzip
        src: figure4.png
        caption: 圖4 — SkillOpt 與 Memento-Skills 兩種既有自我演化方法各自的 skill 膨脹趨勢對照。（來源：原始論文 Figure 4。）
        sha256: 05da1201c7342971ec7ee823939a4cdbe40e347c95db2c1db3758b4d839ec0f5
    importance: 3
    status: normal

  - id: c5
    role: evidence
    text: 壓縮率 SkillZip 為 27.1% 到 36.9%（平均 31.2%），SkillReducer 平均 9.2%；所需 task rollout SkillZip 是 0 次，SkillReducer 要 40 到 80 次
    source_quotes:
      - "SkillZip | 27.1%–36.9%（平均31.2%） | 0.577（未壓縮的evolved skill是0.570） | 0"
      - "SkillReducer（baseline） | 平均9.2% | 0.544 | 40–80次"
    anchor_type: 實驗結果
    comparison_target: SkillReducer
    qualifiers:
      - text: SkillReducer 設計來處理的是一般公開 skill 裡跟主題不相關的內容，SkillZip 壓縮率大幅領先，某種程度上可能只是兩者設計目標不同
        source_quote: "SkillReducer 設計來處理的是前面「兩種『長』不是同一種問題」那一節講的第一種冗餘情境（跟主題不相關的內容），SkillZip 壓縮率大幅贏過 SkillReducer，某種程度上可能只是因為兩者設計目標不同"
    importance: 2
    status: normal

  - id: c6
    role: evidence
    text: 九個設定的宏平均分數，SkillZip 壓縮後是 0.577，未壓縮的 evolved skill 是 0.570，SkillReducer 是 0.544；單看整體平均沒有下滑，甚至略高
    source_quotes:
      - "SkillZip | 27.1%–36.9%（平均31.2%） | 0.577（未壓縮的evolved skill是0.570） | 0"
      - "SkillReducer（baseline） | 平均9.2% | 0.544 | 40–80次"
      - "單看整體平均，SkillZip 壓縮率大幅贏過 SkillReducer，宏平均分數也沒有下滑，甚至比未壓縮版本略高一點。"
    anchor_type: 實驗結果
    comparison_target: 未壓縮的 evolved skill（0.570）與 SkillReducer（0.544）
    importance: 2
    status: normal

  - id: c7
    role: evidence
    text: 逐設定看，九個設定裡有四個壓縮後變差；最差的是 Kimi-K2.6 在 BFCL-V4，從 0.772 掉到 0.747，掉了 0.025（絕對值），相對跌幅約 3.2%，論文全篇沒有對這個個案做額外分析
    source_quotes:
      - "最差的案例是 Kimi-K2.6 在 BFCL-V4 上，從 0.772 掉到 0.747，掉了 0.025（絕對值），相對跌幅約 3.2%，論文全篇沒有對這個個案做任何額外分析。九個設定裡有四個其實是變差的"
    anchor_type: 實驗結果
    comparison_target: 同一設定下未壓縮的 evolved skill
    importance: 2
    status: normal

  - id: c8
    role: evaluation
    text: 論文行文說壓縮「沒有系統性下降」，但嚴格一點說，是「沒有一致地下降，但確實有退步的案例」
    source_quotes:
      - "這跟論文行文裡「沒有系統性下降」的正面敘述有落差。嚴格一點說，是「沒有一致地下降，但確實有退步的案例」。"
    anchor_type: 部落格判斷
    importance: 2
    status: normal

  - id: c9
    role: evaluation
    text: blog 從數據排列推論：跌的案例集中在 Qwen-3.7-Max，而它恰好是三個模型裡 evolved skill 表現最好的（0.869、0.474、0.525 三項都是最高），暗示壓縮對「原本 skill 品質已經很好」的情境風險可能較高；這不是論文明講的結論
    source_quotes:
      - "跌的三個案例全部發生在 Qwen-3.7-Max 這個模型身上，而 Qwen-3.7-Max 恰好是三個模型裡 evolved skill 表現最好的（0.869、0.474、0.525 三項都是最高）。這暗示壓縮對「原本 skill 品質已經很好」的情境，風險可能較高。這是從數據排列推論出的規律，不是論文明講的結論"
    anchor_type: 部落格推論
    importance: 4
    status: pending_author_confirmation

  - id: c10
    role: evaluation
    text: 比較對象的公平性有疑慮：論文自己在討論章節承認 SkillReducer 比較適合定位成一般公開 skill 的第一輪去冗與品質控管方法，兩者不完全是同一個賽道，壓縮率差距不完全是方法論優劣
    source_quotes:
      - "論文自己在討論章節承認 SkillReducer「is more naturally positioned as a first-pass debloating and quality-control method for general public skills」"
      - "baseline 沒有站在同一個賽道上，不完全是純方法論優劣的差距。"
    anchor_type: 部落格判斷
    importance: 2
    status: normal

  - id: c11
    role: evidence
    text: 壓縮開銷：SkillZip 平均耗時 286 秒、0 次 task rollout；SkillReducer 約 1000 秒、要 40 到 80 次 rollout（每次至少一次 agent call），加速約 3.5 倍
    source_quotes:
      - "SkillZip | 286秒 | 0"
      - "SkillReducer | 約1000秒 | 40–80次（每次至少一次agent call）"
      - "加速倍數約 3.5 倍。"
    anchor_type: 實驗結果
    comparison_target: SkillReducer
    importance: 2
    status: normal

  - id: c12
    role: evidence
    text: SkillReducer 直接呼叫壓縮模型的次數其實比 SkillZip 少（3 次對 4 到 8 次），但它額外要跑 40 到 80 次任務驗證的 rollout
    source_quotes:
      - "SkillReducer 用的直接壓縮模型呼叫次數其實比 SkillZip 少（3 次 vs SkillZip 的 4 到 8 次），但額外要跑 40 到 80 次任務驗證的 rollout"
    anchor_type: 實驗結果
    comparison_target: SkillZip
    importance: 3
    status: normal

  - id: c13
    role: evaluation
    text: 壓縮成本是整篇論文最紮實、最可驗證的優勢：「不用跑任何 task 就能壓縮」直接省下了 evaluation-guided compression 最貴的那部分成本，而額外的任務驗證 rollout 才是真正拖慢 SkillReducer 的主因
    source_quotes:
      - "rollout，這才是真正拖慢速度的主因。這組結果是整篇論文工程價值最直接、最可驗證的體現：「不用跑任何 task 就能壓縮」這件事，直接省下了 evaluation-guided compression 最貴的那部分成本。"
    anchor_type: 部落格判斷
    importance: 3
    status: normal
```

## 名詞補充（通用知識，非 blog 內容）

- rollout：讓 agent 實際把任務跑一次的完整執行過程。
- 宏平均（macro average）：先算每個設定各自的分數，再把各設定分數等權平均。
- delta debugging：反覆刪掉一部分輸入、檢查結果是否仍然成立，藉此找出真正必要部分的經典除錯方法。
