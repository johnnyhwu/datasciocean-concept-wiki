---
id: six-field-handoff-note
title: "壓縮對話時別叫模型「摘要」，改寫一張六欄交接單，尤其要留下死路"
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
  - article: no-need-long-context
    article_title: "你真的需要超長 Context 嗎？NVIDIA 論文拆解交接單壓縮與「省 4–8 倍」帳單真相"
    url: https://datasciocean.com/paper-intro/no-need-long-context/
    sections:
      - "Context Compaction 是什麼？三種歷史管理機制對比"
      - "交接單怎麼寫才不會漏掉關鍵資訊？"
      - "論文沒回答的限制與工程落地建議"
    first_appearance: true
parent: null
related:
  - short-window-accuracy-two-conditions
  - long-docs-selective-reading
  - compaction-savings-assumed-discount
  - handoff-readiness-signals-external-judge
  - subagent-boundary-lossy-handoff
  - discard-history-relevance-at-the-time
  - context-chunk-keep-offload-compress-delete
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: "壓縮 Agent 對話時，好的交接單要寫成給下一班的工作簡報，而不是按時間記的流水帳摘要；舊對話是真的直接丟掉，漏寫的線索就回不來了"
    source_quotes:
      - "好的交接單必須寫成給下一班的工作簡報，而不是按時間記的流水帳摘要。"
      - "交接完成後，舊對話是真的直接丟掉，模型無法回頭翻查。交接單漏寫的線索就永遠蒸發。"
    anchor_type: 部落格判斷
    qualifiers:
      - text: "論文沒有給出六欄格式與其他做法的對照分數"
        source_quote: "Appendix A 提到作者比較過「摘要」、「刪訊息」等做法後才選定六欄格式，卻沒給出對照分數，目前只能相信作者的工程直覺。"
    importance: 1
    status: normal

  - id: c2
    role: context
    text: "場景是 Agent 的對話快滿時要做壓縮（compaction）：讓模型寫下交接狀態、丟棄舊歷史，再開啟新對話；新對話拿到的是原始任務加上交接單。這套六欄寫法出自 NVIDIA 論文《You don't need long context》"
    source_quotes:
      - "Context compaction 是讓模型在對話快滿時寫下交接狀態、丟棄舊歷史並開啟新對話的機制。"
      - "下一班同事只拿「原始工單＋交接單」接著做"
    anchor_type: 背景說明
    importance: 2
    status: normal

  - id: c3
    role: mechanism
    text: "論文在各任務類型共用同一套六欄壓縮提示詞：目標、已確認事實、已做修改、驗證紀錄、死路、剩餘計畫"
    source_quotes:
      - "論文在所有任務類型共用一套六欄壓縮提示詞——目標、已確認事實、已做修改、驗證紀錄、死路與剩餘計畫"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c4
    role: mechanism
    text: "一般摘要的毛病是平均分配篇幅，又容易被重複出現的片段帶偏：Agent 反覆跑了五次測試，摘要就會花掉一半字數重述測試過程，把真正關鍵的下一步與避坑資訊埋掉"
    source_quotes:
      - "一般摘要會平均分配篇幅，且很容易被重複出現的片段帶偏：如果 agent 反覆跑了五次測試，摘要就會花掉一半字數重述測試過程，反而把真正關鍵的下一步與避坑資訊埋掉。"
    anchor_type: 原作者解讀
    importance: 2
    status: normal

  - id: c5
    role: mechanism
    text: "最容易被忽略、卻最救命的是「死路」欄：記下試過但失敗、不要重複嘗試的做法；少了它，下一班極可能再走進同一條死胡同"
    source_quotes:
      - "六欄裡最容易被忽略、卻最救命的是**第 5 欄「死路」**。舊對話一丟，模型如果不記得「上次裝 `dateutil` 失敗過」，下一班極大機率會再走進同一條死胡同。"
      - "試過但失敗、絕對不要重複嘗試的做法"
    anchor_type: 部落格判斷
    importance: 2
    status: normal

  - id: c6
    role: mechanism
    text: "存指標，不存內容：工具輸出被截斷時，不要硬抄殘缺的文字，而是記下用哪條指令可以把那段資料再撈回來"
    source_quotes:
      - "另一條關鍵規則是**存指標不存內容**：當工具輸出被截斷時，不要硬抄殘缺文字，而是記下「用哪條指令可以把那段資料再撈回來」。"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c7
    role: mechanism
    text: "「已確認事實」欄要寫精確的路徑、指令、觀察值與錯誤，並且把「已觀察」與「未驗證猜測」分開寫"
    source_quotes:
      - "精確路徑、指令、觀察值與錯誤；「已觀察」與「未驗證猜測」必須分開寫"
    anchor_type: 設計參數
    importance: 3
    status: normal

  - id: c8
    role: mechanism
    text: "「剩餘計畫」欄不是籠統的待辦：要依序排列，並寫出下一個具體指令與完成條件"
    source_quotes:
      - "依序排列的待辦、下一個具體指令與完成條件"
    anchor_type: 設計參數
    importance: 3
    status: normal

  - id: c9
    role: anchor
    text: "以修正 parse_date() 時區崩潰的假想情境為例，死路欄寫的是「改用 dateutil 行不通，執行環境禁止安裝外部套件」，剩餘計畫欄寫的是「下一步修時區比較；完成條件為 test_dates 全過且重現腳本通過」"
    source_quotes:
      - "下表以修正 `parse_date()` 時區崩潰的假想情境，示範每個欄位該放什麼"
      - "改用 `dateutil` 行不通，執行環境禁止安裝外部套件"
      - "下一步修時區比較；完成條件為 `test_dates` 全過且重現腳本通過"
    anchor_type: 部落格舉例
    importance: 3
    status: normal

  - id: c10
    role: evaluation
    text: "論文提過把完整歷史存成檔案備查的想法，但實驗沒有實作；這個保險能不能補救多跳證據的遺失，目前沒有答案"
    source_quotes:
      - "雖然論文 3.1 節提到可以把完整歷史存成檔案備查，但整篇論文的實驗並沒有實作這個保險機制。"
      - "交接後若把完整歷史落盤成檔案供必要時翻查，能否補救 FRAMES 這類多跳證據遺失？論文提了這個想法，但沒做實驗。"
    anchor_type: 部落格判斷
    importance: 3
    status: normal

  - id: c11
    role: evaluation
    text: "blog 給工程團隊的建議是，把壓縮提示詞從「請摘要」改成這六個欄位，尤其務必保留死路與重撈指令"
    source_quotes:
      - "把「壓縮提示詞」從「請摘要」改成「目標／已確認事實／已做修改／驗證紀錄／死路／剩餘計畫」，尤其務必保留**死路**與**重撈指令**。"
    anchor_type: 部落格判斷
    importance: 3
    status: normal
```

## 名詞補充（通用知識，非 blog 內容）

- 多跳證據：要串起好幾份資料才能得到答案的線索
- dateutil：Python 的日期處理套件
