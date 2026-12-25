---
id: adaptive-data-reuse-winners-curse
title: 反覆用同一批題目做決策、每輪挑最高分，什麼都沒改進也會「看起來進步」
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
- article: rrsi
  article_title: "會自我進化的 AI Agent，只是在背考題？Google RRSI 的護欄設計"
  url: https://datasciocean.com/paper-intro/rrsi/
  sections:
  - 前言
  - 核心問題：適應性過擬合
  - 三個造成過擬合的行為
  - Ablation：正則化本身的貢獻
  - 概念一：反覆用同一批資料做決策，為什麼會製造假進步
  - 概念二：贏家詛咒（winner's curse）
  first_appearance: true
parent: null
related:
  - rrsi-proposal-acceptance-guardrails
  - rrsi-results-transfer-over-evolve
  - noise-band-floor-lenient-vs-strict
  - skillopt-blind-acceptance-gate
  - ctx2skill-cross-time-replay
  - harness-tuning-controlled-experiment
  - activesaddler-llm-arm-scoring
status: active
---

## 主張

```yaml
claims:
- id: c1
  role: thesis
  text: 每一輪的決定都建立在同一批題目的結果上，這批題目的分數就不再可信；再加上每輪都從有雜訊的分數裡挑最高的（贏家詛咒），什麼都沒改進，看起來也會進步，而且看的次數越多，假進步越大
  source_quotes:
  - "簡單說，每一輪的決定都建立在這批題目的結果上，這批題目的分數就不再可信"
  - "什麼都沒改進，看起來也會進步，而且看的次數越多，假進步越大。"
  anchor_type: 部落格推論
  importance: 1
  status: normal
- id: c2
  role: context
  text: 情境是任何「自動改進、自動評估」的系統（prompt 優化、skill 進化、agent 進化）；blog 以 Google 的 RRSI 論文為例：讓 LLM 反覆改寫 agent 的 harness（模型以外的提示詞、控制流程、工具介面、記憶與 context 管理），每輪都用同一批 evolve set（進化用題目集）的分數挑選
  source_quotes:
  - "這也是這組觀念裡最耐久的一條：任何「自動改進、自動評估」的系統（prompt 優化、skill 進化、agent 進化）都有這個結構。"
  - "讓一個 LLM 自動修改 agent 的 harness（模型以外的提示詞、控制流程、工具介面、記憶與 context 管理），再用任務分數當回饋反覆迭代"
  - "每一輪都拿同一批有限的題目評分"
  anchor_type: 部落格判斷
  importance: 2
  status: normal
- id: c3
  role: mechanism
  text: 只評估一次是沒有偏差的估計，最多有隨機雜訊；但看了結果、改了系統、再用同一批題目評估，修改方向已帶著這批題目的特徵，量到的分數有一部分是「針對這批題目調整過」的成果，不是真的變強；這批題目不再是獨立的檢驗資料，統計上叫 adaptive data reuse（適應性資料重用）
  source_quotes:
  - "只評估一次，再用這個分數當成「這個系統的水準」，這是沒有偏差的估計，最多有隨機雜訊。"
  - "第二次修改的方向，是根據第一次在這批題目上的結果決定的，所以修改內容已經帶著「這批題目的特徵」。等到第三次評估時，你量到的分數有一部分是「我針對這批題目調整過」的成果，不是真的變強。這批題目已經不再是獨立的檢驗資料，統計上叫 adaptive data reuse"
  anchor_type: 背景說明
  importance: 2
  status: normal
- id: c4
  role: mechanism
  text: 贏家詛咒（winner's curse）：從一堆帶有運氣成分的分數裡挑最高的，被挑中的那個分數幾乎一定被運氣墊高，真實水準比看到的分數低；下一次重新評分時運氣不會跟著它，分數會掉回原處附近
  source_quotes:
  - "從一堆帶有運氣成分的分數裡挑最高的，被挑中的那個，分數幾乎一定被運氣墊高了，所以它的真實水準比看到的分數低。"
  - "你選中它，是因為它運氣好，但下一次重新評分時，運氣不會跟著它走，分數會掉回 90.0 附近。"
  anchor_type: 背景說明
  importance: 2
  status: normal
- id: c5
  role: anchor
  text: 自編例子：4 個候選真實實力都是 90.0，各自量到 89.7、90.4、89.9、90.1；挑最高分選中 90.4，看起來進步 0.4 分，其實一分都沒進步，多出來的 0.4 純粹是這次運氣好
  source_quotes:
  - "4 個候選真實實力都是 90.0，各自量到 89.7、90.4、89.9、90.1，挑最高的 90.4，看起來進步 0.4，其實一分都沒進步"
  - "多出來的 0.4 純粹是這次運氣好。"
  anchor_type: 部落格舉例
  comparison_target: 候選的真實實力 90.0（自編例子）
  importance: 2
  status: normal
- id: c6
  role: anchor
  text: 候選越多，被墊高的幅度越大：每個候選真實效果都是 0 時，4 個候選挑最好的，期望值約被墊高 1.03 個雜訊標準差；100 次評分挑最好的，約 2.51 個
  source_quotes:
  - "以每個候選的真實效果都是 0、雜訊標準差為 \\( \\sigma \\) 為例：4 個候選挑最好的，期望值約 \\( +1.03\\sigma \\)。100 次評分挑最好的，期望值約 \\( +2.51\\sigma \\)。"
  - "候選越多，被墊高的幅度越大：4 個候選挑最高，期望被墊高約 1.03 個雜訊標準差，100 個約 2.51 個。"
  anchor_type: 數學推導
  comparison_target: 候選的真實效果（0）
  qualifiers:
  - text: 這是統計的一般知識，不是論文內容
    source_quote: "以下是統計的一般知識，不是論文內容。"
  importance: 3
  status: normal
- id: c7
  role: mechanism
  text: 第二個放大器是搜尋空間：空間越大、越靈活，越容易找到「恰好貼合這批題目」的修改；harness 進化的搜尋空間是「改任意原始碼」，屬於表達力異常大的空間
  source_quotes:
  - "空間越大、越靈活，越容易找到「恰好貼合這批題目」的修改。harness 進化的搜尋空間是「改任意原始碼」，屬於表達力異常大的空間"
  anchor_type: 部落格推論
  importance: 3
  status: normal
- id: c8
  role: mechanism
  text: 贏家詛咒一詞來自拍賣：得標者往往是對物品估價最樂觀的人，付的價錢通常高過物品的真實價值
  source_quotes:
  - "這個詞最早來自拍賣：得標者往往是對物品估價最樂觀的人，付的價錢通常高過物品的真實價值。"
  anchor_type: 背景說明
  importance: 4
  status: normal
- id: c9
  role: mechanism
  text: 實際做法只有一個：進化用的題目和最後檢驗用的題目要分開，而且檢驗用的題目不能參與任何決策，包括調超參數；檢驗題只在最後量一次
  source_quotes:
  - "實際做法只有一個：進化用的題目和最後檢驗用的題目要分開，而且檢驗用的題目不能參與任何決策，包括調超參數。"
  - "final_score = score(current, holdout_tasks)   # 只在最後量一次"
  anchor_type: 部落格判斷
  importance: 2
  status: normal
- id: c10
  role: evaluation
  text: 實務通則：只要流程裡有「一堆候選挑最高分」這一步，就要假設那個最高分偏高，不要當成真實水準
  source_quotes:
  - "實務上的通則是：只要流程裡有「一堆候選挑最高分」這一步，就要假設那個最高分偏高，不要當成真實水準。"
  anchor_type: 部落格判斷
  importance: 2
  status: normal
- id: c11
  role: evidence
  text: RRSI 論文的超參數只用 evolve 環境選定，沒有參考 held-out 或 OOD；但 RRSI 沒有做到「進化中完全不重用同一批題目」，evolve set 本來就要被反覆評分，它只是用一組護欄降低重用造成的傷害，也沒有推導任何泛化保證
  source_quotes:
  - "這篇論文的超參數就只用 evolve 環境選定，沒有參考 held-out 或 OOD（表 5 的 caption）。"
  - "RRSI 沒有做到「進化中完全不重用同一批題目」（它做不到，evolve set 就是要被反覆評分的），而是用一組護欄降低重用造成的傷害。論文沒有推導任何泛化保證"
  anchor_type: 部落格考證
  importance: 3
  status: normal
- id: c12
  role: evidence
  text: RRSI 每一輪都是「一堆候選挑分數最高」，被選中候選的分數會被記成歷史最高分，這個被墊高的數字會影響之後的分數底線判斷；前面的關卡濾掉明顯有問題的候選，但最後仍在倖存者裡挑最高分，所以贏家詛咒沒有被消除，只是被減輕
  source_quotes:
  - "每一輪 RRSI 都是「一堆候選挑分數最高」，所以每一輪都有這個問題。"
  - "被選中候選的分數會被記成歷史最高分 \\( S^{\\star} \\)，這個被墊高的數字會影響之後的分數底線判斷（概念四）。"
  - "前面的關卡（critic、分數底線、成本規則）把明顯有問題的候選濾掉，但最後仍是在倖存者裡挑最高分，所以贏家詛咒沒有被消除，只是被減輕。"
  anchor_type: 部落格推論
  importance: 3
  status: normal
- id: c13
  role: evidence
  text: 沒有任何正則化的進化在 RRSI 的表 2 裡是個有價值的負面結果：進化用題目分數最高（92.8），沒看過的題目卻只進步 0.6（39.7 到 40.3），token 還多了 144%；評估任何自動進化系統，不要只看它在進化用題目上的分數，要看沒參與決策的題目，也要看成本
  source_quotes:
  - "另外，沒有任何正則化的進化在表 2 裡是個有價值的負面結果：進化分數最高（92.8），沒看過的題目卻只進步 0.6（39.7 到 40.3），token 還多了 144%。評估任何自動進化系統，不要只看它在進化用題目上的分數，要看沒參與決策的題目，也要看成本。"
  anchor_type: 實驗結果
  comparison_target: 沒進化的原始 harness（H0）；表 2 其他變體（進化分數最高）
  qualifiers:
  - text: 只在 agentic workspace 一個領域、每列一個數字，沒有標準差
    source_quote: "每一列都只有一個數字，沒有標準差，3.3 分的 OOD 差距有多穩無從判斷。…只在 agentic 一個領域做了 ablation，coding 與 engineering 沒有。"
  importance: 2
  status: normal
  figures:
  - file: figures/rrsi/table2.png
    article: rrsi
    src: table2.png
    caption: 表 2 — 正則化的 ablation（agentic workspace）。OOD 平均是 JobBench、GDPval、APEX-Agents 的平均，Tokens/trial 是每次試驗平均消耗的 policy tokens（百萬）。（來源：原始論文。）
    sha256: b43ed8a5878ef46b2e7885ff291f7ed047e01678c1e4d041aed1d94c7068107a
```
