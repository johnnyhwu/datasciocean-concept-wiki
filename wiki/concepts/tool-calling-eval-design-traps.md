---
id: tool-calling-eval-design-traps
title: Agent 工具呼叫評測的四個陷阱：格式非解題、Echo-Return 心算、Stop Middleware 控資源與拆分合規指標
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
  - article: bitter-lesson-tool-calling
    article_title: "JSON Tool Calling vs. 程式碼呼叫工具：一篇評測論文教我們的，是怎麼測而不是誰贏"
    url: https://datasciocean.com/paper-intro/bitter-lesson-tool-calling/
    sections:
      - 讀懂數據前必知的三件事
      - 真正值得帶走的六個觀念
      - A. Benchmark 測的是「格式對不對」，不是「任務做完了沒」
      - B. Echo-Return Stub 讓連鎖呼叫其實在考「模型心算」
      - C. Stop Middleware：比較兩個系統前，先鎖死隱性資源
      - D. Enumeration Accuracy vs. Aggregation Accuracy
      - F. 讀 Benchmark 論文的三個防雷習慣
    first_appearance: true
parent: null
related:
  - ptc-vs-json-tool-calling-audit
  - baseline-who-built-it
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 設計或審計 Agent 工具呼叫評測時，必須分清格式比對與真實解題、避開 echo-return 造成的假連鎖、用資源鎖定控制混淆變因，並將行為合規與結果正確拆成兩個指標
    source_quotes:
      - "但它的實驗設計與失誤留下的 **6 個評測與架構觀念**，完全獨立於這篇論文的可信度，非常值得帶回自家系統"
    anchor_type: 部落格判斷
    importance: 1
    status: normal

  - id: c2
    role: context
    text: BFCL 這類 function-calling benchmark 的 ground truth 是靜態的函式名稱與參數配對，評分靠字串或結構比對，量測的是呼叫格式正確性而非工具真正執行後的端到端解題能力
    source_quotes:
      - "BFCL 這類基準的 ground truth 是預先定義好的「函式名稱＋參數」配對，評分靠字串或結構比對，**完全不驗證工具真的執行後算出什麼**。"
      - "這能讓基準便宜、可重現，但也意味著所有 BFCL 分數量的都是「呼叫格式正確性」，不是端到端解題能力。"
    anchor_type: 背景說明
    importance: 2
    status: normal

  - id: c3
    role: mechanism
    text: Echo-return stub 不做真實運算，把傳入參數原封不動包回；在後一步需要前一步結果的連鎖呼叫測試中，模型被迫自行心算中繼值再填入下個函式，使多跳串接評測悄悄變質成心算與簽名填充測試
    source_quotes:
      - "論文用的工具 stub 不做真正運算，只把傳進來的參數原封不動包回來"
      - "在「用 `f1` 結果當 `f2` 參數」的連鎖任務裡，既然 `f1` 沒算給它，模型唯一能過關的方式就是靠自己心算中繼值再填入 `f2`。這讓「多跳工具串接」測試悄悄變質成「模型數學＋簽名填充」測試。"
    anchor_type: 部落格判斷
    qualifiers:
      - text: 論文未用單一句話明寫 JSON baseline 的中間回傳值是否同樣為 echo-return，但 Figure 1 圖說與 Appendix C 的跨範式共用工具描述均指向同一套 stub
        source_quote: "論文對 JSON baseline 的中間回傳值是否同樣為 echo-return 並未用一句話寫死，但 Figure 1 圖說與 Appendix C 的跨範式共用工具描述均強烈指向兩邊共用同一套 stub。"
    importance: 2
    status: normal

  - id: c4
    role: mechanism
    text: 比較兩種工具呼叫範式時，stop middleware 攔截 PTC 執行完腳本後的下一次 LLM 呼叫，避免 PTC 獲得看到真實 stdout 後多一次自我修正的免費機會，讓準確率差距可乾淨歸因於介面本身
    source_quotes:
      - "如果不加 **stop middleware**，讓 agent loop 在 subprocess 跑完後再問模型一次，PTC 就會多賺一次「看到真實 stdout 後自我修正」的免費機會，準確率提升就無法歸因於介面本身。"
    anchor_type: 部落格判斷
    importance: 2
    status: normal

  - id: c5
    role: evaluation
    text: 比較任何兩個 Agent 架構前，應先對齊推論次數、時間、token 與修正機會等隱性資源，否則勝出的可能只是消耗較多資源的一方而非架構本身較優
    source_quotes:
      - "比較任何兩個 Agent 架構時，都要先確認推論次數、時間、token 與修正機會是否已對齊——否則贏的往往只是「多花資源的那一邊」。"
    anchor_type: 部落格判斷
    importance: 3
    status: normal

  - id: c6
    role: mechanism
    text: 在高扇出查詢任務中，部分模型會跳過工具呼叫直接靠參數記憶回答；只看最終答案對不對（aggregation accuracy）會讓違規行為拿滿分，必須改用或拆出 enumeration accuracy 檢驗是否真的發出全部工具呼叫
    source_quotes:
      - "在高扇出任務（「從 \\(N\\) 筆資料裡找出符合條件的 3 筆」）中，部分模型會偷懶跳過呼叫工具，直接用參數記憶吐出答案。如果只看最終答案對不對（aggregation accuracy），這種違規行為會拿滿分。"
      - "論文改採 **enumeration accuracy**（是否真的發出全部 \\(N\\) 次工具呼叫）作為主指標——這是極好的設計：凡是模型能靠記憶繞過工具的場景，必須把「行為合規」與「結果正確」拆成兩個指標。"
    anchor_type: 部落格判斷
    numeric_kind: non_comparative
    numeric_reason: 示範題
    importance: 2
    status: normal

  - id: c7
    role: evaluation
    text: 小樣本消融實驗（31 到 52 筆）的 95% Wilson 信賴區間半寬可達 16.6 個百分點，個別模型的小幅差距往往落在誤差範圍內
    source_quotes:
      - "**95% Wilson 信賴區間（Wilson CI）**：在小樣本或接近 0%／100% 時比常態近似更準的比例信賴區間。這篇的三個消融實驗各自只有 31 到 52 筆樣本，半寬可高達 ±16.6%，單一模型的些微小幅勝負其實都在誤差範圍內。"
    anchor_type: 背景說明
    comparison_target: 小樣本消融中個別模型準確率估計值的 95% Wilson 信賴區間半寬
    importance: 4
    status: normal

  - id: c8
    role: evaluation
    text: 讀 benchmark 論文的第一個習慣是先拆解聚合平均數再相信頭條結論，確認整體差距不是由少數共享同一個軟體 bug 的異常值模型所拉動
    source_quotes:
      - "**先拆解聚合數字，再相信 Headline**：看到「11/14 模型打平或超車」先問變異從哪裡來，別讓 3 個共吃同一個軟體 bug 的異常值左右判讀。"
    anchor_type: 部落格判斷
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 3
    status: normal

  - id: c9
    role: evaluation
    text: 讀 benchmark 論文的第二個習慣是區分世代效應與廠牌效應：若差距隨發布時間軸收斂，背後往往指向訓練資料演進或特定編碼 bug，而不是該廠牌天生不適合某種架構
    source_quotes:
      - "**區分「世代效應」與「廠牌效應」**：若差距沿著發布時間軸收斂（如圖 2 的 OpenAI 曲線），背後多半是訓練資料演進或特定編碼 bug，而不是某廠牌天生不適合某架構。"
    anchor_type: 部落格判斷
    importance: 3
    status: normal

  - id: c10
    role: evaluation
    text: 讀 benchmark 論文的第三個習慣是將結構性斷崖視為預設風險去掃描門檻，不要假設效能會隨並行度或輸出長度平滑衰退
    source_quotes:
      - "**把「結構性斷崖」當作預設風險去測**：像 \\(N=70 \\to 72\\) 突然崩盤的斷崖，往往代表系統撞上某個硬上限（回應長度或長列表注意力）。上線任何高並行 Agent 前，主動掃出自己的斷崖門檻，不要假設效能會平滑衰退。"
    anchor_type: 部落格判斷
    numeric_kind: non_comparative
    numeric_reason: 規格上限
    importance: 3
    status: normal
```
