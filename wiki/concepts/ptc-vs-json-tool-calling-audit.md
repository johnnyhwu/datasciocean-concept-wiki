---
id: ptc-vs-json-tool-calling-audit
title: JSON 與程式碼呼叫工具實測：排除 \n Bug 後的真實差距、高扇出斷崖與選型規則
type_hint: 發現
context_type: bound_to_source
sources:
  - article: bitter-lesson-tool-calling
    article_title: "JSON Tool Calling vs. 程式碼呼叫工具：一篇評測論文教我們的，是怎麼測而不是誰贏"
    url: https://datasciocean.com/paper-intro/bitter-lesson-tool-calling/
    sections:
      - 兩種工具呼叫範式：JSON vs. 程式碼（PTC）
      - 讀懂數據前必知的三件事
      - 實驗設計與主要結果：世代演進還是軟體 Bug？
      - 消融一：連鎖呼叫（\(n=52\)，鏈長 2–20）
      - 消融二：高扇出下的結構性崩潰（\(n=32\)，扇出 7–48）
      - 消融三：上下文汙染（\(n=31\)，Filtered vs. Flood）
      - E. 程式碼介面的武斷性，與可遷移的選型規則
    first_appearance: true
parent: null
related:
  - tool-calling-eval-design-traps
  - toolset-vs-bash-capability-crossover
  - ptc-batching-vs-reach
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 在《The Bitter Lesson of Tool Calling》這篇論文中，多個看似 PTC 落後或反超的頭條結論混雜著同一個 \n 逃逸字元軟體 bug；真正站得住腳的是高扇出下的結構性斷崖與依任務封閉度決定的範式選型規則
    source_quotes:
      - "拆開來看，原本崩盤的三個模型（GPT-4o −26.9 pp、GPT-4.1 −19.8 pp、GPT-5.4-mini −24.3 pp）全都是 `\\n` 逃逸字元 bug 受害者。"
      - "這是整篇論文最站得住腳的發現，但務必守住邊界"
    anchor_type: 部落格判斷
    importance: 1
    status: normal

  - id: c2
    role: context
    text: JSON tool calling 每多一次依序函式呼叫就多花一次 LLM 推論往返；Programmatic Tool Calling（PTC）則在 system prompt 內嵌 typed Python stub，讓模型一次寫完腳本並在 shell subprocess 中批次執行
    source_quotes:
      - "每多一次函式呼叫，就多花一次 LLM 推論往返——這是此範式天生的延遲與成本結構。"
      - "System prompt 內嵌一份帶型別註記的 Python stub module，每個工具對應一支簽名一致的 stub 函式。"
      - "LLM 只寫「一次」Python script，import 該 module 並在同一支腳本內把所有需要的函式呼叫寫完。"
    anchor_type: 背景說明
    figures:
      - file: figures/bitter-lesson-tool-calling/fig1-paradigm-comparison.png
        article: bitter-lesson-tool-calling
        src: fig1-paradigm-comparison.png
        caption: "圖 1｜JSON tool calling 與 Programmatic Tool Calling（PTC）的流程對照。（來源：原始論文 Figure 1）"
        sha256: 6dcd3d199cf4160380c3f8440ba478debe21709cc9e2916b49d19e1f17eca9b9
    importance: 2
    status: normal

  - id: c3
    role: evidence
    text: GPT-4o、GPT-4.1、GPT-5.4-mini 在輸出多行 Python 腳本時把換行寫成字面 \n 而觸發語法錯誤，在 309 筆 BFCL v4 子集上的 PTC 準確率分別比 JSON 低 26.9、19.8、24.3 個百分點
    source_quotes:
      - "本文抽取 309 筆跨 8 類別的代表性子集。"
      - "部分模型在輸出多行 Python 腳本時，把換行寫成字面上的兩個字元 `\\` 與 `n`，而不是真正的斷行符號。這種腳本送進 shell subprocess 直接報語法錯誤、整題算 0 分。"
      - "拆開來看，原本崩盤的三個模型（GPT-4o −26.9 pp、GPT-4.1 −19.8 pp、GPT-5.4-mini −24.3 pp）全都是 `\\n` 逃逸字元 bug 受害者。"
    anchor_type: 實驗結果
    comparison_target: 同模型於 309 筆 BFCL v4 子集上的 JSON tool calling 準確率
    importance: 2
    status: normal

  - id: c4
    role: evidence
    text: 排除受 \n 逃逸 bug 影響的三個模型後，Anthropic 五個受測模型在各世代皆與 JSON 打平或小贏；OpenAI 則呈世代演進，最新三個 GPT-5.6 模型在 PTC 上比 JSON 高出 4.2 到 10.6 個百分點
    source_quotes:
      - "排除這三個之後，**Anthropic 全世代打平或小贏；OpenAI 則是最新三個 GPT-5.6 全面大贏（+4.2 到 +10.6 pp），其餘持平或小贏**。"
    anchor_type: 實驗結果
    comparison_target: 同模型於 309 筆 BFCL v4 子集上的 JSON tool calling 準確率
    figures:
      - file: figures/bitter-lesson-tool-calling/fig2-accuracy-by-generation.png
        article: bitter-lesson-tool-calling
        src: fig2-accuracy-by-generation.png
        caption: "圖 2｜準確率隨模型世代變化：OpenAI 歷經數代才追上並反超，Anthropic 從早期即維持齊平。（來源：原始論文 Figure 2）"
        sha256: c08ed99c96b431301d26fab1e7d81fd138b4cad5a5cf32df180859131bd87d9e
    importance: 3
    status: normal

  - id: c5
    role: evidence
    text: 連鎖呼叫消融（鏈長 2 到 20）在排除 GPT-4.1 的 \n bug 後，其餘 13 個模型呈 6 勝 6 敗 1 平且多數 95% 信賴區間重疊，看不出系統性準確率優勢；論文摘要宣稱鏈長大於等於 12 達 18.8% 差距，正文卻找不到按鏈長分組的支撐數據
    source_quotes:
      - "排除 GPT-4.1 的 `\\n` bug 異常值（40.4%）後，其餘 13 個模型是 **6 勝 6 敗 1 平**，且多數 95% CI 互相重疊，完全看不出哪種範式在連鎖呼叫上有系統性準確率優勢。"
      - "論文摘要與 Introduction 宣稱「PTC 在連鎖呼叫上的優勢隨鏈長增加擴大，鏈長 \\(\\ge 12\\) 時達到 18.8% 的絕對差距」，但全文找不到任何按鏈長分組的表格或圖表去支撐這個數字；§4.2 只呈現把鏈長 2 到 20 混在一起的聚合表。"
    anchor_type: 部落格考證
    comparison_target: JSON tool calling 與 PTC 在連鎖呼叫消融中的準確率
    importance: 3
    status: normal

  - id: c6
    role: evidence
    text: 在連鎖呼叫的延遲表現上，14 個模型中有 13 個使用 PTC 的完成時間約為 JSON baseline 的一半；唯一例外是 GPT-5，其 PTC 延遲反而是 baseline 的 2.8 倍
    source_quotes:
      - "14 個模型中有 13 個在 PTC 下完成時間約為 JSON baseline 的一半（省掉逐輪等回傳的網路與推論往返）；唯一例外是 GPT-5，其 PTC 延遲反而是 baseline 的 2.8 倍，論文歸因於其 reasoning 輸出大幅拉長、吃掉了省下的回合數。"
    anchor_type: 實驗結果
    comparison_target: 同模型使用 JSON tool calling baseline 的完成時間
    importance: 4
    status: normal

  - id: c7
    role: evidence
    text: 在 Claude Sonnet 5 的高扇出極端探測中，JSON tool calling 的 enumeration accuracy 在 N 小於等於 70 維持 100%，N 等於 72 驟降至 75%，N 等於 100 直接歸零；同條件下 PTC 維持 100%
    source_quotes:
      - "作者只對 **Claude Sonnet 5 一個模型**，把扇出數推高到 \\(N = 60, 70, 72, 75, 100\\)"
      - "**JSON tool calling**：enumeration accuracy 在 \\(N \\le 70\\) 維持 100%，到 \\(N = 72\\) 驟降至 75%，\\(N = 100\\) 直接歸零——這是**結構性斷崖**，而非平滑衰退。"
      - "**PTC**：在 \\(N = 72\\) 與 \\(N = 100\\) 依然維持 100%"
    anchor_type: 實驗結果
    comparison_target: 相同高扇出任務下 JSON tool calling 與 PTC 的 enumeration accuracy
    qualifiers:
      - text: 僅在 Claude Sonnet 5 單一模型上量測，論文亦註記 GPT-5.6-Sol 在 N=100 並未崩潰，不可直接推廣為所有模型通則
        source_quote: "它只在 Sonnet 5 單一模型上量到**（論文自己也註記 GPT-5.6-Sol 在 \\(N=100\\) 並未崩潰），因此只能算「已觀察到的結構性風險」，不能外推成所有模型通則。"
    importance: 2
    status: normal

  - id: c8
    role: evidence
    text: 高扇出情境的 Token 成本損益平衡點約在並行呼叫數 N 為 26：低於 26 次時 PTC 因 system prompt 需夾帶完整 stub 原始碼而較貴，超過 26 次後 JSON 總 token 消耗反超（N 等於 48 時 JSON 5,097 tokens 對 PTC 3,535 tokens）
    source_quotes:
      - "另一個實用的工程數字是 **Token 成本損益平衡點 \\(N \\approx 26\\)**：當 \\(N < 26\\)，PTC 因為 System prompt 必須夾帶整份 Python stub 原始碼（固定開銷），反而較貴；當 \\(N > 26\\)，JSON 的總 token 消耗反超（例如 \\(N=30\\) 時 JSON 3,559 vs. PTC 3,380 tokens；\\(N=48\\) 時 JSON 5,097 vs. PTC 3,535 tokens）。"
    anchor_type: 實驗結果
    comparison_target: 同並行呼叫數下 JSON tool calling 與 PTC 的總 token 消耗量
    importance: 3
    status: normal

  - id: c9
    role: evaluation
    text: 上下文汙染消融（128 個工具的 Flood 情境）中，PTC 平均反升 5.5 個百分點主要由受 \n bug 影響的 GPT-5.4-mini、GPT-4o、GPT-4.1 拉動；而 Arg 對照組在零雜訊的 Filtered 條件就已落後 JSON 約 30 個百分點且未交代實作細節
    source_quotes:
      - "在 128 個工具（含大量無關誘餌）的 Flood 情境下，JSON 平均小跌 2.3 pp，論文自創的第三對照組 **Arg（filesystem-discovery）** 暴跌 32.0 pp，而 PTC 平均竟然反升 +5.5 pp。"
      - "在零雜訊的 Filtered 條件下，Arg 就已經落後 JSON 約 30 個百分點，而且全文沒交代 Arg 的具體實作細節"
      - "漲幅最大的三個模型恰好是 **GPT-5.4-mini（+35.5）、GPT-4o（+22.6）、GPT-4.1（+12.9）**——正是受 `\\n` 逃逸 bug 影響的那三顆。"
    anchor_type: 部落格考證
    comparison_target: Filtered（僅相關工具）與 Flood（128 工具）情境下的準確率變化
    importance: 4
    status: normal

  - id: c10
    role: mechanism
    text: 一次性 commit 的 PTC 強迫模型在看到真實執行結果前就把邏輯寫死成 if/else 與布林門檻，在封閉確定性任務是優勢，在需依真實中繼結果做模糊權衡的開放任務反而容易過度武斷
    source_quotes:
      - "像本文這種一次性 commit 的 PTC，強迫模型在看到真實結果之前，就把所有邏輯寫死成 `if/else` 與布林門檻。對於封閉、決定性的任務這是優勢；但遇到需要依真實回傳值做模糊權衡的開放任務，自然語言的多輪判斷反而更安全"
    anchor_type: 部落格判斷
    importance: 2
    status: normal

  - id: c11
    role: qualifier
    text: 工具介面選型可依任務性質區分：封閉確定性任務與高扇出獨立批次查詢適合 PTC；開放式、需權衡模糊標準並依真實中繼結果調整策略的任務適合 JSON tool calling 或允許多輪反思的 PTC
    source_quotes:
      - "封閉式、明確對錯（數學、資料轉換、確定性 API 串接） | PTC（可一次性 commit） | 不需中途反思，程式碼的決定性是優勢"
      - "開放式、需權衡模糊標準、依賴真實中繼結果調整策略 | JSON tool calling 或多輪 PTC | 需在步驟間插入自然語言判斷，避免武斷二元化"
      - "高扇出、大量獨立且確定性的查詢或批次呼叫 | PTC | 迴圈不受單次回應長度上限限制（目前為單一模型證據）"
    anchor_type: 部落格判斷
    importance: 2
    status: normal
```
