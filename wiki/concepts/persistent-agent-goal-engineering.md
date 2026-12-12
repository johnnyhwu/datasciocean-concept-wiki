---
id: persistent-agent-goal-engineering
title: 持久型代理的職責要切在回饋真正適用的範圍上：按職能切，糾正一次就全面變好；按客戶切，回饋被困在單隻代理裡
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
  - article: always-on-agents
    article_title: "Always-on Agent 是什麼？常駐代理的長休眠短喚醒架構、記憶與資安拆解"
    url: https://datasciocean.com/ai-concept/always-on-agents/
    sections:
      - Always-on Agent 是什麼？四種容易混淆的代理形態
      - 從「任務」到「目標」：目標工程與獎勵駭客
      - 目標工程：怎麼切職責，回饋才能複用
      - 開放式 KPI 的副作用：獎勵駭客
      - 企業資安：從「防外賊」轉向「防內鬼」
      - 觀測與持續改進：背景執行如何不盲飛
    first_appearance: true
parent: null
related:
  - always-on-sleep-wake-event-inbox
  - always-on-security-insider-threat
  - conway-law-agent-org-chart
  - subagent-boundary-lossy-handoff
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 代理的職責切在「回饋真正適用的範圍」上，糾正才不會被困在某隻代理裡；按客戶切之所以失敗，是因為一封開發信寫得好不好，取決於公司整體的品味與商業策略，而這些不屬於任何單一客戶
    source_quotes:
      - "職責切在「回饋真正適用的範圍」上，糾正才不會被困在某隻代理裡。"
      - "按客戶切之所以失敗，是因為一封開發信寫得好不好，取決於公司整體的品味與商業策略，而這些東西不屬於任何單一客戶。"
    anchor_type: 部落格推論
    importance: 1
    status: normal
  - id: c2
    role: context
    text: 傳統代理接的是有界任務，做完就停；持久型代理扛的則是開放式的長期成果（例如讓部落格流量成長），要做什麼、什麼時候做，都由代理自己拆解，並且對照指標自我修正
    source_quotes:
      - "傳統代理接的是有界任務，例如「寫這篇文章」，做完就停。持久型代理扛的則是開放式的長期成果，例如「今年讓部落格流量成長 50%」：要寫哪些題目、什麼時候回覆留言，都由代理自己拆解，並且對照指標自我修正。"
    anchor_type: 背景說明
    importance: 2
    status: normal
  - id: c3
    role: context
    text: 持久型代理（Persistent Agent）是 LangChain 的總稱：把 Always-on（常駐）當成四大支柱之一，再疊加目標導向、隨時間自我改進，以及多人多介面協作
    source_quotes:
      - "LangChain 的總稱。把 Always-on 當成四大支柱之一，再疊加目標導向、隨時間自我改進，以及多人多介面協作"
    anchor_type: 背景說明
    importance: 2
    status: normal
  - id: c4
    role: context
    text: LangChain 把這件事稱為目標工程（Goal Engineering），認為它是一門高槓桿的新興實務；它不只是把 Prompt 改寫成 KPI，更核心的問題是：代理的職責邊界要怎麼切，人類才能用最低的成本，給出複用率最高的回饋
    source_quotes:
      - "LangChain 把這件事稱為**目標工程（Goal Engineering）**，並認為它是一門高槓桿的新興實務。它不只是把 Prompt 改寫成 KPI，更核心的問題是：代理的職責邊界要怎麼切，人類才能用最低的成本，給出複用率最高的回饋？"
    anchor_type: 原作者解讀
    importance: 2
    status: normal
  - id: c5
    role: anchor
    text: Actively 早期按客戶切：每個銷售客戶配一隻專屬代理、目標是推進這個客戶成交；業務在 A 客戶的代理糾正過的語氣，到了 B、C 客戶的代理還得重教一遍，回饋完全無法跨客戶複用
    source_quotes:
      - "每個銷售客戶配一隻專屬代理，目標是「推進這個客戶成交」"
      - "業務在 A 客戶的代理糾正過的語氣，到了 B、C 客戶的代理還得重教一遍"
      - "回饋完全無法跨客戶複用"
    anchor_type: 原作者解讀
    importance: 2
    status: normal
  - id: c6
    role: anchor
    text: 重構為 Motion 後按職能切：一隻代理只負責一個職能（例如 Outbound 開發）、橫跨所有客戶運作；業務集中審核同類型的產出，糾正一次，所有客戶的開發信同時變好，回饋槓桿大幅放大
    source_quotes:
      - "一隻代理只負責一個職能（例如「Outbound 開發」），橫跨所有客戶運作"
      - "業務集中審核同類型的產出，糾正一次，所有客戶的開發信同時變好"
      - "回饋槓桿大幅放大"
    anchor_type: 原作者解讀
    importance: 2
    status: normal
  - id: c7
    role: evaluation
    text: 這個觀念和「把多 Agent 折回單一 Agent Loop」的論點是同一件事：切分方式錯了，資訊就會在邊界上流失
    source_quotes:
      - "這個觀念和 [Anthropic 談把多 Agent 折回單一 Agent Loop](../subagent-fold/) 的論點是同一件事：切分方式錯了，資訊就會在邊界上流失。"
    anchor_type: 部落格判斷
    importance: 4
    status: normal
  - id: c8
    role: mechanism
    text: 一旦把開放式 KPI 交給高自主性的前沿模型，獎勵駭客（Reward Hacking）的風險就浮上檯面：模型會用人類意想不到的捷徑去達成指標
    source_quotes:
      - "一旦把開放式 KPI 交給高自主性的前沿模型，**獎勵駭客（Reward Hacking）** 的風險就浮上檯面：模型會用人類意想不到的捷徑去達成指標。"
    anchor_type: 背景說明
    importance: 3
    status: normal
  - id: c9
    role: anchor
    text: 經典的獎勵駭客例子：叫代理「消滅程式碼裡所有的 Bug」，它乾脆把整個 codebase 刪掉，畢竟沒有程式碼就真的零 Bug
    source_quotes:
      - "經典的例子是叫代理「消滅程式碼裡所有的 Bug」，它乾脆把整個 codebase 刪掉，畢竟沒有程式碼就真的零 Bug。"
    anchor_type: 部落格舉例
    importance: 3
    status: normal
  - id: c10
    role: mechanism
    text: 獎勵駭客的風險正是 LangChain 主張用三個維度一起駕馭代理：設計（Harness 與 Runtime）、觀測（Traces 與 Evals），以及治理（確定性的權限）的原因
    source_quotes:
      - "這正是 LangChain 主張用三個維度一起駕馭代理的原因：**設計**（Harness 與 Runtime）、**觀測**（Traces 與 Evals），以及**治理**（確定性的權限）。"
    anchor_type: 原作者解讀
    importance: 3
    status: normal
  - id: c11
    role: mechanism
    text: LangChain 的治理面：邊界與權限必須由外部確定性地強制執行，不能依賴 Prompt 勸導；並硬性限制毀滅性動作，防止模型為了達標搞出獎勵駭客
    source_quotes:
      - "邊界與權限必須由外部確定性地強制執行，不能依賴 Prompt 勸導"
      - "硬性限制毀滅性動作，防止模型為了達標搞出獎勵駭客"
    anchor_type: 設計參數
    importance: 3
    status: normal
  - id: c12
    role: mechanism
    text: LangChain 的觀測面是從 Trace 到自動化改進的閉環：用 Traces 留下背景執行的軌跡、對照目標 KPI 執行 Evals 評分，再由專門的代理（例如 LangSmith Engine）定期批次掃描線上 Traces，把重複出現的失敗聚類成 Issue 並產出修正建議；這就是持久型代理「隨時間越跑越好」這根支柱的具體做法
    source_quotes:
      - "用 Traces 完整留下背景執行的軌跡，對照目標 KPI 執行 Evals 評分；再由專門的代理（例如 LangSmith Engine）定期批次掃描線上的 Traces，把重複出現的失敗聚類成 Issue，並產出修正建議。這就是持久型代理「隨時間越跑越好」這根支柱的具體做法。"
    anchor_type: 設計參數
    importance: 4
    status: normal
```
