---
id: always-on-deferred-approval-toctou
title: 延遲工具呼叫讓代理等人類時不卡死，卻打開跨天審批的 TOCTOU：核准抵達時，當初檢查的前提可能已不存在
type_hint: 判斷
context_type: evidence_from_single_source
sources:
  - article: always-on-agents
    article_title: "Always-on Agent 是什麼？常駐代理的長休眠短喚醒架構、記憶與資安拆解"
    url: https://datasciocean.com/ai-concept/always-on-agents/
    sections:
      - 出口：發訊工具化、延遲工具呼叫與跨天審批
      - 延遲工具呼叫：寫入檢查點後放人，不卡死 Worker
      - 跨天審批的陷阱：TOCTOU
      - 上線前的六點設計檢查清單
    first_appearance: true
parent: null
related:
  - always-on-sleep-wake-event-inbox
  - always-on-discernment-start-quiet
  - always-on-security-insider-threat
  - jevact-pre-execution-gate
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 延遲工具呼叫解決了「等人類時不卡死」，卻打開了一個新問題：人類可能好幾天後才按同意，而這段期間外部世界已經變了，當初檢查時成立的條件，執行時已經不成立（TOCTOU）
    source_quotes:
      - "延遲工具呼叫解決了「等人類時不卡死」，卻打開了一個新問題：人類可能好幾天後才按同意，而這段期間外部世界已經變了。"
      - "當初檢查時成立的條件，執行時已經不成立。"
    anchor_type: 部落格推論
    importance: 1
    status: normal
  - id: c2
    role: context
    text: TOCTOU（Time-of-Check to Time-of-Use）指檢查的時間點和真正使用的時間點脫節，當初檢查時成立的條件，執行時已經不成立
    source_quotes:
      - "這就是 **TOCTOU（Time-of-Check to Time-of-Use）**：檢查的時間點和真正使用的時間點脫節，當初檢查時成立的條件，執行時已經不成立。"
    anchor_type: 背景說明
    importance: 2
    status: normal
  - id: c3
    role: context
    text: Anthropic 的延遲工具呼叫（Deferred Tool Calls）：代理呼叫退款這類高風險工具時被權限 Hook 攔下，當前 Run 立刻寫入檢查點並結束、釋放 Worker；系統用互動式審批卡片通知人類，等待期間 Worker 照常處理其他事件；人類按下同意後，核准結果被當成一筆新事件寫回 Event Inbox，再由 Worker 喚醒原本的 Session 續跑
    source_quotes:
      - "代理呼叫高風險工具時，權限 Hook 攔截下來。"
      - "當前 Run 立刻寫入檢查點並結束，釋放 Worker。"
      - "系統透過互動式的審批卡片通知人類，例如用 MCP Apps 在聊天介面裡呈現可以直接按的卡片。這段等待期間，Worker 照常處理其他事件，不會被卡住。"
      - "人類按下同意之後，核准結果被當成一筆新事件寫回 Event Inbox，再由 Worker 喚醒原本的 Session 續跑。"
    anchor_type: 設計參數
    importance: 2
    status: normal
  - id: c4
    role: mechanism
    text: 和計時器一樣，審批結果也走「寫回 Inbox」這條路，所以自動享有去重、單一 Worker 與重試這整套保護
    source_quotes:
      - "和前面的計時器一樣，審批結果也走「寫回 Inbox」這條路，所以它自動享有去重、單一 Worker 與重試這整套保護。"
    anchor_type: 設計參數
    importance: 4
    status: normal
  - id: c5
    role: anchor
    text: 退款示範時間線：Day 1 代理查到訂單是 paid、版本 v3，呼叫退款被權限 Hook 攔下，寫入檢查點、送出審批卡；Day 2 客戶直接打客服專線，真人客服手動完成退款，訂單變成 refunded、版本跳到 v4；Day 4 主管過了 72 小時才點「同意」，審批卡上那筆退款的前提已經不存在
    source_quotes:
      - "**Day 1，檢查並凍結放人。** 代理查到訂單 #9821 的狀態是 `paid`，版本是 v3。它呼叫退款 150 美元，被權限 Hook 攔下，於是把 Session 寫入檢查點、釋放 Worker，送出審批卡"
      - "**Day 2，外部狀態改變。** 客戶等不及，直接打客服專線，真人客服手動完成了退款，訂單變成 `refunded`，版本跳到 v4。TOCTOU 的地雷就在這時埋下了：審批卡上的那筆退款，前提已經不存在。"
      - "**Day 4，人類遲來的核准。** 主管過了 72 小時才點「同意」"
    anchor_type: 部落格舉例
    numeric_kind: non_comparative
    numeric_reason: 示範題
    importance: 3
    status: normal
  - id: c6
    role: mechanism
    text: 四道縱深防線（TTL 時效檢查、樂觀版本鎖、喚醒重查、跟進計時器撤回），任何一道單獨生效就足以擋下重複退款；可以把它們想成層層備援，前面沒設定或失守，後面還有人接手
    source_quotes:
      - "下圖的四道防線（TTL、樂觀版本鎖、喚醒重查、跟進計時器撤回）"
      - "這四道是縱深防禦，任何一道單獨生效就足以擋下這筆重複退款。"
      - "可以把它們想成層層備援，前面沒設定或失守，後面還有人接手"
    anchor_type: 部落格推論
    qualifiers:
      - text: 原文沒有說明跨天狀態過期要怎麼處理；四道防線是本站結合分散式系統實務所做的推論，不是任何一家的官方建議
        source_quote: "原文並沒有說明跨天狀態過期要怎麼處理。下圖的四道防線（TTL、樂觀版本鎖、喚醒重查、跟進計時器撤回）是本站結合分散式系統實務所做的推論，不是任何一家的官方建議。"
    importance: 2
    status: normal
    figures:
    - file: figures/always-on-agents/diagrams/diagram-02-desktop.svg
      article: always-on-agents
      src: diagrams/diagram-02-desktop.svg
      caption: 圖 2｜延遲工具呼叫與跨天審批的 TOCTOU 防護：Day 1 凍結待審動作並綁定預期版本，Day 2 真人客服先退了款，Day 4 遲來的核准被層層攔下。（本站繪製的概念圖，四道防線為本站推論）
      sha256: 89dca062b640f589c94a4f5d9ff48b3f53acddfc69a5cfc5046386f3a1a626c4
  - id: c7
    role: mechanism
    text: 分工原則：金流、寫入這類硬副作用，靠後端的 TTL 與版本鎖確定性地擋死；信件、溝通這類軟語境，則靠注入經過的時間以及喚醒後重新查詢，避免代理拿著過時的認知做事
    source_quotes:
      - "**硬副作用**（金流、寫入）靠後端的 TTL 與版本鎖確定性地擋死；**軟語境**（信件、溝通）則靠注入經過的時間，以及喚醒後重新查詢，避免代理拿著過時的認知做事。"
    anchor_type: 部落格推論
    qualifiers:
      - text: 這套防線與分工是本站推論，不是任何一家的官方建議
        source_quote: "是本站結合分散式系統實務所做的推論，不是任何一家的官方建議"
    importance: 2
    status: normal
  - id: c8
    role: mechanism
    text: 第一道防線 TTL 時效檢查擋在 HTTP Handler、入匣之前：核准已逾時就直接擋回並更新審批卡片，不寫進 Inbox、也不喚醒代理
    source_quotes:
      - "1. TTL 時效檢查 | HTTP Handler，入匣之前 | 先檢查核准是否已逾時，逾時就直接擋回並更新審批卡片，不寫進 Inbox、也不喚醒代理"
    anchor_type: 部落格推論
    importance: 3
    status: normal
  - id: c9
    role: mechanism
    text: 第二道防線樂觀版本鎖擋在執行退款的後端：待審動作在送審時綁定預期版本（expected_v=3）與一把冪等鍵，後端發現預期版本 v3 不等於目前版本 v4，就回傳 409 Conflict 退回 Session，確定性地擋下、絕不重複退款
    source_quotes:
      - "這個待審動作綁定了 `expected_v=3` 和一把冪等鍵。"
      - "2. 樂觀版本鎖 | 執行退款的後端 | 搭配冪等鍵，後端檢查預期版本 v3 不等於目前版本 v4，回傳 `409 Conflict` 退回 Session，確定性地擋下、絕不重複退款"
    anchor_type: 部落格推論
    numeric_kind: non_comparative
    numeric_reason: 示範題
    importance: 3
    status: normal
  - id: c10
    role: mechanism
    text: 第三道防線軟狀態強制重查發生在代理被喚醒續跑時：在上下文注入「已經過了多久」，要求代理重新讀取最新狀態，當成安全煞車
    source_quotes:
      - "3. 軟狀態強制重查 | 代理被喚醒續跑時 | 在上下文注入「已經過了 72 小時」，要求代理重新讀取最新狀態，安全煞車，零重複退款"
    anchor_type: 部落格推論
    importance: 3
    status: normal
  - id: c11
    role: mechanism
    text: 第四道防線綁定跟進計時器：送出審批卡時同步掛上跟進計時器，逾時沒人按就催辦或主動撤回（Void）舊卡片，不讓過期按鈕留在聊天室裡被誤按；它不是在核准抵達時才擋，而是事前主動清掉地雷；但如果它只做了催辦而沒有撤回卡片，或根本沒設定，遲來的核准仍然會抵達
    source_quotes:
      - "4. 綁定跟進計時器 | 審批卡本身 | 送出審批卡時同步掛上 24 小時的跟進計時器；逾時沒人按，就催辦或主動撤回（Void）舊卡片，不讓過期按鈕留在聊天室裡被誤按"
      - "第 4 道防線比較特別，它不是在核准抵達時才擋，而是事前主動清掉地雷，讓過期的核准根本沒機會發生。"
      - "但如果它只做了催辦而沒有撤回卡片，或者根本沒設定，Day 4 的核准仍然會抵達。"
    anchor_type: 部落格推論
    importance: 3
    status: normal
  - id: c12
    role: context
    text: 常駐代理把「醒著幹活」和「開口打擾人類」徹底拆開：發訊是一個明確的工具呼叫，多數情境給代理一個簡單的 send 工具就夠；只有要控管通知節奏（合併低優先更新、避開夜間勿擾），或要做失敗重試與冪等保證時，才需要建一張和 Inbox 鏡像對稱的寄件匣資料表（Outbox）加上派送器
    source_quotes:
      - "在常駐代理裡，「醒著幹活」和「開口打擾人類」必須徹底拆開。Anthropic 與 Rubric Labs 都把發訊改成一個明確的工具呼叫"
      - "多數情境下，給代理一個簡單的 `send` 工具就夠了。只有在兩種需求出現時，才需要正式建一張和 Inbox 鏡像對稱的**寄件匣資料表（Outbox Table）**，加上一個**派送器（Dispatcher）**：一是要控管通知節奏，例如合併多則低優先的更新、避開夜間勿擾時段；二是要做失敗重試與冪等保證。"
    anchor_type: 設計參數
    importance: 4
    status: normal
  - id: c13
    role: evaluation
    text: 上線前檢查：需要人類核准的高危動作，是否走延遲工具呼叫（寫入檢查點後放人、不卡死 Worker）？跨天審批是否加上 TTL 與樂觀版本鎖，防範 TOCTOU？
    source_quotes:
      - "需要人類核准的高危動作，是否走延遲工具呼叫（寫入檢查點後放人、不卡死 Worker）？跨天審批是否加上 TTL 與樂觀版本鎖，防範 TOCTOU？"
    anchor_type: 部落格判斷
    importance: 5
    status: normal
```
