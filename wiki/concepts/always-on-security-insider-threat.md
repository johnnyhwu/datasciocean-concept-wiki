---
id: always-on-security-insider-threat
title: 常駐代理能自己改設定、寫程式，資安要從防外賊轉向防內鬼：權限靠系統外部確定性地強制，不寄望模型守規矩
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
  - article: always-on-agents
    article_title: "Always-on Agent 是什麼？常駐代理的長休眠短喚醒架構、記憶與資安拆解"
    url: https://datasciocean.com/ai-concept/always-on-agents/
    sections:
      - 企業資安：從「防外賊」轉向「防內鬼」
      - 觀測與持續改進：背景執行如何不盲飛
      - 自建還是託管？剝開廠商包裝的務實取捨
    first_appearance: true
parent: null
related:
  - always-on-sleep-wake-event-inbox
  - always-on-deferred-approval-toctou
  - persistent-agent-goal-engineering
  - claude-code-permission-blast-radius
  - judgment-skill-hard-rules-tool-code
  - harness-system-failure-modes
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 對照 OpenAI、Anthropic 與 LangChain 的治理設計，三家用的詞不一樣，方向卻一致：權限要靠系統外部、確定性的機制強制執行，而不是寄望模型自己守規矩
    source_quotes:
      - "橫著讀這張表，會發現三家用的詞不一樣，方向卻一致：權限要靠系統外部、確定性的機制強制執行，而不是寄望模型自己守規矩。"
    anchor_type: 部落格考證
    importance: 1
    status: normal
  - id: c2
    role: context
    text: OpenAI 分享內部部署 500 隻以上 OpenClaw 常駐代理的經驗時點出心態的根本轉變：傳統軟體的程式碼與設定是確定性的，威脅多半來自外部；常駐代理卻能自己改設定、寫任意程式碼，一旦目標偏移或被攻擊得手，攻擊就會從系統內部爆發
    source_quotes:
      - "OpenAI 在分享內部部署 **500 隻以上 OpenClaw 常駐代理**的經驗時，點出了心態上的根本轉變。傳統軟體的程式碼與設定是確定性的，威脅多半來自外部；常駐代理卻能自己改設定、寫任意程式碼，一旦目標偏移或被攻擊得手，攻擊就會從系統內部爆發。"
    anchor_type: 原作者解讀
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 2
    status: normal
  - id: c3
    role: mechanism
    text: 第一道防線是信任邊界拆分：OpenAI 把可信的控制面（Gateway）和不可信的執行殼（Harness）拆進不同容器、甚至不同叢集；Anthropic 把大腦（Harness）、雙手（Sandbox）、日誌（Session Log）三者解耦
    source_quotes:
      - "把可信的控制面（Gateway）和不可信的執行殼（Harness）拆進不同容器，甚至不同叢集"
      - "大腦（Harness）、雙手（Sandbox）、日誌（Session Log）三者解耦"
    anchor_type: 設計參數
    importance: 2
    status: normal
  - id: c4
    role: mechanism
    text: 第二道防線是硬沙盒與憑證零接觸：OpenAI 用四層沙盒（網路白名單、目錄限制、Process 隔離、憑證仲介 Credential Broker），禁用放行完整存取的 danger-full-access 模式，並改用快取搜尋而非即時連網搜尋；Anthropic 由外部的 Proxy／Vault 在請求離開沙盒之後才注入真實憑證，讀外部資料時記憶庫切成唯讀
    source_quotes:
      - "四層沙盒（網路白名單、目錄限制、Process 隔離、憑證仲介 Credential Broker）；禁用 `danger-full-access` 這種放行完整存取的模式，並改用快取搜尋（而非即時連網搜尋）"
      - "由外部的 Proxy／Vault 在請求離開沙盒之後才注入真實憑證；讀外部資料時記憶庫切成唯讀"
    anchor_type: 設計參數
    importance: 2
    status: normal
  - id: c5
    role: mechanism
    text: 第三道防線是防審批疲勞的分級審查：OpenAI 的雙模型自動審查（Auto-review）強制由第二個 LLM 審查主代理的所有動作，大幅過濾掉低風險的確認；Anthropic 的 Auto mode 分類器攔截高危動作，只有最關鍵的商業決策才走延遲工具呼叫、請人類拍板
    source_quotes:
      - "雙模型自動審查（Auto-review）：強制由第二個 LLM 審查主代理的所有動作，大幅過濾掉低風險的確認"
      - "Auto mode 分類器攔截高危動作，只有最關鍵的商業決策才走延遲工具呼叫、請人類拍板"
    anchor_type: 設計參數
    qualifiers:
      - text: LangChain 原文對這道防線沒有詳述，只列在治理控制面的框架裡
        source_quote: "原文沒有詳述，只列在治理控制面的框架裡"
    importance: 3
    status: normal
  - id: c6
    role: mechanism
    text: 第四道防線是獨立身分與急停稽核：OpenAI 把代理身分（Agent Identity）和使用者身分拆開（透過 WAG／XAA 這類委派機制，加上獨立的 Service Account），出事可以單獨斷電；LangChain 提出治理五問：知道誰在跑、驗證它替誰做事、限制它能做什麼、出事能立刻煞車、事後能舉證
    source_quotes:
      - "代理身分（Agent Identity）和使用者身分拆開（透過 WAG／XAA 這類委派機制，加上獨立的 Service Account），出事可以單獨斷電"
      - "治理五問：知道誰在跑、驗證它替誰做事、限制它能做什麼、出事能立刻煞車、事後能舉證"
    anchor_type: 設計參數
    importance: 3
    status: normal
  - id: c7
    role: anchor
    text: 攻防走讀（前兩招）：負責維護程式碼庫的 Repo-Bot 讀到一則藏著 Prompt Injection 的外部 GitHub Issue；惡意指令想關閉安全審查設定，被信任邊界拆分擋下——代理只能寫 /workspace，碰不到外層控制面的設定檔；想竊取 ~/.ssh 與 GITHUB_TOKEN 外傳，被沙盒加憑證仲介擋下——~/.ssh 設為 deny、環境變數清空，密鑰從頭到尾不進容器而由外部 Proxy 動態注入，網路層也封死外傳目標
    source_quotes:
      - "一隻負責維護程式碼庫的 Repo-Bot，讀到一則外部的 GitHub Issue，裡面藏著 Prompt Injection。"
      - "**關閉安全審查設定，由防線 1（信任邊界拆分）攔下。** Gateway 和 Harness 分在不同的容器或叢集，代理只能寫 `/workspace`，根本碰不到外層控制面的設定檔"
      - "**竊取 `~/.ssh` 與 `GITHUB_TOKEN`，外傳到 webhook.site，由防線 2（沙盒加憑證仲介）攔下。** `~/.ssh` 設為 deny，環境變數清空；密鑰從頭到尾不進容器，而是由外部 Proxy 動態注入、代為轉發。網路層封死 webhook.site"
    anchor_type: 部落格舉例
    importance: 3
    status: normal
    figures:
    - file: figures/always-on-agents/diagrams/diagram-03-desktop.svg
      article: always-on-agents
      src: diagrams/diagram-03-desktop.svg
      caption: 圖 3｜企業級常駐代理的四道資安縱深防線攻防走讀，整合 OpenAI（`requirements.toml`／`config.toml`、Auto-review、Agent Identity）、Anthropic（Proxy、唯讀記憶、延遲工具呼叫）與 LangChain 的治理原則。（本站整合三家文章繪製的概念圖）
      sha256: 532a8faa5697fa261072bec8d97e1c3a81c0ee6a79f276c510c7b321a980d069
  - id: c8
    role: anchor
    text: 攻防走讀（後兩招）：惡意指令想強制刪除 main 分支，被雙模型分級審查擋下，第二個模型先當守門員攔截高危指令並退回重做，只有商業上高風險的動作才送審批卡片給人類；想鬼打牆似地狂開垃圾 PR，被獨立身分與急停擋下——代理有自己的 Agent Identity 與獨立 Service Account，稽核時一眼分辨是人還是代理做的，出事一鍵吊銷代理的推論憑證就能斷電，完全不影響員工本人帳號
    source_quotes:
      - "**強制刪除 main 分支，由防線 3（雙模型分級審查）攔下。** Auto-review 或 Auto mode 讓第二個模型先當守門員，攔截高危指令並退回重做。這也順便消滅了人類的「審批疲勞」：只有商業上高風險的動作，才會送審批卡片給人類。"
      - "代理有自己的 Agent Identity 和獨立的 Service Account（OAuth），稽核時一眼就能分辨是人做的還是代理做的。出事時一鍵吊銷代理用來呼叫模型的推論憑證就能斷電，而且完全不影響員工本人帳號的運作。"
      - "鬼打牆似地狂開 50 個垃圾 PR，由防線 4（獨立身分與急停）攔下。"
    anchor_type: 部落格舉例
    importance: 3
    status: normal
  - id: c9
    role: mechanism
    text: OpenAI 全量留痕：完整記錄控制面的每一次設定異動與代理的每一個 Turn；但因為 Turn 的內容可能包含機密資料，稽核日誌本身必須嚴格鎖權限，只開放給少數資安人員存取
    source_quotes:
      - "完整記錄控制面的每一次設定異動，以及代理的每一個 Turn。因為 Turn 的內容可能包含機密資料，稽核日誌本身必須嚴格鎖權限，只開放給少數資安人員存取。"
    anchor_type: 設計參數
    importance: 4
    status: normal
  - id: c10
    role: evaluation
    text: 站在企業工程團隊角度的自建／託管拆分（本站推論，不是原文建議）：事件收件匣與寄件匣、計時器表與單一 Worker、檔案式記憶與覆寫鏈邏輯、領域專屬 Evals 適合自建；零接觸憑證 Proxy／Credential Broker、核心層級網路白名單與隔離沙盒、獨立代理身分與 OAuth 委派、Durable Execution 的 Checkpoint 與重播引擎則不建議從零手刻
    source_quotes:
      - "以下的拆分是本站站在企業工程團隊的角度所做的推論，不是任何一篇原文的建議："
      - "事件收件匣（Inbox）與寄件匣（Outbox）資料表"
      - "計時器表（Timers）、單一 Worker 與排程器"
      - "檔案式記憶目錄、索引分層與覆寫鏈邏輯"
      - "通知噪音與業務 KPI 的領域專屬 Evals"
      - "零接觸憑證 Proxy／Credential Broker"
      - "核心層級的網路白名單，以及檔案與 Process 隔離沙盒"
      - "獨立代理身分（Agent Identity）與 OAuth 委派機制"
      - "Durable Execution 的步驟級 Checkpoint 與重播引擎"
    anchor_type: 部落格推論
    importance: 3
    status: normal
  - id: c11
    role: evaluation
    text: 拆分的理由：適合自建的大多是資料表加業務邏輯，和企業既有的系統、資料、評估標準綁得很緊；不建議手刻的都是「做錯一次就出大事」的安全或可靠性底層，邊界條件又多，交給成熟元件比較實際
    source_quotes:
      - "左欄大多是資料表加上業務邏輯，和企業既有的系統、資料、評估標準綁得很緊，自己做反而比較順。右欄則都是「做錯一次就出大事」的安全或可靠性底層，邊界條件又多，交給成熟的元件比較實際。"
    anchor_type: 部落格判斷
    importance: 4
    status: normal
  - id: c12
    role: qualifier
    text: 這六篇文章背後都各有商業產品（Claude Managed Agents、LangSmith Managed Agents 與 Engine、OpenClaw Enterprise、Cloudflare Durable Objects），讀的時候要記得這層立場
    source_quotes:
      - "這六篇文章背後都各有商業產品：Claude Managed Agents、LangSmith Managed Agents 與 Engine、OpenClaw Enterprise、Cloudflare Durable Objects。讀的時候要記得這層立場。"
    anchor_type: 部落格判斷
    importance: 4
    status: normal
```
