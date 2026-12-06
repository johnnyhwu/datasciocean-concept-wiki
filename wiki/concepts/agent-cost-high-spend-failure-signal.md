---
id: agent-cost-high-spend-failure-signal
title: Agent 花愈多 token 不代表做得愈好：異常高消耗是鬼打牆的故障訊號，該監控與熔斷
type_hint: 發現
context_type: evidence_from_single_source
sources:
  - article: coding-agents-spend-your-money
    article_title: "AI Coding Agent 把錢花在哪？16,000 條 SWE-bench 軌跡的 Token 成本拆解"
    url: https://datasciocean.com/paper-intro/coding-agents-spend-your-money/
    sections:
      - 實驗怎麼做：16,000 條軌跡從哪來
      - 發現二：同一題跑兩次，帳單可以差 30 倍
      - 發現三：花愈多錢，結果不會愈好
      - 不同模型的「花錢性格」
      - 冗餘動作，以及不知道停損
      - 帶回工程現場：三個成本防禦設計
      - 二、動作感知熔斷器
      - 這篇研究不能直接套用的地方
    first_appearance: true
parent: null
related:
  - agent-cost-cache-read-dominates
  - agent-cost-upfront-quote-unreliable
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 把同一題的 4 次執行依 token 消耗由低到高分成四組（MinCost、LowerCost、UpperCost、MaxCost）比較成功率，成功率在中等成本那組達到高點，之後在最貴的兩組停滯、甚至往下掉；成本暴增的軌跡，對同一個檔案重複 view 與重複 modify 的頻率在最貴的 MaxCost 組急劇竄高
    source_quotes:
      - "研究團隊把同一題的 4 次執行依 token 消耗由低到高分成四組：MinCost、LowerCost、UpperCost、MaxCost"
      - "實際上成功率在中等成本那組達到高點，之後在 UpperCost 與 MaxCost 停滯，甚至往下掉。"
      - "成本暴增的軌跡有個共同特徵：agent 對**同一個檔案**重複 view 與重複 modify 的頻率，在 MaxCost 組急劇竄高（原論文 Figure 4）。"
    anchor_type: 實驗結果
    numeric_kind: non_comparative
    numeric_reason: 計數
    qualifiers:
      - text: 各組成功率是用混合效應迴歸（控制題目與模型）比較的
        source_quote: "然後用混合效應迴歸（控制題目與模型）比較各組的成功率"
      - text: 16,000 條軌跡全建立在 OpenHands 這種單線、append-only 記憶的框架上；樹狀搜尋、RAG 式記憶檢索或多代理協作的 token 累積會完全不同，數字不能直接搬
        source_quote: "16,000 條軌跡全部建立在 OpenHands 上，那是單線、append-only 記憶的框架。如果你的系統是樹狀搜尋、RAG 式記憶檢索或多代理協作，token 的累積動態與快取命中率會完全不同，這裡的數字不能直接搬。"
    figures:
      - file: figures/coding-agents-spend-your-money/fig3-accuracy-vs-cost.png
        article: coding-agents-spend-your-money
        src: fig3-accuracy-vs-cost.png
        caption: 圖 3｜準確率與成本的關係。同一題之內，表現在中等成本的那次執行達到高點，之後再多花也沒有回報。（原論文 Figure 3）
        sha256: e96992f84ebcd4deadbe4fcc1b9557241ec1f708bc02adaef1f83b6105dd9ef3
    importance: 1
    status: normal

  - id: c2
    role: context
    text: 這項研究讓 8 款前沿模型（Claude Sonnet 3.7 / 4 / 4.5、GPT-5、GPT-5.2、Qwen3-Coder、Kimi-K2、Gemini-3-Pro）在 SWE-bench Verified 的 500 個人類專家篩過的開源 GitHub 任務上，用 OpenHands 框架執行；每個模型每題跑 4 次，共 16,000 條軌跡，再逐回合拆解 token 與成本
    source_quotes:
      - "**資料集是 SWE-bench Verified**，500 個經人類專家篩過的開源 GitHub 任務。"
      - "**Agent 框架是 OpenHands**"
      - "**模型有 8 款**：Claude Sonnet 3.7 / 4 / 4.5、GPT-5、GPT-5.2、Qwen3-Coder-480B-A35B-Instruct、Kimi-K2、Gemini-3-Pro。為了壓下 agent 的隨機性，每個模型每題跑 4 次，500 × 8 × 4 就是 16,000 條軌跡。"
      - "**逐回合換算成美元**"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 2
    status: normal

  - id: c3
    role: anchor
    text: 同模型、同任務的 4 次獨立執行中，最貴那次平均是最便宜那次的 2 倍，極端情況可以差到 30 倍；這純粹是 agent 自主試錯路徑的不確定性
    source_quotes:
      - "**同模型、同任務**：4 次獨立執行中，最貴那次平均是最便宜那次的 **2 倍**，極端情況可以差到 **30 倍**。"
      - "但同一題、同一個模型差 30 倍，就純粹是 agent 自主試錯路徑的不確定性。"
    anchor_type: 實驗結果
    comparison_target: 同模型同題 4 次執行中最便宜的那次
    importance: 2
    status: normal

  - id: c4
    role: mechanism
    text: 這些高成本軌跡不是模型在深思熟慮，而是在鬼打牆：反覆讀同一個檔案、反覆改同一段程式碼、被自己製造出來的錯誤 log 帶著跑
    source_quotes:
      - "這些高成本軌跡不是模型在深思熟慮，而是在鬼打牆：反覆讀同一個檔案、反覆改同一段程式碼、被自己製造出來的錯誤 log 帶著跑。"
    anchor_type: 部落格推論
    importance: 2
    status: normal

  - id: c5
    role: evaluation
    text: 異常高的 token 消耗是故障訊號，不是努力訊號；它值得被監控、被中斷，而不是被容忍
    source_quotes:
      - "異常高的 token 消耗是一個**故障訊號**，不是努力訊號。它值得被監控、被中斷，而不是被容忍。"
    anchor_type: 部落格判斷
    importance: 2
    status: normal

  - id: c6
    role: context
    text: 推論期投入的算力超過某個點之後效果反轉，這種現象被稱為 inverse test-time scaling
    source_quotes:
      - "推論期投入的算力超過某個點之後效果反轉，這種現象被稱為 **inverse test-time scaling**。"
    anchor_type: 背景說明
    importance: 4
    status: normal

  - id: c7
    role: evidence
    text: 把準確率與平均 token 用量畫成散佈圖，8 款模型大致分成三群：GPT-5、GPT-5.2 成本低、成功率維持在高檔；Claude Sonnet 4.5、Sonnet 4、Qwen3-Coder-480B 準確率好看但 token 燒得兇；Kimi-K2 是成本高、準確率卻不高的離群值
    source_quotes:
      - "把準確率與平均 token 用量畫成散佈圖，8 款模型的位置差很多，大致分成三群"
      - "高效率 | GPT-5、GPT-5.2 | 成本低，成功率維持在高檔"
      - "高成本高準確 | Claude Sonnet 4.5、Sonnet 4、Qwen3-Coder-480B | 準確率好看，但 token 燒得兇"
      - "離群值 | Kimi-K2 | 成本高，準確率卻不高"
    anchor_type: 部落格考證
    numeric_kind: non_comparative
    numeric_reason: 計數
    figures:
      - file: figures/coding-agents-spend-your-money/fig6-model-efficiency.png
        article: coding-agents-spend-your-money
        src: fig6-model-efficiency.png
        caption: 圖 6｜各模型的 token 效率與準確率（左），以及在共同成功／共同失敗子集上的用量（右），相對排名幾乎不變。（原論文 Figure 6）
        sha256: c6d363d166a3d9a9730f1d2416feb9e195171016962efa1750c0a62c4a0bc7e1
    importance: 3
    status: pending_author_confirmation

  - id: c8
    role: anchor
    text: 在相同任務上，Kimi-K2 與 Claude Sonnet 4.5 平均比 GPT-5 多用超過 150 萬個 token
    source_quotes:
      - "在相同任務上，Kimi-K2 與 Claude Sonnet 4.5 平均比 GPT-5 **多用超過 150 萬個 token**。"
    anchor_type: 實驗結果
    comparison_target: GPT-5 在相同任務上的平均 token 用量
    importance: 3
    status: normal

  - id: c9
    role: evidence
    text: 為了排除「題目難度不同」，研究挑出所有模型都成功的子集（n = 230）與所有模型都失敗的子集（n = 100），各模型的相對成本排名在兩組裡都一致
    source_quotes:
      - "研究團隊排除「題目難度不同」這個變因的方法很漂亮：挑出所有模型都成功的子集（n = 230）與所有模型都失敗的子集（n = 100），在兩組裡各模型的相對成本排名都一致。"
    anchor_type: 實驗結果
    numeric_kind: non_comparative
    numeric_reason: 計數
    figures:
      - file: figures/coding-agents-spend-your-money/fig6-model-efficiency.png
        article: coding-agents-spend-your-money
        src: fig6-model-efficiency.png
        caption: 圖 6｜各模型的 token 效率與準確率（左），以及在共同成功／共同失敗子集上的用量（右），相對排名幾乎不變。（原論文 Figure 6）
        sha256: c6d363d166a3d9a9730f1d2416feb9e195171016962efa1750c0a62c4a0bc7e1
    importance: 3
    status: pending_author_confirmation

  - id: c9b
    role: mechanism
    text: token 效率是模型的先天行為慣性，不是被它剛好遇到的題目決定的
    source_quotes:
      - "也就是說，**token 效率是模型的先天行為慣性**，不是被它剛好遇到的題目決定的。"
    anchor_type: 部落格推論
    importance: 3
    status: pending_author_confirmation

  - id: c10
    role: evidence
    text: 細看檔案操作，GPT-5 與 GPT-5.2 是精準型，查看與修改次數都少、幾乎不重複；Qwen3-Coder、Kimi-K2、Claude Sonnet 4 是冗餘型，檔案操作頻繁，其中高達 50% 的動作是對同一個檔案重複查看或修改
    source_quotes:
      - "細看檔案操作，性格差異更明顯（原論文 Figure 7）。GPT-5 與 GPT-5.2 是精準型，查看與修改次數都少，幾乎不重複。Qwen3-Coder、Kimi-K2、Claude Sonnet 4 是冗餘型，檔案操作頻繁，其中高達 **50% 的動作是對同一個檔案重複查看或修改**。"
    anchor_type: 實驗結果
    comparison_target: 冗餘型模型的全部檔案操作動作
    importance: 3
    status: normal

  - id: c11
    role: evidence
    text: 失敗時差距會被放大：在共同失敗的子集裡，GPT-5.2 的成本只微幅上升（不到 50 萬 token），Kimi-K2 卻暴增將近 200 萬 token
    source_quotes:
      - "失敗時差距會被放大。在共同失敗的子集裡，GPT-5.2 的成本只微幅上升（不到 50 萬 token），Kimi-K2 卻暴增將近 200 萬 token。"
    anchor_type: 實驗結果
    comparison_target: 各模型在所有模型都成功的子集上的 token 用量
    importance: 4
    status: pending_author_confirmation

  - id: c12
    role: mechanism
    text: 差別不在誰比較聰明，而在於有沒有「這題我做不出來」的自覺；沒有這個自覺的模型只會不斷重讀、重試、重寫，把失敗的成本推到天上去
    source_quotes:
      - "差別不在誰比較聰明，而在於**有沒有「這題我做不出來」的自覺**。沒有這個自覺的模型，只會不斷重讀、重試、重寫，把失敗的成本推到天上去。"
    anchor_type: 部落格推論
    importance: 3
    status: normal

  - id: c13
    role: evaluation
    text: 對應「重複動作暴增而模型自己不知道要停」，可以在 agent 框架外圍加一層動作感知熔斷器，用可量化的指標觸發：最近 5 回合內對同一檔案路徑 view 或 modify 的比例高於 80% 且單元測試仍未通過；連續 3 回合測試回傳的 traceback 文字相似度高於 90%；單次執行累計帳單觸及預算硬上限（例如 8 美元）就強制中斷
    source_quotes:
      - "**對應的發現**：高成本失敗軌跡的共同特徵是重複動作暴增，而模型自己不知道要停。"
      - "在 agent 框架外圍加一層狀態監控，用可量化的指標觸發熔斷："
      - "**操作重複率**：滑動視窗（例如最近 5 回合）內，對同一個檔案路徑呼叫 view 或 modify 的比例高於 80%，而單元測試仍未通過。"
      - "**同質報錯監控**：連續 3 回合跑測試，回傳的 traceback 文字相似度高於 90%，判定它卡在修復盲區。"
      - "**預算硬上限**：限制單次執行的最大預算（例如 8 美元），累計帳單觸頂就強制中斷。"
    anchor_type: 部落格判斷
    comparison_target: 熔斷門檻（80% 對比滑動視窗內全部檔案操作、90% 是 traceback 之間的文字相似度、8 美元是單次執行的累計帳單）
    qualifiers:
      - text: 這是 blog 作者從論文發現推導出的設計，不是論文提出或實測的方法
        source_quote: "下面三個做法是我從這些發現推導出來的，不是論文提出的方法"
      - text: 這些閾值是起點而不是定論，實際數字要用自己的軌跡資料校準
        source_quote: "上面的閾值是起點而不是定論，實際數字要用自己的軌跡資料校準。"
    importance: 2
    status: normal

  - id: c14
    role: evaluation
    text: 熔斷之後不要直接回報失敗：保留當下的執行狀態，把執行紀錄與卡住的地方整理成一頁總結請人類工程師介入；人給一句關鍵指引，往往能用很低的代價救回一個高價值任務
    source_quotes:
      - "熔斷之後不要直接回報失敗。比較好的做法是保留當下的執行狀態，把執行紀錄與卡住的地方整理成一頁總結，請人類工程師介入。人給一句關鍵指引，往往能用很低的代價救回一個高價值任務。"
    anchor_type: 部落格判斷
    importance: 4
    status: normal
```
