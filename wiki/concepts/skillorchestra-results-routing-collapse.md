---
id: skillorchestra-results-routing-collapse
title: 8B 編排器＋一本技能手冊，在 FRAMES 比 RL 編排器與頂級商用模型更準也更省
type_hint: 發現
context_type: bound_to_source
sources:
  - article: skillorchestra
    article_title: "SkillOrchestra 論文導讀：不靠 RL，用一本技能手冊治好多 Agent 路由崩潰"
    url: https://datasciocean.com/paper-intro/skillorchestra/
    sections:
      - 兩組實驗裡的「search」不是同一件事
      - 手冊長什麼樣子
      - 現有兩條路線卡在哪
      - 指標，以及「單價便宜不等於總花費便宜」
      - 主實驗：又準又省
      - 路由分佈：不再全押同一個模型
      - 跨編排器遷移：同一本手冊，直接換骨幹
      - 限制與還沒回答的問題
      - 結論
    first_appearance: true
parent: null
related:
  - skillorchestra-skill-handbook
  - skill-granularity-match-orchestrator
  - ctx2skill-results-transfer
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: SkillOrchestra 在 FRAMES 上以 84.3% 準確率、72.7 美元總花費，同時贏過 RL 編排器 ToolOrchestra 和三個頂級商用模型；同一本手冊不重訓就讓其他編排器骨幹提升 14.8 到 24.3 個百分點，呼叫分佈也明顯分散
    source_quotes:
      - "**成果**：FRAMES 上 84.3%、72.7 美元，同時贏過 ToolOrchestra 和三個頂級商用模型；同一本手冊不重訓就讓其他骨幹提升 14.8 到 24.3 個百分點；呼叫分佈明顯分散。"
    anchor_type: 實驗結果
    comparison_target: FRAMES 上比 ToolOrchestra（76.3%、92.7 美元）與直接拿 GPT-5、Claude Opus 4.5、Gemini 3 Pro 當編排器；遷移增益比同一骨幹沒掛手冊
    qualifiers:
      - text: 遷移增益是 3 個一般問答資料集的平均
        source_quote: "完全不重訓，3 個一般問答資料集取平均"
    importance: 1
    status: normal

  - id: c15
    role: context
    text: SkillOrchestra 不把派工知識隱式綁在編排器權重裡，而是從不到 50 題的成敗對照軌跡學出一本外部技能手冊，線上把選出的部分寫成結構化 Markdown 純文字放進編排器的系統 Prompt；手冊分三欄回答「現在該進哪個模式」「這個模式需要哪種能力」「這種能力誰做得好、要花多少錢」，編排器每次派工就從左到右查一遍
    source_quotes:
      - "隱式綁在權重裡"
      - "顯式寫成外部**技能手冊**"
      - "系統把選出的子圖序列化成**結構化的 Markdown 純文字**，直接放進編排器的系統 Prompt。"
      - "左欄回答「現在該進哪個模式」，中欄回答「這個模式需要哪種能力」，右欄回答「這種能力誰做得好、要花多少錢」。編排器每做一次派工決定，就是從左到右查一遍。"
      - "從不到 50 題的成敗對照軌跡學出三元件手冊"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 2
    status: normal

  - id: c2
    role: context
    text: 論文用兩個設定驗證：實驗一是多輪模型路由，對齊基準方法 Router-R1，編排器 Qwen2.5-3B、最多 4 輪、沒有外部工具，這裡的 search 不是上網搜尋，而是呼叫模型池裡的外部 LLM；實驗二是完整 Agent 編排，在 FRAMES 基準上對齊 ToolOrchestra，編排器 Qwen3-8B、最多 50 輪，有網路搜尋、本地檢索與 Python 沙盒等工具，候選模型包含 GPT-5、GPT-5-mini 與多個開源模型
    source_quotes:
      - "**實驗一：多輪模型路由**（無外部工具，對齊 Router-R1；編排器 Qwen2.5-3B，最多 4 輪） | **不是上網搜尋**，而是呼叫模型池裡的外部 LLM"
      - "**實驗二：完整 Agent 編排**（FRAMES 基準，對齊 ToolOrchestra；編排器 Qwen3-8B，最多 50 輪） | 工具：WebSearch（Tavily）、LocalSearch（FAISS＋Qwen3-Embedding-8B）；模型：GPT-5、GPT-5-mini、Qwen3-32B | 工具：PythonExec 沙盒"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 規格上限
    importance: 2
    status: normal

  - id: c3
    role: context
    text: RL 端對端編排器會路由崩潰，呼叫幾乎全押在單一選項：Router-R1（PPO）在實驗一把 98.02% 的呼叫集中在 Llama-3.1-70B，其餘五個選項各自不超過 0.92%；ToolOrchestra（GRPO）在 search 模式 99.7% 叫 GPT-5-mini、answer 模式 97.9% 叫 GPT-5，池子裡明明有更便宜也夠用的 Qwen3-32B 和數學專才模型
    source_quotes:
      - "**98.02%** 的呼叫集中在 Llama-3.1-70B。其餘五個選項幾乎閒置，各自都不超過 0.92%"
      - "search 模式 **99.7%** 叫 GPT-5-mini，answer 模式 **97.9%** 叫 GPT-5。池子裡明明有更便宜也夠用的 Qwen3-32B 和數學專才模型，策略還是只押單一選項。"
    anchor_type: 實驗結果
    comparison_target: 同一個 RL 編排器派給池中其他選項的呼叫比例
    importance: 2
    status: normal

  - id: c4
    role: evidence
    text: 實驗一的 7 個問答資料集平均（Exact Match），同樣用 Qwen2.5-3B 當編排器，SkillOrchestra 47.4%、38.4 美分，Router-R1 41.6%、51.8 美分；同一本手冊換上更強的編排器骨幹（SkillOrchestra+）是 51.6%、41.6 美分
    source_quotes:
      - "7 個 QA 平均（EM） | Router-R1（PPO） | 41.6 | 51.8 美分"
      - "7 個 QA 平均（EM） | SkillOrchestra | 47.4（+5.8） | 38.4 美分 | 同樣用 Qwen2.5-3B 當編排器，又準又省"
      - "7 個 QA 平均（EM） | SkillOrchestra+ | 51.6（+10.0） | 41.6 美分"
    anchor_type: 實驗結果
    comparison_target: Router-R1（41.6%、51.8 美分）
    qualifiers:
      - text: SkillOrchestra+ 換上的是哪一個編排器骨幹，blog 手邊資訊沒有說明
        source_quote: "SkillOrchestra+ 則是同一本手冊換上更強的編排器骨幹（是哪一個，本文手邊資訊沒有說明）"
    figures:
    - file: figures/skillorchestra/fig1-pareto.png
      article: skillorchestra
      src: fig1-pareto.png
      caption: 圖 5｜多輪模型路由（左）與 Agent 編排（右）的效能與成本取捨，SkillOrchestra 位於帕累托前緣。（原論文 Figure 1）
      sha256: 1d50a21d69926eaa4425c7ee20b1f12bd0c6dc7743f9651fedfa65519e79f026
    importance: 3
    status: normal

  - id: c5
    role: evidence
    text: 數學推理差距特別大：MATH 與 AMC23 上 SkillOrchestra 是 73.6% 與 52.5%，Router-R1 是 55.8% 與 25.0%；花費 SkillOrchestra 是 3.6 與 0.5 美分，Router-R1 是 6.5 與 1.6 美分
    source_quotes:
      - "MATH／AMC23 | Router-R1 | 55.8／25.0 | 6.5／1.6 美分"
      - "MATH／AMC23 | SkillOrchestra | 73.6／52.5 | 3.6／0.5 美分"
      - "數學推理的差距特別大"
    anchor_type: 實驗結果
    comparison_target: Router-R1
    figures:
    - file: figures/skillorchestra/fig5-math-vs-router-r1.png
      article: skillorchestra
      src: fig5-math-vs-router-r1.png
      caption: 圖 4｜數學推理上 SkillOrchestra 與 Router-R1 的準確率與花費對比。（原論文 Figure 5）
      sha256: 09f5d2c92b56dfe323296ff9bf19b443687b6479c8b99acf941c1fb3f22acd2f
    importance: 3
    status: normal

  - id: c6
    role: evaluation
    text: 論文圖說寫數學推理「準確率最多提升 22.5 個百分點，花費降低約 2 倍」，但拿表格直接相減，MATH 高 17.8、AMC23 高 27.5 個百分點，兩個都不是 22.5；花費是 Router-R1 的約 55% 與 31%，和「約 2 倍」相符。22.5 對應哪個資料集或哪種平均無法確認，引用時應連同這個落差一起說
    source_quotes:
      - "圖說寫的是「準確率最多提升 22.5 個百分點，花費降低約 2 倍」。但拿上表直接相減，MATH 高 17.8 個百分點、AMC23 高 27.5 個百分點，兩個都不是 22.5。花費則是 Router-R1 的約 55%（3.6 對 6.5）與 31%（0.5 對 1.6），和「約 2 倍」相符。22.5 對應的是哪個資料集或哪種平均，手邊資訊無法確認，引用時最好連同這個落差一起說。"
    anchor_type: 部落格考證
    comparison_target: Router-R1（MATH 55.8%、AMC23 25.0%；花費 6.5 與 1.6 美分）
    importance: 3
    status: normal

  - id: c7
    role: evidence
    text: FRAMES 完整 Agent 編排：SkillOrchestra（Qwen3-8B 編排器）84.3%、72.7 美元；ToolOrchestra 76.3%、92.7 美元；直接拿 GPT-5 編排 74.6%、120.4 美元；Claude Opus 4.5 是 77.9%、758.1 美元；Gemini 3 Pro 是 78.9%、1729.3 美元
    source_quotes:
      - "ToolOrchestra（GRPO） | 76.3 | 92.7"
      - "GPT-5（單一大模型編排） | 74.6 | 120.4"
      - "Claude Opus 4.5 | 77.9 | 758.1"
      - "Gemini 3 Pro | 78.9 | 1729.3"
      - "**SkillOrchestra**（Qwen3-8B） | **84.3**（+8.0） | **72.7**（−21.6%） | 全場最準、最省"
    anchor_type: 實驗結果
    comparison_target: ToolOrchestra 與以 GPT-5、Claude Opus 4.5、Gemini 3 Pro 當編排器
    figures:
    - file: figures/skillorchestra/fig1-pareto.png
      article: skillorchestra
      src: fig1-pareto.png
      caption: 圖 5｜多輪模型路由（左）與 Agent 編排（右）的效能與成本取捨，SkillOrchestra 位於帕累托前緣。（原論文 Figure 1）
      sha256: 1d50a21d69926eaa4425c7ee20b1f12bd0c6dc7743f9651fedfa65519e79f026
    importance: 2
    status: normal

  - id: c8
    role: evidence
    text: 相對 ToolOrchestra，SkillOrchestra 準確率高 8.0 個百分點、花費少約 21.6%；一個 8B 的開源編排器靠一本手冊，準確率贏 Gemini 3 Pro 5.4 個百分點，花費只有它的約 4%
    source_quotes:
      - "一個 8B 的開源編排器靠一本手冊，準確率贏 Gemini 3 Pro 5.4 個百分點，花費只有它的約 4%。表中的 +8.0 與 −21.6% 是相對 ToolOrchestra"
    anchor_type: 部落格考證
    comparison_target: ToolOrchestra（76.3%、92.7 美元）與 Gemini 3 Pro（78.9%、1729.3 美元）
    importance: 2
    status: normal

  - id: c9
    role: evidence
    text: 實驗一 SkillOrchestra 的呼叫分佈：Mixtral-8x22B 44.53%、Qwen2.5-7B 25.99%、Llama-3.1-70B 15.38%，另有 11.50% 由編排器 Qwen2.5-3B 自己回答，剩下約 2.6% 分散在其他模型；對照 Router-R1 把 98.02% 押在 Llama-3.1-70B
    source_quotes:
      - "左半是實驗一的分佈：Mixtral-8x22B 44.53%、Qwen2.5-7B 25.99%、Llama-3.1-70B 15.38%，另有 11.50% 由編排器 Qwen2.5-3B 自己回答，剩下約 2.6% 分散在其他模型。對照 Router-R1 把 98.02% 押在 Llama-3.1-70B"
    anchor_type: 實驗結果
    comparison_target: Router-R1 的呼叫分佈（98.02% 在 Llama-3.1-70B）
    figures:
    - file: figures/skillorchestra/fig6-routing-transfer.png
      article: skillorchestra
      src: fig6-routing-transfer.png
      caption: 圖 6｜技能式編排緩解路由崩潰（左），並能遷移到不同編排器（右）。（原論文 Figure 6）
      sha256: 1669a1fed5608b0f13923df1bd75dd883776199e793521634889436e2e5725e9
    importance: 2
    status: normal

  - id: c10
    role: evidence
    text: FRAMES 上 SkillOrchestra 的 search 模式 100% 派給最便宜又夠用的 Qwen3-32B；answer 模式只有 58.4% 動用 GPT-5，其餘分給 GPT-5-mini（10.0%）、Qwen3-32B 和數學專才模型（後兩者合計約 31.6%）
    source_quotes:
      - "search 模式 100% 派給最便宜又夠用的 Qwen3-32B；answer 模式只有 58.4% 動用 GPT-5，其餘分給 GPT-5-mini（10.0%）、Qwen3-32B 和數學專才模型（後兩者各自的比例此處未列出，合計約 31.6%）。"
    anchor_type: 實驗結果
    comparison_target: ToolOrchestra（search 99.7% 叫 GPT-5-mini、answer 97.9% 叫 GPT-5）
    qualifiers:
      - text: search 模式 100% 派給 Qwen3-32B 本質上也是一種集中，只是剛好集中到便宜又夠用的選項；它和 RL 的路由崩潰在機制上是否真的不同，仍待追問
        source_quote: "FRAMES 的 search 模式 100% 派給 Qwen3-32B，本質上也是一種集中，只是剛好集中到便宜又夠用的選項；它和 RL 的路由崩潰在機制上是否真的不同，仍是值得追問的問題。"
    importance: 3
    status: normal

  - id: c11
    role: evidence
    text: 從 Qwen2.5-3B 軌跡學出的手冊原封不動套到其他編排器骨幹、完全不重訓，3 個一般問答資料集平均：Qwen2.5-3B（手冊來源）40.7% → 56.1%（+15.4）、Qwen2.5-7B 35.7% → 60.0%（+24.3）、Mistral-7B 36.5% → 59.8%（+23.3）、Llama-3.1-8B 35.5% → 58.0%（+22.5）、Mixtral-8x22B 46.5% → 61.3%（+14.8）
    source_quotes:
      - "從 Qwen2.5-3B 軌跡學出的手冊原封不動套到其他骨幹，完全不重訓，3 個一般問答資料集取平均"
      - "Qwen2.5-3B（手冊來源） | 40.7 | 56.1 | +15.4"
      - "Qwen2.5-7B | 35.7 | 60.0 | +24.3"
      - "Mistral-7B | 36.5 | 59.8 | +23.3"
      - "Llama-3.1-8B | 35.5 | 58.0 | +22.5"
      - "Mixtral-8x22B | 46.5 | 61.3 | +14.8"
    anchor_type: 實驗結果
    comparison_target: 同一個編排器骨幹沒有掛手冊時
    figures:
    - file: figures/skillorchestra/fig6-routing-transfer.png
      article: skillorchestra
      src: fig6-routing-transfer.png
      caption: 圖 6｜技能式編排緩解路由崩潰（左），並能遷移到不同編排器（右）。（原論文 Figure 6）
      sha256: 1669a1fed5608b0f13923df1bd75dd883776199e793521634889436e2e5725e9
    importance: 2
    status: normal

  - id: c12
    role: evaluation
    text: 增益最大的反而不是手冊來源，而是沒參與學習的 7B、8B 模型（+22.5 到 +24.3），說明手冊記下的派工知識不只對某個特定模型有效
    source_quotes:
      - "增益最大的反而不是手冊來源，而是沒參與學習的 7B、8B 模型（+22.5 到 +24.3），說明手冊記下的派工知識不只對某個特定模型有效。"
    anchor_type: 部落格判斷
    comparison_target: 同一個編排器骨幹沒有掛手冊時
    importance: 3
    status: normal

  - id: c13
    role: mechanism
    text: 論文特別點出每個 Token 單價低，不代表總花費低：總成本是「單價 × 生成長度 × 互動步數」相乘，便宜的小模型常因能力不足產出又長又沒用的思考鏈或反覆重試，反而燒更多錢；SkillOrchestra 權衡的是整體成本
    source_quotes:
      - "論文特別點出一件常被忽略的事：**每個 Token 單價低，不代表總花費低**。總成本是「單價 × 生成長度 × 互動步數」相乘。便宜的小模型常因能力不足產出又長又沒用的思考鏈或反覆重試，反而燒更多錢。SkillOrchestra 權衡的是整體成本"
    anchor_type: 原作者解讀
    importance: 3
    status: normal

  - id: c14
    role: evaluation
    text: 論文摘要主打的 700 倍與 300 倍學習成本降幅，原文沒給計算口徑，例如有沒有算進收集對照軌跡和 GPT-5 反思的 API 費用
    source_quotes:
      - "摘要主打的 700 倍與 300 倍學習成本降幅，原文沒給計算口徑，例如有沒有算進收集對照軌跡和 GPT-5 反思的 API 費用。"
    anchor_type: 部落格判斷
    comparison_target: Router-R1 與 ToolOrchestra（論文宣稱的比較對象，但計算口徑不明）
    importance: 4
    status: normal
```
