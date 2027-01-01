---
id: agentbaton-results-cost-vs-noise
title: "AgentBaton 平均省 65.9% API 成本，省錢可信，交棒後「變準」多半還在雜訊裡"
type_hint: 發現
context_type: bound_to_source
sources:
  - article: agent-baton
    article_title: "AgentBaton：長任務 Agent 中途交棒給便宜模型，真的省錢又不掉準度嗎？"
    url: https://datasciocean.com/paper-intro/agent-baton/
    sections:
      - "為什麼開工前 Model Routing 在長任務 Agent 會失靈？"
      - "AgentBaton 如何線上偵測交棒時機？"
      - "實驗結果怎麼讀？省了多少，又贏過哪些基準？"
      - "限制、缺口與可遷移的工程原則"
    first_appearance: true
parent: null
related:
  - agentbaton-strong-first-handoff
  - handoff-readiness-signals-external-judge
  - harness-tax-success-model-cost-harness
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: "AgentBaton 在 22 組設定上平均降低 65.9% 的 API 成本，其中 12 組準確率維持或相對降幅小於 5%；省錢有證據，交棒後偶爾變準則不能當成交棒本身會提分"
    source_quotes:
      - "在 22 組跨模型與雙 benchmark 設定上，AgentBaton 平均降低 65.9% API 成本，12 組維持準確率或相對降幅小於 5%"
      - "公允的解讀是「準確率大致持平，偶有隨機波動或新 session 多一雙眼睛的效果」，而非交棒本身能保證提分。"
    anchor_type: 部落格判斷
    comparison_target: "各第一棒強模型單獨跑的 API 成本與準確率"
    qualifiers:
      - text: "自架 Qwen3.8-27B 與 2B 偵測器的 GPU 成本記為 0 美元，實際導入須補計"
        source_quote: "**本地算力未入帳**：自建 Qwen3.8-27B 與每輪跑 2B 偵測器的 GPU 成本記為 0 美元，實際導入須補計自架推論費用。"
      - text: "論文的數字來自單次執行，沒有重複跑分與變異區間"
        source_quote: "**全數為單次執行**：論文沒有重複跑分與變異區間，幾個百分點的增減都在雜訊範圍內。"
    importance: 1
    status: normal

  - id: c2
    role: context
    text: "AgentBaton 是長任務 Agent 的單次交棒架構：貴而準的強模型先跑，外部的小型偵測器每輪判斷時機，一喊可以交棒就換便宜模型做到結束"
    source_quotes:
      - "**強模型**（capable model）貴而準，**省錢模型**（efficient model）便宜或可在本地跑。"
      - "獨立訓練一個 2B 外部偵測器"
      - "第一次出現 `HANDOFF_READY` 就立刻換第二棒做到結束"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c3
    role: anchor
    text: "DeepSWE 的 113 題上，Kimi K3 單獨跑的準確率是 73.5%、每題 4.73 美元；交棒給本地的 Qwen 3.8-27B 收尾是 72.6%、1.28 美元，交給計費的 GPT-5.6 Luna 是 77.0%、1.58 美元"
    source_quotes:
      - "先看 DeepSWE v1.1（113 題）的主結果"
      - "Kimi K3 | 73.5% / 4.73 美元 | 72.6% / 1.28 美元 | 77.0% / 1.58 美元"
      - "第一棒 | 單獨跑（準確率 / 成本） | AgentBaton → Qwen3.8-27B | AgentBaton → GPT-5.6 Luna"
      - "Qwen 與 2B 偵測器的本地 GPU 成本未入帳，但換成**完全計費的 GPT-5.6 Luna** 接手時"
    anchor_type: 實驗結果
    comparison_target: "Kimi K3 單獨跑"
    qualifiers:
      - text: "自架 Qwen3.8-27B 與 2B 偵測器的 GPU 成本記為 0 美元，實際導入須補計"
        source_quote: "**本地算力未入帳**：自建 Qwen3.8-27B 與每輪跑 2B 偵測器的 GPU 成本記為 0 美元，實際導入須補計自架推論費用。"
      - text: "論文的數字來自單次執行，沒有重複跑分與變異區間"
        source_quote: "**全數為單次執行**：論文沒有重複跑分與變異區間，幾個百分點的增減都在雜訊範圍內。"
    importance: 2
    status: normal

  - id: c4
    role: evidence
    text: "省錢不是靠本地模型記 0 元撐出來的：換成完全計費的 GPT-5.6 Luna 接手，DeepSWE 上的 API 成本依然下降 66.6% 到 73.9%"
    source_quotes:
      - "先看 DeepSWE v1.1（113 題）的主結果"
      - "Qwen 與 2B 偵測器的本地 GPU 成本未入帳，但換成**完全計費的 GPT-5.6 Luna** 接手時，API 成本依然大降 **66.6% 到 73.9%**，證實「交棒省錢」不是靠會計魔術撐起來的。"
    anchor_type: 部落格考證
    comparison_target: "各第一棒強模型單獨跑的每題 API 成本"
    qualifiers:
      - text: "每輪跑 2B 偵測器的 GPU 成本仍未計入"
        source_quote: "**本地算力未入帳**：自建 Qwen3.8-27B 與每輪跑 2B 偵測器的 GPU 成本記為 0 美元，實際導入須補計自架推論費用。"
    importance: 2
    status: normal

  - id: c5
    role: evaluation
    text: "便宜模型單獨跑也是對手：DeepSWE 上 GPT-5.6 Luna 單獨跑（60.2%、0.40 美元）就比 GLM 交給 Qwen（58.4%、0.49 美元）又準又便宜；AgentBaton 的價值在便宜模型單獨摸不到的高準確率區間"
    source_quotes:
      - "在 DeepSWE 上，Luna 單獨跑（60.2% / 0.40 美元）就已經比 GLM → Qwen 又準又便宜。AgentBaton 真正的價值落在便宜模型單獨摸不到的高準確率區間"
      - "GLM-5.3 | 61.1% / 3.16 美元 | 58.4% / 0.49 美元"
      - "GPT-5.6 Luna 單獨跑是 60.2% / 0.40 美元。"
    anchor_type: 部落格判斷
    comparison_target: "GLM-5.3 交棒給 Qwen3.8-27B 的準確率與成本"
    importance: 2
    status: normal

  - id: c6
    role: evidence
    text: "準確率會不會守住要看配對：DeepSWE 上 GPT-5.6 Sol 交給 Qwen 從 68.1% 掉到 60.2%，交給 Luna 則是 67.3%"
    source_quotes:
      - "先看 DeepSWE v1.1（113 題）的主結果"
      - "GPT-5.6 Sol | 68.1% / 5.32 美元 | 60.2% / 1.02 美元 | 67.3% / 1.39 美元"
    anchor_type: 實驗結果
    comparison_target: "GPT-5.6 Sol 單獨跑的準確率"
    qualifiers:
      - text: "論文的數字來自單次執行，沒有重複跑分與變異區間"
        source_quote: "**全數為單次執行**：論文沒有重複跑分與變異區間，幾個百分點的增減都在雜訊範圍內。"
    importance: 3
    status: normal

  - id: c7
    role: evidence
    text: "交棒後變準的現象沒有跨 benchmark 重現：DeepSWE 上 5 個第一棒交給 Luna 有 4 個超過單獨跑，換到 Terminal-Bench 則是 Opus 變好，其餘四組掉 1.3% 到 7.7%"
    source_quotes:
      - "DeepSWE 上 5 個第一棒交給 Luna 有 4 個超過單獨跑（Opus 甚至 +8.8 個百分點），但換到 Terminal-Bench 就只有 Opus 變好，其餘四組全掉 1.3%–7.7%。"
    anchor_type: 實驗結果
    comparison_target: "各第一棒模型單獨跑的準確率"
    qualifiers:
      - text: "論文的數字來自單次執行，沒有重複跑分與變異區間"
        source_quote: "**全數為單次執行**：論文沒有重複跑分與變異區間，幾個百分點的增減都在雜訊範圍內。"
    importance: 3
    status: normal

  - id: c8
    role: evaluation
    text: "以二項分布估算，DeepSWE 113 題單次跑分的標準誤約 4.4 個百分點，兩次獨立執行差值的標準誤約 6.2 個百分點；連 Opus 交給 Luna 的 +8.8 個百分點也約為 1.4 倍標準誤"
    source_quotes:
      - "以二項分布估算 DeepSWE"
      - "4.4\\text{ 個百分點}"
      - "兩次獨立執行的差值標準誤約 \\(4.4 \\times \\sqrt{2} \\approx 6.2\\) 個百分點，連 Opus 的 +8.8 個百分點也只有約 1.4 倍標準誤。"
      - "先看 DeepSWE v1.1（113 題）的主結果"
    anchor_type: 數學推導
    comparison_target: "Claude Opus 5 交棒給 Luna 與單獨跑的準確率差距，對照估算的標準誤"
    importance: 2
    status: normal

  - id: c9
    role: evidence
    text: "對比每輪重選模型的 MTRouter，AgentBaton 在四組對照的準確率持平或更高，成本省下 47% 到 87%"
    source_quotes:
      - "接著看它能不能贏過更簡單的規則（Table 4，接手者皆為 Qwen3.8-27B）"
      - "相較每輪重選的 **MTRouter**，AgentBaton 準確率持平或更高，成本卻省下 47%–87%"
      - "AgentBaton 在四組全都多拿"
    anchor_type: 實驗結果
    comparison_target: "MTRouter（每輪切換模型）"
    qualifiers:
      - text: "四組對照的接手者皆為 Qwen3.8-27B，本地 GPU 成本未入帳"
        source_quote: "**本地算力未入帳**：自建 Qwen3.8-27B 與每輪跑 2B 偵測器的 GPU 成本記為 0 美元，實際導入須補計自架推論費用。"
      - text: "論文的數字來自單次執行，沒有重複跑分與變異區間"
        source_quote: "**全數為單次執行**：論文沒有重複跑分與變異區間，幾個百分點的增減都在雜訊範圍內。"
    importance: 3
    status: normal

  - id: c10
    role: evidence
    text: "對比事先給定平均交棒輪數的固定輪數規則，AgentBaton 在四組對照多拿 2.7 到 4.5 個百分點，每題多花 0.01 到 0.20 美元；blog 認為它勝在能依每題狀態提早或延後交棒"
    source_quotes:
      - "相較送了平均交棒輪數當參數的**固定輪數**，AgentBaton 在四組全都多拿 **2.7–4.5 個百分點**（每題僅多 0.01–0.20 美元），勝在能依每題狀態動態提早或延後"
    anchor_type: 部落格考證
    comparison_target: "固定輪數交棒規則"
    qualifiers:
      - text: "差距仍在單次執行的雜訊範圍內"
        source_quote: "**全數為單次執行**：論文沒有重複跑分與變異區間，幾個百分點的增減都在雜訊範圍內。"
    importance: 3
    status: normal

  - id: c11
    role: context
    text: "固定進度規則是拿來對照的參考線，不能上線使用：它得先偷看整題總共跑了幾輪；AgentBaton 的表現已逼近這條線"
    source_quotes:
      - "固定進度（偷看總輪數） | **不可**"
      - "且表現已逼近偷看總輪數的「固定進度」參考線"
    anchor_type: 部落格判斷
    importance: 4
    status: normal
```

## 名詞補充（通用知識，非 blog 內容）

- 標準誤：同樣的實驗重做時，結果預期會波動的幅度
- 二項分布：每題只有對或錯時，答對題數的機率分布
