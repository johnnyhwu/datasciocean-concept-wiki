---
id: ctx2skill-results-transfer
title: Ctx2Skill 煉出的技能讓三個 GPT 模型都變強，強模型煉的技能還能直接掛給弱模型用
type_hint: 發現
context_type: bound_to_source
sources:
- article: ctx2skill
  article_title: "LLM 能自己出題、自己解題，煉出技能檔嗎？拆解 Ctx2Skill"
  url: https://datasciocean.com/paper-intro/ctx2skill/
  sections:
  - 推論與部署：一次提煉、終身受用
  - 實驗設計與關鍵發現
  - 實驗一：主結果——Ctx2Skill 到底有沒有用
  - 實驗二：技能可以跨模型遷移嗎
  - 這套方法有哪些限制
  - 結論
  first_appearance: true
parent: null
related:
  - ctx2skill-self-play-method
  - ctx2skill-cross-time-replay
  - self-generated-rubric-feedback-loop
  - skillorchestra-results-routing-collapse
  - rrsi-results-transfer-over-evolve
  - agent-skill-gain-vs-raw-uncertain
status: active
---

## 主張

```yaml
claims:
- id: c1
  role: thesis
  text: Ctx2Skill 的主結果全面超越無技能基準與其他自動化技能生成方法，技能也可以跨模型遷移，達成低成本的知識蒸餾；但它不是萬靈丹，前期建構成本、只適用於規則明確的情境、過嚴的評判機制，都是落地前得算清楚的成本
  source_quotes:
  - "實驗數據撐得住這套設計：主結果全面超越無技能基準與其他自動化方法，技能可以跨模型遷移、達成低成本的知識蒸餾"
  - "它也不是萬靈丹——前期建構成本、只適用於規則明確的情境、以及過嚴的評判機制，都是實際落地前得算清楚的成本。"
  anchor_type: 部落格判斷
  qualifiers:
  - text: 這些結果都是在 CL-bench 這個基準測試上量的
    source_quote: "作者在 CL-bench 這個基準測試上做了完整評估"
  importance: 1
  status: normal
- id: c2
  role: context
  text: Ctx2Skill 讓出題的 Challenger 與解題的 Reasoner 自我對弈，不更新模型參數、不靠人工標註與外部反饋，從一份長文本提煉出可重複使用的自然語言技能檔，上線時把技能檔放在 LLM 前面當 Prompt 使用
  source_quotes:
  - "Ctx2Skill 解決的問題很具體：怎麼讓 LLM 在零參數更新、沒有人工標註、沒有外部反饋的前提下，自己從陌生的長文本裡煉出可重複使用的技能。"
  - "第一，線上推論完全是 Prompt Engineering，不需要昂貴的 GPU 微調"
  anchor_type: 設計參數
  importance: 2
  status: normal
- id: c3
  role: context
  text: CL-bench 有 500 個複雜情境、1,899 個任務、31,607 條評分標準，涵蓋領域知識推理、規則系統應用、程序任務執行、經驗發現與模擬四個高難度類別
  source_quotes:
  - "作者在 CL-bench 這個基準測試上做了完整評估——500 個複雜情境、1,899 個任務、31,607 條評分標準，涵蓋四個高難度類別：領域知識推理、規則系統應用、程序任務執行、經驗發現與模擬。"
  anchor_type: 背景說明
  numeric_kind: non_comparative
  numeric_reason: 計數
  importance: 3
  status: normal
- id: c4
  role: context
  text: 主實驗比較三種對照：完全沒有技能、裸跑的前沿模型；直接一次性生成技能的 Prompting 基準；文獻中的 AutoSkill4Doc 基準
  source_quotes:
  - "實驗比較了三種設定：完全沒有技能的 Frontier LM（裸跑）、直接一次性生成技能的 Prompting 基準，以及文獻中的 AutoSkill4Doc 基準。"
  anchor_type: 設計參數
  importance: 3
  status: normal
- id: c5
  role: anchor
  text: Ctx2Skill 在三個 backbone 上都提升解題率：GPT-4.1 從 11.1% 到 16.5%（+5.4%），GPT-5.1 從 21.1% 到 25.8%（+4.7%），GPT-5.2 從 18.2% 到 21.4%（+3.2%）
  source_quotes:
  - "Ctx2Skill 在所有 backbone 模型上都取得明顯提升：GPT-4.1 從 11.1% 提升到 16.5%（+5.4%），GPT-5.1 從 21.1% 提升到 25.8%（+4.7%），GPT-5.2 從 18.2% 提升到 21.4%（+3.2%）。"
  anchor_type: 實驗結果
  comparison_target: 同一模型不帶技能裸跑的解題率
  figures:
  - file: figures/ctx2skill/table1.png
    article: ctx2skill
    src: table1.png
    caption: 表 2 — CL-bench 主要結果：Ctx2Skill 對比無技能基準與其他技能生成方法。（來源：原始論文 Table 1。）
    sha256: 0f52957e99a517591cf9d57f0c71cc018db41a4696ffc7184c693988594924ac
  importance: 2
  status: normal
- id: c6
  role: evidence
  text: 提升最明顯的是「程序任務執行」類別：GPT-4.1 從 10.4% 到 17.6%（+7.2%）
  source_quotes:
  - "提升最明顯的是「程序任務執行」這個類別，GPT-4.1 從 10.4% 一路衝到 17.6%（+7.2%）。"
  anchor_type: 實驗結果
  comparison_target: GPT-4.1 在程序任務執行類別不帶技能裸跑的解題率
  importance: 3
  status: normal
- id: c7
  role: evaluation
  text: blog 的解讀：純文本的情境學習對現在最頂尖的 LLM 依然很難（GPT-5.1 裸跑的解題率也很低）；單次生成的 Prompting、或簡單切片文件的 AutoSkill4Doc，都不足以抓到文本裡複雜的語意規則，只有對弈打磨出來的結構化技能才真正幫上忙
  source_quotes:
  - "這組數字說明一件事：純文本的情境學習，對現在最頂尖的 LLM 依然很難——GPT-5.1 裸跑也只有 21.1% 的解題率。單次生成的 Prompting、或是簡單切片文件的 AutoSkill4Doc，都不足以抓到文本裡複雜的語意規則；只有透過對弈打磨出來的結構化技能，才能真正幫模型精準推理。"
  anchor_type: 部落格判斷
  numeric_kind: non_comparative
  numeric_reason: 名稱
  importance: 3
  status: normal
- id: c8
  role: mechanism
  text: 跨模型遷移實驗把 GPT-5.1 對弈提煉出的技能庫直接掛給 GPT-4.1 解題，不動程式碼、不碰模型權重，測強模型的技能能不能給弱模型用
  source_quotes:
  - "強模型對弈提煉出來的技能，能不能直接拿給弱模型用，做到不用動任何程式碼、不用碰模型權重的知識蒸餾？作法是把 GPT-5.1 跑出來的技能庫，掛給 GPT-4.1 解題"
  anchor_type: 設計參數
  numeric_kind: non_comparative
  numeric_reason: 名稱
  importance: 3
  status: normal
- id: c9
  role: anchor
  text: 裸跑只有 11.1% 的 GPT-4.1，掛上 GPT-5.1 提煉的技能後到 16.1%，已非常接近 GPT-4.1 用自己技能的 16.5%
  source_quotes:
  - "原本裸跑只有 11.1% 解題率的 GPT-4.1，掛上 GPT-5.1 提煉出的技能後，成績飆到 16.1%——已經非常接近 GPT-4.1 用自己技能的上限（16.5%）。"
  anchor_type: 實驗結果
  comparison_target: GPT-4.1 裸跑（11.1%）與 GPT-4.1 掛自己對弈提煉的技能（16.5%）
  figures:
  - file: figures/ctx2skill/table3.png
    article: ctx2skill
    src: table3.png
    caption: 表 3 — CL-bench 分析結果總表（涵蓋消融實驗、變體設計、技能遷移、回放效果等區塊，後面兩節提到相同資料時就不重複貼圖了）。（來源：原始論文 Table 3。）
    sha256: 56b110091f277dc856735b5f20f3a009c70ab1a1554c38a0830498a6b481fca5
  importance: 2
  status: normal
- id: c10
  role: evaluation
  text: blog 認為這代表「大模型離線提煉 SOP、小模型線上執行」的師徒制範式可行：花一次成本讓大模型跑 Ctx2Skill 提煉技能，之後線上查詢交給便宜的小模型搭配這份技能
  source_quotes:
  - "這代表「大模型離線提煉 SOP、小模型線上執行」這種師徒制範式完全可行。實務上，大模型的推論成本往往偏高，只要花一次成本讓大模型跑 Ctx2Skill 提煉技能，之後線上查詢全部交給便宜的小模型搭配這份技能"
  anchor_type: 部落格判斷
  qualifiers:
  - text: 遷移後的 16.1% 接近的是 GPT-4.1 用自己技能的上限 16.5%，不是 GPT-5.1 的水準
    source_quote: "已經非常接近 GPT-4.1 用自己技能的上限（16.5%）"
  importance: 3
  status: normal
- id: c10b
  role: evaluation
  text: blog 稱小模型搭配大模型煉的技能，就能用很低的成本拿到接近大模型的解題表現
  source_quotes:
  - "之後線上查詢全部交給便宜的小模型搭配這份技能，就能用很低的成本拿到接近大模型的解題表現。"
  anchor_type: 部落格判斷
  importance: 5
  status: pending_author_confirmation
- id: c11
  role: evaluation
  text: 成本攤銷：自我對弈階段會消耗不少 API token（論文設定 5 輪迭代、每輪 5 題，一次大概是幾十美元），但每份 Context 文件只需要跑這一次，之後上千次查詢都能重複使用同一份技能，成本被大量攤銷
  source_quotes:
  - '雖然自我對弈階段會消耗不少 API token（論文設定 \(N=5\)、\(M=5\)，一次大概是幾十美元的成本），但每份 Context 文件只需要跑這一次——之後上千次查詢都能重複使用同一份 \(S^R_*\)，成本被大量攤銷掉。'
  - "離線對弈階段（5 輪迭代、每輪 5 題、多個 Agent 呼叫）"
  anchor_type: 部落格考證
  numeric_kind: non_comparative
  numeric_reason: 計數
  importance: 3
  status: normal
- id: c12
  role: evaluation
  text: 前期建構成本不低：論文提到含大量探索性實驗在內，總 API 成本約 30,000 美元
  source_quotes:
  - "**前期建構成本不低**：雖然推論成本被攤銷掉了，但離線對弈階段（5 輪迭代、每輪 5 題、多個 Agent 呼叫）會吃掉不少 API token——論文提到含大量探索性實驗在內，總 API 成本約 30,000 美元。"
  anchor_type: 實驗結果
  comparison_target: 無直接比較對象；是整篇論文的 API 總花費（含大量探索性實驗），不是單份文件跑一次對弈的成本
  importance: 3
  status: normal
```
