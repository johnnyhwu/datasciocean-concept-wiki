---
id: ctx2skill-cross-time-replay
title: 自我對弈跑愈久技能不一定愈好：Ctx2Skill 用難題 × 簡單題通過率相乘，挑出不偏科的版本
type_hint: 發現
context_type: bound_to_source
sources:
- article: ctx2skill
  article_title: "LLM 能自己出題、自己解題，煉出技能檔嗎？拆解 Ctx2Skill"
  url: https://datasciocean.com/paper-intro/ctx2skill/
  sections:
  - 自我對弈本身也有風險：對抗性崩潰
  - 探針題庫的暗中收集
  - 跨時間回放機制：用乘法公式挑出不偏科的技能
  - 大會考
  - 拉普拉斯平滑通過率
  - 乘法判定
  - 探針題庫的防禦性資料清洗
  - 實驗一：主結果——Ctx2Skill 到底有沒有用
  - 實驗三：對抗性崩潰是真的嗎？跨時間回放機制的效果
  - 心法三：自我演化系統要有防禦性設計
  first_appearance: true
parent: null
related:
  - ctx2skill-self-play-method
  - ctx2skill-results-transfer
  - self-generated-rubric-feedback-loop
  - skillopt-epoch-level-control
  - propose-validate-reject-evolution-loop
  - skillzip-zip-on-write-prevent-redundancy
  - adaptive-data-reuse-winners-curse
status: active
---

## 主張

