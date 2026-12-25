---
id: activesaddler-cost-per-patch-vs-accuracy
title: 貴在調度、省在執行：每個補丁貴 45%–68%，達到同樣準確率卻花得更少
type_hint: 發現
context_type: bound_to_source
sources:
  - article: active-saddler
    article_title: "ActiveSaddler 是什麼？Agent Harness 優化該先修哪道題：用 Bandit 課程學習動態選題"
    url: https://datasciocean.com/paper-intro/active-saddler/
    sections:
      - 和 AutoSaddler 的分工
      - 一輪迴圈的六個步驟
      - 實驗設定：兩個性格迥異的基準
      - 每個補丁變貴了
      - 看「達到同樣準確率要花多少」
      - 結論
    first_appearance: true
parent: null
related:
  - activesaddler-curriculum-overview-results
  - activesaddler-failure-pattern-arms
  - activesaddler-llm-arm-scoring
  - activesaddler-explore-pull-draw
  - harness-tax-success-model-cost-harness
  - harness2-results-cost-and-deployment
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 動態選題的帳要這樣算：ActiveSaddler 每個補丁的優化器端費用比 AutoSaddler 貴 45% 到 68%，但達到同樣驗證集準確率的總成本低很多——GAIA2 達到 58.5% 只要 298 美元，AutoSaddler 要 1,360 美元
    source_quotes:
      - "貴在調度，省在執行。每個補丁貴了 45% 到 68%，但達到同樣驗證集準確率的總成本低很多（GAIA2 58.5% 只要 298 美元，AutoSaddler 要 1,360 美元）。"
    anchor_type: 實驗結果
    comparison_target: 同一底層優化器、固定隨機順序的 AutoSaddler
    qualifiers:
      - text: 論文證明的是「達到同樣準確率花得更少」，沒有報告整場跑完的總花費比較，也沒有宣稱整體支出一定下降
        source_quote: "論文證明的是「達到同樣準確率花得更少」，並沒有報告整場跑完的總花費比較，也沒有宣稱整體支出一定下降。"
    importance: 1
    status: normal

  - id: c2
    role: context
    text: ActiveSaddler 是套在外殼優化器 AutoSaddler 外面、只換掉選題的課程；它每輪要多跑抽取（把失敗整理成弱點）、評分（替弱點排優先）、探索（決定修舊弱點或探新題）這幾個 LLM Session，優化器端的成本一定上升
    source_quotes:
      - "ActiveSaddler 完全不動這個修殼引擎，只在最外層換掉課程策略"
      - "ActiveSaddler 每輪要多跑抽取、評分、探索這幾個 LLM Session，優化器端的成本一定上升。"
    anchor_type: 原作者解讀
    importance: 2
    status: normal

  - id: c3
    role: context
    text: 所有方法跑到同一份 rollout 預算才停，優化過程中所有任務層級的執行（包括優化器評估候選外殼時跑的）都計入預算；預算等於 10 輪的訓練加驗證題數，GAIA2 為 1,400 次、TB2 為 490 次
    source_quotes:
      - "優化過程中所有任務層級的執行，包括優化器評估候選外殼時跑的那些，全部都計入同一份 rollout 預算。"
      - "既然所有方法都跑到同一份 rollout 預算才停"
      - "對應「在 Meta-Harness 的訓練集上完整跑 10 輪」"
      - "GAIA2 是"
      - "TB2 是"
      - "GAIA2 | Universe（使用者人格） | Universe 29，75 題 | Universe 30，65 題 | Universe 21、22、27，共 300 題（107、112、81） | 1,400"
      - "TB2 | 隨機切分 | 30 題 | 19 題 | 40 題 | 490"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 規格上限
    importance: 3
    status: normal

  - id: c4
    role: evidence
    text: 每個補丁的優化器端平均費用，GAIA2 是 11.44 美元對 AutoSaddler 的 7.87 美元（貴約 45%），TB2 是 11.37 美元對 6.77 美元（貴約 68%）；LLM 呼叫數與 token 用量也明顯較多，ActiveSaddler 產生的補丁數也最多（GAIA2 37 個、TB2 35 個）
    source_quotes:
      - "每個補丁的費用，GAIA2 是 11.44 美元對 AutoSaddler 的 7.87 美元（貴約 45%），TB2 是 11.37 美元對 6.77 美元（貴約 68%）；LLM 呼叫數與 token 用量也都明顯較多。ActiveSaddler 產生的補丁數也最多（GAIA2 37 個、TB2 35 個）。"
    anchor_type: 實驗結果
    comparison_target: AutoSaddler（固定隨機順序）每個補丁的平均費用
    importance: 2
    status: normal

  - id: c5
    role: evidence
    text: 論文的結論是各方法單次 rollout 的成本大致相當，總成本的差異主要來自 rollout 被分配到哪裡，而不是單次執行變便宜
    source_quotes:
      - "論文的結論是各方法單次 rollout 的成本大致相當，總成本的差異主要來自「rollout 被分配到哪裡」，而不是單次執行變便宜。"
    anchor_type: 原作者解讀
    qualifiers:
      - text: TB2 要打折扣：ActiveSaddler 每次 rollout 的輸入 tokens 約 31 萬，比 AutoSaddler 的約 20 萬多了一半左右，論文沒有另外解釋
        source_quote: "TB2 則要打個折扣：ActiveSaddler 每次 rollout 的輸入 tokens 約 31 萬，比 AutoSaddler 的約 20 萬多了一半左右（但低於兩種排序變體的約 32 到 33 萬），論文沒有另外解釋這個差距。"
    importance: 3
    status: normal

  - id: c6
    role: evidence
    text: TB2 上 ActiveSaddler 每次 rollout 的輸入 tokens 約 31 萬，比 AutoSaddler 的約 20 萬多一半左右，但低於兩種先易後難排序變體的約 32 到 33 萬；GAIA2 上單次 rollout 成本確實大致相當
    source_quotes:
      - "GAIA2 上確實如此；TB2 則要打個折扣：ActiveSaddler 每次 rollout 的輸入 tokens 約 31 萬，比 AutoSaddler 的約 20 萬多了一半左右（但低於兩種排序變體的約 32 到 33 萬）"
    anchor_type: 部落格考證
    comparison_target: AutoSaddler 與兩種準確率排序變體每次 rollout 的輸入 tokens
    importance: 4
    status: normal

  - id: c7
    role: evidence
    text: 只算任務端 rollout 次數時，兩個基準上 ActiveSaddler 都用更少的 rollout 達到更高的驗證集準確率；但這沒有反映優化器端多出來的 LLM 成本，所以論文接著把兩端費用加總比較
    source_quotes:
      - "兩個基準上 ActiveSaddler 都用更少的 rollout 達到更高的驗證集準確率。但這張圖只算任務端的執行次數，沒有反映優化器端多出來的 LLM 成本。所以論文接著把兩端的費用加總"
    anchor_type: 實驗結果
    comparison_target: GEPA、Meta-Harness、AutoSaddler 與兩種準確率排序變體
    importance: 3
    status: normal

  - id: c8
    role: evidence
    text: 計入優化器端與任務端的累計美元成本後，GAIA2 上 ActiveSaddler 花 298 美元達到 58.5%、730 美元達到 61.5%、1,178 美元達到 63.1%；AutoSaddler 要花到 1,360 美元才達到 58.5%（約 4.6 倍），花到 1,838 美元還停在那裡；類別排序要 673 美元才到 58.5%，題目排序花了 1,698 美元也沒超過 56.9%
    source_quotes:
      - "ActiveSaddler 花 298 美元達到 58.5%、730 美元達到 61.5%、1,178 美元達到 63.1%。AutoSaddler 要花到 1,360 美元才達到 58.5%（約 4.6 倍），而且花到 1,838 美元還停在那裡；類別排序要 673 美元才到 58.5%，花到 1,479 美元仍停在原地；題目排序花了 1,698 美元也沒超過 56.9%。"
    anchor_type: 實驗結果
    comparison_target: AutoSaddler、類別準確率排序與題目準確率排序（同樣計入兩端成本）
    figures:
    - file: figures/active-saddler/fig5-end-to-end-cost.png
      article: active-saddler
      src: fig5-end-to-end-cost.png
      caption: 圖 12｜端到端的優化效率：同時計入優化器端與任務端的累計成本。（原始論文 Figure 5）
      sha256: 0814d3acbeb20c292c4952c9a78904ac8a6921efe93653e5a2d256c2861d370b
    importance: 2
    status: normal

  - id: c9
    role: evidence
    text: TB2 上 ActiveSaddler 花 128 美元達到 78.9%、181 美元達到 84.2%；AutoSaddler 與題目排序分別要花 220 美元與 363 美元，才達到它們的最高點 78.9%，類別排序花了 548 美元也沒超過 73.7%
    source_quotes:
      - "ActiveSaddler 花 128 美元達到 78.9%、181 美元達到 84.2%。AutoSaddler 與題目排序分別要花 220 美元與 363 美元，才達到它們的最高點 78.9%；類別排序花了 548 美元也沒超過 73.7%。"
    anchor_type: 實驗結果
    comparison_target: AutoSaddler、題目準確率排序與類別準確率排序（同樣計入兩端成本）
    figures:
    - file: figures/active-saddler/fig5-end-to-end-cost.png
      article: active-saddler
      src: fig5-end-to-end-cost.png
      caption: 圖 12｜端到端的優化效率：同時計入優化器端與任務端的累計成本。（原始論文 Figure 5）
      sha256: 0814d3acbeb20c292c4952c9a78904ac8a6921efe93653e5a2d256c2861d370b
    importance: 3
    status: normal

  - id: c10
    role: evaluation
    text: 課程調度確實讓每個補丁變貴，但它把昂貴的任務 rollout 導向更有用的優化目標，整體的成本效率反而更好
    source_quotes:
      - "ActiveSaddler 的課程調度確實讓每個補丁變貴，但它把昂貴的任務 rollout 導向更有用的優化目標，整體的成本效率反而更好。"
    anchor_type: 部落格判斷
    qualifiers:
      - text: 論文證明的是「達到同樣準確率花得更少」，沒有報告整場跑完的總花費比較，也沒有宣稱整體支出一定下降
        source_quote: "論文證明的是「達到同樣準確率花得更少」，並沒有報告整場跑完的總花費比較，也沒有宣稱整體支出一定下降。"
    importance: 2
    status: normal

  - id: c11
    role: qualifier
    text: 比較對象中作者自建的「先易後難」課程，要先用基礎外殼在訓練集上跑 5 次量出準確率再排序，這 5 次全量評估的成本同時計入 rollout 預算與累計花費
    source_quotes:
      - "作者自建的固定「先易後難」課程：用基礎外殼在訓練集上跑 5 次量出準確率，依類別或依題目排序。這 5 次全量評估的成本同時計入 rollout 預算與累計花費。"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 4
    status: normal
```

## 名詞補充（通用知識，非 blog 內容）

- rollout：讓 Agent 實際把一道任務從頭跑完一次；rollout 預算即允許的任務執行總次數。
