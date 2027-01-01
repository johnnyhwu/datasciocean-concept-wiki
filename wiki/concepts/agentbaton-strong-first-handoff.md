---
id: agentbaton-strong-first-handoff
title: "長任務 Agent 混用兩個模型，要讓強模型先跑、便宜模型收尾，反過來兩頭空"
type_hint: 發現
context_type: bound_to_source
sources:
  - article: agent-baton
    article_title: "AgentBaton：長任務 Agent 中途交棒給便宜模型，真的省錢又不掉準度嗎？"
    url: https://datasciocean.com/paper-intro/agent-baton/
    sections:
      - "為什麼開工前 Model Routing 在長任務 Agent 會失靈？"
      - "強 → 省 vs 省 → 強：怎麼交棒才划算？"
      - "限制、缺口與可遷移的工程原則"
    first_appearance: true
parent: null
related:
  - handoff-readiness-signals-external-judge
  - agentbaton-results-cost-vs-noise
  - agent-cost-upfront-quote-unreliable
  - skill-granularity-match-orchestrator
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: "長任務 Agent 中途換模型，划算的方向是強模型先跑、便宜模型收尾；反過來讓便宜模型先跑，做太久會把現場弄亂、強模型接手也救不回，做太短又省不到錢"
    source_quotes:
      - "只有強模型先跑、便宜模型收尾才有甜蜜點。"
      - "**省 → 強註定兩頭空**——便宜模型做太久會把現場弄亂、強模型接手也救不回；做得太短又省不到錢（GPT 30% 只省 6.1%）。"
    anchor_type: 部落格判斷
    qualifiers:
      - text: "依據是 DeepSWE 上的重播實驗"
        source_quote: "在 DeepSWE 重播實驗中"
      - text: "論文的數字來自單次執行，沒有重複跑分與變異區間"
        source_quote: "**全數為單次執行**：論文沒有重複跑分與變異區間，幾個百分點的增減都在雜訊範圍內。"
    importance: 1
    status: normal

  - id: c2
    role: context
    text: "AgentBaton 論文研究的是單次交棒：同一題做到一半，把任務從一個模型交給另一個模型。兩個角色是貴而準的強模型，以及便宜或可在本地跑的省錢模型"
    source_quotes:
      - "**強模型**（capable model）貴而準，**省錢模型**（efficient model）便宜或可在本地跑。"
      - "**如果不能事前猜，那能不能在任務中途「交棒（handoff）」一次？**"
    anchor_type: 背景說明
    importance: 2
    status: normal

  - id: c3
    role: context
    text: "兩個角色的落差：在 DeepSWE 的 113 題軟體工程任務上，GPT-5.6 Sol 單獨跑準確率 68.1%、每題 API 成本 5.32 美元；本地的 Qwen 3.8-27B 單獨跑是 29.2%、API 記帳 0 美元"
    source_quotes:
      - "在 DeepSWE v1.1 的 113 題上，單獨跑 GPT-5.6 Sol 的準確率是 68.1%、每題平均 API 成本 5.32 美元；單獨跑本地 Qwen3.8-27B 則是 29.2%、API 記帳 0 美元。"
      - "因為軟體工程 Agent 的難度不是靜態的。"
    anchor_type: 實驗結果
    comparison_target: "GPT-5.6 Sol 單獨跑 vs 本地 Qwen3.8-27B 單獨跑"
    qualifiers:
      - text: "自架 Qwen3.8-27B 與 2B 偵測器的 GPU 成本記為 0 美元，實際導入須補計"
        source_quote: "**本地算力未入帳**：自建 Qwen3.8-27B 與每輪跑 2B 偵測器的 GPU 成本記為 0 美元，實際導入須補計自架推論費用。"
    importance: 3
    status: normal

  - id: c4
    role: mechanism
    text: "開工前先猜題目難度的路由器抓不到「前難後易」：軟體工程 Agent 前段要讀懂 repo、定位 root cause、設計修改方案，方向確定後剩下改幾行 code 與補跑測試，後半段不需要最貴的模型坐鎮"
    source_quotes:
      - "前段要讀懂整個 repo、定位 root cause、設計修改方案；一旦核心方向確定、只剩改幾行 code 與補跑測試，後半段其實不需要最貴的模型坐鎮。"
      - "只讀題目描述的事前路由器，根本看不到 repo 裡藏著什麼坑，也抓不到「前難後易」的動態變化。"
    anchor_type: 部落格判斷
    importance: 2
    status: normal

  - id: c5
    role: evidence
    text: "論文用 2,000 題微調 Qwen 3.5-2B 當事前路由器，訓練集準確率 99.55%，到測試集卻幾乎把題目全丟給強模型、僅分 1 題給 Qwen，等於沒省到錢"
    source_quotes:
      - "論文用 Qwen3.5-2B 在 2,000 題 SWE-rebench V2 訓練事前路由器，訓練集準確率達 99.55%，測試時卻幾乎全判給強模型、僅分 1 題給 Qwen"
      - "訓練集背到 99.55%，上測試集卻退回極端保守策略，幾乎把所有題目全丟給強模型，等於完全沒省到錢。"
      - "論文實際微調了一個 Qwen3.5-2B 事前路由器"
    anchor_type: 實驗結果
    comparison_target: "同一個事前路由器在訓練集與測試集的表現"
    qualifiers:
      - text: "對照組細節不足，不代表事前路由沒有用"
        source_quote: "未交代測試集準確率、benchmark 與門檻調整，只能證明該設定不夠，不代表事前路由完全無用。"
    importance: 3
    status: normal

  - id: c6
    role: anchor
    text: "DeepSWE 重播實驗裡，強 → 省在 30% 到 60% 的進度交棒，能守住準確率並省下 47.9% 到 82.4% 的 API 成本；省 → 強的最佳點（Qwen → GPT，30% 進度）僅省 6.1%"
    source_quotes:
      - "在 DeepSWE 重播實驗中，省 → 強最佳點（Qwen → GPT，30%）僅省 6.1% 成本，太晚交則準確率重挫；強 → 省則能用 30%–60% 進度守住準確率並省 47.9%–82.4% 成本。"
    anchor_type: 實驗結果
    comparison_target: "同一個強模型單獨跑的每題平均 API 成本"
    qualifiers:
      - text: "論文的數字來自單次執行，沒有重複跑分與變異區間"
        source_quote: "**全數為單次執行**：論文沒有重複跑分與變異區間，幾個百分點的增減都在雜訊範圍內。"
      - text: "自架 Qwen3.8-27B 與 2B 偵測器的 GPU 成本記為 0 美元，實際導入須補計"
        source_quote: "**本地算力未入帳**：自建 Qwen3.8-27B 與每輪跑 2B 偵測器的 GPU 成本記為 0 美元，實際導入須補計自架推論費用。"
    figures:
      - file: figures/agent-baton/fig3-direction-progress-deepswe.png
        article: agent-baton
        src: fig3-direction-progress-deepswe.png
        caption: "圖 3｜DeepSWE v1.1 上兩種方向的交棒進度曲線：(a)(b) 省 → 強幾乎沒有划算的交點；(c)(d) 強 → 省能在準確率貼近虛線的同時顯著壓低成本。（來源：原始論文 Figure 3）"
        sha256: 0f649fae34458cae3a0f63cfd719cde77863851fa3e574014619cd2b5d296b7c
    importance: 2
    status: normal

  - id: c7
    role: evidence
    text: "強 → 省的甜蜜點隨強模型而異：交給 Qwen 時，GLM 在 30% 進度（準確率 61.1%，與單獨跑相同，省 82.4%）、Kimi 在 45%（72.6% 對 73.5%，省 61.5%）、GPT 在 60%（67.3% 對 68.1%，省 47.9%）"
    source_quotes:
      - "強 → 省 | GLM → Qwen（30%） | 61.1%（61.1%） | 82.4%"
      - "強 → 省 | Kimi → Qwen（45%） | 72.6%（73.5%） | 61.5%"
      - "強 → 省 | GPT → Qwen（60%） | 67.3%（68.1%） | 47.9%"
    anchor_type: 實驗結果
    comparison_target: "各強模型單獨跑的準確率與每題平均 API 成本"
    qualifiers:
      - text: "論文的數字來自單次執行，沒有重複跑分與變異區間"
        source_quote: "**全數為單次執行**：論文沒有重複跑分與變異區間，幾個百分點的增減都在雜訊範圍內。"
    importance: 3
    status: normal

  - id: c8
    role: evaluation
    text: "把規則寫死成「第 X% 交棒」不能通用：三個強模型的甜蜜點分別落在 30%、45%、60%，而且上線時也無從得知整題總共要跑幾輪"
    source_quotes:
      - "三個強模型的甜蜜點分別落在 **30%、45%、60%**，代表「寫死在第 X% 交棒」根本不能通用，而且上線時你也無從得知整題總共要跑幾輪。"
    anchor_type: 部落格判斷
    comparison_target: "三個強模型（GLM、Kimi、GPT）各自的甜蜜點交棒進度"
    importance: 2
    status: normal

  - id: c9
    role: mechanism
    text: "交棒時第二棒會繼承同一個工作區，差別在對話紀錄怎麼給：整段對話傳遞把第一棒的完整歷史塞進第二棒的 context；日誌檔傳遞把每輪回覆與指令輸出存成 .jsonl，第二棒開新 session、先看最後幾筆，需要時自行查找"
    source_quotes:
      - "無論哪種交接方式，第二棒都會繼承同一個工作區（包含已經改過的檔案與產出物），差別只在對話紀錄怎麼給"
      - "直接把第一棒的完整對話歷史塞進第二棒的 context。"
      - "將每輪回覆與指令的 return code、stdout、stderr 存成 `.jsonl`，第二棒開新 session 並被指示先看最後幾筆，需要時自行 `cat` / `grep`。"
    anchor_type: 設計參數
    figures:
      - file: figures/agent-baton/fig2-handoff-overview.png
        article: agent-baton
        src: fig2-handoff-overview.png
        caption: "圖 2｜單次交棒（one-time handoff）流程：第二棒繼承共用工作區，並透過日誌檔（logfile）或整段對話（in-context）接續任務。（來源：原始論文 Figure 2）"
        sha256: 93f30da49e08033f87a44334fb5b382d4582d905400c368596bde9495bb2a5a2
    importance: 3
    status: normal

  - id: c10
    role: evidence
    text: "在 DeepSWE 上，交接方式選錯可能更貴又更不準：Qwen 做到 75% 再交給 Kimi，用整段對話傳遞得到 37.2% 準確率、每題 5.76 美元，比 Kimi 從頭做完的 4.73 美元還貴；改用日誌檔傳遞是 50.4%、2.52 美元"
    source_quotes:
      - "看 DeepSWE 在 75% 交棒進度的交接方式對照"
      - "省 → 強 | Qwen → Kimi | 37.2% / 5.76 美元 | **50.4% / 2.52 美元**"
      - "Qwen → Kimi 竟然花到 5.76 美元——比 Kimi 自己從頭做完的 4.73 美元還貴，準確率還暴跌到 37.2%。"
    anchor_type: 實驗結果
    comparison_target: "同一交棒進度下的日誌檔傳遞，以及 Kimi 單獨跑"
    qualifiers:
      - text: "論文的數字來自單次執行，沒有重複跑分與變異區間"
        source_quote: "**全數為單次執行**：論文沒有重複跑分與變異區間，幾個百分點的增減都在雜訊範圍內。"
    importance: 3
    status: normal

  - id: c11
    role: mechanism
    text: "省 → 強若把整段對話交過去，昂貴的強模型每輪要重讀前一棒的冗長歷史，不只變貴，還容易被錯誤思路帶偏"
    source_quotes:
      - "若用在省 → 強，昂貴的強模型每輪都得重讀前一棒的冗長歷史，不只變貴還容易被錯誤思路帶偏。"
    anchor_type: 部落格推論
    importance: 4
    status: normal

  - id: c12
    role: qualifier
    text: "強 → 省該用哪種交接方式要看第一棒是誰：GLM 或 Kimi 通常用整段對話傳遞較準，GPT 則採日誌檔傳遞，論文推測原因是 GPT 不公開完整推理內容"
    source_quotes:
      - "**適用場景**：強 → 省且第一棒為 GLM-5.3 或 Kimi K3 時通常較準。"
      - "強 → 省且第一棒為 GPT-5.6 Sol 時亦採用此法（論文推測因 GPT 不公開完整推理內容，整段傳遞優勢消失）。"
    anchor_type: 原作者解讀
    importance: 4
    status: normal
```

## 名詞補充（通用知識，非 blog 內容）

- root cause：問題的根本原因
- repo：程式碼儲存庫
