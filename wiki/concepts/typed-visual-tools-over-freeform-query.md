---
id: typed-visual-tools-over-freeform-query
title: 外接看圖模型不只要接上，還要包成固定格式的工具：同一個模型讓 agent 自由提問，只拿到一部分進步
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
  - article: vision-as-a-tool
    article_title: "Vision-as-a-Tool 論文：agent 看圖寫程式卡在比對，VHarness 用五個視覺工具補上"
    url: https://datasciocean.com/paper-intro/vision-as-a-tool/
    sections:
      - 不訓練模型，把「看圖」包成五個工具
      - 先看懂目標：transcribe、grep、inspect 由粗到細
      - 工具的本體是提示詞：同一個 Gemini，五份說明書
      - Freestyle 消融：同一雙眼睛，自由提問只拿到一部分
      - 限制：功勞拆解只有一組實驗，成本只算了一半
      - 結論：補上比對者，把眼睛包成函式，再算清楚帳
    first_appearance: true
parent: null
related:
  - vaat-comparison-bottleneck-visual-toolbox
  - vaat-results-gain-and-token-cost
  - bash-vs-typed-tools-results
  - judgment-skill-hard-rules-tool-code
  - stateful-and-budget-matched-controls
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 包裝本身就有價值：同一個外接看圖模型讓寫碼者自由提問，外觀相似度（DINOv2）只拿到約四成的進步，剩下約六成要靠五個固定工具；形狀改善（Chamfer）則約七成光靠多一雙眼睛就拿到
    source_quotes:
      - "包裝本身就有價值。Freestyle 消融顯示，同一個外接模型讓寫碼者自由提問，外觀相似度（DINOv2）只拿到約四成的進步，剩下約六成要靠五個固定工具；形狀改善（Chamfer）倒有約七成光靠多一雙眼睛就拿到。"
    anchor_type: 部落格考證
    comparison_target: 沒有工具箱、Freestyle（自由提問）、五個工具三組設定（GPT-5.6-sol，3D 任務）
    qualifiers:
      - text: 這個結論只來自一組 Freestyle 消融：一個模型（GPT-5.6-sol）、一個任務（3D），在 HTML、SVG 或其他寫碼者上是否同樣成立，論文沒有驗證
        source_quote: "「固定工具比自由提問好」是整篇最有工程意義的結論，卻只來自一組 Freestyle 消融：一個模型（GPT-5.6-sol）、一個任務（3D）。在 HTML、SVG 或其他寫碼者上是否同樣成立，論文沒有驗證。"
    importance: 1
    status: normal

  - id: c2
    role: context
    text: 請 agent 把網頁截圖還原成 HTML，它得反覆跑「寫程式、渲染、和目標比對、修改」的迴圈；VHarness 替寫程式的 agent 配五個視覺工具，背後都是同一個通用模型 Gemini-3.8-Flash，沒有經過訓練、也沒有用任何專門的視覺模型，差在每個工具都有自己專屬的一份提示詞
    source_quotes:
      - "請 agent 把一張網頁截圖還原成 HTML，它得反覆跑「寫程式、渲染、和目標比對、修改」這個迴圈。"
      - "五個工具背後都是同一個通用模型 Gemini-3.8-Flash，沒有經過訓練，也沒有用任何專門的視覺模型。那「工具」和「直接問模型」差在哪？差在每個工具都有**自己專屬的一份提示詞**"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 名稱
    importance: 2
    status: normal

  - id: c3
    role: context
    text: 主結果藏著一個混淆：工具箱同時帶來兩樣東西，一是「多了一雙更好的眼睛」（Gemini），二是「把看圖包成五個固定工具」
    source_quotes:
      - "主結果藏著一個混淆：工具箱同時帶來兩樣東西，一是「多了一雙更好的眼睛」（Gemini），二是「把看圖包成五個固定工具」。"
    anchor_type: 部落格判斷
    importance: 2
    status: normal

  - id: c4
    role: mechanism
    text: Freestyle 消融保留同一個 Gemini，但只給寫碼者一個「自由提問」的工具，問題由寫碼者自己寫，不經過五個工具各自的提示詞；只用 GPT-5.6-sol 跑 3D 任務
    source_quotes:
      - "這組叫 **Freestyle**：保留同一個 Gemini，但只給寫碼者一個「自由提問」的工具，問題由寫碼者自己寫，不經過五個工具各自的提示詞。這組實驗只用 GPT-5.6-sol 跑 3D 任務"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 名稱
    importance: 2
    status: normal

  - id: c5
    role: evidence
    text: DINOv2（越高越像）：沒有工具箱 0.705、Freestyle 0.748、五個工具 0.812；Chamfer（形狀距離，越低越好）：0.0157、0.0070、0.0035
    source_quotes:
      - "| 沒有工具箱 | 0.705 | 0.0157 |"
      - "| Freestyle（同一個 Gemini，自由提問） | 0.748 | 0.0070 |"
      - "| 五個工具 | 0.812 | 0.0035 |"
    anchor_type: 實驗結果
    comparison_target: 沒有工具箱與 Freestyle（GPT-5.6-sol，3D 任務）
    figures:
      - file: figures/vision-as-a-tool/table3.png
        article: vision-as-a-tool
        src: table3.png
        caption: 表 3 — 以單一自由提問介面取代五個工具的消融實驗（GPT-5.6-sol，3D 任務）。（來源：原始論文 Table 3。）
        sha256: 9eda7adb0273769923b632938b5b657b419d296fda323ada8ac46ccf62388a10
    importance: 3
    status: normal

  - id: c6
    role: evidence
    text: DINOv2 總提升 0.107，Freestyle 拿到 0.043、約佔 40%；Chamfer 總改善 0.0122，Freestyle 拿到 0.0087、約佔 71%
    source_quotes:
      - "DINOv2：總提升是 \\( 0.812 - 0.705 = 0.107 \\)，其中 Freestyle 拿到 \\( 0.748 - 0.705 = 0.043 \\)，約佔 40%；剩下約六成來自「包成五個固定工具」。"
      - "Chamfer：總改善是 \\( 0.0157 - 0.0035 = 0.0122 \\)，其中 Freestyle 拿到 \\( 0.0157 - 0.0070 = 0.0087 \\)，約佔 71%。"
    anchor_type: 數學推導
    comparison_target: 沒有工具箱到五個工具的總提升
    importance: 3
    status: normal

  - id: c7
    role: evaluation
    text: 光是多一雙眼睛就有幫助，而把看圖整理成有型別的固定工具，在兩個指標上都還能再往前推一段
    source_quotes:
      - "光是多一雙眼睛就有幫助，而把看圖整理成有型別的固定工具，在兩個指標上都還能再往前推一段。"
    anchor_type: 部落格判斷
    importance: 2
    status: normal

  - id: c8
    role: mechanism
    text: 把「隨便問」變成「工具」，靠的是提示詞裡的五種約束：限定輸出結構（只回嚴格 JSON、欄位固定）、限定用詞（字重只能從固定選項挑）、規定順序（diff 先列大問題）、規定不做什麼（transcribe 不准給座標、顏色、字型）、統一座標（位置框縮放到 0 到 1000）
    source_quotes:
      - "把「隨便問」變成「工具」，靠的是提示詞裡的五種約束："
      - "限定輸出結構：只能回嚴格 JSON，欄位固定。"
      - "限定用詞：`inspect` 的字重只能從 thin 到 black 的固定選項裡挑。"
      - "規定順序：`diff` 先列大問題，後列小細節。"
      - "規定不做什麼：`transcribe` 不准給座標、顏色、字型。"
      - "統一座標：所有位置框都縮放到 0 到 1000。"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 定義
    importance: 2
    status: normal

  - id: c9
    role: mechanism
    text: 用工程的話來說，這是把 LLM 包成有型別的函式：呼叫端只看得到函式簽名（輸入什麼、回傳什麼結構），提示詞則是函式內部的實作；固定格式讓寫碼者能直接串接輸出，例如把 diff 的位置框拿去裁圖、再丟給 inspect
    source_quotes:
      - "用工程的話來說，這是把 LLM 包成**有型別的函式**。呼叫端只看得到函式簽名，也就是輸入什麼、回傳什麼結構；提示詞則是函式內部的實作。論文本身沒有這樣闡述，我的推論是固定格式讓寫碼者能直接串接輸出，例如把 `diff` 的位置框拿去裁圖、再丟給 `inspect`。"
    anchor_type: 部落格推論
    importance: 3
    status: normal

  - id: c10
    role: evaluation
    text: inspect 的文字模式用固定選項描述字型、圖像模式卻自由描述，論文沒有說明理由；blog 的解讀是字型屬性的每個選項都能直接對到一個 CSS 屬性，寫碼者不必猜「看起來有點粗」到底是 600 還是 700，圖形的種類卻是無窮的，只能用自然語言描述
    source_quotes:
      - "為什麼文字模式用固定選項，圖像模式卻自由描述？論文沒有說明理由。我的解讀是：字型屬性的每個選項都能直接對到一個 CSS 屬性，寫碼者不必猜「看起來有點粗」到底是 600 還是 700；圖形的種類卻是無窮的，只能用自然語言描述。"
    anchor_type: 部落格推論
    numeric_kind: non_comparative
    numeric_reason: 示範題
    importance: 4
    status: normal

  - id: c11
    role: evaluation
    text: 做讓 agent 看截圖、看設計稿的流程，最便宜的一步是把現有的看圖呼叫改成幾個固定格式的工具：一個回差異清單、一個回 true 或 false，座標統一縮放，先看品質變化；但「包成工具勝過自由提問」目前只有一個模型、一個任務的證據，換到自己的任務上要再驗一次
    source_quotes:
      - "如果你正在做讓 agent 看截圖、看設計稿的流程，最便宜的一步是把現有的看圖呼叫改成幾個固定格式的工具：一個回差異清單、一個回 true 或 false，座標統一縮放，先看品質變化。"
      - "對「包成工具勝過自由提問」這個結論，記得它目前只有一個模型、一個任務的證據，換到你的任務上要自己再驗一次。"
    anchor_type: 部落格判斷
    importance: 2
    status: normal

  - id: c12
    role: qualifier
    text: 帶工具箱時寫碼者收到的使用說明沒有附上，附錄只附了給「沒有工具箱的 baseline」和「Freestyle」的兩種說明；blog 推想這份說明也會左右寫碼者的行為
    source_quotes:
      - "帶工具箱時寫碼者收到的使用說明沒有附上。附錄只附了兩種給寫碼者的說明，分別給「沒有工具箱的 baseline」和「Freestyle」；我推想這份說明也會左右寫碼者的行為。"
    anchor_type: 部落格推論
    importance: 4
    status: normal
```