```yaml
claims:
- id: c1
  role: thesis
  text: 自我演化的系統很容易走向過擬合或對抗性崩潰，不能盲目信任最後一個版本；Ctx2Skill 在演化過程裡動態建立「基本功題庫」與「極限挑戰題庫」的雙重會考，用乘法公式挑出最穩健的版本，而不是只看單一指標的分數
  source_quotes:
  - "自我演化的系統很容易走向過擬合或對抗性崩潰，設計時不能盲目信任最後一個版本。得在演化過程裡動態建立「基本功題庫」跟「極限挑戰題庫」的雙重會考機制，並用類似乘法公式的方式挑出最穩健的版本，而不是只看單一指標的分數。"
  anchor_type: 部落格判斷
  qualifiers:
  - text: 「後期技能退化」的直接證據來自 GPT-4.1：把第一輪到第五輪產生的技能各自固定拿去測試的對照
    source_quote: "作法是把 GPT-4.1 自我對弈中，固定使用第一輪到第五輪產生的技能分別拿去測試，再跟跨時間回放機制挑出來的技能表現對比。"
  importance: 1
  status: normal
- id: c2
  role: context
  text: 論文稱為「對抗性崩潰（Adversarial Collapse）」的風險：隨著對弈輪數增加，出題的 Challenger 為了突破解題的 Reasoner 會愈出愈刁鑽、愈極端，生出一堆邊緣案例；Reasoner 為了應付只好不斷往技能庫塞針對性的特例補丁，技能庫愈養愈臃腫，不只吃掉大量 Prompt token，還容易忘記文本中最核心、最常規的推理規則
  source_quotes:
  - "隨著對弈輪數增加，Challenger 為了突破 Reasoner 的防線，會愈出愈刁鑽、愈極端，逐漸生出一堆邊緣案例。"
  - "Reasoner 為了應付這些怪題，只好不斷往技能庫裡塞入針對性的特例補丁，技能庫愈養愈臃腫，不只吃掉大量 Prompt token，更嚴重的是：模型很容易因此忘記文本中最核心、最常規的推理規則，發生「災難性遺忘」。"
  - "論文把這個現象稱為「對抗性崩潰（Adversarial Collapse）」，是 Ctx2Skill 整套設計要正面處理的核心風險。"
  anchor_type: 原作者解讀
  importance: 2
  status: normal
- id: c3
  role: mechanism
  text: 系統在演化過程中暗中收集兩份探針題庫：每輪若有失敗題，挑 Rubric 通過率最低的那一題放進困難題庫（Hard Probe），測技能庫的「上限」；若有成功題，挑 Rubric 數量最少的那一題放進簡單題庫（Easy Probe），測技能庫的「下限」——演化到後來會不會連最基礎的常識都忘了
  source_quotes:
  - "**收集最難的失敗題（Hard Probe，…）**：如果這輪有失敗題目 … ，挑出 Rubric 通過率最低的那一題。這是在測技能庫的「上限」——能不能解決最難的問題。"
  - "**收集最簡單的成功題（Easy Probe，…）**：如果這輪有成功題目 … ，挑出 Rubric 數量最少的那一題。這是在測技能庫的「下限」——會不會演化到後來，連最基礎的常識都忘了。"
  anchor_type: 設計參數
  figures:
  - file: figures/ctx2skill/figure2.png
    article: ctx2skill
    src: figure2.png
    caption: 圖 2 — Ctx2Skill 架構總覽：（a）自我對弈迴圈，（b）跨時間回放機制。（來源：原始論文 Figure 2。）
    sha256: 472c443ef13793567ced4eb99c4fda7d0fe16894bfc0e056b99e910885625903
  importance: 2
  status: normal
- id: c4
  role: mechanism
  text: 迭代跑完後，跨時間回放讓每一版歷史解題技能重新回答困難題庫與簡單題庫裡的每一題，由 Judge 重新批改，從中挑出泛化能力最強的一版
  source_quotes:
  - '\(N\) 輪迭代跑完後，手上會有一整串歷史候選技能 \(S^R_1, S^R_2, \dots, S^R_N\)。跨時間回放要從中挑出真正泛化能力最強的一版。'
  - "）重新去回答 … 與 … 裡的每一題，由 Judge 重新批改，得出二元解題指標"
  anchor_type: 設計參數
  importance: 3
  status: normal
- id: c5
  role: mechanism
  text: 兩個題庫的通過率用拉普拉斯平滑計算（分子分母同時加 1），即使某個題庫全錯，通過率仍是一個很小的正數，避免乘法運算因單一個 0 就整個歸零
  source_quotes:
  - "為了避免某個題庫全錯導致機率變成 … （乘法運算下會直接把整體分數歸零），用拉普拉斯平滑計算通過率："
  - '分子分母同時加 \(1\)，即使某輪 \(y_q\) 全部是 \(0\)，通過率依然會是一個很小的正數'
  - '確保後面乘法運算不會因為單一個 \(0\) 就整個歸零。'
  anchor_type: 設計參數
  numeric_kind: non_comparative
  numeric_reason: 定義
  importance: 3
  status: normal
- id: c6
  role: mechanism
  text: 最終技能是讓「難題通過率」與「簡單題通過率」乘積最大的那一輪
  source_quotes:
  - "挑出能讓「難題通過率」與「簡單題通過率」乘積最大的那一輪技能庫："
  anchor_type: 設計參數
  importance: 2
  status: normal
- id: c7
  role: mechanism
  text: 用乘法而不用加法的理由：加法下，難題 0.9、簡單題 0.1 的偏科技能（過擬合後期怪題、忘光基礎題）仍拿 1.0 的高分；乘法下它的分數是 0.09，而難題、簡單題都拿 0.5 的平衡技能得 0.25，反而勝出——乘法會強烈懲罰偏科
  source_quotes:
  - '假設用加法（\(\rho^h + \rho^e\)），一個 \(\rho^h = 0.9\)、\(\rho^e = 0.1\) 的偏科技能——極度過擬合到後期的怪題、忘光基礎題——依然能拿到 \(1.0\) 的高分。'
  - '但如果用乘法：偏科技能的分數是 \(0.9 \times 0.1 = 0.09\)，直接被判出局；而一個難題、簡單題都拿 \(0.5\) 的平衡技能，分數是 \(0.5 \times 0.5 = 0.25\)，反而勝出。乘法在數學上會強烈懲罰偏科'
  anchor_type: 數學推導
  comparison_target: 加法與乘法兩種計分下，偏科技能（難題 0.9、簡單題 0.1）對平衡技能（兩者皆 0.5）
  importance: 2
  status: normal
- id: c8
  role: evidence
  text: GPT-4.1 上固定用第一輪（Iter-1）的技能有 15.9% 的解題率，固定用第五輪（Iter-5）的技能反而掉到 14.7%；完整 Ctx2Skill（用跨時間回放挑技能）在 GPT-4.1 是 16.5%
  source_quotes:
  - "固定用第一輪（Iter-1）技能有 15.9% 的解題率，但到了第五輪（Iter-5），解題率反而掉到 14.7%"
  - "GPT-4.1 從 11.1% 提升到 16.5%（+5.4%）"
  anchor_type: 實驗結果
  comparison_target: 同在 GPT-4.1 上：Iter-1 固定技能 vs Iter-5 固定技能，兩者再對照跨時間回放選出的技能
  qualifiers:
  - text: 這組固定輪次的對照只在 GPT-4.1 上做
    source_quote: "作法是把 GPT-4.1 自我對弈中，固定使用第一輪到第五輪產生的技能分別拿去測試，再跟跨時間回放機制挑出來的技能表現對比。"
  figures:
  - file: figures/ctx2skill/table3.png
    article: ctx2skill
    src: table3.png
    caption: 表 3 — CL-bench 分析結果總表（涵蓋消融實驗、變體設計、技能遷移、回放效果等區塊，後面兩節提到相同資料時就不重複貼圖了）。（來源：原始論文 Table 3。）
    sha256: 56b110091f277dc856735b5f20f3a009c70ab1a1554c38a0830498a6b481fca5
  importance: 2
  status: normal
- id: c9
  role: evidence
  text: 技能愈寫愈長：Iter-1 的技能平均字數只有 313.9 字，到 Iter-5 膨脹到 1704.1 字
  source_quotes:
  - "Iter-1 的技能平均字數只有 313.9 字，到了 Iter-5 卻膨脹到了 1704.1 字"
  anchor_type: 實驗結果
  comparison_target: Iter-1 技能的平均字數
  qualifiers:
  - text: 這段分析接在 GPT-4.1 固定輪次對照之後，字數對應的是 GPT-4.1 的技能
    source_quote: "作法是把 GPT-4.1 自我對弈中，固定使用第一輪到第五輪產生的技能分別拿去測試"
  figures:
  - file: figures/ctx2skill/table10.png
    article: ctx2skill
    src: table10.png
    caption: 表 4 — 各迭代輪次的技能集合字數統計。（來源：原始論文 Table 10。）
    sha256: 74585f5171ec3d1390ba328bc4c12c9f49a06a0f8d348bf424403214c494f39a
  importance: 3
  status: normal
- id: c10
  role: evaluation
  text: blog 的解讀：解題率下滑證實後期技能發生了對抗性崩潰，字數膨脹則印證模型在後期不斷往技能庫裡塞進無用、冗長的特例補丁
  source_quotes:
  - "證實了後期技能確實發生了對抗性崩潰。"
  - "字數統計能解釋為什麼"
  - "印證了模型在後期不斷往技能庫裡塞進無用、冗長的特例補丁。"
  anchor_type: 部落格推論
  importance: 3
  status: normal
- id: c11
  role: evidence
  text: 跨時間回放實際最常選中的是早期的 Iter-1 到 Iter-3，但在部分情境下也會選到後期版本；blog 據此認為這套機制不是無腦選最早的一版，而是針對每個情境動態判斷
  source_quotes:
  - "跨時間回放機制最常選中的還是早期的 Iter-1 到 Iter-3，但在少數複雜情境下，還是會選到後期的版本——這證明了這套篩選機制不是無腦選最早的一版，而是真的針對每個情境動態判斷。"
  anchor_type: 部落格考證
  numeric_kind: non_comparative
  numeric_reason: 名稱
  figures:
  - file: figures/ctx2skill/figure4.png
    article: ctx2skill
    src: figure4.png
    caption: 圖 5 — 跨時間回放機制實際選中各迭代輪次的分布。（來源：原始論文 Figure 4。）
    sha256: 75df1a0855694cecce002b46d14fe1a4f8ac0f4d3077e7ac2e1262d35b900edf
  importance: 3
  status: normal
- id: c12
  role: evaluation
  text: 教訓是在 LLM 自我對弈的演化過程裡「最新不代表最好」：盲目拿最後一輪的 Prompt 去部署，會因 token 膨脹和邊緣案例過擬合讓泛化能力崩潰；跨時間回放搭配乘法公式嚴懲偏科，是讓這套演化系統能落地的關鍵保護栓
  source_quotes:
  - "這裡的教訓很直接：在 LLM 自我對弈的演化過程裡，「最新不代表最好」。如果盲目拿最後一輪的 Prompt 去部署，會因為 token 膨脹和邊緣案例過擬合，讓泛化能力崩潰；跨時間回放這種「期末考篩選機制」，搭配乘法公式嚴懲偏科，是讓這套演化系統真正能落地的關鍵保護栓。"
  anchor_type: 部落格判斷
  importance: 2
  status: normal
- id: c13
  role: mechanism
  text: 探針題庫還有一層防禦性清洗：Challenger 偶爾因 JSON 解析失敗產生 Rubric 數量為 0 的無效任務，收集簡單題庫時會明確過濾掉；不過濾的話，挑「Rubric 最少」的規則會把這些沒有評分標準、任何技能去考都拿滿分的垃圾題當成最簡單的題目，污染跨時間回放的結果
  source_quotes:
  - '自我對弈過程中，Challenger 偶爾會因為 JSON 格式解析失敗，產生「Rubric 數量等於 \(0\)」的無效任務。系統在收集簡單題庫 \(Q^e\)（挑 Rubric 數量最少的題目）時，會明確過濾掉這種 Rubric 數量為 \(0\) 的垃圾任務。'
  - "如果不做這層過濾，演算法會因為 … ，自動把這些「格式壞掉、沒有評分標準」的垃圾題目，當成「最簡單的題目」存進 … ——這種題目沒有 Rubric，任何技能去考都會拿滿分，會嚴重污染後面跨時間回放的大會考結果"
  anchor_type: 設計參數
  numeric_kind: non_comparative
  numeric_reason: 計數
  importance: 3
  status: normal
- id: c14
  role: evaluation
  text: blog 從這個細節得出：設計 Multi-Agent 自我演化系統時，必須假設任何一個節點都可能吐出垃圾，並在關鍵節點（例如資料累積的地方）做好防禦性清洗
  source_quotes:
  - "這提醒我們：設計 Multi-Agent 自我演化系統時，必須假設任何一個節點都可能吐出垃圾，並在關鍵節點（例如資料累積的地方）做好防禦性清洗。"
  anchor_type: 部落格判斷
  importance: 4
  status: normal
```
