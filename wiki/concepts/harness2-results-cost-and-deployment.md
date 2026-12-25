---
id: harness2-results-cost-and-deployment
title: 弱模型配上自改外殼能反超強模型的原廠基準，同模型自改也有效；代價是單題上千萬 token
type_hint: 發現
context_type: bound_to_source
sources:
  - article: harness2
    article_title: "HARNESS² 論文導讀：開放世界的雙層遞迴 Agent 外殼優化，不靠標準答案也能越改越強"
    url: https://datasciocean.com/paper-intro/harness2/
    sections:
      - 三、核心方法：雙層遞迴架構詳解
      - 3.2 擴大探索預算（k > 1）：平行遞迴 vs. 序列遞迴
      - 四、關鍵實驗結果、算力權衡與深度評價
      - 4.1 主戰果與基線對照
      - 4.3 是「強模型帶弱模型」的紅利嗎？同模型自改檢驗
      - 4.4 線上算力帳與工程逃生通道
      - 4.5 綜合評價：核心強項 vs. 無法迴避的硬傷
      - 五、值得帶走的 3 項實務工程啟發
    first_appearance: true
parent: null
related:
  - harness2-two-level-recursion
  - harness-tuning-controlled-experiment
  - harness-component-cost-tiers
  - harness-tax-success-model-cost-harness
  - activesaddler-cost-per-patch-vs-accuracy
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: HARNESS² 的主結果傳達：弱模型配上優化後的外殼，足以反超強模型的原廠基準——GLM-5 在 WorkBuddy-Bench 單步改進（k = 1）就從 64.2 升到 75.7，超過 Gemini 3.5 Flash 的基準 72.4；同模型自己改自己，五個模型在三個基準上也全數正成長；代價是探索預算 k = 5 時單題超過 1,000 萬 tokens
    source_quotes:
      - "第一，**弱模型配上優化後的外殼，足以反超強模型的原廠基準**"
      - "**WorkBuddy-Bench（GLM-5）** | 64.2 | 75.7（**+11.5**） | 79.6（**再 +3.9**） | 單步改進即反超 Gemini 3.5 Flash 基準（72.4）"
      - "五個模型在三個基準上**全數正成長**"
      - "時 WorkBuddy-Bench 單題消耗**超過 1,000 萬（>10M）tokens**"
    anchor_type: 實驗結果
    comparison_target: GLM-5 對自己的基準外殼（64.2）與 Gemini 3.5 Flash 的基準外殼（72.4）；同模型自改對各模型自己的基準外殼
    qualifiers:
      - text: 主實驗的改殼編輯器與盲選裁判預設是 Claude Opus 4.8，同模型自改是另做的 k = 2 實驗
        source_quote: "預設編輯器與盲選裁判為 Claude Opus 4.8"
    importance: 1
    status: normal

  - id: c2
    role: context
    text: HARNESS² 是在不重播已完成任務的線上任務流中、測試當下自動優化 Agent 外殼的方法：每題先重置回乾淨的初始外殼做任務層改殼，交卷後再把實證有效的元件與教訓存進改殼經驗庫；探索預算 k 是每題願意多投入的測試時算力（對比探索量）
    source_quotes:
      - "HARNESS² 在不重播已完成任務的線上任務流（one-pass deployment stream）中運行"
      - "系統先重置回乾淨的"
      - "交卷後再啟動**改殼層遞迴**，將實證有效的元件與教訓更新至"
      - "當願意投入更多測試時算力"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c3
    role: context
    text: 評測在三個跨領域專業基準上做，數字是三次隨機排序任務流的平均：WorkBuddy-Bench（Code／Web／Office）、JobBench（長週期跨檔案專業專案）、LAB（法律基準，報告單項標準通過率 Partial）；主實驗以 Gemini 3.5 Flash 與 GLM-5 當凍結執行器，搭配 OpenCode 與 Codex 兩套現成初始外殼
    source_quotes:
      - "作者在三大跨領域專業基準（三次隨機排序任務流平均）進行評測：**WorkBuddy-Bench**（Code / Web / Office）、**JobBench**（長週期跨檔案專業專案）與 **LAB**（Harvey 法律基準，報告單項標準通過率 Partial）。主實驗以 Gemini 3.5 Flash 與 GLM-5 作為凍結執行器，搭配 OpenCode 與 Codex 兩套現成初始外殼"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 2
    status: normal

  - id: c4
    role: evidence
    text: 代表性配置（OpenCode 外殼）的成績：WorkBuddy-Bench 上 GLM-5 從 64.2 到 75.7（k = 1）、79.6（k = 5），Gemini 3.5 Flash 從 72.4 到 77.5、80.8；JobBench 上 3.5 Flash 從 31.5 到 36.0、39.0；LAB Partial 上 GLM-5 從 59.6% 到 71.4%、78.1%
    source_quotes:
      - "**WorkBuddy-Bench（GLM-5）** | 64.2 | 75.7（**+11.5**） | 79.6（**再 +3.9**）"
      - "**WorkBuddy-Bench（3.5 Flash）** | 72.4 | 77.5（**+5.1**） | 80.8（**再 +3.3**）"
      - "**JobBench（3.5 Flash）** | 31.5 | 36.0（**+4.5**） | 39.0（**再 +3.0**）"
      - "**LAB Partial（GLM-5）** | 59.6 | 71.4（**+11.8pp**） | 78.1（**再 +6.7pp**）"
    anchor_type: 實驗結果
    comparison_target: 同模型的基準外殼；k = 5 欄另比 k = 1
    qualifiers:
      - text: 這些是 OpenCode 外殼下的代表性配置，不是全部配置
        source_quote: "代表性配置（OpenCode 外殼）"
    importance: 3
    status: normal

  - id: c5
    role: evidence
    text: 主實驗用 Claude Opus 4.8 幫 Flash 與 GLM-5 改殼，會讓人懷疑收益全來自「大帶小」；作者補做執行器與編輯器用同一個模型的自改實驗（k = 2），橫跨 GLM-5、Gemini 3.5／3.7 Flash、Opus 4.8 與 Claude Opus 5，五個模型在三個基準上全數正成長：GLM-5 在 LAB 漲 13.7 分，最強的 Claude Opus 5 在 JobBench 也從 62.4 升到 67.9（+5.5）
    source_quotes:
      - "主實驗用 Claude Opus 4.8 幫 Flash 與 GLM-5 改殼，難免令人懷疑收益全來自「大帶小」。作者在 Figure 8 補做了**同模型自改實驗（"
      - "橫跨 GLM-5、Gemini 3.5/3.7 Flash、Opus 4.8 與最強的 **Claude Opus 5**"
      - "五個模型在三個基準上**全數正成長**：GLM-5 自己改自己在 LAB 大漲 **+13.7 分**，最強的 Claude Opus 5 自己改自己也在 JobBench 斬獲 **+5.5 分（62.4 → 67.9）**。"
    anchor_type: 實驗結果
    comparison_target: 各模型自己的基準外殼
    figures:
      - file: figures/harness2/fig8-same-model.png
        article: harness2
        src: fig8-same-model.png
        caption: Figure 8｜同模型自改實驗（Executor 與 Editor 使用相同模型，k = 2）。五個模型在三大基準上全數呈現正成長（原論文 Figure 8）。
        sha256: 2abe7c758ce3a12ad003c4bdc1ed527b170021cb1d375aba1928e8c5618aaa27
    importance: 2
    status: normal

  - id: c6
    role: evidence
    text: 改好的外殼能跨模型、經驗庫能跨基準遷移：為 Flash 優化的外殼直接套給 GLM-5，在 Code 領域漲 17.3 分；JobBench 累積的經驗庫遷到 WorkBuddy Office 再多賺 2.9 分
    source_quotes:
      - "跨模型遷移實驗（Figure 12）顯示，為 Flash 優化的外殼直接套給 GLM-5，在 Code 領域也能直接暴漲 **+17.3 分**。"
      - "JobBench 經驗庫遷至 WorkBuddy Office 再賺 **+2.9 分**"
    anchor_type: 實驗結果
    comparison_target: 跨模型遷移比 GLM-5 原本的基準外殼；跨基準遷移比沒掛 JobBench 經驗庫的 HARNESS²
    figures:
      - file: figures/harness2/fig7-library-transfer.png
        article: harness2
        src: fig7-library-transfer.png
        caption: Figure 7｜改殼層遞迴效果：左圖為不跑探測、直接查經驗庫改殼的表現；右圖為將 JobBench 經驗庫跨基準遷移至 WorkBuddy-Bench 的收益（原論文 Figure 7）。
        sha256: 5dc0e09a9234b873b3a973ae0cd18ae1745553429f805626e28b5a5cb78989b0
    importance: 3
    status: normal

  - id: c7
    role: evaluation
    text: 完整版的線上成本非常沉重：即使 k = 1 仍卡著 3 段串行執行；k = 5 時 WorkBuddy-Bench 單題消耗超過 1,000 萬 tokens，長週期的 JobBench 單題更衝破 1 億 tokens，無法直接用於低延遲的即時對話
    source_quotes:
      - "完整版 HARNESS² 的線上成本非常沉重：即使"
      - "仍卡著 3 段串行執行；"
      - "時 WorkBuddy-Bench 單題消耗**超過 1,000 萬（>10M）tokens**，長週期 JobBench 單題更衝破 **1 億（>100M）tokens**。"
      - "單題千萬至破億 token 消耗，無法直接用於低延遲即時對話。"
    anchor_type: 實驗結果
    comparison_target: 低延遲即時對話的使用情境（單題絕對消耗量，無對照方法）
    importance: 2
    status: normal

  - id: c8
    role: evidence
    text: 即使成本沉重，在算力與分數的權衡曲線上，HARNESS² 仍以更少的總 token 勝過需要訓練集離線搜尋的 Meta-Harness
    source_quotes:
      - "不過在算力—分數 Pareto 曲線上（Figure 6），HARNESS² 仍以更少總 token 擊敗需要訓練集離線搜尋的 Meta-Harness。"
    anchor_type: 實驗結果
    comparison_target: Meta-Harness（需要訓練集的離線外殼搜尋）
    figures:
      - file: figures/harness2/fig6-compute-pareto.png
        article: harness2
        src: fig6-compute-pareto.png
        caption: Figure 6｜JobBench 與 WorkBuddy-Bench 的算力（總 Token 消耗）與表現權衡曲線，對比離線搜尋方法 Meta-Harness（原論文 Figure 6）。
        sha256: 349f18a70896e87269142c4fe5a64fdb382d41f352f5722c0126e4aa0f19326e
    importance: 3
    status: normal

  - id: c9
    role: evidence
    text: 論文保留了一條省成本的路：面對新任務完全跳過基準與 Probe 探測，只靠累積好的經驗庫對初始外殼一次性修改就執行交卷；掛上 k = 5 累積的經驗庫，WB-code、WB-web、WB-office 分別比初始外殼高 0.9、4.4、5.1 分，沒有經驗庫的盲改則讓 WB-code 掉 10.2 分
    source_quotes:
      - "論文的 **Direct Editing w/o Execution（Figure 7 左圖）** 為工程落地保留了一條實用的逃生通道——上線面對新任務時完全跳過基準與 Probe 探測，只靠累積好的經驗庫對"
      - "一次性修改即執行交卷"
      - "累積之經驗庫** | **74.3（+0.9）** | **74.3（+4.4）** | **79.1（+5.1）**"
      - "無經驗庫直接盲改（w/o library） | 63.2（**-10.2**）"
    anchor_type: 實驗結果
    comparison_target: 初始基準外殼（WB-code 73.4、WB-web 69.9、WB-office 74.0）
    qualifiers:
      - text: 這組數字是 Gemini 3.5 Flash 加 OpenCode 的設定
        source_quote: "線上直接改殼設定（完全不跑基準與 Probe，3.5 Flash + OpenCode）"
    figures:
      - file: figures/harness2/fig7-library-transfer.png
        article: harness2
        src: fig7-library-transfer.png
        caption: Figure 7｜改殼層遞迴效果：左圖為不跑探測、直接查經驗庫改殼的表現；右圖為將 JobBench 經驗庫跨基準遷移至 WorkBuddy-Bench 的收益（原論文 Figure 7）。
        sha256: 5dc0e09a9234b873b3a973ae0cd18ae1745553429f805626e28b5a5cb78989b0
    importance: 2
    status: normal

  - id: c10
    role: evaluation
    text: blog 的工程落地建議是「背景養庫＋線上輕量」：把昂貴的完整版 Propose-Probe-Compose 搬到背景非同步排程，定期針對失敗或高價值的歷史 trace 養肥經驗庫；面向使用者的線上服務不跑探測迴圈，僅靠經驗庫做一次性輕量組裝就執行交付
    source_quotes:
      - "**工程落地推論**：將昂貴的完整版 Propose-Probe-Compose（甚至"
      - "搬到**背景非同步排程**，定期針對失敗或高價值歷史 trace 養肥經驗庫；面向使用者的**線上服務**則不跑探測迴圈，僅靠經驗庫做一次性輕量組裝即執行交付。"
      - "用「背景養庫＋線上輕量」務實落地"
    anchor_type: 部落格判斷
    importance: 2
    status: normal
```
