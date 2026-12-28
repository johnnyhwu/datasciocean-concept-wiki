---
id: agent-skill-gain-vs-raw-uncertain
title: Skill 顯著贏過直接塞執行紀錄，對「什麼都不給」的優勢卻沒通過顯著檢定
type_hint: 發現
context_type: bound_to_source
sources:
- article: demystifying-agent-skills
  article_title: Agent Skill 真的有用嗎？8,135 筆執行紀錄拆解 SKILL.md 為什麼有效、何時失效
  url: https://datasciocean.com/paper-intro/demystifying-agent-skills/
  sections:
  - Agent Skill 是什麼？和直接給執行紀錄差在哪
  - 怎麼看出 skill 改變了什麼：配對比較加兩層標籤
  - Skill 真的贏過什麼都不給嗎？
  - 該拿成功還是失敗案例來寫 skill？
  - 換一個 agent 框架，skill 還有用嗎
  - 花費：skill 不是最便宜的
  - 讀這篇論文要留意的限制
  - 結論
  first_appearance: true
parent: null
related:
  - agent-skill-procedural-anchor
  - agent-skill-fixes-slips-not-judgment
  - agent-skill-distill-from-successes
  - agent-skill-library-precision-vs-success
  - ctx2skill-results-transfer
status: active
---

## 主張

