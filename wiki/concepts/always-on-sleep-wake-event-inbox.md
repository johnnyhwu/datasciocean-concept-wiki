---
id: always-on-sleep-wake-event-inbox
title: Always-on 是使用者的體感，休眠才是系統的常態：一切事件先進 Event Inbox，由單一 Worker 喚醒做完一輪就睡
type_hint: 方法
context_type: evidence_from_single_source
sources:
  - article: always-on-agents
    article_title: "Always-on Agent 是什麼？常駐代理的長休眠短喚醒架構、記憶與資安拆解"
    url: https://datasciocean.com/ai-concept/always-on-agents/
    sections:
      - 為什麼常駐代理到 2026 年底才真正跑通
      - Always-on Agent 是什麼？四種容易混淆的代理形態
      - 核心執行架構：一個事件從進門到收尾
      - 入口、喚醒與併發控制
      - 不爆視窗：Run 與 Session 分離，加上固定前綴快取
      - 不卡死：子代理分派與代理自己管上下文
      - 工程深挖：foldContext 會不會把 Prompt Cache 打爛？
      - 不重做：Durable Execution 與大腦／雙手解耦
      - 不燒待機費：Actor Model 的休眠經濟
      - 結論
    first_appearance: true
parent: null
related:
  - always-on-deferred-approval-toctou
  - persistent-agent-goal-engineering
  - always-on-memory-anti-rot
  - always-on-discernment-start-quiet
  - always-on-security-insider-threat
  - context-edit-cost-by-position
  - context-chunk-keep-offload-compress-delete
  - clm-context-as-editable-file
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: Always-on 是使用者的體感，休眠才是系統的常態：常駐代理絕大部分時間都在休眠、Token 消耗是零，只有事件抵達或計時器到期時才醒來執行一個回合（Run），結束後馬上沉睡
    source_quotes:
      - "Always-on 是使用者的體感，休眠才是系統的常態。"
      - "實際上，常駐代理絕大部分時間都在休眠，Token 消耗是零；只有事件抵達或計時器到期時，它才醒來執行一個**回合（Run）**，結束後馬上沉睡。"
    anchor_type: 部落格判斷
    importance: 1
    status: normal
  - id: c2
    role: context
    text: Always-on Agent（常駐型代理）是一種體感上 24/7 在線、底層卻「長休眠、短喚醒」的 AI 代理；它和環境觸發代理（Ambient Agent）最大的差別，是會自己設鬧鐘叫醒自己，而環境觸發代理只會被動等 Webhook 或開發者寫死的 Cron
    source_quotes:
      - "Always-on Agent（常駐型代理）是一種體感上 24/7 在線、底層卻「長休眠、短喚醒」的 AI 代理：它平常不消耗任何 Token，只在外部事件抵達或自己設定的計時器到期時醒來執行一個回合，做完立刻休眠。它和環境觸發代理最大的差別，是會自己設鬧鐘叫醒自己。"
      - "被動等 Webhook 或開發者寫死的 Cron 才醒來，不會自己排程"
    anchor_type: 部落格考證
    numeric_kind: non_comparative
    numeric_reason: 定義
    importance: 2
    status: normal
  - id: c3
    role: context
    text: 如果代理真的整天掛著一個 while 迴圈空燒 Token，成本和上下文視窗都會立刻失控
    source_quotes:
      - "如果代理真的 24 小時掛著一個 `while` 迴圈空燒 Token，成本和上下文視窗都會立刻失控。"
    anchor_type: 部落格推論
    importance: 3
    status: normal
  - id: c4
    role: context
    text: 讓 Slack Webhook、GitHub 事件和使用者訊息各自直接呼叫代理迴圈的天真寫法，會撞上四個經典事故：Webhook 等不到回應而逾時狂重試、事件只存在記憶體裡、當機就掉單、兩筆事件同時進來造成競態條件，以及每則無關通知都叫醒昂貴主模型而燒光 Token
    source_quotes:
      - "先想像最天真的寫法：Slack Webhook、GitHub 事件和使用者訊息各自直接呼叫代理迴圈。很快就會撞上四個經典事故："
      - "**Webhook 逾時狂重試**：代理一跑就是幾十秒，對方等不到 `200 OK`，於是不斷重送。"
      - "**當機就掉單**：事件只存在於記憶體裡的呼叫中，Process 一掛就消失。"
      - "**競態條件（Race Condition）**：兩筆事件同時進來，開出兩個迴圈，互相覆寫記憶或重複寄信。"
      - "**雜訊燒光 Token**：每則無關通知都叫醒昂貴的主模型。"
    anchor_type: 部落格推論
    importance: 3
    status: normal
  - id: c5
    role: mechanism
    text: Anthropic 的事件收件匣（Event Inbox）由一張持久化資料表、一個 HTTP 處理器（Handler）和一個背景工作者（Worker）組成；Handler 只依來源端的 event_id 去重、寫入一列、立刻回傳 200 OK，解掉逾時重試與當機掉單；像 Prompt Injection 檢查這種耗時驗證不卡在 Handler，留到代理真正執行時再做
    source_quotes:
      - "收件匣由三個部分組成：一張持久化資料表（建議從每人一張收件匣起步）、一個 HTTP 處理器（Handler），以及一個背景工作者（Worker）。Handler 只做最輕的事：依來源端的 `event_id` 去重、寫入新的一列，然後立刻回傳 `200 OK`。這一步解掉**逾時重試**（Handler 馬上回應）與**當機掉單**（事件先寫進資料表才回覆）。Anthropic 特別強調，像 Prompt Injection 檢查這種耗時的驗證不要卡在 Handler，應該留到代理真正執行時再做。"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 名稱
    importance: 2
    status: normal
    figures:
    - file: figures/always-on-agents/diagrams/diagram-01-desktop.svg
      article: always-on-agents
      src: diagrams/diagram-01-desktop.svg
      caption: 圖 1｜六家工程架構的整合全景：外部的非同步雜訊、自設鬧鐘與人類審批全部收斂進 Event Inbox，經單一活躍 Worker 進入具備斷點續跑能力的執行核心，收尾後立刻休眠歸零。（本站整合六篇文章繪製的概念圖）
      sha256: 06527032d922a1aaefac8296f0bf039cc942c73d39744eb91d164cb4df78d41d
  - id: c6
    role: mechanism
    text: Rubric Labs 在叫醒主模型之前，先讓便宜的輕量小模型（System 1）對通知做二元分類：促銷廣告或無關群組的訊息標為 unimportant、留給之後的批次掃描，只有 important 的事件才立刻喚醒 Worker，解掉雜訊燒光 Token
    source_quotes:
      - "**System 1 小模型的噪音分流**（Rubric Labs）"
      - "便宜的小模型負責反射式分流，昂貴的主模型才是深思的那一個。在叫醒主模型之前，先讓輕量小模型對通知做二元分類：促銷廣告或無關群組的訊息標為 `unimportant`，留給之後的批次掃描；只有 `important` 的事件才立刻喚醒 Worker。這一步解掉**雜訊燒光 Token**。"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 名稱
    importance: 3
    status: normal
  - id: c7
    role: mechanism
    text: 收件匣是唯一的真相來源，一張收件匣同一時間只允許一個活躍 Worker；Worker 醒來先撈出所有 pending 事件，當機了新 Worker 可以重新撈取重試；使用者短時間內連發好幾句話，Worker 會把它們批次合併成一個 Run，再決定路由回舊的會話（Session）還是開新 Session，解掉競態條件
    source_quotes:
      - "收件匣是唯一的真相來源（Source of Truth）。Worker 醒來後，先撈出所有 `pending` 的事件；如果中途當機，新的 Worker 可以重新撈取、重試。一張收件匣同一時間只允許一個活躍 Worker。如果使用者 5 秒內連發三句話，Worker 會把它們批次合併（Batching）成一個 Run，再決定要路由回舊的**會話（Session）**，還是開一個新 Session。這一步解掉**競態條件**。"
    anchor_type: 設計參數
    importance: 2
    status: normal
  - id: c8
    role: mechanism
    text: 計時器也走同一個漏斗：排程器輪詢到期的計時器時不直接啟動代理，而是往 Event Inbox 寫入一筆新事件再喚醒 Worker，這樣一來所有來源都共用同一套鎖定與重試管線；也因為計時器同樣走 Event Inbox，加上「自己設鬧鐘」這個能力，幾乎不需要改動既有的鎖定與重試設計
    source_quotes:
      - "背景的**排程器**（Scheduler）輪詢到期的計時器時，並不直接啟動代理，而是往 Event Inbox 寫入一筆新事件、再喚醒 Worker。這樣一來，所有來源都共用同一套鎖定與重試管線。"
      - "也因為計時器同樣走 Event Inbox，加上「自己設鬧鐘」這個能力，幾乎不需要改動既有的鎖定與重試設計。"
    anchor_type: 設計參數
    importance: 3
    status: normal
  - id: c9
    role: mechanism
    text: Anthropic 把一次喚醒做的事（Run）和一段持續的對話脈絡（Session）分開；每個 Run 開場都要載入 System Prompt、工具定義與記憶索引這筆固定開銷，應保持精簡並套用 Prompt Caching 壓低成本
    source_quotes:
      - "Anthropic 把「一次喚醒做的事」（Run）和「一段持續的對話脈絡」（Session）分開。每個 Run 開場都要載入一筆固定開銷：System Prompt、工具定義，以及記憶索引。這段固定前綴應該保持精簡，並套用 Prompt Caching 壓低成本。"
    anchor_type: 設計參數
    importance: 4
    status: normal
  - id: c10
    role: mechanism
    text: Rubric Labs 不讓外部程式在半路硬壓縮上下文（那會切斷代理正在進行的思考），而是每一輪告訴代理目前的 Token 水位，並提供 foldContext（把一段舊的推理與工具呼叫換成代理自己寫的摘要）與 dropContext（直接丟棄那一段）兩個工具讓代理自己處理；代理通常會在任務告一段落的空檔才自行折疊
    source_quotes:
      - "Rubric Labs 的選擇是**不讓外部程式在半路硬壓縮上下文**，因為那會切斷代理正在進行的思考。"
      - "每一輪都告訴代理目前的 Token 水位"
      - "提供兩個工具讓代理自己處理：`foldContext` 把一段舊的推理與工具呼叫，替換成代理自己寫的摘要；`dropContext` 則直接丟棄那一段。"
      - "代理通常會在任務告一段落（lull）的空檔，才自行折疊。"
    anchor_type: 設計參數
    importance: 4
    status: normal
  - id: c11
    role: evaluation
    text: Prompt Cache 是「前綴」快取，從被改動的位置開始，後面所有內容的快取都會失效、必須重寫；所以代理折疊上下文的尾巴很便宜，挖掉中間很貴
    source_quotes:
      - "Prompt Cache 是「前綴」快取。從被改動的那個位置開始，後面所有內容的快取都會失效、必須重寫。所以折疊**尾巴**很便宜（後面沒有東西了），挖掉**中間**很貴（後面整段都要重寫）。"
    anchor_type: 部落格推論
    qualifiers:
      - text: Rubric Labs 原文沒有分析快取失效的成本；後面的帳本是本站為說明取捨設計的示意計算，數字不是任何一家的實測
        source_quote: "Rubric Labs 原文並沒有分析快取失效的成本，只觀察到代理在實務上多半是在任務空檔才動手折疊。以下的帳本是本站為了說明取捨而設計的示意計算，數字不是任何一家的實測。"
    importance: 3
    status: normal
  - id: c12
    role: anchor
    text: 示意帳本情境 A：對話尾巴塞了 40K 工具輸出、總長 50K，代理把這 40K 折成 2K 摘要後再續跑 20 輪，等效成本從不折疊的 100K 降到 26.5K，省下 73.5K
    source_quotes:
      - "代理剛做完任務 A，對話尾巴塞了 40K 的工具輸出，總長 50K。它把這 40K 折成 2K 的摘要，然後再續跑 20 輪。"
      - "等效成本從 100K 降到 26.5K，省下 73.5K。"
    anchor_type: 數學推導
    comparison_target: 不折疊、照樣續跑 20 輪的等效成本（100K）
    qualifiers:
      - text: 假設固定前綴 10K 並穩定命中快取，快取讀取費率是原價 0.1 倍、寫入 1.25 倍，成本換算成以原價計的 Token 數
        source_quote: "假設固定前綴是 10K Token，並且穩定命中快取；快取讀取的費率是原價的 0.1 倍，快取寫入是 1.25 倍。以下的「成本」都換算成以原價計的 Token 數。"
    importance: 4
    status: normal
  - id: c13
    role: anchor
    text: 示意帳本情境 B：60K 的對話裡把中間 5K 舊任務 dropContext 丟掉，後面 45K 全部失去前綴快取，下一輪要多付 56.25K 的重寫費，而每輪只省 0.5K 讀取費；要再跑 112 輪以上才補得回來，在那之前這次清理都是淨虧損
    source_quotes:
      - "對話已經長到 60K，組成是 10K 前綴、5K 的舊任務，以及 45K 正在進行的工作。如果這時把中間那 5K 用 `dropContext` 丟掉，它後面的 45K 全部失去前綴快取，下一輪立刻要多付一筆重寫費："
      - "的讀取費。照同樣的假設換算，要再跑 112 輪以上，每輪省下的 0.5K 才補得回這次 56.25K 的重寫費"
      - "在那之前，這次清理都是淨虧損。"
    anchor_type: 數學推導
    comparison_target: 丟掉中間 5K 後每輪省下的 0.5K 讀取費
    qualifiers:
      - text: 假設快取讀取費率是原價 0.1 倍、寫入 1.25 倍
        source_quote: "快取讀取的費率是原價的 0.1 倍，快取寫入是 1.25 倍"
    importance: 4
    status: normal
  - id: c14
    role: evaluation
    text: 由兩個情境推出三道實務護欄（本站推論，不是原文建議）：引導工具只折疊剛結束的尾部區間、不回頭挖對話前半段；設定 Token 水位線與冷卻時間，確保重寫成本能被後續輪次攤提；重活優先交給子代理分派，讓髒輸出根本不進主線
    source_quotes:
      - "從這兩個情境，可以推出三道實務護欄（這是本站的推論，不是原文的建議）："
      - "引導工具只折疊剛結束的尾部區間，不要回頭挖對話的前半段。"
      - "設定 Token 水位線與冷卻時間（例如超過 50K 才開放整理），確保重寫成本能被後續的輪次攤提。"
      - "重活優先交給子代理分派，讓那 40K 的髒輸出根本不進主線。"
    anchor_type: 部落格推論
    importance: 5
    status: normal
  - id: c15
    role: mechanism
    text: Vercel／Inngest 的持久化執行（Durable Execution）把每一次 LLM 呼叫和工具呼叫都封裝成可持久化的 Step 並即時寫入檢查點；容器中途被回收，重啟後透過重播（Replay）直接讀取前面步驟的快取結果，不重新呼叫模型、也不重新送出外部 API，所以動作不會重做
    source_quotes:
      - "Vercel／Inngest 的**持久化執行（Durable Execution）**，把每一次 LLM 呼叫和工具呼叫都封裝成一個可持久化的 Step，並且即時寫入檢查點（Checkpoint）。"
      - "重啟之後，系統透過重播（Replay）直接讀取前兩步的快取結果，不重新呼叫模型，也不重新送出外部 API，所以會議不會被取消兩次，雞湯也不會點兩碗。"
    anchor_type: 設計參數
    importance: 3
    status: normal
  - id: c16
    role: mechanism
    text: Cloudflare 讓每個代理對應一顆 Durable Object（Actor Model 的實作）：天生單執行緒、自帶專屬的嵌入式 SQLite；Run 結束後進入休眠，算力計費歸零，喚醒延遲只有毫秒級，讓大量常駐代理、同時只有少數在活動的規模在商業成本上成立
    source_quotes:
      - "Cloudflare 讓每個代理對應一顆 Durable Object，正是這種模型的實作：Durable Object 天生是單執行緒，而且自帶一個專屬的嵌入式 SQLite，剛好呼應前面「單一 Worker 消滅競態」的需求。Run 結束後，它進入**休眠（Hibernation）**，算力計費歸零；喚醒延遲只有毫秒級。這讓「一萬個常駐代理、同一時間只有 1% 在活動」這種規模，在商業成本上成立。"
    anchor_type: 設計參數
    importance: 3
    status: normal
  - id: c17
    role: anchor
    text: 常駐代理到 2026 年底才跑通，第一個硬條件是長週期任務的單位成本大幅下降：Anthropic 指出在長週期寫程式的基準測試上，Opus 5.5 每解完一個任務的成本比 Opus 5 下降 78%，遠高於一般短任務工作負載 40% 的降幅
    source_quotes:
      - "到了 2026 年底，各家能同步把常駐／持久型代理推上產線，是因為三個硬條件同時到位"
      - "**長週期任務的單位成本大幅下降。** Anthropic 指出，模型變聰明的意思是少繞遠路，而越長的任務受惠越多。在長週期寫程式的基準測試上，Opus 5.5 每解完一個任務的成本比 Opus 5 下降了 78%，遠高於一般短任務工作負載 40% 的降幅。"
    anchor_type: 官方宣稱
    comparison_target: Opus 5 每解完一個任務的成本（對照：一般短任務工作負載的降幅為 40%）
    importance: 4
    status: normal
  - id: c18
    role: evaluation
    text: 六家做法收斂起來的第一件事，是把外部事件、計時器、心跳、審批結果一切都變成可以去重、可以重播的 Inbox 事件，讓單一 Worker 和步驟級 Checkpoint 去處理競態、當機與重做
    source_quotes:
      - "第一，把一切（外部事件、計時器、心跳、審批結果）都變成可以去重、可以重播的 Inbox 事件，讓單一 Worker 和步驟級 Checkpoint 去處理競態、當機與重做"
    anchor_type: 部落格判斷
    importance: 2
    status: normal
```
