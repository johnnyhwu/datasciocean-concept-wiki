---
id: agent-cost-cache-read-dominates
title: Coding agent 的帳單主角是 cache read 而不是 output：append-only 歷史每回合都被重讀一次
type_hint: 發現
context_type: bound_to_source
sources:
  - article: coding-agents-spend-your-money
    article_title: "AI Coding Agent 把錢花在哪？16,000 條 SWE-bench 軌跡的 Token 成本拆解"
    url: https://datasciocean.com/paper-intro/coding-agents-spend-your-money/
    sections:
      - 實驗怎麼做：16,000 條軌跡從哪來
      - 發現一：Agentic 任務的量級完全不同
      - 帳單的時間軸：Cache Read 才是主角
      - 尖峰從哪裡來
      - 帶回工程現場：三個成本防禦設計
      - 一、Context 垃圾回收
      - 這篇研究不能直接套用的地方
      - 結論
    first_appearance: true
parent: null
related:
  - agent-cost-high-spend-failure-signal
  - agent-cost-upfront-quote-unreliable
  - intermediate-results-out-of-context
  - skillstate-state-replaces-history
  - context-chunk-keep-offload-compress-delete
  - harness-tax-three-cost-sinks
  - compaction-savings-assumed-discount
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 在 OpenHands 上跑 SWE-bench 的 coding agent，成本幾乎完全由 input token 驅動，input 與 output 比例是 153.85 比 1；帳單的主角是 cache read 而不是 output，雖然 output token 的單價大約是 cache read 的 80 倍
    source_quotes:
      - "agentic 任務的 input 與 output 比例是 153.85 比 1。成本幾乎完全由 input token 驅動。"
      - "**帳單的主角是 cache read，不是 output**。"
      - "單價上 output token 大約是 cache read 的 **80 倍**"
    anchor_type: 實驗結果
    comparison_target: 153.85 是 input token 對 output token 的比例；80 倍是 output token 對 cache read 的單價
    qualifiers:
      - text: 16,000 條軌跡全建立在 OpenHands 這種單線、append-only 記憶的框架上；樹狀搜尋、RAG 式記憶檢索或多代理協作的 token 累積與快取命中率會完全不同，數字不能直接搬
        source_quote: "16,000 條軌跡全部建立在 OpenHands 上，那是單線、append-only 記憶的框架。如果你的系統是樹狀搜尋、RAG 式記憶檢索或多代理協作，token 的累積動態與快取命中率會完全不同，這裡的數字不能直接搬。"
      - text: 依階段的成本拆解只以 Claude Sonnet 4.5 為對象
        source_quote: "研究團隊以 Claude Sonnet 4.5 為對象，把軌跡切成五個階段"
    importance: 1
    status: normal

  - id: c2
    role: context
    text: 這項研究讓 8 款前沿模型（Claude Sonnet 3.7 / 4 / 4.5、GPT-5、GPT-5.2、Qwen3-Coder、Kimi-K2、Gemini-3-Pro）在 SWE-bench Verified 的 500 個人類專家篩過的開源 GitHub 任務上，用 OpenHands 框架執行；每個模型每題跑 4 次，共 16,000 條軌跡，再逐回合拆解 token 與成本
    source_quotes:
      - "**資料集是 SWE-bench Verified**，500 個經人類專家篩過的開源 GitHub 任務。"
      - "**Agent 框架是 OpenHands**"
      - "**模型有 8 款**：Claude Sonnet 3.7 / 4 / 4.5、GPT-5、GPT-5.2、Qwen3-Coder-480B-A35B-Instruct、Kimi-K2、Gemini-3-Pro。為了壓下 agent 的隨機性，每個模型每題跑 4 次，500 × 8 × 4 就是 16,000 條軌跡。"
      - "**逐回合換算成美元**"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 2
    status: normal

  - id: c3
    role: context
    text: OpenHands 給模型一個能下 bash、讀檔、跑單元測試的 Linux 環境；所有歷史對話與環境回饋，每一回合都原封不動往後傳，也就是「只增不減」（append-only）的設計
    source_quotes:
      - "給模型一個可互動的 Linux 環境，能下 bash、讀檔、跑單元測試。關鍵細節是：所有歷史對話與環境回饋，每一回合都原封不動往後傳。這個「只增不減」（append-only）的設計"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c4
    role: context
    text: 研究把 token 分成四類：output、non-cached input、cache creation（新內容寫進快取），以及 cache read（每一輪重新讀取已快取的歷史，單價最便宜的一種），並依各家 API 官方定價、含 prompt caching 折扣，逐回合換算成美元
    source_quotes:
      - "**Token 分四類**：output、non-cached input、cache creation（新內容寫進快取），以及 cache read（每一輪重新讀取已快取的歷史，單價最便宜的一種）。"
      - "**逐回合換算成美元**：依各家 API 官方定價計算，含 prompt caching 折扣。"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c5
    role: anchor
    text: Agentic coding 的 token 消耗約是單輪程式推理（丟一題、回一個答案）的 3500 倍、多輪程式對話（來回討論但不實際執行）的 1200 倍，差了三個數量級
    source_quotes:
      - "Agentic coding 的 token 消耗，是單輪程式推理（丟一題、回一個答案）的約 **3500 倍**，是多輪程式對話（來回討論但不實際執行）的約 **1200 倍**。這不是「比較貴」，是差了三個數量級。"
    anchor_type: 實驗結果
    comparison_target: 單輪程式推理與多輪程式對話的 token 消耗
    figures:
      - file: figures/coding-agents-spend-your-money/fig1-cost-magnitude.png
        article: coding-agents-spend-your-money
        src: fig1-cost-magnitude.png
        caption: 圖 1｜三類程式任務的成本量級。Agentic coding 的 input/output 比例高達 153.85，差距主要來自 input token。（原論文 Figure 1）
        sha256: 643c4cc5fa6157f1e702992471ea7ae6be2222dfbb8085e35314faea20e34cac
    importance: 2
    status: normal

  - id: c6
    role: mechanism
    text: input 會滾雪球：每一回合的工具回饋與程式碼變更都疊進下一輪的 prompt，回合數線性成長、每回合要重讀的歷史也線性成長，累積的 input 是二次方成長
    source_quotes:
      - "原因是滾雪球。"
      - "每一回合的工具回饋、每一次程式碼變更，都疊進下一輪的 prompt。回合數線性成長，每回合要重讀的歷史也線性成長，所以累積的 input 是二次方成長。"
    anchor_type: 部落格推論
    importance: 2
    status: normal

  - id: c7
    role: anchor
    text: 單價最便宜的 cache read 會變成帳單最大塊，是因為它被重複太多次：假設回顧一個字 1 元、寫一個字 80 元，模型每輪重看 15 萬字歷史要花 15 萬元，這一輪只寫 500 字程式碼的寫作成本是 4 萬元
    source_quotes:
      - "假設「回顧一個字」1 元、「寫一個字」80 元。模型每一輪都要重看前面累積的 15 萬字歷史，回顧就花 15 萬元；這一輪只寫了 500 字程式碼，寫作成本 4 萬元。單價最便宜的那一項，因為被重複太多次，變成帳單上最大的一塊。"
    anchor_type: 部落格舉例
    comparison_target: 同一輪的寫作（output）成本 4 萬元對回顧（cache read）成本 15 萬元，單價假設為 80 比 1
    importance: 2
    status: normal

  - id: c8
    role: evidence
    text: 以 Claude Sonnet 4.5 的軌跡切成五個階段，Fix（修改程式碼、除錯迭代）佔總回合數 33.53%、Explore（搜尋程式碼、找根本原因）佔 30.37%，兩者加起來接近三分之二；Setup、Validate、Closeout 分別佔 9.98%、16.59%、9.53%
    source_quotes:
      - "研究團隊以 Claude Sonnet 4.5 為對象，把軌跡切成五個階段"
      - "Setup | 任務規劃、環境設定、初步重現問題 | 9.98%"
      - "Explore | 搜尋程式碼、查看檔案、找根本原因 | 30.37%"
      - "Fix | 修改程式碼、除錯迭代、修補 patch | 33.53%"
      - "Validate | 跑測試、回歸檢查、驗證 | 16.59%"
      - "Closeout | 最終檢查、清理、輸出總結 | 9.53%"
      - "Fix 與 Explore 加起來接近三分之二。"
    anchor_type: 實驗結果
    comparison_target: Claude Sonnet 4.5 軌跡的總回合數
    importance: 3
    status: normal

  - id: c8b
    role: evidence
    text: 以 Claude Sonnet 4.5 的軌跡來看，在 Setup、Explore、Fix、Validate、Closeout 五個階段裡，cache read 的總花費都佔最大宗
    source_quotes:
      - "研究團隊以 Claude Sonnet 4.5 為對象，把軌跡切成五個階段"
      - "但在五個階段裡，**cache read 的總花費都佔最大宗**。"
    anchor_type: 實驗結果
    figures:
      - file: figures/coding-agents-spend-your-money/fig8-phase-cost.png
        article: coding-agents-spend-your-money
        src: fig8-phase-cost.png
        caption: 圖 7｜各階段的 token 用量（左）與實際成本（右）。不論哪個階段，cache read 都主導了帳單。（原論文 Figure 8）
        sha256: 8197bdb4b1f939d1eba835c3909af2b0181fbd9440ab1d7c8a1f3a8e40eedb55
    importance: 4
    status: pending_author_confirmation

  - id: c9
    role: mechanism
    text: 單一軌跡（astropy-7336）的逐回合成本不是平順上升，而是一條隨 context 累積穩定變大的 cache read 基線，加上幾根由引入全新內容的動作造成的尖峰：讀進大檔案、建立新檔、跑測試噴出大量 error log、最後的總結；input 吃重的回合來自工具回傳的新內容，output 吃重的回合來自 agent 自己的推理與產生腳本
    source_quotes:
      - "把單一軌跡（astropy-7336）的成本畫成逐回合時間序列（原論文 Figure 9），它不是平順上升的曲線，而是一條穩定上升的基線加上幾根很高的尖峰。基線是 cache read，隨 context 累積而穩定變大；尖峰則對應到**引入全新內容**的動作：讀進一個大檔案、建立新檔、跑測試噴出一大坨 error log、最後的總結。"
      - "input 吃重的回合來自工具回傳的新內容（查看新檔案、跑測試、清理），output 吃重的回合來自 agent 自己的推理與產生腳本。"
    anchor_type: 實驗結果
    numeric_kind: non_comparative
    numeric_reason: 名稱
    importance: 3
    status: normal

  - id: c10
    role: mechanism
    text: 因為尖峰綁定在特定動作類型上，成本尖峰是可以預測、也可以主動迴避的
    source_quotes:
      - "也因為尖峰綁定在特定動作類型上，**成本尖峰是可以預測、也可以主動迴避的**。"
    anchor_type: 部落格推論
    importance: 3
    status: normal

  - id: c11
    role: evaluation
    text: 對應 cache read 主導帳單，可以做 Context 垃圾回收：把 prompt 當成需要管理的記憶體，而不是只能往後寫的日誌；在階段轉換時主動刪掉 Explore 階段 cat、grep 吐出、之後大多沒用的中介回饋，並在準備動手改 code 時把前面的探勘對話壓成低成本 summary，只留關鍵錯誤原因與鎖定的目標檔案行數
    source_quotes:
      - "**對應的發現**：cache read 主導帳單，而它之所以那麼大，是因為 append-only 的 prompt 把歷史無差別往後打包。"
      - "把 prompt 當成需要管理的記憶體，而不是只能往後寫的日誌。"
      - "Explore 階段跑的那些 `cat`、`grep` 吐出來的長程式碼與目錄樹，進入 Fix 與 Validate 之後大多沒用了。在階段轉換時主動把這些中介回饋從歷史裡刪掉。"
      - "agent 分析完、準備動手改 code 時，對前面的探勘對話做一次低成本 summary，只留下關鍵錯誤原因與鎖定的目標檔案行數。"
    anchor_type: 部落格判斷
    qualifiers:
      - text: 這是 blog 作者從論文發現推導出的設計，不是論文提出或實測的方法
        source_quote: "下面三個做法是我從這些發現推導出來的，不是論文提出的方法"
    importance: 3
    status: normal

  - id: c12
    role: anchor
    text: blog 的示意：探索階段的 prompt 堆了系統提示詞、問題描述、10 次 grep 結果與 2 個檔案的完整程式碼，約 150k；轉到修復階段觸發 Context GC 後，只留系統提示詞、目標問題總結與鎖定檔案的目標程式碼區段，約 15k；省下的是後面每一回合都要再付一次的 cache read
    source_quotes:
      - "(系統提示詞) + (問題描述) + (10 次 grep 結果) + (2 個檔案的完整程式碼)"
      - "--> Context 體積約 150k"
      - "(系統提示詞) + (目標問題總結) + (僅鎖定檔案的目標程式碼區段)"
      - "--> Context 體積約 15k"
      - "省下來的，就是後面每一回合都要再付一次的 cache read。"
    anchor_type: 部落格舉例
    comparison_target: 壓縮前探索階段的 context 體積（約 150k）
    qualifiers:
      - text: 這是 blog 作者推導的設計示意，不是論文實測數字
        source_quote: "下面三個做法是我從這些發現推導出來的，不是論文提出的方法"
    importance: 4
    status: normal

  - id: c13
    role: evaluation
    text: Context 垃圾回收的代價是 summary 可能漏掉之後才發現重要的細節，所以壓縮前最好保留「被丟掉的內容可以用工具重新讀回」的退路
    source_quotes:
      - "代價是 summary 可能漏掉之後才發現重要的細節，所以壓縮前最好保留「被丟掉的內容可以用工具重新讀回」的退路。"
    anchor_type: 部落格判斷
    importance: 3
    status: normal

  - id: c14
    role: qualifier
    text: SWE-bench 是純 Python，單元測試跑得快、環境也輕；換成 Java、C++ 這種編譯繁重的語言或需要瀏覽器渲染的前端任務，工具回饋的時間與 error log 體積都會更大，成本動態只會比論文呈現的更極端
    source_quotes:
      - "**SWE-bench 是純 Python**。Python 的單元測試跑得快、環境也輕。換成 Java、C++ 這種編譯繁重的語言，或需要瀏覽器渲染的前端任務，工具回饋的時間與 error log 的體積都會更大，成本動態只會比論文呈現的更極端。"
    anchor_type: 部落格推論
    importance: 4
    status: normal
```