```yaml
claims:
- id: c1
  role: thesis
  text: 論文的配對檢定只支持「skill 比直接塞執行紀錄好」；skill 對什麼都不給的優勢很可能存在，但沒有達到顯著，大小也高度取決於你拿什麼案例去做它
  source_quotes:
  - '| Skill 對 Workflow memory | +6.06 pp | [+0.76, +11.36] | 是 |'
  - '| Skill 對 Raw | +2.84 pp | [−2.27, +7.95] | 否 |'
  - '**skill 對 Raw 的優勢很可能存在，但大小高度取決於你拿什麼案例去做它**'
  anchor_type: 部落格判斷
  qualifiers:
  - &id001
    text: 檢定用的 528 組配對應該全部來自 Codex 加 GPT-5.3-Codex 這一組設定，不是跨 agent 的結論
    source_quote: 這 528 組配對應該全部來自 Codex 加 GPT-5.3-Codex。
  - text: Skill 是從同一批任務的過往執行蒸餾出來、再回去跑這批任務，測的是「重做」，不是遷移到全新任務
    source_quote: Skill 是從**同一批任務**的過往執行蒸餾出來，再回去跑這批任務，測的是「重做」，不是遷移到全新任務。
  importance: 1
  status: normal
- id: c2
  role: context
  text: Skill 是把可重用的做事方法寫成 SKILL.md、需要時才翻開來用的文件。論文比較三種條件：Raw 沒有任何先驗經驗；Workflow memory 把清理過的執行紀錄直接附進指令；Skill 把同一批紀錄蒸餾成 SKILL.md。後兩者原料相同，差別只在包裝
  source_quotes:
  - Agent Skill 是把可重用的做事方法寫成一份文件（通常是 `SKILL.md`），放在 agent 的執行環境裡，需要時才翻開來用。
  - '| Raw | 沒有任何先驗經驗 | 基準線 |'
  - '| Workflow memory | 清理過的執行紀錄，直接附進指令 |'
  - '| Skill | 同一批紀錄蒸餾成的標準化 `SKILL.md` |'
  - 兩者的原料可以完全一樣，差別只在包裝。
  anchor_type: 設計參數
  figures:
  - file: figures/demystifying-agent-skills/fig1-pipelines.png
    article: demystifying-agent-skills
    src: fig1-pipelines.png
    caption: 圖 2｜論文的兩條實驗流程：上半部比較 skill 與 workflow memory，下半部測 skill 檢索。（來源：原始論文 Figure 1）
    sha256: ccf972885548521a8353029b926b3aa8db33b997b998c76aa35c9882d5fd0c35
  importance: 2
  status: normal
- id: c3
  role: context
  text: 任務來自 Terminal-Bench 2.0、SkillsBench、Terminal-Bench-Pro 三個基準，都是在終端機裡操作、除錯、跑服務的工作；成敗一律由自動驗證程式判定，不採信 agent 自己說的「我做完了」
  source_quotes:
  - 任務來自三個基準：Terminal-Bench 2.0、SkillsBench、Terminal-Bench-Pro，都是在終端機裡操作、除錯、跑服務的工作。成敗一律由 **verifier**（自動驗證程式）判定，不採信 agent 自己說的「我做完了」。
  anchor_type: 設計參數
  numeric_kind: non_comparative
  numeric_reason: 計數
  importance: 3
  status: normal
- id: c4
  role: evidence
  text: 把同一個任務在三種條件下的執行湊成一組，對 528 組做 1,000 次 bootstrap 重抽樣，Skill 平均比 Workflow memory 高 6.06 個百分點，95% 信賴區間 +0.76 到 +11.36，不含 0，達到顯著
  source_quotes:
  - 把同一個任務的 Raw、Workflow、Skill 三次執行湊成一組，共 528 組
  - 論文對 528 組配對做了 1,000 次 bootstrap 重抽樣，估計成功率差距有多少可能只是運氣。信賴區間不含 0，才算顯著
  - '| 比較 | 平均差距 | 95% 信賴區間 | 顯著？ |'
  - '| Skill 對 Workflow memory | +6.06 pp | [+0.76, +11.36] | 是 |'
  anchor_type: 實驗結果
  comparison_target: Workflow memory（同一批紀錄直接附進指令）
  qualifiers:
  - *id001
  importance: 2
  status: normal
- id: c5
  role: evidence
  text: 同一個檢定裡，Skill 只比 Raw 高 2.84 個百分點，95% 信賴區間 −2.27 到 +7.95，跨過 0，不顯著
  source_quotes:
  - 信賴區間不含 0，才算顯著
  - '| 比較 | 平均差距 | 95% 信賴區間 | 顯著？ |'
  - '| Skill 對 Raw | +2.84 pp | [−2.27, +7.95] | 否 |'
  anchor_type: 實驗結果
  comparison_target: Raw（沒有任何先驗經驗）
  qualifiers:
  - text: 這個檢定每組只取一次執行，且把六種來源比例（成功與失敗案例的配比）混在一起平均，包括全部用失敗案例做的 skill
    source_quote: 這個檢定每組只取**一次**執行，而且把六種來源比例混在一起平均，包括全部用失敗案例做的 skill。
  - *id001
  importance: 2
  status: normal
- id: c6
  role: evidence
  text: 直接塞執行紀錄也沒有贏過什麼都不給：Workflow memory 對 Raw 平均低 3.22 個百分點，95% 信賴區間 −8.14 到 +2.08，不顯著
  source_quotes:
  - '| 比較 | 平均差距 | 95% 信賴區間 | 顯著？ |'
  - '| Workflow memory 對 Raw | −3.22 pp | [−8.14, +2.08] | 否 |'
  anchor_type: 實驗結果
  comparison_target: Raw（沒有任何先驗經驗）
  importance: 4
  status: normal
- id: c7
  role: evidence
  text: 也別急著說 skill 沒用：用每題 5 次執行的完整結果，在同一個 Codex 設定下按任務數加權，Skill 約 66%、Raw 約 55%，差距大得多
  source_quotes:
  - 論文 Table 1 用了每題 5 次執行的完整結果，同一個 Codex 設定下，按任務數加權後 Skill 約 66%、Raw 約 55%，差距大得多（加權平均是本文從 Table 1 算的，論文沒有替它附信賴區間）。
  anchor_type: 部落格考證
  comparison_target: 同一個 Codex 設定下的 Raw（約 55%）
  qualifiers:
  - text: 加權平均是 blog 從論文表格算的，論文沒有替它附信賴區間
    source_quote: 加權平均是本文從 Table 1 算的，論文沒有替它附信賴區間
  importance: 2
  status: normal
- id: c8
  role: evidence
  text: 拿什麼案例做 skill，結果差很多：在兩種 agent、三個基準上，來源以成功案例為主時 12 格全部贏過 Raw，只有失敗案例時 6 格全部輸給 Raw
  source_quotes:
  - 來源是 `5s0f` 或 `4s1f` 時，兩種 agent、三個基準共 12 格，Skill 全部贏過 Raw。
  - '`0s5f` 時 6 格全部輸給 Raw'
  anchor_type: 實驗結果
  comparison_target: 同一 agent、同一基準的 Raw
  qualifiers:
  - text: 例外：把 Codex 產生的經驗搬到 Gemini CLI 的跨框架實驗裡，全失敗來源的 skill 成功率 62%，仍高於 56% 的 Raw 基準線
    source_quote: 作者把 Codex 產生的 skill 和 workflow memory 原封不動搬到 Gemini CLI 上跑…| 來源比例 | 0s5f |…| Skill | 62 |…Skill 六種比例全都高過 56% 的基準線。
  importance: 3
  status: normal
- id: c9
  role: evidence
  text: 把 Codex 產生的經驗原封不動搬到 Gemini CLI，Skill 在六種來源比例下的成功率是 62% 到 84%，全都高過 56% 的 Raw 基準線；Workflow memory 有一次打平、一次跌破
  source_quotes:
  - 作者把 Codex 產生的 skill 和 workflow memory 原封不動搬到 Gemini CLI 上跑
  - '| Skill | 62 | 76 | 76 | 76 | 74 | 84 |'
  - Skill 六種比例全都高過 56% 的基準線。Workflow memory 有一次打平、一次跌破
  anchor_type: 實驗結果
  comparison_target: Gemini CLI 的 Raw 基準線 56%
  figures:
  - file: figures/demystifying-agent-skills/fig4-cross-framework.png
    article: demystifying-agent-skills
    src: fig4-cross-framework.png
    caption: 圖 5｜Codex 產生的經驗搬到 Gemini CLI 後的成功率（%），虛線是 Gemini CLI 的 Raw 基準線 56%。（來源：原始論文 Figure 4）
    sha256: f012399588189666d6885558c177a70fac4936eb86bb744e1b54f9a4d51b3f29
  importance: 3
  status: normal
- id: c10
  role: evaluation
  text: 如果團隊同時用好幾種 coding agent，跨框架的結果支持把共用經驗整理成 skill，而不是互相轉貼對話紀錄
  source_quotes:
  - 如果你的團隊同時用好幾種 coding agent，這組結果支持把共用經驗整理成 skill，而不是互相轉貼對話紀錄。
  anchor_type: 部落格判斷
  importance: 4
  status: normal
- id: c11
  role: evidence
  text: 在 83 個三種條件都有完整 token 紀錄的任務上，Skill 每題平均用 521.5K token，比 Raw 的 555.7K 少約 6%，但比 Workflow memory 的 426.2K 多約 22%
  source_quotes:
  - 論文在 83 個三種條件都有完整 token 紀錄的任務上比較成本
  - '| Raw | 64.1% | 555.7K |'
  - '| Workflow memory | 64.8% | 426.2K |'
  - '| Skill | 69.6% | 521.5K |'
  - Skill 比 Raw 少用約 6%，但比 workflow memory 多用約 22%。
  anchor_type: 實驗結果
  comparison_target: 同一批任務上的 Raw（555.7K）與 Workflow memory（426.2K）
  importance: 3
  status: normal
- id: c12
  role: qualifier
  text: 這組實驗只保留 Raw 有成有敗的任務，太簡單和太難的都不在內；測的也是重做同一批任務，「換了相似任務就跑歪」的情境沒有直接測到
  source_quotes:
  - 只保留 Raw 有成有敗的任務，太簡單和太難的都不在內。
  - Skill 是從**同一批任務**的過往執行蒸餾出來，再回去跑這批任務，測的是「重做」，不是遷移到全新任務。
  - 開頭那個「換了相似任務就跑歪」的情境，這篇論文其實沒有直接測到。
  anchor_type: 部落格判斷
  importance: 3
  status: normal
- id: c13
  role: evaluation
  text: 最值得帶走的是評測方法：同一個任務配對比較、成敗交給外部驗證、再問「行為改變在哪裡」，今天就能用在自己的 skill 上
  source_quotes:
  - '**最值得帶走的是評測方法。** 同一個任務配對比較、成敗交給外部驗證、再問「行為改變在哪裡」，這套做法不必等下一篇論文，今天就能用在自己的 skill 上。'
  anchor_type: 部落格判斷
  importance: 3
  status: normal
```

## 名詞補充（通用知識，非 blog 內容）

- bootstrap 重抽樣：從原樣本中反覆隨機抽樣（可重複抽到同一筆）並重算統計量，用來估計結果的不確定範圍。
