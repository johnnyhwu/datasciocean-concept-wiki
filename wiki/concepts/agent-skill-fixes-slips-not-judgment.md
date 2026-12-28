---
id: agent-skill-fixes-slips-not-judgment
title: Skill 治得好粗心，治不好判斷力：環境設置失誤幾乎消失，演算法寫錯幾乎沒動
type_hint: 發現
context_type: evidence_from_single_source
sources:
- article: demystifying-agent-skills
  article_title: Agent Skill 真的有用嗎？8,135 筆執行紀錄拆解 SKILL.md 為什麼有效、何時失效
  url: https://datasciocean.com/paper-intro/demystifying-agent-skills/
  sections:
  - Agent Skill 是什麼？和直接給執行紀錄差在哪
  - 怎麼看出 skill 改變了什麼：配對比較加兩層標籤
  - Skill 治得好粗心，治不好判斷力
  - 在 skill 裡寫「記得驗證」有用嗎？
  - Skill 帶來的新失敗：指引是對的，但用錯了
  - 帶回去用：SKILL.md 怎麼寫
  - 讀這篇論文要留意的限制
  - 結論
  first_appearance: true
parent: null
related:
  - agent-skill-procedural-anchor
  - agent-skill-gain-vs-raw-uncertain
  - agent-skill-distill-from-successes
  - agent-skill-library-precision-vs-success
  - judgment-skill-hard-rules-tool-code
status: active
---

## 主張

```yaml
claims:
- id: c1
  role: thesis
  text: Skill 有明確的天花板：環境設置這類容易漏掉的失誤幾乎消失，演算法錯誤和驗證不足幾乎沒動；把步驟固定下來，沒辦法讓錯的演算法變對
  source_quotes:
  - '**它有明確的天花板。** 環境設置的失誤幾乎消失，演算法錯誤和驗證不足幾乎沒動。'
  - 把步驟固定下來，沒辦法讓錯的演算法變對。
  anchor_type: 部落格判斷
  qualifiers:
  - text: 這些行為標籤應該全部來自 Codex 加 GPT-5.3-Codex 這一組設定
    source_quote: 這 528 組配對應該全部來自 Codex 加 GPT-5.3-Codex。
  - text: 只測終端機與工具操作類任務
    source_quote: 只測終端機與工具操作類任務，沒有長程網頁操作或開放式協作。
  importance: 1
  status: normal
- id: c2
  role: context
  text: Skill 是把可重用的做事方法寫成 SKILL.md、需要時才翻開來用的文件。論文讓 agent 在三種條件下跑任務再比較失敗模式：Raw 什麼先驗經驗都不給，Workflow 把清理過的執行紀錄直接附進指令，Skill 用同一批紀錄蒸餾成的 SKILL.md
  source_quotes:
  - Agent Skill 是把可重用的做事方法寫成一份文件（通常是 `SKILL.md`），放在 agent 的執行環境裡，需要時才翻開來用。
  - '| Raw | 沒有任何先驗經驗 | 基準線 |'
  - '| Workflow memory | 清理過的執行紀錄，直接附進指令 |'
  - '| Skill | 同一批紀錄蒸餾成的標準化 `SKILL.md` |'
  anchor_type: 設計參數
  importance: 2
  status: normal
- id: c3
  role: context
  text: 失敗模式的標法是把同一個任務的 Raw、Workflow、Skill 三次執行湊成一組，共 528 組，由 LLM 裁判一起看，對照 12 種行為模式逐次標記
  source_quotes:
  - 把同一個任務的 Raw、Workflow、Skill 三次執行湊成一組，共 528 組，交給 LLM 裁判一起看。裁判要替每一次執行標行為模式
  - 收斂成 12 種行為模式
  anchor_type: 設計參數
  numeric_kind: non_comparative
  numeric_reason: 計數
  qualifiers:
  - text: 配對標籤是 LLM 輔助標註，沒有全數經過人工複核
    source_quote: 論文在附錄承認，這部分仍是 LLM 輔助標註，沒有全數經過人工複核。
  importance: 3
  status: normal
- id: c4
  role: evidence
  text: Skill 把環境與基礎設施沒弄好的比例從 Raw 的 5.3% 壓到 0.2%，輸出格式不符從 7.4% 降到 3.2%，背景服務沒管好從 2.7% 降到 0.8%
  source_quotes:
  - '| 環境與基礎設施沒弄好 | 5.3% | 1.7% | 0.2% | 幾乎消失 |'
  - '| 輸出格式不符 | 7.4% | 3.8% | 3.2% | 減半以上 |'
  - '| 背景服務沒管好 | 2.7% | 2.5% | 0.8% | 明顯下降 |'
  anchor_type: 實驗結果
  comparison_target: Raw（沒有任何先驗經驗）的同一失敗模式比例
  importance: 2
  status: normal
- id: c5
  role: evidence
  text: 需要判斷的失誤幾乎沒動：演算法邏輯寫錯從 Raw 的 8.3% 到 Skill 的 7.4%，只做靜態檢查、沒實際跑過從 12.5% 到 11.7%
  source_quotes:
  - '| 演算法邏輯寫錯 | 8.3% | 11.0% | 7.4% | 幾乎沒動 |'
  - '| 只做靜態檢查，沒實際跑過 | 12.5% | 12.5% | 11.7% | 幾乎沒動 |'
  anchor_type: 實驗結果
  comparison_target: Raw（沒有任何先驗經驗）的同一失敗模式比例
  importance: 2
  status: normal
- id: c6
  role: mechanism
  text: 相依套件的安裝順序、路徑慣例、輸出欄位，都是「知道怎麼做、但容易漏掉」的事，一旦找到就能寫成固定步驟重複使用；演算法對不對、測試夠不夠嚴格，要的是當下的判斷
  source_quotes:
  - 前三列是「知道怎麼做、但容易漏掉」的事：相依套件的安裝順序、路徑慣例、輸出欄位。這類經驗一旦被找到，就能寫成固定步驟重複使用。
  - 後兩列要的是當下的判斷：演算法對不對、這個測試夠不夠嚴格。
  anchor_type: 部落格推論
  importance: 2
  status: normal
- id: c7
  role: anchor
  text: 在 skill 裡寫「記得驗證」也補不起來：論文產生 skill 的模板本來就有 Verify 段落，「沒實際跑過」的比例還是只從 12.5% 降到 11.7%
  source_quotes:
  - 論文產生 skill 的模板**本來就有**一個 `## Verify` 段落，「沒實際跑過」的比例還是只從 12.5% 降到 11.7%。
  anchor_type: 實驗結果
  comparison_target: Raw 的 12.5%
  importance: 3
  status: normal
