---
id: vaat-results-gain-and-token-cost
title: 加上視覺工具箱，四個寫碼模型全面進步、純文字模型也能上場，但輸出 token 變成 2.0 到 6.4 倍
type_hint: 發現
context_type: bound_to_source
sources:
  - article: vision-as-a-tool
    article_title: "Vision-as-a-Tool 論文：agent 看圖寫程式卡在比對，VHarness 用五個視覺工具補上"
    url: https://datasciocean.com/paper-intro/vision-as-a-tool/
    sections:
      - 不訓練模型，把「看圖」包成五個工具
      - 工具的本體是提示詞：同一個 Gemini，五份說明書
      - 實驗：四個模型全部進步，包裝本身也有功勞
      - 實驗設定：三種任務各 100 題，主要看兩個指標
      - 主結果：每一格都變好，最弱的模型進步最多
      - 代價：寫碼者的輸出 token 變成 2.0 到 6.4 倍
      - 限制：功勞拆解只有一組實驗，成本只算了一半
    first_appearance: true
parent: null
related:
  - vaat-comparison-bottleneck-visual-toolbox
  - typed-visual-tools-over-freeform-query
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 四個多模態寫碼者加上視覺工具箱後，三個任務全部變好、3D 提升最大，純文字模型配上工具箱也能完成任務；代價是寫碼者的輸出 token 變成 2.0 到 6.4 倍
    source_quotes:
      - "四個多模態寫碼者加上工具箱後，三個任務全部變好，3D 提升最大。"
      - "純文字模型配上工具箱也能完成任務。"
      - "代價是寫碼者的輸出 token 變成 2.0 到 6.4 倍。"
    anchor_type: 實驗結果
    comparison_target: 同一個寫碼模型不帶工具箱
    qualifiers:
      - text: 成本只算了一部分：論文只報告寫碼模型自己輸出的 token，它讀進來的 token 和 Gemini 那一側的費用都沒有數字
        source_quote: "成本只算了一部分：論文只報告寫碼模型自己輸出的 token，它讀進來的 token 和 Gemini 那一側的費用都沒有數字。"
    importance: 1
    status: normal

  - id: c2
    role: context
    text: VHarness 給看圖寫程式的 agent 一組視覺工具：不改寫程式的 agent、不訓練任何模型，只替它配五個視覺工具（transcribe、grep、inspect、diff、align），背後由同一個能看圖的 Gemini-3.8-Flash 當「外接眼睛」，什麼時候叫哪一個由 agent 自己決定
    source_quotes:
      - "這篇論文的解法很工程：不改寫程式的 agent，也不訓練任何模型，只替它配一組視覺工具，背後由同一個能看圖的模型 Gemini-3.8-Flash 當「外接眼睛」。"
      - "做出來的工具箱叫 **VHarness**：五個工具 `transcribe`、`grep`、`inspect`、`diff`、`align`，各配一份專屬提示詞和嚴格的 JSON 輸出格式，什麼時候叫哪一個由 agent 自己決定。"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 名稱
    importance: 2
    status: normal

  - id: c3
    role: context
    text: 三個任務各 100 題：HTML 與 SVG 選自公開來源的高複雜度案例，3D 抽自 3DCodeBench；所有寫碼者都跑在 Claude Code 裡，推理強度設為 high
    source_quotes:
      - "三個任務各 100 題：HTML 與 SVG 題目選自公開來源的高複雜度案例，3D 題目抽自 3DCodeBench。所有寫碼者都跑在 [Claude Code](../../ai-concept/claude-code/) 裡，推理強度設為 high"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 3
    status: normal

  - id: c4
    role: context
    text: 主要看兩個指標：DINOv2 用 DINOv2 視覺模型把兩張圖各轉成向量算相似度（0 到 1，越高越像，測整體外觀）；Chamfer 是兩個 3D 模型表面點彼此最近距離的平均（越低越接近，只用在 3D 任務）
    source_quotes:
      - "用 DINOv2 視覺模型把兩張圖各轉成一個向量，計算相似度（0 到 1，越高越像） | 整體外觀像不像"
      - "兩個 3D 模型表面點彼此最近距離的平均（越低越接近） | 3D 形狀差多少，只用在 3D 任務"
    anchor_type: 背景說明
    numeric_kind: non_comparative
    numeric_reason: 定義
    importance: 2
    status: normal

  - id: c5
    role: evidence
    text: 每一格都變好，3D 的幅度最大：以 GPT-5.6-sol 為例，3D 的 DINOv2 從 0.705 升到 0.812，Chamfer 從 0.0157 降到 0.0035
    source_quotes:
      - "每一格都變好，3D 欄的幅度最大。以 GPT-5.6-sol 為例，3D 的 DINOv2 從 0.705 升到 0.812，Chamfer 從 0.0157 降到 0.0035。"
    anchor_type: 實驗結果
    comparison_target: GPT-5.6-sol 不帶工具箱
    figures:
      - file: figures/vision-as-a-tool/table1.png
        article: vision-as-a-tool
        src: table1.png
        caption: 表 1 — 有無 VHarness 時，三種任務的成品品質比較（每個任務 100 題）。（來源：原始論文 Table 1。）
        sha256: a3417a459e0f93623ded351758dba12bd02aef86ad88bd1bbfa46c9c6de3bf3d
    importance: 2
    status: normal

  - id: c6
    role: evidence
    text: 最大的提升來自 baseline 最弱的模型：Claude Opus 4.8 沒有工具箱時 HTML 的 DINOv2 只有 0.717，加上工具後拉到 0.872；其餘三個模型在 HTML 上只多了 0.007 到 0.020
    source_quotes:
      - "最大的提升來自 baseline 最弱的模型。Claude Opus 4.8 沒有工具箱時明顯偏弱（HTML 只有 0.717），加上工具後拉到 0.872；其餘三個模型在 HTML 上只多了 0.007 到 0.020。"
    anchor_type: 實驗結果
    comparison_target: 同一個寫碼模型不帶工具箱
    figures:
      - file: figures/vision-as-a-tool/table1.png
        article: vision-as-a-tool
        src: table1.png
        caption: 表 1 — 有無 VHarness 時，三種任務的成品品質比較（每個任務 100 題）。（來源：原始論文 Table 1。）
        sha256: a3417a459e0f93623ded351758dba12bd02aef86ad88bd1bbfa46c9c6de3bf3d
    importance: 3
    status: normal

  - id: c7
    role: evidence
    text: 純文字模型 GLM-5.2 看不到圖，沒有工具箱時根本無法參賽；在相同的 50 題上，它配上工具箱和不帶工具箱的 GPT-5.5 比 DINOv2，HTML 0.895 對 0.894、SVG 0.866 對 0.861、3D 0.662 對 0.670
    source_quotes:
      - "GLM-5.2 看不到圖，沒有工具箱時根本無法參賽"
      - "論文 Table 8 改在相同的 50 題上，拿它和「沒有工具箱的 GPT-5.5」比 DINOv2："
      - "| HTML | 0.895 | 0.894 |"
      - "| SVG | 0.866 | 0.861 |"
      - "| 3D | 0.662 | 0.670 |"
    anchor_type: 實驗結果
    comparison_target: 相同 50 題上不帶工具箱的 GPT-5.5
    qualifiers:
      - text: GLM-5.2 因為預算限制只跑了隨機抽的 50 題，不能直接和其他模型各跑 100 題的數字比
        source_quote: "GLM-5.2 那一列要小心讀：它因為預算限制只跑了隨機抽的 50 題，不能直接和上面各跑 100 題的數字比。"
    importance: 3
    status: normal

  - id: c8
    role: evaluation
    text: 三個任務大致打平：一個看不到圖的模型配上工具箱，表現接近一個能看圖的模型單獨作業
    source_quotes:
      - "三個任務大致打平。一個看不到圖的模型配上工具箱，表現接近一個能看圖的模型單獨作業。"
    anchor_type: 部落格判斷
    qualifiers:
      - text: 「接近能看圖的模型」建立在 GLM-5.2 只跑的 50 題上，樣本較小
        source_quote: "**純文字模型的結論樣本較小。**GLM-5.2 只跑了 50 題，「接近能看圖的模型」建立在這 50 題上。"
    importance: 2
    status: normal

  - id: c9
    role: evidence
    text: 加上工具箱後，寫碼者的輸出 token 變成原本的 2.0 到 6.4 倍；工具回傳的 JSON 對寫碼者來說是輸入 token，不算在內，所以增加的部分全是寫碼者自己寫出來的
    source_quotes:
      - "加上工具箱後，寫碼者的輸出 token 變成原本的 2.0 到 6.4 倍。工具回傳的 JSON 對寫碼者來說是輸入 token，不算在這張表裡，所以增加的部分全是寫碼者自己寫出來的。"
    anchor_type: 實驗結果
    comparison_target: 同一個寫碼模型不帶工具箱
    figures:
      - file: figures/vision-as-a-tool/table5.png
        article: vision-as-a-tool
        src: table5.png
        caption: 表 5 — 寫碼者每題平均輸出 token 數。（來源：原始論文 Table 5。）
        sha256: 70e2f1554efc80e6c1f13009f1141ca5164f327a9fc800010956a7cd7c492107
    importance: 2
    status: normal

  - id: c10
    role: mechanism
    text: 有沒有工具箱，兩邊都不設最少輪數或 token 預算，寫碼者判斷「成品看起來完成了」就停；baseline 靠自己的眼睛，常常提早收工，帶工具箱時 diff、inspect 會持續回報剩下的差異，迴圈就繼續下去，這同時牽動品質和成本
    source_quotes:
      - "有沒有工具箱，兩邊都不設最少輪數或 token 預算，寫碼者判斷「成品看起來完成了」就停。差別在由誰來判斷：baseline 靠自己的眼睛，所以常常提早收工；帶工具箱時靠外接眼睛確認，`diff`、`inspect` 會持續回報剩下的差異，迴圈就繼續下去。"
      - "這個設計同時牽動品質和成本"
    anchor_type: 原作者解讀
    qualifiers:
      - text: 具體的停止條件是什麼（例如是不是等到 diff 回空清單），論文沒有說明
        source_quote: "具體的停止條件是什麼，例如是不是等到 `diff` 回空清單，論文沒有說明。"
    importance: 2
    status: normal

  - id: c11
    role: evidence
    text: 工具呼叫次數和 token 倍數看得出一點對應：呼叫最少的 GLM-5.3-Flash 每題叫 11 到 36 次，倍數也最小（2.0 到 3.0 倍）；呼叫最多的 GPT-5.5 每題叫 92 到 285 次，倍數是 3.3 到 6.3 倍
    source_quotes:
      - "工具呼叫次數和 token 倍數之間看得出一點對應"
      - "工具呼叫最少的 GLM-5.3-Flash 每題叫 11 到 36 次，token 倍數也最小，是 2.0 到 3.0 倍；呼叫最多的 GPT-5.5 每題叫 92 到 285 次，倍數是 3.3 到 6.3 倍"
    anchor_type: 部落格考證
    comparison_target: 同一個寫碼模型不帶工具箱（token 倍數）
    qualifiers:
      - text: 只有 4 個模型，稱不上嚴格的相關
        source_quote: "雖然只有 4 個模型，稱不上嚴格的相關"
    importance: 4
    status: normal

  - id: c12
    role: evidence
    text: 純文字的 GLM-5.2 更極端，在 HTML 任務每題輸出 68.6 萬 token、呼叫工具 733 次，它所有的「看」都得透過工具完成
    source_quotes:
      - "純文字的 GLM-5.2 更極端，在 HTML 任務每題輸出 68.6 萬 token、呼叫工具 733 次，畢竟它所有的「看」都得透過工具完成。"
    anchor_type: 實驗結果
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 4
    status: normal

  - id: c13
    role: evaluation
    text: 成本帳只算了一半：寫碼者讀進來的 token 和 Gemini 的呼叫費用都沒有數字，實際總成本只會更高，也沒辦法判斷品質提升值不值得多花的錢
    source_quotes:
      - "**成本帳只算了一半。**論文只報告寫碼者的輸出 token；輸入 token 和 Gemini 的呼叫費用都沒有數字，沒辦法判斷品質提升值不值得多花的錢。"
      - "它讀進來的 token 和 Gemini 那一側的花費都沒報告，實際總成本只會更高。"
    anchor_type: 部落格判斷
    importance: 2
    status: normal
```
