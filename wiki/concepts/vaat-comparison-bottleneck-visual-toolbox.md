---
id: vaat-comparison-bottleneck-visual-toolbox
title: 看圖寫程式的迴圈卡在「比對」；VHarness 不訓練模型，用五個視覺工具補上比對者
type_hint: 方法
context_type: bound_to_source
sources:
  - article: vision-as-a-tool
    article_title: "Vision-as-a-Tool 論文：agent 看圖寫程式卡在比對，VHarness 用五個視覺工具補上"
    url: https://datasciocean.com/paper-intro/vision-as-a-tool/
    sections:
      - 四步迴圈裡唯一不確定的一步
      - 多模態 agent：自己看圖，上限就是自己的視力
      - 純文字 agent：外接的眼睛只會看單張圖
      - VHarness 的核心想法：給寫碼者一組視覺版 Unix 指令
      - 五個工具：三個看懂目標，兩個負責比對
      - 先看懂目標：transcribe、grep、inspect 由粗到細
      - 渲染之後：diff 找出問題，align 鎖住答案
      - 一次執行怎麼走：工具沒有固定順序
      - 結論：補上比對者，把眼睛包成函式，再算清楚帳
    first_appearance: true
parent: null
related:
  - vaat-results-gain-and-token-cost
  - typed-visual-tools-over-freeform-query
  - claude-code-agentic-loop-and-tools
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 看圖寫程式的迴圈裡，寫程式和渲染都有確定的工具，卡住的是比對；VHarness 不改、不訓練寫碼者，用同一個 Gemini-3.8-Flash 加五份提示詞做成五個視覺工具，透過 MCP 讓寫碼者自由呼叫
    source_quotes:
      - "看圖寫程式的迴圈裡，寫程式和渲染都有確定的工具，卡住的是比對。"
      - "VHarness 不改、不訓練寫碼者，用同一個 Gemini-3.8-Flash 加五份提示詞做出 `transcribe`、`grep`、`inspect`（看懂目標）與 `diff`、`align`（比對與確認），透過 MCP 讓寫碼者自由呼叫。"
    anchor_type: 部落格判斷
    numeric_kind: non_comparative
    numeric_reason: 名稱
    importance: 1
    status: normal

  - id: c2
    role: context
    text: 截圖轉 HTML、點陣圖轉 SVG（用座標和形狀描述圖形的向量圖檔）、四個視角的照片轉成 Blender 建模腳本，跑的是同一個四步迴圈：寫程式、渲染、比對（看渲染結果和目標圖哪裡不像）、修改
    source_quotes:
      - "截圖轉 HTML、點陣圖轉 **SVG**（用座標和形狀描述圖形的向量圖檔）、四個視角的照片轉成 Blender（開源 3D 軟體）的建模腳本，看起來是三種任務，跑的其實是同一個四步迴圈："
      - "比對：看渲染結果和目標圖哪裡不像。"
    anchor_type: 背景說明
    importance: 2
    status: normal

  - id: c3
    role: mechanism
    text: 寫程式有程式語言、渲染有確定的工具，結果都可以預期；唯一不確定的是比對，得有人真的看出哪裡不像，下一輪才知道要改哪裡，比對做不好，迴圈就只是在原地打轉
    source_quotes:
      - "寫程式有程式語言，渲染有確定的工具，這兩步的結果都可以預期。唯一不確定的是比對：得有人真的看出渲染結果哪裡和目標不像，下一輪才知道要改哪裡。比對做不好，迴圈就只是在原地打轉。"
    anchor_type: 部落格推論
    importance: 2
    status: normal

  - id: c4
    role: context
    text: 最常見的做法是讓多模態 agent 自己比對；先裁切、放大再看的進階版本，只是讓同一雙眼睛看更大的圖，上限仍是模型自己的視力
    source_quotes:
      - "現在最常見的做法，是讓 agent 底層的**多模態大型語言模型**（MLLM，能同時讀圖和文字的模型）自己比對"
      - "進階一點的版本會先把圖裁切、放大再看，但那只是讓同一雙眼睛看更大的圖，上限仍是模型自己的視力。"
    anchor_type: 部落格判斷
    importance: 3
    status: normal

  - id: c5
    role: anchor
    text: 論文的成品對照裡，目標網頁的文字繞著插圖排成圓弧，沒有工具箱的 baseline 沒看出這個排法，直接排成一條直欄
    source_quotes:
      - "只看第一列：目標頁面的文字繞著插圖排成圓弧，沒有工具箱的 **baseline**（對照組，也就是不帶工具的原始 agent）沒看出這個排法，直接排成一條直欄。"
    anchor_type: 實驗結果
    figures:
      - file: figures/vision-as-a-tool/figure2.png
        article: vision-as-a-tool
        src: figure2.png
        caption: 圖 2 — 網頁、向量圖、3D 三種任務的成品對照。（來源：原始論文 Figure 2。）
        sha256: bc262002282ea5d66647747d71edadbfa499e6f4ea82c8e1ee7638ea6375f245
    importance: 2
    status: normal

  - id: c6
    role: mechanism
    text: 自己看圖不只會看錯：「做完了沒」也靠同一雙眼睛判斷，論文附錄指出 baseline 常常漏看細小的位移或缺漏，就自認完成、提早收工
    source_quotes:
      - "問題還不只看錯。「做完了沒」也靠同一雙眼睛判斷，論文附錄 C.1 指出，baseline 常常漏看細小的位移或缺漏，就自認完成、提早收工。"
    anchor_type: 原作者解讀
    importance: 2
    status: normal

  - id: c7
    role: context
    text: 純文字模型只能請外面的模型代看，但既有的外接方式只會看「一張」圖、不會拿目標和渲染結果「互比」：外接專門模型（圖說、OCR）給不出「圓弧」這種版面關係；看圖答題流程問對問題能答出圓弧，但設計前提是看一張靜態圖、回答問題
    source_quotes:
      - "純文字模型看不到圖，只能請外面的模型代看。既有做法分兩類，撐不起迴圈的原因卻一樣：外接的東西只會看「一張」圖，不會拿目標和渲染結果「互比」。"
      - "外接固定模組的問題最根本：專門模型只會輸出它被訓練的那種東西，圖說模型給不出「圓弧」這種版面關係。看圖答題流程聰明得多，問對問題就能答出圓弧，但它的設計前提是「看一張靜態圖、回答問題」。"
    anchor_type: 部落格判斷
    importance: 3
    status: normal

  - id: c8
    role: mechanism
    text: 五個工具對應寫程式時會問的五個問題：動手前看懂目標，由粗到細是整體骨架（transcribe）、某個東西在哪（grep）、它長什麼樣（inspect）；渲染後比對，是整張差在哪（diff）、某一處對不對（align）
    source_quotes:
      - "五個工具對應寫程式時真正會問的五個問題。動手寫之前要看懂目標，問題由粗到細：整體骨架是什麼、某個東西在哪、它長什麼樣。渲染之後要比對，問的是整張差在哪、某一處對不對。"
      - "`transcribe`、`grep`、`inspect`（看懂目標）與 `diff`、`align`（比對與確認）"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c9
    role: mechanism
    text: diff 吃目標圖和渲染圖、回傳差異清單，沒有差異時回傳空清單；它有兩種輸出格式：依顯眼程度排序（每條含在哪一區、錯在哪、顯眼程度，大問題先列），以及成對位置框（同一元素在目標圖與渲染圖各自的位置，渲染圖缺這個元素就填 null）
    source_quotes:
      - "它吃目標圖和渲染圖，回傳差異清單；沒有差異時回傳 `[]`。"
      - "依顯眼程度排序的格式，每一條差異包含 `where`（在哪一區）、`what`（錯在哪）和 `prominence`（high、medium、low），大問題先列。"
      - "成對位置框的格式，每一條包含 `tag`（哪個元素）、`target_bbox`（它在目標圖的位置）和 `render_bbox`（它在渲染圖的位置）；如果渲染圖裡根本缺這個元素，`render_bbox` 就填 `null`。"
    anchor_type: 設計參數
    qualifiers:
      - text: 兩種輸出格式在什麼情況下用哪一種，論文沒有說明
        source_quote: "它有兩種輸出格式，各自回答不同的問題，什麼情況下用哪一種，論文沒有說明。"
    importance: 3
    status: normal

  - id: c10
    role: mechanism
    text: align 回答「這一處對不對」，只回傳 true 或 false，判斷時只看字義與用字、忽略字型
    source_quotes:
      - "**`align` 回答「這一處對不對」。**它只回傳 `true` 或 `false`，判斷時只看字義與用字、忽略字型。"
    anchor_type: 設計參數
    importance: 3
    status: normal

  - id: c11
    role: mechanism
    text: 所有工具共用同一種位置框格式「上、左、下、右」，數值縮放到 0 到 1000、不用像素，不論圖多大，座標的意義都一樣
    source_quotes:
      - "所有工具共用同一種位置框格式：`[上, 左, 下, 右]`，數值縮放到 0 到 1000，不用像素。好處是不論圖多大，座標的意義都一樣。"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 定義
    importance: 4
    status: normal

  - id: c12
    role: mechanism
    text: 五個工具之間沒有固定流程，什麼時候呼叫哪一個完全由寫碼者決定；工具透過 MCP 交給寫碼者，多模態寫碼者自己的眼睛和工具箱都能用，純文字寫碼者只能透過工具箱看世界
    source_quotes:
      - "五個工具之間沒有固定流程，什麼時候呼叫哪一個完全由寫碼者決定。"
      - "工具透過 **MCP**（Model Context Protocol，讓 agent 用統一格式呼叫外部工具的協定）交給寫碼者。多模態寫碼者兩種眼睛都能用，自己的眼睛仍在；純文字寫碼者只能透過工具箱看世界。"
    anchor_type: 設計參數
    importance: 3
    status: normal

  - id: c13
    role: evaluation
    text: 不把順序寫死，是因為同一套工具要能用在 HTML、SVG、3D 三種任務上，而固定流程正是「為單一任務量身打造」做法（例如修網頁的 DesignRepair、修 SVG 的 Chat2SVG，換一個任務就得整套重寫）的弱點
    source_quotes:
      - "不把順序寫死，是因為同一套工具要能用在 HTML、SVG、3D 三種任務上，而固定流程正是前面那些「為單一任務量身打造」做法的弱點。"
      - "另一條路是為單一任務量身打造修正流程，例如修網頁的 DesignRepair、修 SVG 的 Chat2SVG，缺點是換一個任務就得整套重寫。"
    anchor_type: 部落格推論
    numeric_kind: non_comparative
    numeric_reason: 名稱
    importance: 4
    status: normal

  - id: c14
    role: evaluation
    text: VaaT 並不是全新的類別，比較像把「純文字推理者＋外部看圖模型」這個既有做法，針對寫程式迴圈補上「比對」和「確認」兩個動作
    source_quotes:
      - "我的推論是，照上表來看，VaaT 並不是全新的類別，比較像把「純文字推理者＋外部看圖模型」這個既有做法，針對寫程式迴圈補上「比對」和「確認」兩個動作。"
    anchor_type: 部落格推論
    importance: 3
    status: normal
```