- id: c8
  role: mechanism
  text: 差別可能在提醒能不能被機械式執行：「先跑 npm install，再跑 npm run build」幾乎沒有模糊空間；「確認結果正確」卻要 agent 自己決定測什麼、測到什麼程度才算過
  source_quotes:
  - 本文的推測是，差別在提醒能不能被機械式執行。「先跑 `npm install`，再跑 `npm run build`」幾乎沒有模糊空間；「確認結果正確」卻要 agent 自己決定測什麼、測到什麼程度才算過。
  anchor_type: 部落格推論
  qualifiers:
  - text: 論文沒有拆開看各份 Verify 段落寫得多具體，這點還不能下定論
    source_quote: 論文沒有拆開看各份 `## Verify` 寫得多具體，所以這點還不能下定論。
  importance: 3
  status: normal
- id: c9
  role: evaluation
  text: 實務上可以把驗證寫成一條可以直接執行、會明確成功或失敗的指令，而不是一句提醒；需要判斷力的檢查，交給測試或另一道關卡
  source_quotes:
  - '**把驗證寫成一條可以直接執行、會明確成功或失敗的指令**，而不是一句提醒。'
  - 需要判斷力的檢查，交給測試或另一道關卡。
  anchor_type: 部落格判斷
  importance: 3
  status: normal
- id: c10
  role: evidence
  text: Skill 也會製造新問題：「呼叫與邊界失敗」這一大類在 Raw 只有 3.6%，在 Skill 是 14.8%
  source_quotes:
  - 「呼叫與邊界失敗」這一大類在 Raw 只有 3.6%（19/528），在 Skill 是 14.8%（78/528）。
  anchor_type: 實驗結果
  comparison_target: Raw 的 3.6%（19/528）
  qualifiers:
  - text: 這把尺對三種條件不完全公平：多少是 skill 造成的新失敗、多少是標籤定義造成的偏斜，現有資料分不出來
    source_quote: 這把尺對三種條件並不完全公平。「集中在 Skill」是真的，但其中多少是 skill 造成的新失敗、多少是標籤定義造成的偏斜，現有資料分不出來。
  importance: 3
  status: normal
- id: c11
  role: evidence
  text: 兩種包裝各有各的壞法：Skill 有 10.0% 是指引被誤用或忽略，例如機械式照搬、漏看適用條件、沿用已經不成立的假設；Workflow memory 則有 10.6% 逾時或預算耗盡
  source_quotes:
  - 「skill 指引被誤用或忽略」佔 **10.0%**（Raw 0.8%、Workflow 0.4%）。指引本身合理，agent 卻機械式照搬、漏看適用條件，或沿用已經不成立的假設。
  - 「逾時或預算耗盡」佔 **10.6%**（Raw 1.7%、Skill 4.4%）。
  anchor_type: 實驗結果
  comparison_target: 指引誤用或忽略：Raw 0.8%、Workflow 0.4%；逾時或預算耗盡：Raw 1.7%、Skill 4.4%
  qualifiers:
  - text: 指引誤用這個模式定義上綁著 skill，而 Raw 沒有 skill 可以誤用，10.0% 要打折看
    source_quote: 不過那個 10.0% 要打個折看。這個模式的名字就叫 `skill_guidance_misapplied_or_ignored`，定義上綁著 skill，而 Raw 根本沒有 skill 可以誤用。
  figures:
  - file: figures/demystifying-agent-skills/fig2-mode-distribution.png
    article: demystifying-agent-skills
    src: fig2-mode-distribution.png
    caption: 圖 3｜三種條件在六種來源比例下的行為模式分布，每根長條 88 次執行。綠色是成功，藍色是執行與驗證失敗，紅橘色是呼叫與邊界失敗。（來源：原始論文 Figure 2）
    sha256: e98a2e3c91e5e7f0c782a68bd83a781c0a861a5d92c3083a2f299e76fb90b443
  importance: 3
  status: normal
- id: c12
  role: evaluation
  text: SKILL.md 要寫清楚什麼時候該用、什麼時候不該用；除了「何時使用」和「前置條件」，可以再補一段「不適用的情況」
  source_quotes:
  - '**寫清楚什麼時候該用、什麼時候不該用。**（本文推論）那 10% 的誤用多半是漏看條件或照搬過時假設。論文的模板有「何時使用」和「前置條件」兩段，可以再補一段「不適用的情況」。'
  anchor_type: 部落格判斷
  importance: 4
  status: normal
```
