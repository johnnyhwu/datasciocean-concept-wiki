---
id: harness-tax-success-model-cost-harness
title: 同一個模型換外殼，成功率幾乎不動、帳單最高差 5.1 倍：能力看模型，帳單模型與外殼都有份
type_hint: 發現
context_type: bound_to_source
sources:
  - article: harness-tax
    article_title: "Harness Tax 是什麼？同一個模型換 Coding Agent 外殼，帳單最高差 5.1 倍"
    url: https://datasciocean.com/paper-intro/harness-tax/
    sections:
      - Harness Tax 是什麼？
      - Agent Harness 是什麼：模型是 CPU，外殼是作業系統
      - 怎麼量才公平
      - 成功率看模型，成本兩邊都有份
      - 整體成績：換外殼動不了成功率，卻能讓帳單翻倍
      - 四個工具就站上每個基準的前緣
      - 模型不必綁原廠外殼
      - Subagent 失控：模型與外殼的交互作用
      - 限制與還沒回答的問題
    first_appearance: true
parent: null
related:
  - harness-tax-three-cost-sinks
  - harness-system-failure-modes
  - harness-component-ablations
  - compaction-threshold-escape-valve
  - harness2-results-cost-and-deployment
  - harness-design-conditional-system
  - activesaddler-cost-per-patch-vs-accuracy
  - agentbaton-results-cost-vs-noise
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 固定模型、只換執行外殼，成功率幾乎不變，成本卻常有可偵測的差異：在 72 組同模型對照中，成本差異可偵測的有 51 組（Holm 校正後 37 組），成功率只有 2 組（校正後 0 組）；能力幾乎由模型決定，帳單則是模型和外殼都有份
    source_quotes:
      - "在 SWE-bench Lite、TB2、TB4 上，8 個模型、3 種外殼兩兩配對，共 72 組同模型對照："
      - "成本 | 51 組 | 37 組"
      - "成功率 | 2 組 | 0 組"
      - "**能力幾乎由模型決定，帳單則是模型和外殼都有份**"
    anchor_type: 實驗結果
    comparison_target: 同一個模型在 Claude Code、Codex CLI、Pi 三套外殼之間兩兩配對（72 組），比較成本與成功率差異是否統計可偵測
    qualifiers:
      - text: 四個基準都是公開題庫，模型訓練時可能接觸過類似任務，這或許會稀釋外殼之間的差異
        source_quote: "四個基準都是公開的，模型訓練時可能接觸過類似任務，這或許會稀釋外殼之間的差異。"
      - text: 所有實驗都是無人值守的自動跑分、關閉了權限確認；任務清單、權限防呆與進度回報對真人使用者可能仍值得它們的成本，只是不會反映在通過率上
        source_quote: "所有實驗都是無人值守的自動跑分，關閉了權限確認。任務清單、權限防呆與進度回報對真人使用者可能仍然值得它們的成本，只是不會反映在通過率上。"
    importance: 1
    status: normal

  - id: c2
    role: context
    text: HarnessTax 論文把 coding agent 拆成模型與執行外殼（Harness）分開量：模型像 agent 的 CPU，外殼像作業系統，提供工具集、管理上下文、收拾卡住的指令，還要調度 Subagent（由主代理派出、擁有獨立上下文的子代理）；實驗固定模型、抽換外殼，8 個模型各放進 Claude Code、Codex CLI 與 Pi，主實驗共 7,092 次執行
    source_quotes:
      - "可以把大語言模型想成 agent 的 CPU，外殼就是它的作業系統：提供系統呼叫介面（工具集）、管理記憶體（上下文）、收拾卡住的行程（指令逾時），還要調度子行程（Subagent，也就是由主代理派出去、擁有獨立上下文的子代理）。"
      - "實驗的骨架是固定模型、抽換外殼。8 個模型是"
      - "每個模型都放進 Claude Code、Codex CLI、Pi，另外加跑一部分 Cursor CLI 當對照。"
      - "主實驗的 7,092 次執行"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 2
    status: normal

  - id: c3
    role: context
    text: 四個基準依任務長度分成兩組：短任務是 SWE-bench Lite 與 Terminal-Bench 2.0（TB2），長任務是 Terminal-Bench 4.0（TB4）與 Terminal-Bench Science 0.1（TB-Science）；TB-Science 只跑 6 個模型
    source_quotes:
      - "四個基準依任務長度分成兩組："
      - "短任務 | SWE-bench Lite"
      - "短任務 | Terminal-Bench 2.0（TB2）"
      - "長任務 | Terminal-Bench 4.0（TB4）"
      - "長任務 | Terminal-Bench Science 0.1（TB-Science）"
      - "TB-Science 只跑 6 個模型，沒有 Sonnet 4.6 與 Haiku 4.5。"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 3
    status: normal

  - id: c4
    role: context
    text: Harness Tax（外殼稅）是同一個模型、成功率相近時，較貴的執行外殼比較便宜的外殼多付的成本倍率（較貴外殼的平均單次任務成本 ÷ 較便宜外殼的平均單次任務成本）；「成功率相近」要求差距的 90% 信賴區間完全落在 ±10 個百分點以內（TOST），並用倍率而非價差，避免跨模型 50 倍的單價差與任務長短干擾比較
    source_quotes:
      - "**Harness Tax（外殼稅）是同一個模型、成功率相近時，較貴的執行外殼比較便宜的外殼多付的成本倍率。**"
      - "作者要求差距的 90% 信賴區間完全落在 ±10 個百分點以內（雙單尾檢定，TOST），才算成功率相近。"
      - "只在成功率相近的配對裡計算，而且用倍率而非價差，這樣跨模型 50 倍的單價差與任務長短才不會干擾比較"
    anchor_type: 設計參數
    comparison_target: 同一模型下，較貴外殼對較便宜外殼的平均單次任務成本；50 倍是不同模型之間的單價差
    importance: 2
    status: normal

  - id: c5
    role: context
    text: 判斷「換外殼有沒有差」用同題配對（同一道題在兩個外殼的結果相減，抵銷題目難易的落差），再用精確的成對符號翻轉檢定判斷是否統計可偵測（不怕成本右偏的極端值），並另外用 Holm 校正收緊門檻、分開回報校正後的數字
    source_quotes:
      - "**同題配對**：把同一道題目在兩個外殼的結果相減，抵銷題目難易的落差。"
      - "**統計可偵測**：採精確的成對符號翻轉檢定（exact paired sign-flip test）。"
      - "它不怕成本右偏的極端值"
      - "所以作者另外用 Holm 校正收緊門檻，分開回報校正後的數字。"
    anchor_type: 設計參數
    importance: 3
    status: normal

  - id: c6
    role: mechanism
    text: 外殼每次呼叫模型都會重送指令、工具定義與累積歷史，這些 token 不一定讓 agent 更會解題，卻都要計費
    source_quotes:
      - "外殼每次呼叫模型都會重送指令、工具定義與累積歷史，這些 token 不一定讓 agent 更會解題，卻都要計費。"
    anchor_type: 部落格推論
    importance: 2
    status: normal

  - id: c7
    role: anchor
    text: 成功率相近的 36 組配對中，外殼稅的中位數是 1.33 倍；最高的 5.1 倍出現在 GPT-5.6 Luna 跑 SWE-bench Lite：Claude Code 每次 0.152 美元，Pi 只要 0.030 美元
    source_quotes:
      - "成功率相近的配對共有 36 組，外殼稅的中位數是 1.33 倍。最高的 5.1 倍出現在 GPT-5.6 Luna 跑 SWE-bench Lite：Claude Code 每次 0.152 美元，Pi 只要 0.030 美元。"
    anchor_type: 實驗結果
    comparison_target: 同一模型、成功率相近時，較貴外殼對較便宜外殼的平均單次任務成本；5.1 倍是 Claude Code 對 Pi
    qualifiers:
      - text: TB4 上 Claude Code 對 Pi 的 2.1 倍與 6.1 倍只是單純的成本倍率，那兩組沒有通過「成功率相近」的檢定，不算在 36 組外殼稅裡，最高值仍是 5.1 倍
        source_quote: "TB4 上的 2.1 倍與 6.1 倍是單純的成本倍率。這兩組沒有通過「成功率相近」的檢定，所以不算在 36 組外殼稅裡，最高值仍是 5.1 倍。"
    importance: 2
    status: normal

  - id: c8
    role: anchor
    text: 以 Claude Fable 5 跑 SWE-bench Lite 為例，Claude Code 通過率 97.8%、每次 1.33 美元，Pi 通過率 96.7%、每次 0.666 美元；兩者能力相近，外殼稅約 2.0 倍
    source_quotes:
      - "以 Claude Fable 5 跑 SWE-bench Lite 為例：Claude Code 通過率 97.8%、每次 1.33 美元；Pi 通過率 96.7%、每次 0.666 美元。兩者能力相近，外殼稅就是"
      - "\\approx 2.0\\times"
    anchor_type: 實驗結果
    comparison_target: Claude Code 對 Pi（同為 Claude Fable 5、SWE-bench Lite）的通過率與單次成本
    importance: 3
    status: normal

  - id: c9
    role: evidence
    text: 合併三個基準，換模型帶來的成功率標準差是 15.9 個百分點，換外殼只有 1.8 個百分點，相差 8.8 倍；成本則不同，換外殼的一個標準差相當於貴或便宜 1.5 倍，換模型是 3.0 倍
    source_quotes:
      - "合併三個基準來看，換模型帶來的成功率標準差是 15.9 個百分點，換外殼只有 1.8 個百分點，相差 8.8 倍。成本則是另一回事：換外殼的一個標準差相當於貴或便宜 1.5 倍，換模型是 3.0 倍。"
    anchor_type: 實驗結果
    comparison_target: 固定外殼換模型 vs 固定模型換外殼，各自造成的成功率與成本離散程度（扣除雜訊後的標準差）
    figures:
      - file: figures/harness-tax/fig3-model-vs-harness-spread.png
        article: harness-tax
        src: fig3-model-vs-harness-spread.png
        caption: 圖 3｜換外殼與換模型各自造成的成功率與成本離散程度。（原論文 Figure 4）
        sha256: f8ad50c95c4b00bb4df03a5420076cd37a3e5ba098c148c5244c18e168b53e26
    importance: 2
    status: normal

  - id: c10
    role: evaluation
    text: 換模型和換外殼都能動到帳單，差別在於換模型省錢通常要犧牲能力，換外殼多半不用
    source_quotes:
      - "**能力幾乎由模型決定，帳單則是模型和外殼都有份**。差別在於，換模型省錢通常要犧牲能力，換外殼多半不用。"
    anchor_type: 部落格判斷
    importance: 2
    status: normal

  - id: c11
    role: evidence
    text: 極簡外殼 Pi 只有 read、write、edit、bash 四個工具和一段很短的指令，卻在全部 4 個基準都有組合落在成本效益前緣（找不到其他組合能同時更便宜又更準的那些點）上，從最便宜的 GPT-5.6 Luna 到頂規的 Opus 5.5、GPT-5.6 Sol 都有
    source_quotes:
      - "圖中的 **Pareto Frontier（成本效益前緣）**，是指找不到其他組合能同時更便宜又更準的那些點。"
      - "Pi 只有 `read`、`write`、`edit`、`bash` 四個工具和一段很短的指令，卻在全部 4 個基準都有組合落在前緣上，從最便宜的 GPT-5.6 Luna 到頂規的 Opus 5.5、GPT-5.6 Sol 都有。"
    anchor_type: 實驗結果
    numeric_kind: non_comparative
    numeric_reason: 計數
    figures:
      - file: figures/harness-tax/fig2-cost-vs-success.png
        article: harness-tax
        src: fig2-cost-vs-success.png
        caption: 圖 2｜每一組模型與外殼在四個基準上的成功率與單次成本。（原論文 Figure 2）
        sha256: 0ea11b4fb51b4b00f067b60792f60348b0036e47ab4ea83adbf799c321fc3f92
    importance: 2
    status: normal

  - id: c12
    role: qualifier
    text: 把任務重新抽樣 10,000 次，Pi 搭 Luna 有超過 99% 的機率留在前緣；Luna 以外的 Pi 組合，至少有一組留在前緣的機率也不低於 72%，但這不代表 Pi 搭任何模型都划算，例如 Pi 搭 Fable 5 在 TB2 上的機率是 0%
    source_quotes:
      - "作者把任務重新抽樣 10,000 次。Pi 搭 Luna 有超過 99% 的機率留在前緣；Luna 以外的 Pi 組合，至少有一組留在前緣的機率也不低於 72%。後面這個數字說的是「至少一組」，不代表 Pi 搭任何模型都划算，例如 Pi 搭 Fable 5 在 TB2 上的機率就是 0%。"
    anchor_type: 實驗結果
    comparison_target: 10,000 次任務重抽樣中，該組合留在成本效益前緣的機率
    importance: 3
    status: normal

  - id: c13
    role: evidence
    text: 模型不必綁原廠外殼：7 個 Claude 與 GPT 模型在三個基準上共 21 組比較，原廠外殼從未以可偵測的幅度贏過表現最好的第三方外殼；例如 Opus 5.5 跑 TB2，放在 Codex 是 85.6%，放在自家 Claude Code 是 78.9%（這個差距本身也不可偵測）
    source_quotes:
      - "7 個 Claude 與 GPT 模型在三個基準上共 21 組比較，原廠外殼從未以可偵測的幅度贏過表現最好的第三方外殼。以 Opus 5.5 跑 TB2 為例，放在 Codex 裡是 85.6%，放在自家 Claude Code 裡是 78.9%（這個差距本身也不可偵測）。"
    anchor_type: 實驗結果
    comparison_target: 模型的原廠外殼 vs 表現最好的第三方外殼的成功率
    importance: 3
    status: normal

  - id: c14
    role: evidence
    text: 價格上原廠外殼倒是吃虧：21 組裡有 17 組原廠外殼比 Pi 貴，其中 15 組可偵測，Holm 校正後剩 10 組
    source_quotes:
      - "價格倒是有差：21 組裡有 17 組原廠外殼比 Pi 貴，其中 15 組可偵測，Holm 校正後剩 10 組。"
    anchor_type: 實驗結果
    comparison_target: 原廠外殼 vs Pi 的單次成本
    importance: 3
    status: normal

  - id: c15
    role: evaluation
    text: 寫程式是各家模型深度後訓練過的領域，所以通用的 Coding Harness 應該優先追求成本效率與執行穩定；論文認為在模型能力還不成熟的新領域，專用護欄可能仍有必要
    source_quotes:
      - "寫程式是各家模型深度後訓練過的領域，所以通用的 Coding Harness 應該優先追求成本效率與執行穩定。論文認為，在模型能力還不成熟的新領域，專用護欄可能仍有必要"
    anchor_type: 原作者解讀
    importance: 3
    status: normal
```

## 名詞補充（通用知識，非 blog 內容）

- Holm 校正：一次做多個統計檢定時，依 p 值由小到大逐步收緊顯著門檻的多重比較校正方法，用來降低「靠運氣過關」的偽陽性。
- 標準差：衡量一組數值離散程度的統計量。
