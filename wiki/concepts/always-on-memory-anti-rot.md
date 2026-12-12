---
id: always-on-memory-anti-rot
title: 常駐代理的記憶只存查不回來的東西、索引先行按需讀，再靠覆寫鏈與離線整理防止腐爛
type_hint: 方法
context_type: evidence_from_single_source
sources:
  - article: always-on-agents
    article_title: "Always-on Agent 是什麼？常駐代理的長休眠短喚醒架構、記憶與資安拆解"
    url: https://datasciocean.com/ai-concept/always-on-agents/
    sections:
      - 不爆視窗：Run 與 Session 分離，加上固定前綴快取
      - 記憶系統：只存查不回來的東西，並且防止腐爛
      - 檔案式記憶與分層載入
      - 防腐爛：兩招維護加一道資安鎖
      - 上線前的六點設計檢查清單
    first_appearance: true
parent: null
related:
  - always-on-sleep-wake-event-inbox
  - always-on-discernment-start-quiet
  - single-loop-progressive-disclosure
  - evoontology-query-over-prompt-stuffing
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 常駐代理的記憶只存「查不回來的東西」，依內容分類、只有非帶不可的每次載入、其餘索引先行按需讀取；再靠過時覆寫鏈與離線整理（Dreaming）兩招維護，不讓記憶隨時間腐爛
    source_quotes:
      - "它立下一條鐵律：**只存「查不回來的東西」**。"
      - "整體的原則是漸進揭露：只有非帶不可的東西才每次都載入，其餘先放索引，需要時再讀。"
      - "為了不讓記憶隨時間腐爛，業界目前靠兩招維護機制，再加上一道資安鎖："
    anchor_type: 部落格考證
    importance: 1
    status: normal
  - id: c2
    role: context
    text: 最天真的做法是把每次對話的摘要無腦塞進資料庫、每次喚醒再全部撈出來；不出兩週就會出現三種災難：固定開銷爆炸、新舊事實互相打架，以及代理反覆提醒同一件事
    source_quotes:
      - "最天真的做法，是把每次對話的摘要無腦塞進資料庫，每次喚醒再全部撈出來。不出兩週就會出現三種災難：固定開銷爆炸、新舊事實互相打架，以及代理反覆提醒同一件事。"
    anchor_type: 部落格推論
    importance: 2
    status: normal
  - id: c3
    role: mechanism
    text: Anthropic 把記憶抽象成一個檔案目錄，底層可以對應資料庫或物件儲存；如果資料本來就住在 Jira 或 CRM 裡，記憶只存一個指標（Pointer），不複製全文
    source_quotes:
      - "Anthropic 的解法是把記憶抽象成一個檔案目錄，底層可以對應資料庫或物件儲存。"
      - "如果資料本來就住在 Jira 或 CRM 裡，記憶只存一個指標（Pointer），不複製全文。"
    anchor_type: 設計參數
    importance: 2
    status: normal
  - id: c4
    role: mechanism
    text: 使用者指令（長期行為規範，例如寄信前一定要先審批）每個 Run 都強制載入，因為使用者不在場盯著，規則必須跨回合延續
    source_quotes:
      - "使用者指令（User Instructions） | 長期的行為規範，例如「寄信前一定要先審批」 | 每個 Run 都強制載入，因為使用者不在場盯著，規則必須跨回合延續"
    anchor_type: 設計參數
    importance: 3
    status: normal
  - id: c5
    role: mechanism
    text: 使用者筆記（角色、偏好、歷次糾正）長大後拆成多個小檔，開場只載入索引、需要時再按需讀檔；任務進度同樣索引先行，接手特定任務時才拉進上下文
    source_quotes:
      - "使用者筆記（User Notes） | 角色、偏好、歷次的糾正紀錄 | 長大後拆成多個小檔；開場只載入索引（Index），需要時再按需讀檔"
      - "任務進度（Task Progress） | 長期任務已完成與待辦的項目 | 同樣索引先行，接手特定任務時才拉進上下文"
    anchor_type: 設計參數
    importance: 3
    status: normal
  - id: c6
    role: mechanism
    text: 歷史發訊（代理已經向使用者報告過的內容）開場載入最近幾則或一份獨立紀錄檔，避免跨 Session 重複碎念
    source_quotes:
      - "歷史發訊（Past Messages） | 代理已經向使用者報告過的內容 | 開場載入最近幾則，或是一份獨立的紀錄檔，避免跨 Session 重複碎念"
    anchor_type: 設計參數
    importance: 3
    status: normal
  - id: c7
    role: evaluation
    text: 分層載入正好對應三種災難：索引先行壓住固定開銷，歷史發訊防止重複提醒，至於新舊事實打架，則要靠維護機制
    source_quotes:
      - "這張表正好對應前面的三種災難：索引先行壓住固定開銷，歷史發訊防止重複提醒，至於新舊事實打架，則要靠接下來的維護機制。"
    anchor_type: 部落格考證
    importance: 2
    status: normal
  - id: c8
    role: mechanism
    text: 過時覆寫鏈（Supersession Chains，出自 Cloudflare）：新事實推翻舊事實時，既不粗暴地刪除舊紀錄，也不讓兩條並存打架，而是明確標記「新記憶覆寫了舊記憶」；檢索時只呈現最新有效的事實，同時保留完整的稽核軌跡
    source_quotes:
      - "**過時覆寫鏈（Supersession Chains）**，出自 Cloudflare 的 *Agents that remember*。當新事實推翻舊事實時，既不粗暴地刪除舊紀錄，也不讓兩條並存打架，而是明確標記「新記憶覆寫了舊記憶」。檢索時只呈現最新有效的事實，同時保留完整的稽核軌跡。"
    anchor_type: 設計參數
    importance: 2
    status: normal
  - id: c9
    role: mechanism
    text: 離線整理又稱做夢（Dreaming，出自 Anthropic）：代理閒置時由背景任務回顧過去多輪 Session，淘汰過期的條目，並提煉只有跨回合才看得出來的規律，例如使用者連續三次把週五下午的會議改期
    source_quotes:
      - "**離線整理，又稱做夢（Dreaming）**，出自 Anthropic。代理閒置時，由背景任務回顧過去多輪的 Session，負責兩件事：淘汰過期的條目，以及提煉只有跨回合才看得出來的規律，例如「使用者連續三次把週五下午的會議改期」。"
    anchor_type: 設計參數
    importance: 2
    status: normal
  - id: c10
    role: mechanism
    text: 防記憶投毒的唯讀鎖（出自 Anthropic Managed Agents）：代理讀取陌生網頁、公開 Issue 這類外部不可信內容時，把記憶庫切換成唯讀，防止攻擊者透過 Prompt Injection 把惡意指令永久寫進記憶
    source_quotes:
      - "**防記憶投毒的唯讀鎖（Read-only Lock）**，出自 Anthropic Managed Agents。當代理讀取外部不可信的內容（例如陌生網頁、公開的 Issue）時，把記憶庫切換成唯讀，防止攻擊者透過 Prompt Injection 把惡意指令永久寫進記憶。"
    anchor_type: 設計參數
    importance: 3
    status: normal
  - id: c11
    role: mechanism
    text: Session 太長時壓縮舊訊息或另開新 Session 都會掉細節，所以重要資訊必須在過程中就先寫進外部記憶，而不是寄望上下文會一直留著它
    source_quotes:
      - "Session 變得太長時，可以壓縮舊訊息，也可以另開新 Session，但兩種做法都會掉細節。所以重要的資訊必須在過程中就先寫進外部記憶，而不是寄望上下文會一直留著它。"
    anchor_type: 設計參數
    importance: 3
    status: normal
  - id: c12
    role: context
    text: LangChain 補充記憶內容的三種來源：初始的種子文件、人類對草稿的即時糾正，以及延遲回傳的真實結果（Delayed Outcomes），例如一週之後才確認某封開發信到底有沒有成交
    source_quotes:
      - "LangChain 補充了三種來源：初始的種子文件、人類對草稿的即時糾正，以及**延遲回傳的真實結果（Delayed Outcomes）**，例如一週之後才確認某封開發信到底有沒有成交。"
    anchor_type: 設計參數
    importance: 4
    status: normal
```
