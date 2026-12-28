---
id: agent-skill-procedural-anchor
title: Skill 之所以有效，多半是把做事步驟固定下來，而不是補上 agent 不會的知識
type_hint: 發現
context_type: evidence_from_single_source
sources:
- article: demystifying-agent-skills
  article_title: Agent Skill 真的有用嗎？8,135 筆執行紀錄拆解 SKILL.md 為什麼有效、何時失效
  url: https://datasciocean.com/paper-intro/demystifying-agent-skills/
  sections:
  - Agent Skill 是什麼？和直接給執行紀錄差在哪
  - 怎麼看出 skill 改變了什麼：配對比較加兩層標籤
  - Skill 為什麼有效：它固定步驟，不是補知識
  - 一個例子：大家都會 `Promise.all`，差在順序
  - 會不會只是「有給提示」就好？
  - 4.5% 不代表企業知識不重要
  - 帶回去用：SKILL.md 怎麼寫
  first_appearance: true
parent: null
related:
  - agent-skill-fixes-slips-not-judgment
  - agent-skill-gain-vs-raw-uncertain
  - agent-skill-distill-from-successes
  - agent-skill-library-precision-vs-success
  - harness-component-cost-tiers
  - evoontology-query-over-prompt-stuffing
status: active
---

## 主張

