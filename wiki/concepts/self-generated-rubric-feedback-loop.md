---
id: self-generated-rubric-feedback-loop
title: 沒有標準答案可對時，讓出題者在出題當下就定義二元 Rubric，自己造一個反饋迴圈
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
- article: ctx2skill
  article_title: "LLM 能自己出題、自己解題，煉出技能檔嗎？拆解 Ctx2Skill"
  url: https://datasciocean.com/paper-intro/ctx2skill/
  sections:
  - 沒有外部反饋可以驗證對錯
  - 自我對弈本身也有風險：對抗性崩潰
  - 五個各司其職的 Agent
  - 步驟三：Judge 嚴格評判
  - Challenger：想新招
  - 裁判模型的不對稱設定
  - 實驗四：拔掉 Challenger 演化的消融實驗
  - 心法二：自己造一個反饋迴圈
  - 這套方法有哪些限制
  first_appearance: true
parent: null
related:
  - ctx2skill-self-play-method
  - ctx2skill-cross-time-replay
  - ctx2skill-results-transfer
  - judge-readable-vs-derive
status: active
---

## 主張

```yaml
claims:
- id: c1
  role: thesis
  text: 沒有外部編譯器或標準答案可用時，可以讓出題者在出題當下自己定義好二元檢核表（Rubrics），人為創造出內部反饋迴圈；這個「出題兼定義判準」的思路不只限於情境學習，任何缺乏 ground truth 的自動化評估場景都可以套用
  source_quotes:
  - "沒有外部編譯器或標準答案可用時，可以讓「出題者在出題當下，自己定義好二元檢核表（Rubrics）」，人為創造出內部反饋迴圈。這幫非驗證領域的自我演化開了一條新路——不只限於情境學習，任何缺乏 ground truth 的自動化評估場景，都可以套用這個「出題兼定義判準」的思路。"
  anchor_type: 部落格判斷
  qualifiers:
  - text: 前提是文本裡存在明確的規則、流程與邏輯；寫作、創意發想這種主觀、沒有絕對對錯的情境，「出題 → Rubric 判定」的閉環立不起來
    source_quote: "這套方法高度依賴文本裡存在明確的規則、流程與邏輯。像寫作、創意發想這種主觀、沒有絕對對錯的情境，「出題 → Rubric 判定」這個閉環根本立不起來。"
  importance: 1
  status: normal
- id: c2
  role: context
  text: 過去成功的自動化技能建構框架（AutoSkill、SkillX、AutoRefine）走得通，是因為它們運作在可驗證的領域：寫程式可以丟給編譯器跑，解數學題可以對答案；情境學習要做的是純文本的語意理解與規則套用（例如判斷某個桌遊動作合不合規則），沒有編譯器也沒有標準答案，少了這種外部客觀反饋，既有的自動化技能演化流程就停擺
  source_quotes:
  - "過去成功的自動化技能建構框架（AutoSkill、SkillX、AutoRefine）之所以走得通，是因為它們運作在「可驗證」的領域：寫程式可以丟給編譯器跑，解數學題可以對答案。"
  - "情境學習不一樣——模型要做的是純文本的語意理解與規則套用，例如判斷某個桌遊動作合不合規則。這裡沒有編譯器，也沒有標準答案，一旦少了這種外部客觀反饋，既有的自動化技能演化流程就直接停擺。"
  anchor_type: 外部研究引用
  importance: 2
  status: normal
- id: c3
  role: context
  text: 學界常見的解法是「出題者（Challenger）與解題者（Reasoner）」的自我對弈：由 Challenger 出題兼評分，人為創造出反饋訊號。Ctx2Skill 的 Challenger 看著文本與出題技能，生成多道任務與對應的二元（通過／不通過）Rubrics；Judge 是一個中立、不配備任何技能的固定模型，嚴格判定答案是否通過所有 Rubrics
  source_quotes:
  - "要在沒有外部反饋的情況下製造一個內部反饋迴圈，學界常見的解法是設計「出題者（Challenger）與解題者（Reasoner）」的自我對弈：由 Challenger 出題兼評分，人為創造出反饋訊號。"
  - "負責出題。看著 … 與目前的出題技能 … ，生成 … 道任務與對應的二元 Rubrics。"
  - "負責閱卷。是一個中立、不配備任何技能的固定模型，嚴格判定 … 是否通過所有 Rubrics。"
  anchor_type: 設計參數
  importance: 2
  status: normal
- id: c4
  role: mechanism
  text: 判定採 all-or-nothing：只要有一條 Rubric 沒過，整題就算失敗，逼解題者展現極高的細節遵循能力
  source_quotes:
  - "這是一個 all-or-nothing 的判法：只要有一條 Rubric 沒過 … ，整題就算失敗 … 。這逼著 Reasoner 得展現極高的細節遵循能力，差一點都不行。"
  anchor_type: 設計參數
  importance: 3
  status: normal
- id: c5
  role: mechanism
  text: 裁判比選手強：測 GPT-4.1 的能力時，Challenger、Reasoner、Proposer、Generator 全都用 GPT-4.1，但 Judge 固定用更強的 GPT-5.1
  source_quotes:
  - "論文的作法是：測 GPT-4.1 的能力時，Challenger、Reasoner、Proposer、Generator 全都用 GPT-4.1，但 Judge 固定用更強的 GPT-5.1。"
  anchor_type: 設計參數
  numeric_kind: non_comparative
  numeric_reason: 名稱
  importance: 2
  status: normal
- id: c6
  role: evaluation
  text: blog 的理由：自我對弈有 Reward Hacking 的陷阱，Judge 不夠聰明時，Reasoner 學到的可能是「怎麼騙過裁判」而不是讀懂文本；Judge 若跟 Reasoner 同等級，後期寫出的精緻答案可能批改不動，回饋訊號一旦失準，演化方向就跟著走偏；道理是裁判的眼力得比選手好
  source_quotes:
  - "自我對弈裡有個常見陷阱叫 Reward Hacking：如果 Judge 不夠聰明，Reasoner 在演化過程中學到的，可能是「怎麼騙過裁判」，而不是真正讀懂文本。"
  - "道理很直白——裁判的眼力得比選手好。如果 Judge 跟 Reasoner 是同一個等級，Reasoner 到了第三輪以後寫出的精緻答案，Judge 可能根本批改不動，回饋訊號一旦失準，演化方向就跟著走偏。"
  anchor_type: 部落格推論
  importance: 3
  status: normal
- id: c7
  role: mechanism
  text: 出題者也要跟著進化：為了不讓 Reasoner 摸清題型後對弈失去張力，Challenger 靠 Reasoner 解出的成功案例自我升級，分析 Reasoner 是怎麼破解題目的，藉此找出出題方式的漏洞
  source_quotes:
  - "為了不讓 Reasoner 摸清題型後對弈失去張力，Challenger 也得靠成功案例 … 自我升級——分析 Reasoner 是怎麼破解題目的，藉此找出出題方式的漏洞："
  anchor_type: 設計參數
  importance: 2
  status: normal
- id: c8
  role: evidence
  text: 拔掉 Challenger 演化出題技能的機制、讓它每一輪都用隨機、未優化的 Prompt 出題（消融名稱 -w/o Challenger Skills Evolving），GPT-4.1 的解題率從 16.5% 跌到 13.8%（-2.7%），是所有消融實驗裡摔得最重的一項
  source_quotes:
  - "做法是拔掉 Challenger 演化出題技能的機制，讓它每一輪都用隨機、未優化的 Prompt 出題（消融名稱是 `-w/o Challenger Skills Evolving`，對照表 3 的 Ablation Study 區塊）。"
  - "這是所有消融實驗裡摔得最重的一項：GPT-4.1 上的解題率直接從 16.5% 暴跌到 13.8%（-2.7%）。"
  anchor_type: 實驗結果
  comparison_target: 完整 Ctx2Skill（GPT-4.1，Challenger 有演化出題技能）
  figures:
  - file: figures/ctx2skill/table3.png
    article: ctx2skill
    src: table3.png
    caption: 表 3 — CL-bench 分析結果總表（涵蓋消融實驗、變體設計、技能遷移、回放效果等區塊，後面兩節提到相同資料時就不重複貼圖了）。（來源：原始論文 Table 3。）
    sha256: 56b110091f277dc856735b5f20f3a009c70ab1a1554c38a0830498a6b481fca5
  importance: 2
  status: normal
- id: c9
  role: evaluation
  text: blog 從這個消融得出：沒有對抗就沒有進化。出題水準停在原地（題目重複、太簡單），解題者很快就會停滯；設計任何合成資料生成或自我演化框架時，「升級考卷」跟「升級考生」得雙軌並行，才能維持持續的對抗壓力
  source_quotes:
  - "這印證了一條對話式 Agent 設計的鐵律——沒有對抗，就沒有進化。如果對手出題水準停在原地（題目重複、太簡單），Reasoner 很快就會陷入停滯，失去繼續挖掘文本隱含規則的動力。設計任何合成資料生成或自我演化框架時，「升級考卷」跟「升級考生」得雙軌並行，才能維持持續的對抗壓力。"
  anchor_type: 部落格判斷
  importance: 3
  status: normal
- id: c10
  role: evaluation
  text: 對抗也有副作用：隨著對弈輪數增加，Challenger 為了突破 Reasoner 的防線會愈出愈刁鑽、愈極端，生出一堆邊緣案例；論文把由此引發的問題稱為「對抗性崩潰」，是 Ctx2Skill 整套設計要正面處理的核心風險
  source_quotes:
  - "但這個機制自己也有副作用：隨著對弈輪數增加，Challenger 為了突破 Reasoner 的防線，會愈出愈刁鑽、愈極端，逐漸生出一堆邊緣案例。"
  - "論文把這個現象稱為「對抗性崩潰（Adversarial Collapse）」，是 Ctx2Skill 整套設計要正面處理的核心風險。"
  anchor_type: 原作者解讀
  importance: 3
  status: normal
- id: c11
  role: evaluation
  text: all-or-nothing 的判定可能過嚴：有時會因極細微的格式落差或語意微調，Reasoner 的 Rubric 通過率明明很高、題目卻整題被判失敗，導致演化方向過度偏向格式微調，而不是邏輯改進
  source_quotes:
  - "採用 all-or-nothing 判定，有時候會因為極細微的格式落差或語意微調——Reasoner 的 Rubric 通過率明明有 90%，題目卻整題被判失敗——導致演化方向過度偏向格式微調，而不是邏輯改進。"
  anchor_type: 部落格推論
  importance: 3
  status: normal
```
