---
id: handoff-readiness-signals-external-judge
title: "交棒看的是狀態不是進度：三個就緒徵兆到齊才換人，而且別讓執行者自己判斷"
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
  - article: agent-baton
    article_title: "AgentBaton：長任務 Agent 中途交棒給便宜模型，真的省錢又不掉準度嗎？"
    url: https://datasciocean.com/paper-intro/agent-baton/
    sections:
      - "什麼時候可以交棒？決定成敗的三個就緒徵兆"
      - "AgentBaton 如何線上偵測交棒時機？"
      - "限制、缺口與可遷移的工程原則"
    first_appearance: true
parent: null
related:
  - agentbaton-strong-first-handoff
  - agentbaton-results-cost-vs-noise
  - six-field-handoff-note
  - subagent-boundary-lossy-handoff
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: "Agent 能不能中途交給便宜模型，看的是三個就緒徵兆有沒有同時成立，不是已經跑了幾輪；這個判斷應該交給外部的輕量裁判，不要讓執行者自己決定什麼時候退場"
    source_quotes:
      - "能不能安全交棒不看已經跑了幾輪，而是看三個狀態是否同時成立"
      - "**不要讓執行者自己決定什麼時候退場**"
      - "抽出來交給讀 trace 的外部輕量裁判元件"
    anchor_type: 部落格判斷
    qualifiers:
      - text: "證據來自 AgentBaton 單篇論文，且為單次執行、沒有變異區間"
        source_quote: "**全數為單次執行**：論文沒有重複跑分與變異區間，幾個百分點的增減都在雜訊範圍內。"
    importance: 1
    status: normal

  - id: c2
    role: context
    text: "AgentBaton 是一套中途換模型的做法：強模型先處理任務，時機成熟時交棒一次，由便宜的省錢模型做到結束；交棒時機由一個獨立訓練的小型外部偵測器判斷"
    source_quotes:
      - "AgentBaton 不把交棒指令塞進強模型 prompt，而是獨立訓練一個 2B 外部偵測器（Qwen3.5-2B 微調）。"
      - "第一次出現 `HANDOFF_READY` 就立刻換第二棒做到結束；若始終沒喊，就由第一棒跑完。"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c3
    role: mechanism
    text: "三個就緒徵兆是：已有實質產出物、已拿到真實的執行回饋、剩餘工作已收斂為局部修補"
    source_quotes:
      - "① 已有實質產出物、② 已拿到真實執行回饋、③ 剩餘工作已收斂為局部修補。"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c4
    role: mechanism
    text: "背後的心智模型是：省錢模型擅長目標明確的局部修補，不擅長從零探索與定位問題；交棒門檻就是把「調查型」任務轉成「實作型」任務"
    source_quotes:
      - "**省錢模型擅長目標明確的局部修補，不擅長從零探索與定位問題**。因此交棒門檻就是把「調查型」任務轉成「實作型」任務"
    anchor_type: 部落格判斷
    importance: 2
    status: normal

  - id: c5
    role: anchor
    text: "壓縮器案例（GLM 交給 Qwen）在 30% 進度交棒失敗、45% 成功，但 45% 交出去的程式一樣是壞的；差別在強模型已追到第一個 token 就出錯，把範圍鎖定在 sign bit 處理與算術編碼，Qwen 接手後重寫該段就解壓正確"
    source_quotes:
      - "三個案例裡最反直覺的是 **(c) 壓縮器（write-compressor，GLM → Qwen）**"
      - "**30% 交棒（失敗）**：編碼器已經能產出壓縮檔，但只知道「解壓會當掉」，整條壓縮管線都可能有問題。"
      - "**45% 交棒（成功）**：強模型**並沒有把編碼器修好**——交出去的程式一樣是壞的！差別只在強模型已經追到「第一個 token 就出錯」，把範圍鎖定在 sign bit 處理與算術編碼。Qwen 接手後直接重寫該段，產出的 2,370 bytes 檔案解壓完全正確。"
    anchor_type: 實驗結果
    comparison_target: "同一條軌跡上 30% 與 45% 兩個交棒切點"
    figures:
      - file: figures/agent-baton/fig4-readiness-case-studies.png
        article: agent-baton
        src: fig4-readiness-case-studies.png
        caption: "圖 4｜同一條軌跡上，較早切點失敗與較晚切點成功的對照：最具啟發性的是 (c) 壓縮器，45% 交棒時編碼器仍是壞的，但錯誤已被鎖定在 sign bit 與算術編碼。（來源：原始論文 Figure 4）"
        sha256: 3d6c41ba10c4b22557c8ecf28b8549512ff76cb75643b9a116684ef225fe79ae
    importance: 2
    status: normal

  - id: c6
    role: mechanism
    text: "算數的回饋不必是測試全綠：已編譯、執行或測試並看到結果就行，失敗也算，條件是它把問題縮小到局部；沒跑測試就當成功、或環境壞掉沒測到，則不算"
    source_quotes:
      - "已編譯、執行或測試並看到結果；**失敗也算**，只要暴露局部問題 | 沒跑測試就當成功；環境壞掉沒測到"
      - "**回饋不必是「測試全綠」，只要它把失敗範圍縮小到局部**"
    anchor_type: 設計參數
    importance: 3
    status: normal

  - id: c7
    role: qualifier
    text: "另外兩個徵兆也有明確的不成立情形：手上是調查筆記、計畫或沒跑過的草稿，不算有實質成果；還在選核心架構、或主體還沒寫，不算剩餘工作已收斂"
    source_quotes:
      - "已有實作、可執行的原型或題目要求的產出物 | 只有調查筆記、計畫或沒跑過的草稿"
      - "只剩局部診斷、修補、強化、驗證或整理輸出 | 還在選核心架構，或主體還沒寫"
    anchor_type: 設計參數
    importance: 3
    status: normal

  - id: c8
    role: evidence
    text: "把「覺得可以就自己交棒」寫進 prompt 並不可靠：DeepSWE 的 113 題裡，GLM-5.3 交了 6 題、Kimi K3 一題都沒交，GPT-5.6 Sol 則每題都交，準確率從單獨跑的 68.1% 掉到 62.8%"
    source_quotes:
      - "論文在 DeepSWE 上實測了 prompt 自行交棒"
      - "GLM-5.3 | 6 / 113 | 54.9%（61.1%）"
      - "Kimi K3 | **0 / 113** | 64.6%（73.5%）"
      - "GPT-5.6 Sol | 113 / 113 | 62.8%（68.1%）"
      - "**讓執行者自己決定退場並不可靠**"
    anchor_type: 實驗結果
    comparison_target: "同一模型不加交棒指令、單獨跑的準確率"
    qualifiers:
      - text: "幾個百分點的差距落在單次執行的雜訊範圍內"
        source_quote: "**全數為單次執行**：論文沒有重複跑分與變異區間，幾個百分點的增減都在雜訊範圍內。"
    importance: 2
    status: normal

  - id: c9
    role: evaluation
    text: "加了自行交棒指令後，Kimi 一題都沒交，準確率卻從 73.5% 掉到 64.6%、成本多 3%；可能是額外指令分心干擾了任務，也可能是單次執行的隨機波動"
    source_quotes:
      - "Kimi 一題都沒交，準確率卻從 73.5% 掉到 64.6%（少了 10 題），成本反而多 3%——要嘛是額外指令分心干擾了任務表現，要嘛反映單次執行的隨機波動。"
    anchor_type: 部落格推論
    comparison_target: "Kimi K3 單獨跑的準確率與成本"
    importance: 4
    status: normal

  - id: c10
    role: mechanism
    text: "外部偵測器像場邊教練：第一棒每跑完一輪，它就把該輪的動作與工具輸出（不含內部推理文字）追加到自己的獨立歷史，再輸出「可以交棒」或「還不行」的二元判斷"
    source_quotes:
      - "第一棒每跑完一輪，外部 2B 偵測器就把該輪的**動作與工具輸出**（不含第一棒的內部推理文字）追加到自己的獨立歷史，回答 `{\"judgement\":\"HANDOFF_NOT_READY\"}` 或 `{\"judgement\":\"HANDOFF_READY\"}`。"
      - "AgentBaton 把判斷抽成「場邊教練」"
    anchor_type: 設計參數
    figures:
      - file: figures/agent-baton/fig5-online-detector-history.png
        article: agent-baton
        src: fig5-online-detector-history.png
        caption: "圖 5｜AgentBaton 線上執行架構：強模型與 2B 偵測器各自維護獨立的對話歷史，避免干擾第一棒推理，並可善用前綴 KV cache 重用壓低延遲。（來源：原始論文 Figure 5）"
        sha256: ee3ffac6f064edb6e792d6229b2cf193494b76c43def7e4ce7df1a638b3eb1c9
    importance: 3
    status: normal

  - id: c11
    role: evidence
    text: "2B 偵測器每輪判斷的延遲，中位數是 338 毫秒、p95 是 1.11 秒"
    source_quotes:
      - "它維護獨立的只追加對話歷史，每輪只讀動作與工具輸出並輸出二元 JSON，中位數延遲 338 毫秒、p95 為 1.11 秒。"
      - "獨立訓練一個 2B 外部偵測器"
    anchor_type: 實驗結果
    comparison_target: "同一偵測器延遲分布的中位數與 p95（非與其他方法比較）"
    importance: 4
    status: normal

  - id: c12
    role: mechanism
    text: "偵測器的訓練標籤由 Codex 事後檢視整條強模型軌跡標出，標註時不看模型推理、最終評分或接手者結果，同一個偵測器可以搭配不同的接手模型"
    source_quotes:
      - "每題隨機挑 2 個強模型跑出共 4,000 條軌跡，交由 Codex 事後檢視整條軌跡的動作與工具輸出，標出三個徵兆最早同時成立的輪次"
      - "標註過程嚴格禁止看模型推理、最終評分或接手者結果——因此同一個偵測器不綁定特定接手模型"
    anchor_type: 設計參數
    qualifiers:
      - text: "標籤沒考慮第二棒有多強，換成更弱的小模型須自行重驗通過率"
        source_quote: "Codex 標註時未考慮第二棒有多強，若換成更弱的小模型須自行重驗通過率。"
    importance: 4
    status: normal

  - id: c13
    role: evaluation
    text: "可遷移的做法是把「該換人、該停止重試、該預算熔斷、該轉交真人」這類決定交給獨立元件，就像後端用獨立的 health check 與 circuit breaker 監控服務；執行 Agent 的優化目標是把任務做完，不是幫你省錢"
    source_quotes:
      - "執行 Agent 的優化目標是把任務做完，不是幫你省錢"
      - "把「該換人、該停止重試、該預算熔斷、該轉交真人」抽出來交給讀 trace 的外部輕量裁判元件，就像後端工程用獨立的 health check 與 circuit breaker 監控服務一樣"
    anchor_type: 部落格判斷
    importance: 2
    status: normal
```

## 名詞補充（通用知識，非 blog 內容）

- p95：95% 的請求都在這個時間內完成
- health check／circuit breaker：後端用來偵測服務是否正常、異常時自動切斷呼叫的機制
- trace：Agent 執行過程的紀錄（動作與工具輸出）
- 算術編碼：一種無失真壓縮的編碼方法；sign bit 是表示正負號的位元