```yaml
claims:
- id: c1
  role: thesis
  text: 在這批終端機任務裡，skill 主要扮演程序錨點：告訴 agent 先做什麼、照什麼順序呼叫工具、中間檢查什麼；靠補知識起作用的只佔少數
  source_quotes:
  - 在這批任務裡，skill 主要扮演**程序錨點**（procedural anchor），也就是告訴 agent 先做什麼、照什麼順序呼叫工具、中間檢查什麼。裁判把 65.7% 的 skill 案例歸在這一類，補充缺少的領域知識只佔 4.5%
  anchor_type: 實驗結果
  qualifiers:
  - text: 這 528 組配對的標籤應該全部來自 Codex 加 GPT-5.3-Codex，機制比例不宜當成跨模型的結論
    source_quote: 這 528 組配對應該全部來自 Codex 加 GPT-5.3-Codex。…所以 65.7% 這類機制數字，不宜當成跨模型的結論。
  importance: 1
  status: normal
- id: c2
  role: context
  text: Agent Skill 是把可重用的做事方法寫成一份文件（通常叫 SKILL.md），放在 agent 的執行環境裡，需要時才翻開來用；它記的不是上次發生了什麼，而是該做什麼、該檢查什麼、哪些坑要避開
  source_quotes:
  - Agent Skill 是把可重用的做事方法寫成一份文件（通常是 `SKILL.md`），放在 agent 的執行環境裡，需要時才翻開來用。它記的不是「上次發生了什麼」，而是「該做什麼、該檢查什麼、哪些坑要避開」。
  anchor_type: 背景說明
  importance: 2
  status: normal
- id: c3
  role: context
  text: 論文讓 agent 在三種條件下跑任務：Raw 什麼先驗經驗都不給；Workflow memory 把清理過的執行紀錄直接附進指令；Skill 則是把同一批紀錄蒸餾成 SKILL.md。原料固定、只變包裝，差異就能歸因於經驗怎麼被表達
  source_quotes:
  - '| Raw | 沒有任何先驗經驗 | 基準線 |'
  - '| Workflow memory | 清理過的執行紀錄，直接附進指令 |'
  - '| Skill | 同一批紀錄蒸餾成的標準化 `SKILL.md` |'
  - workflow memory 和 skill 來自**同一批**紀錄。如果 skill 比較好，就不能說是「因為它看過比較多經驗」，只能歸因於經驗怎麼被表達。
  anchor_type: 設計參數
  figures:
  - file: figures/demystifying-agent-skills/diagrams/diagram-01-desktop.svg
    article: demystifying-agent-skills
    src: diagrams/diagram-01-desktop.svg
    caption: 圖 1｜同一批執行紀錄，三種處理方式。原料固定，只變包裝。（本文依論文 §3.3 繪製的概念圖）
    sha256: 9ba2bb348a86d5019684da805ac0b40b9ee8d0539abcd8237512fd0e57922d7f
  importance: 2
  status: normal
- id: c4
  role: evidence
  text: LLM 裁判比對同一任務三種條件的執行後，把 65.7% 的 skill 案例標為程序錨點，標為補充領域知識的只有 4.5%，相差約 14.6 倍
  source_quotes:
  - 把同一個任務的 Raw、Workflow、Skill 三次執行湊成一組，共 528 組，交給 LLM 裁判一起看。
  - 裁判把 65.7% 的 skill 案例歸在這一類，補充缺少的領域知識只佔 4.5%，相差約 14.6 倍。
  anchor_type: 實驗結果
  comparison_target: 程序錨點（65.7%）對補充領域知識（4.5%）兩種機制標籤的占比
  qualifiers:
  - text: 這 528 組配對的標籤是 LLM 輔助標註，沒有逐筆經過人工複核，裁判也不是盲測
    source_quote: '**沒有逐筆驗證的是 528 組配對的標籤。** 論文在附錄承認，這部分仍是 LLM 輔助標註，沒有全數經過人工複核。…裁判看得到每一筆是哪個條件，不是盲測'
  importance: 2
  status: normal
- id: c5
  role: evaluation
  text: 剩下約 29.8% 混合了三種標籤：提醒了一個坑、skill 沒被實際用到、誤導 agent 讓結果更差；論文沒列出各自比例，而「沒被用到」和「幫了倒忙」是完全不同的問題
  source_quotes:
  - '| `failure_warning` | 提醒了一個坑，agent 因此避開 | 三者合計約 29.8% |'
  - '| `none` | 這份 skill 沒有被實際用到 | 論文未列出 |'
  - '| `counterproductive` | 誤導了 agent，結果更差 | 各自的比例 |'
  - 「沒被用到」和「幫了倒忙」是完全不同的問題，卻混在同一個 29.8% 裡。
  anchor_type: 部落格判斷
  comparison_target: 全部 skill 案例的機制標籤
  importance: 4
  status: normal
- id: c6
  role: anchor
  text: 一個加速 React 網站的案例：結帳 API 要呼叫使用者、設定、個人檔案三個服務，個人檔案必須先拿到使用者 id。Workflow memory 版等使用者和設定都回來才查個人檔案，花 915 毫秒，超過 800 毫秒上限；Skill 版使用者一回來就往下查，平均約 712 毫秒，測試全過
  source_quotes:
  - 其中結帳 API 要依序呼叫三個服務：使用者、設定、個人檔案；個人檔案必須先拿到使用者 id 才能查。
  - 它把使用者和設定改成平行，但等**兩個都回來**才去查個人檔案，花了 915 毫秒，超過 800 毫秒的上限。
  - agent 照著做，平均約 712 毫秒，11 項測試全過。
  - 使用者一回來就查個人檔案，不必等設定
  anchor_type: 實驗結果
  comparison_target: Workflow memory 版的 915 毫秒與測試上限 800 毫秒
  importance: 2
  status: normal
- id: c7
  role: mechanism
  text: 這個案例裡失敗的 Workflow memory 版也用了 Promise.all，所以缺的不是語法知識，而是遇到部分相依的流程時該照什麼順序發動
  source_quotes:
  - 失敗的那一版也用了 `Promise.all`，所以缺的不是語法知識，而是「遇到部分相依的流程，該照什麼順序發動」。這正是程序錨點的樣子。
  anchor_type: 部落格判斷
  qualifiers:
  - text: 論文沒有標明這個案例的機制標籤，歸為程序錨點是 blog 對照定義做的判斷
    source_quote: 論文沒有標明這個案例的機制標籤，這是本文對照定義做的判斷。
  importance: 2
  status: normal
- id: c8
  role: evidence
  text: 在 26 個 Terminal-Bench 2.0 任務上用 Gemini CLI 測試，只從任務說明寫一份 3 到 5 步的短計畫，成功率 47.7%，沒贏過什麼都不給的 50.0%；從執行紀錄蒸餾的 Skill 則是 79.2%
  source_quotes:
  - 作者在 26 個 Terminal-Bench 2.0 任務上，用 Gemini CLI 多測了兩種輕量提示
  - '| Raw | 50.0% |'
  - '| 從任務說明寫一份 3 到 5 步的短計畫 | 47.7% |'
  - '| Skill | 79.2% |'
  - 短計畫甚至沒贏過 Raw。
  anchor_type: 實驗結果
  comparison_target: 同一批任務上的 Raw（50.0%）與短計畫（47.7%）
  importance: 2
  status: normal
- id: c9
  role: evaluation
  text: 沒有真實執行經驗當原料的「步驟」，看起來像 skill，作用卻差很多
  source_quotes:
  - 沒有真實執行經驗當原料的「步驟」，看起來像 skill，作用卻差很多。
  anchor_type: 部落格判斷
  importance: 3
  status: normal
- id: c10
  role: qualifier
  text: 補知識只佔 4.5%，不等於 skill 不用寫知識：這些基準考的是終端機操作與除錯，需要的知識大多公開，模型訓練時很可能就看過，本來就沒多少缺口可以補
  source_quotes:
  - 看到 4.5%，很容易得出「skill 不用寫知識」的結論，這就過頭了。這些基準考的是終端機操作與除錯，需要的知識大多公開，模型訓練時很可能就看過。…本來就沒多少缺口可以補。
  anchor_type: 部落格推論
  comparison_target: 全部 skill 案例的機制標籤
  importance: 3
  status: normal
- id: c11
  role: evaluation
  text: 內部系統代號、業務規則、專有門檻值，模型不可能知道，步驟再漂亮，走到該填數字的那一步還是會用猜的；比較穩的讀法是步驟是骨架，私有知識是另一塊必要的料
  source_quotes:
  - 內部系統代號、特定業務規則、專有門檻值，模型不可能知道；步驟寫得再漂亮，走到該填數字的那一步它還是會用猜的。
  - '**步驟是骨架，私有知識是另一塊必要的料**，兩者的比例要看你的任務缺什麼。'
  anchor_type: 部落格判斷
  qualifiers:
  - text: 論文沒有測企業內部知識這種情境
    source_quote: 論文沒有測這種情境
  importance: 3
  status: normal
- id: c12
  role: evaluation
  text: 數量大又常變的規則塞進 skill，會過期，也會塞爆上下文；比較好的分工是讓檢索負責內容，skill 只教 agent 何時查、去哪裡查、查完怎麼用
  source_quotes:
  - 數量大又常變的規則塞進 skill，會過期，也會塞爆上下文；比較好的分工是讓檢索負責內容，skill 只教 agent 何時查、去哪裡查、查完怎麼用。
  anchor_type: 部落格判斷
  figures:
  - file: figures/demystifying-agent-skills/diagrams/diagram-02-desktop.svg
    article: demystifying-agent-skills
    src: diagrams/diagram-02-desktop.svg
    caption: 圖 7｜一份知識該放進 skill 還是交給檢索。（本文依論文機制定義延伸的判斷流程，不是論文內容）
    sha256: 4ed37b450fcc14fe90c710fb2e4c135ed90e92ae6763e3f52e6ad7896c90d53f
  importance: 4
  status: normal
```

## 名詞補充（通用知識，非 blog 內容）

- Promise.all：JavaScript 語法，同時等待多個非同步工作，全部完成後才往下走。
