---
id: ctx2skill-self-play-method
title: Ctx2Skill 讓出題者與解題者自我對弈，不改參數、不靠標註，從長文本煉出可重用的技能檔
type_hint: 方法
context_type: bound_to_source
sources:
- article: ctx2skill
  article_title: "LLM 能自己出題、自己解題，煉出技能檔嗎？拆解 Ctx2Skill"
  url: https://datasciocean.com/paper-intro/ctx2skill/
  sections:
  - 前言
  - Ctx2Skill 整體設計：五個角色的自我對弈
  - 先把問題形式化
  - 五個各司其職的 Agent
  - 步驟三：Judge 嚴格評判
  - 考卷分流
  - Reasoner：補破網
  - Challenger：想新招
  - 推論與部署：一次提煉、終身受用
  - 技能的嚴格內部解剖學
  - 純粹負面反饋：嚴格按邊路由
  - 心法一：把「認知任務」拆開來做
  - 這套方法有哪些限制
  first_appearance: true
parent: null
related:
  - ctx2skill-cross-time-replay
  - ctx2skill-results-transfer
  - self-generated-rubric-feedback-loop
  - clm-text-steering-and-skill-evolution
  - selfindex-diagnose-revise-loop
status: active
---

## 主張

```yaml
claims:
- id: c1
  role: thesis
  text: Ctx2Skill 讓一對會協同進化的 Agent——出題的 Challenger 與解題的 Reasoner——在沒有人類標註、沒有外部反饋的前提下，透過自我對弈與文字修改，自動為特定文本提煉出推理技能
  source_quotes:
  - "Ctx2Skill 的核心想法，用一句話講完：讓一對會協同進化的 AI Agent——出題的 Challenger 與解題的 Reasoner——在沒有人類標註、沒有外部反饋的前提下，透過自我對弈與文字修改，自動為特定文本提煉出推理技能。"
  anchor_type: 設計參數
  qualifiers:
  - text: 這套方法高度依賴文本裡存在明確的規則、流程與邏輯；寫作、創意發想這種主觀、沒有絕對對錯的情境，「出題 → Rubric 判定」的閉環立不起來
    source_quote: "這套方法高度依賴文本裡存在明確的規則、流程與邏輯。像寫作、創意發想這種主觀、沒有絕對對錯的情境，「出題 → Rubric 判定」這個閉環根本立不起來。"
  importance: 1
  status: normal
- id: c2
  role: context
  text: 它要解決的是情境學習（Context Learning）的處境：模型得在推論當下讀懂一份從沒見過的長文本（例如全新的 API 文件、一套自訂桌遊規則、某個領域的實驗規範），從中歸納出隱含的規則與操作程序，才能正確解題
  source_quotes:
  - "這正是情境學習（Context Learning）在 LLM 身上遇到的處境：模型得在推論當下讀懂一份從沒見過的長文本——可能是全新的 API 文件、一套自訂桌遊規則，或是某個領域的實驗規範——並從中歸納出隱含的規則與操作程序，才能正確解題。"
  anchor_type: 背景說明
  importance: 2
  status: normal
- id: c3
  role: context
  text: Ctx2Skill 不做任何參數微調，純粹在推論層運作；技能萃取過程不需要人類標註答案，也沒有外部反饋（例如編譯器或標準答案）可用，產物是一份人類看得懂的自然語言技能檔，之後可以直接掛在任何 LLM 前面重複使用
  source_quotes:
  - "它的定位很明確：不做任何參數微調，純粹在推論層運作；而且整個技能萃取過程不需要人類標註答案，也沒有外部反饋（例如編譯器或標準答案）可用——多個 Agent 靠自我對弈，自己把文本裡的隱含規則濃縮成一份人類看得懂的自然語言技能檔，之後就能直接掛在任何 LLM 前面重複使用。"
  anchor_type: 設計參數
  importance: 2
  status: normal
- id: c4
  role: mechanism
  text: 論文把問題形式化成三個要素：一份全新的複雜文本（Context）、必須依賴這份文本才能解答的任務（Tasks）、每個任務一組二元（通過／不通過）的評分標準（Rubrics）；目標是生成一個自然語言技能庫，放在系統前端當 Prompt 時，模型的答案能完美通過所有 Rubrics
  source_quotes:
  - "一個情境學習任務，由三個要素組成："
  - "一份全新的複雜文本，例如一份桌遊規則手冊。"
  - "必須依賴 … 才能解答的任務。"
  - "針對任務 … 的一組二元（通過／不通過）評分標準。"
  - "目標是生成一個自然語言技能庫 … ，讓它作為系統前端的 Prompt 時，模型 … 產生的答案 … 能完美通過所有 Rubrics："
  anchor_type: 設計參數
  importance: 3
  status: normal
- id: c5
  role: mechanism
  text: 每一輪迭代由五個參數凍結的 LLM Agent 協同運作：Challenger 看著文本與出題技能出題並附上二元 Rubrics；Reasoner 看著文本、題目與解題技能作答；Judge 是中立、不配備任何技能的固定模型，負責判定答案是否通過所有 Rubrics；Proposer（雙方各一個）批次分析考卷，產出 JSON 格式的技能修改建議書；Generator（雙方各一個）把建議書寫成人類可讀的 Markdown 技能檔
  source_quotes:
  - "每一輪迭代 … ，系統由五個參數凍結的 LLM Agent 協同運作："
  - "負責出題。看著 … 與目前的出題技能 … ，生成 … 道任務與對應的二元 Rubrics。"
  - "負責解題。看著 … 、題目 … 、與目前的解題技能 … ，產出回答"
  - "負責閱卷。是一個中立、不配備任何技能的固定模型，嚴格判定 … 是否通過所有 Rubrics。"
  - "雙方各一個）**：負責診斷。批次分析考卷，產出高階的「技能修改建議書」（JSON 格式）。"
  - "雙方各一個）**：負責動手寫。把診斷書轉化成排版嚴謹、人類可讀的 Markdown 技能檔"
  anchor_type: 設計參數
  figures:
  - file: figures/ctx2skill/figure2.png
    article: ctx2skill
    src: figure2.png
    caption: 圖 2 — Ctx2Skill 架構總覽：（a）自我對弈迴圈，（b）跨時間回放機制。（來源：原始論文 Figure 2。）
    sha256: 472c443ef13793567ced4eb99c4fda7d0fe16894bfc0e056b99e910885625903
  importance: 2
  status: normal
- id: c6
  role: mechanism
  text: Judge 用 all-or-nothing 的判法：只要有一條 Rubric 沒過，整題就算失敗，逼 Reasoner 展現極高的細節遵循能力
  source_quotes:
  - "這是一個 all-or-nothing 的判法：只要有一條 Rubric 沒過 … ，整題就算失敗 … 。這逼著 Reasoner 得展現極高的細節遵循能力，差一點都不行。"
  anchor_type: 設計參數
  importance: 3
  status: normal
- id: c7
  role: mechanism
  text: 評判完的題目分成失敗堆與成功堆，分別送往兩邊：失敗題送給 Reasoner Proposer 診斷，輸出含 action（新增／合併）、skill_name、proposed_skill 等欄位的 JSON，再由 Reasoner Generator 寫成新的解題技能檔；成功題送給 Challenger 這一側，分析 Reasoner 是怎麼破解題目的，找出出題方式的漏洞來升級出題技能
  source_quotes:
  - "個任務評判完後，系統自動分成兩堆："
  - "失敗的題目送給 Reasoner Proposer 診斷："
  - "輸出是一份 JSON，包含 `action`（新增／合併）、`skill_name`、`proposed_skill`（高階概念）等欄位。接著由 Reasoner Generator 把這份診斷書實體化成新技能檔："
  - "Challenger 也得靠成功案例 … 自我升級——分析 Reasoner 是怎麼破解題目的，藉此找出出題方式的漏洞："
  anchor_type: 設計參數
  importance: 2
  status: normal
- id: c8
  role: evidence
  text: 失敗案例只送 Reasoner、成功案例只送 Challenger 是刻意的設計；作者測過直覺版本——把成功和失敗案例一起塞給 Reasoner Proposer（論文稱為 Joint Outcome Skill Update），解題率反而下降了 1.0%
  source_quotes:
  - "反向演化時，作者刻意把 Failed 案例只送給 Reasoner、Solved 案例只送給 Challenger，而不是兩邊都塞給 Reasoner Proposer 讓它「順便學一下成功經驗」。作者確實測過這個直覺版本——把 Solved 和 Failed 一起塞給 Reasoner Proposer，論文稱為 Joint Outcome Skill Update——結果解題率反而下降了 1.0%。"
  anchor_type: 實驗結果
  comparison_target: 原設計（Failed 只送 Reasoner、Solved 只送 Challenger）的 Ctx2Skill
  figures:
  - file: figures/ctx2skill/table3.png
    article: ctx2skill
    src: table3.png
    caption: 表 3 — CL-bench 分析結果總表（涵蓋消融實驗、變體設計、技能遷移、回放效果等區塊，後面兩節提到相同資料時就不重複貼圖了）。（來源：原始論文 Table 3。）
    sha256: 56b110091f277dc856735b5f20f3a009c70ab1a1554c38a0830498a6b481fca5
  importance: 3
  status: normal
- id: c9
  role: evaluation
  text: blog 對這個結果的解釋：資訊密度與對焦度很重要，把「你這裡做得很完美」這種無用資訊也塞進去，反而會分散 Proposer 的注意力；純粹的失敗驅動能讓 Proposer 像 debugger 一樣專注找出並修掉 bug
  source_quotes:
  - "原因跟 LLM 的 Context Window 特性有關：資訊密度與對焦度很重要，如果把「你這裡做得很完美」這種無用資訊也塞進去，反而會分散 Proposer 的注意力。純粹的失敗驅動，能強迫 Proposer 像 debugger 一樣，百分之百專注在找出並修掉 bug"
  anchor_type: 部落格推論
  importance: 4
  status: normal
- id: c10
  role: mechanism
  text: 技能更新拆成兩個角色，blog 比喻為「醫生看診、藥劑師配藥」：Proposer 只看病歷（Trace）、寫 JSON 診斷書，不管 Markdown 怎麼排；Generator 專心照著診斷書，把它轉成有 YAML 標頭、排版完整的 Markdown。若讓一個 LLM 看著錯誤案例直接改技能檔，它得同時處理「邏輯上錯在哪」與「格式要排版精準」，容易顧此失彼
  source_quotes:
  - "這裡的 Proposer／Generator 拆分，其實就是「醫生看診、藥劑師配藥」的分工。如果直接叫一個 LLM 看著錯誤案例去改 Markdown 技能檔，它常常得同時處理「邏輯上錯在哪」跟「格式要排版精準」兩件事，容易顧此失彼。Proposer 只負責看病歷（Trace）、寫診斷書（JSON），不用管 Markdown 怎麼排；Generator 專心照著診斷書配藥，把它轉成有 YAML 標頭、排版完整的 Markdown。"
  anchor_type: 設計參數
  importance: 3
  status: normal
- id: c11
  role: evaluation
  text: blog 把這個拆分一般化成可遷移的原則：不要叫同一個 Agent 同時做「深度推理」跟「嚴格排版」，拆成專注邏輯診斷的 Proposer 與專注格式與實體化的 Generator，能明顯提高輸出品質與穩定度；任何要求 LLM 同時做分析與排版的場景都可以借鏡
  source_quotes:
  - "不要叫同一個 Agent 同時做「深度推理」跟「嚴格排版」。拆成 Proposer（專注邏輯診斷）跟 Generator（專注格式與實體化）兩個角色，能明顯提高輸出品質與穩定度"
  - "任何要求 LLM 同時做分析與排版的場景都可以借鏡。"
  anchor_type: 部落格判斷
  importance: 3
  status: normal
- id: c12
  role: mechanism
  text: 為了避免技能檔寫成「請仔細閱讀」這種空話，作者在 Generator 的 Prompt 裡強制規定技能檔（SKILL.md）必須包含四個區塊：答題前檢查表（Pre-answer checklist，作答前先做顯式資訊提取）、具體作答步驟（Response procedure，規定思考路徑甚至句型模板）、自我驗證步驟（Self-verification steps，寫完草稿後自我對照）、常見避坑指南（Common pitfalls to avoid）
  source_quotes:
  - "如果放任 LLM 自由發揮寫技能庫，很容易寫出「請仔細閱讀」、「注意時間限制」這種空話。為了讓產出的技能真的有約束力，作者在 Generator 的 Prompt 裡，強制規定技能檔（`SKILL.md`）必須包含以下四個區塊，不允許夾雜其他廢話："
  - "Pre-answer checklist（答題前檢查表）**：強制 Reasoner 作答前先做顯式資訊提取"
  - "Response procedure（具體作答步驟）**：規定第一步、第二步、第三步的思考路徑，甚至指定句型模板"
  - "Self-verification steps（自我驗證步驟）**：寫完草稿後要求模型自我對照"
  - "Common pitfalls to avoid（常見避坑指南）**：列出這個領域常見的直覺性錯誤。"
  anchor_type: 設計參數
  importance: 3
  status: normal
- id: c13
  role: evaluation
  text: blog 認為這個結構把語意模糊的自然語言提示，轉成強約束的「逐步執行演算法」，逼 LLM 在推理時執行自我檢查，降低因粗心或幻覺導致的 Rubric 違規
  source_quotes:
  - "這個結構把語意模糊的自然語言提示，轉成了強約束的「逐步執行演算法」，逼 LLM 在推理時執行自我檢查，大幅降低因為粗心或幻覺導致的 Rubric 違規。"
  anchor_type: 部落格推論
  importance: 4
  status: normal
- id: c14
  role: mechanism
  text: 選出最終技能之後，自我對弈迴圈就功成身退；上線面對全新任務時，只要把這份技能、文本與任務一起交給 Reasoner。線上推論完全是 Prompt Engineering、不需要 GPU 微調，而且每份文件只需要跑一次對弈，之後上千次查詢都重複使用同一份技能
  source_quotes:
  - "選出來之後，整個自我對弈迴圈就功成身退了。實際上線時，面對全新、未知的任務 … ，只需要："
  - "第一，線上推論完全是 Prompt Engineering，不需要昂貴的 GPU 微調"
  - "但每份 Context 文件只需要跑這一次——之後上千次查詢都能重複使用同一份"
  anchor_type: 設計參數
  importance: 2
  status: normal
```
