---
id: agent-skill-distill-from-successes
title: 寫 skill 要拿成功案例打底：多用成功案例的全贏，只用失敗案例的反而輸給什麼都不給
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
- article: demystifying-agent-skills
  article_title: Agent Skill 真的有用嗎？8,135 筆執行紀錄拆解 SKILL.md 為什麼有效、何時失效
  url: https://datasciocean.com/paper-intro/demystifying-agent-skills/
  sections:
  - Agent Skill 是什麼？和直接給執行紀錄差在哪
  - 該拿成功還是失敗案例來寫 skill？
  - 告訴它哪些成功、哪些失敗，很重要
  - 換一個 agent 框架，skill 還有用嗎
  - 帶回去用：SKILL.md 怎麼寫
  - 讀這篇論文要留意的限制
  - 結論
  first_appearance: true
parent: null
related:
  - agent-skill-procedural-anchor
  - agent-skill-fixes-slips-not-judgment
  - agent-skill-gain-vs-raw-uncertain
  - agent-skill-library-precision-vs-success
  - skillorchestra-skill-handbook
  - taste-fork-outcome-labels
  - clm-text-steering-and-skill-evolution
status: active
---

## 主張

```yaml
claims:
- id: c1
  role: thesis
  text: 來源案例的組成對 skill 的成敗很關鍵：在兩種 agent、三個基準的比較裡，以成功案例為主、標明成敗的 skill 穩定贏過什麼都不給；只用失敗案例做的，全部輸
  source_quotes:
  - 來源是 `5s0f` 或 `4s1f` 時，兩種 agent、三個基準共 12 格，Skill 全部贏過 Raw。
  - '**原料比格式更早決定成敗。** 成功案例為主、標明成敗的 skill 穩定贏過 Raw；只用失敗案例做的，全部輸。'
  anchor_type: 部落格判斷
  qualifiers:
  - &id001
    text: 例外：把 Codex 產生的經驗搬到 Gemini CLI 的跨框架實驗裡，全失敗來源的 skill 成功率 62%，仍高於 56% 的 Raw 基準線
    source_quote: 作者把 Codex 產生的 skill 和 workflow memory 原封不動搬到 Gemini CLI 上跑…| 來源比例 | 0s5f |…| Skill | 62 |…Skill 六種比例全都高過 56% 的基準線。
  - text: Skill 是從同一批任務的過往執行蒸餾出來、再回去跑這批任務，測的是「重做」，不是遷移到全新任務
    source_quote: Skill 是從**同一批任務**的過往執行蒸餾出來，再回去跑這批任務，測的是「重做」，不是遷移到全新任務。
  importance: 1
  status: normal
- id: c2
  role: context
  text: 這裡的 skill 是把 agent 過去的執行紀錄蒸餾成一份標準化的 SKILL.md；對照的 Raw 是沒有任何先驗經驗的基準線，Workflow memory 則是把清理過的執行紀錄直接附進指令
  source_quotes:
  - '| Raw | 沒有任何先驗經驗 | 基準線 |'
  - '| Workflow memory | 清理過的執行紀錄，直接附進指令 |'
  - '| Skill | 同一批紀錄蒸餾成的標準化 `SKILL.md` |'
  anchor_type: 設計參數
  importance: 2
  status: normal
- id: c3
  role: context
  text: 來源案例的組成用代號表示，s 是成功、f 是失敗：3s2f 就是用 3 筆成功加 2 筆失敗的紀錄去做，實驗從 5s0f（全成功）一路測到 0s5f（全失敗）
  source_quotes:
  - 圖裡的 `5s0f` 到 `0s5f` 是來源案例的組成：`s` 是成功、`f` 是失敗，`3s2f` 就是用 3 筆成功加 2 筆失敗的紀錄去做。
  anchor_type: 設計參數
  numeric_kind: non_comparative
  numeric_reason: 定義
  importance: 2
  status: normal
- id: c4
  role: evidence
  text: 來源以成功為主（5s0f 或 4s1f）時，兩種 agent、三個基準共 12 格，Skill 全部贏過 Raw
  source_quotes:
  - 來源是 `5s0f` 或 `4s1f` 時，兩種 agent、三個基準共 12 格，Skill 全部贏過 Raw。
  anchor_type: 實驗結果
  comparison_target: 同一 agent、同一基準的 Raw
  importance: 2
  status: normal
- id: c5
  role: evidence
  text: 在同樣的兩種 agent、三個基準上，只用失敗案例（0s5f）時 6 格全部輸給 Raw，平均低約 7 個百分點，不如不寫
  source_quotes:
  - 來源是 `5s0f` 或 `4s1f` 時，兩種 agent、三個基準共 12 格，Skill 全部贏過 Raw。
  - '**只有失敗案例，不如不寫。** `0s5f` 時 6 格全部輸給 Raw，平均低約 7 個百分點（本文從 Table 1 計算的簡單平均）。'
  anchor_type: 部落格考證
  comparison_target: 同一 agent、同一基準的 Raw
  qualifiers:
  - *id001
  importance: 2
  status: normal
- id: c6
  role: mechanism
  text: 只知道哪些路不通，拼不出一條走得通的路
  source_quotes:
  - 只知道哪些路不通，拼不出一條走得通的路。
  anchor_type: 部落格推論
  importance: 2
  status: normal
- id: c7
  role: evidence
  text: 蒸餾時有沒有告訴它哪些成功、哪些失敗也很重要：只要來源混了失敗案例，30 格裡有 24 格是有標籤的比較好
  source_quotes:
  - 同一批紀錄，但蒸餾 skill 時**不說**哪些成功、哪些失敗
  - 只要來源混了失敗案例，30 格裡有 24 格是有標籤的比較好。
  anchor_type: 實驗結果
  comparison_target: 同一批紀錄、蒸餾時隱藏成敗標籤的 skill
  qualifiers:
  - text: 規律並不完美，例如 Gemini CLI 在 Terminal-Bench-Pro 上有三格是沒標籤的反而高；方向可以信，單格數字別太當真
    source_quote: 規律並不完美。Gemini CLI 在 Terminal-Bench-Pro 上有三格是沒標籤的反而高…方向可以信，單格的數字別太當真。
  figures:
  - file: figures/demystifying-agent-skills/fig5-outcome-labels.png
    article: demystifying-agent-skills
    src: fig5-outcome-labels.png
    caption: 圖 4｜蒸餾 skill 時看得到（藍）與看不到（橘）成敗標籤的成功率。（來源：原始論文 Figure 5）
    sha256: a0c49aceca56acbf2b179fcaee41f44619c2feee88112a1182f813e96d3e0aa1
  importance: 2
  status: normal
- id: c8
  role: anchor
  text: 最極端的例子是 Gemini CLI 在 Terminal-Bench 2.0 的 3s2f：蒸餾時有成敗標籤，成功率 74.6%；沒標籤只剩 40.0%
  source_quotes:
  - 最極端的例子是 Gemini CLI 在 Terminal-Bench 2.0 的 `3s2f`：有標籤 74.6%，沒標籤只剩 40.0%。
  anchor_type: 實驗結果
  comparison_target: 同一批紀錄、蒸餾時隱藏成敗標籤的 skill（40.0%）
  importance: 3
  status: normal
- id: c9
  role: mechanism
  text: 分不清哪一段是示範、哪一段是教訓，就可能把錯的做法也寫成步驟
  source_quotes:
  - 分不清哪一段是示範、哪一段是教訓，就可能把錯的做法也寫成步驟。
  anchor_type: 部落格推論
  importance: 3
  status: normal
- id: c10
  role: evidence
  text: 直接附執行紀錄則很看場合：Codex 在 Terminal-Bench 2.0 上不管怎麼配都比 Raw 差（27% 到 45%，Raw 是 59%）；換到其他組合，30 格裡又有 26 格比 Raw 好
  source_quotes:
  - '**Workflow memory 很看場合。** Codex 在 Terminal-Bench 2.0 上，不管怎麼配，附上執行紀錄都比 Raw 差（27% 到 45%，Raw 是 59%）；換到其他組合，30 格裡又有 26 格比 Raw 好。'
  anchor_type: 實驗結果
  comparison_target: 同一 agent、同一基準的 Raw
  importance: 4
  status: normal
- id: c11
  role: evaluation
  text: 實際做法是從跑成功的紀錄開始寫，失敗案例當配角，並清楚標明每一筆是成功還是失敗；成敗由測試或自動驗證程式判定，不要採信 agent 自己的回報
  source_quotes:
  - '**從跑成功的紀錄開始寫，失敗案例當配角。**（論文支持）至少要有成功案例打底，並清楚標明每一筆是成功還是失敗，而且由測試或 verifier 判定，不要採信 agent 自己的回報。'
  - 成敗一律由 **verifier**（自動驗證程式）判定
  anchor_type: 部落格判斷
  importance: 2
  status: normal
```
