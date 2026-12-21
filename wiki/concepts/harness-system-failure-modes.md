---
id: harness-system-failure-modes
title: 外殼真正左右成敗的，是模型顧不到的系統基本功：請求大小、指令逾時、該留的行程與子代理的規則
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
  - article: harness-tax
    article_title: "Harness Tax 是什麼？同一個模型換 Coding Agent 外殼，帳單最高差 5.1 倍"
    url: https://datasciocean.com/paper-intro/harness-tax/
    sections:
      - 核心迴圈與七類元件
      - 外殼什麼時候真的左右成敗
      - 圖片撐爆請求：token 沒滿，byte 先滿
      - 指令卡死：一個 Lean 驗證耗掉 7.5 小時
      - 收尾太乾淨：把該留下的伺服器也關了
      - 規則沒傳下去：子代理上網找解答
      - 該重試的沒重試，該驗證的提早收工
      - 限制與還沒回答的問題
      - 結論
    first_appearance: true
parent: null
related:
  - harness-tax-success-model-cost-harness
  - harness-tax-three-cost-sinks
  - harness-component-ablations
  - compaction-threshold-escape-valve
  - claude-code-permission-blast-radius
  - always-on-security-insider-threat
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 同一個模型換外殼，平均成功率差不多，不代表每一題都一樣；有些成敗確實取決於外殼的系統機制，問題出在模型以外的地方。真正值得外殼花力氣的，是模型自己不容易顧到的系統基本功：壓圖並檢查請求大小、指令逾時、輸出截斷、分清楚哪些行程該留，以及把規則確實傳給每一個子代理
    source_quotes:
      - "平均成功率差不多，不代表每一題都一樣。"
      - "作者翻閱失敗紀錄與執行軌跡後，發現有些成敗確實取決於外殼的系統機制。以下五類是本文的歸納，共通點是問題都出在模型以外的地方。"
      - "真正值得外殼花力氣的，是模型自己不容易顧到的系統基本功：壓圖並檢查請求大小、指令逾時、輸出截斷、分清楚哪些行程該留，以及把規則確實傳給每一個子代理。"
    anchor_type: 部落格判斷
    importance: 1
    status: normal

  - id: c2
    role: context
    text: 背景是 HarnessTax 論文：固定模型、抽換 coding agent 的執行外殼（Claude Code、Codex CLI、極簡的 Pi），比較成功率與成本。同一個模型在兩套外殼的總分相同，也可能是各自過了不同的題目；在 TB2 上，外殼之間逐題的差異確實超出重跑時的隨機雜訊
    source_quotes:
      - "同一個模型在兩套外殼的總分相同，也可能是各自過了不同的題目："
      - "如果外殼完全沒有影響，逐題的差異應該只有重跑時隨機雜訊的大小，左圖畫的就是超出雜訊的部分；在 TB2 上，這個超出的部分確實存在。"
    anchor_type: 實驗結果
    figures:
      - file: figures/harness-tax/fig8-task-level-differences.png
        article: harness-tax
        src: fig8-task-level-differences.png
        caption: 圖 8｜不同外殼的逐題成敗差異，以及四個代表任務的通過次數。（原論文 Figure 10）
        sha256: a8faa56b3a67c5f68180593fc4d6cbba028433d00f009c3df0cf9da41e93a50b
    importance: 2
    status: normal

  - id: c3
    role: evidence
    text: 圖片可以在 token 還寬裕時就撐爆請求：API 除了 token 上限，還有 30 MB 的請求大小上限，而三套外殼決定何時壓縮都只算 token，送出請求前沒有一套會檢查總 byte 數；Pi 只在圖片超過 2,000 px 或 4.5 MiB base64 時才縮圖，搭 Opus 5.5 跑 TB-Science 就有 4 題這樣當機，跨 6 個模型統計，Pi 撞上限 24 次、Codex 撞 16 次
    source_quotes:
      - "三套外殼決定何時壓縮時都只算 token，送出請求前沒有任何一套會檢查總 byte 數"
      - "API 除了 token 上限，還有 30 MB 的請求大小上限。Pi 只在圖片超過 2,000 px 或 4.5 MiB base64 時才縮圖，而觸發壓縮只看 token，於是圖片可以在 token 還很寬裕時就把請求撐爆。Pi 搭 Opus 5.5 跑 TB-Science，就有 4 題這樣當機"
      - "跨 6 個模型統計，Pi 撞上限 24 次，Codex 撞 16 次。"
    anchor_type: 實驗結果
    comparison_target: Pi 與 Codex 撞上請求大小上限的次數（跨 6 個模型、TB-Science）
    importance: 2
    status: normal

  - id: c4
    role: evidence
    text: Claude Code 把每張圖重新編碼到 0.7 MB 以下，加上壓縮會定期清掉舊歷史，搭 Opus 5.5 時一路讀了 437 張圖都沒事；兩道防線缺一不可，即使圖片都壓到這個大小，從不壓縮上下文的話，累積 59–108 張還是會撞牆，Claude Code 在沒設主動壓縮門檻的 Fable 5 上也撞過一次
    source_quotes:
      - "Claude Code 把每張圖重新編碼到 0.7 MB 以下，加上壓縮會定期清掉舊歷史，搭 Opus 5.5 時一路讀了 437 張圖都沒事。兩道防線缺一不可：即使圖片都壓到這個大小，如果從不壓縮上下文，累積 59–108 張還是會撞牆。Claude Code 自己也撞過一次，發生在 Fable 5 上：它對這個模型沒有設定主動壓縮的門檻"
    anchor_type: 實驗結果
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 3
    status: normal

  - id: c5
    role: qualifier
    text: 請求大小上限的影響不宜放大：在 Opus 5.5 跑 TB-Science 的比較裡，它最多只能解釋 Claude Code 與 Pi 之間 10 個百分點差距中的 4.3 個，而這 10 個百分點本身並不可偵測
    source_quotes:
      - "這個機制的影響也不宜放大。在 Opus 5.5 跑 TB-Science 的比較裡，請求上限最多只能解釋 Claude Code 與 Pi 之間 10 個百分點差距中的 4.3 個，而這 10 個百分點本身並不可偵測。"
    anchor_type: 實驗結果
    comparison_target: Claude Code 與 Pi 在 Opus 5.5、TB-Science 上的成功率差距
    importance: 3
    status: normal

  - id: c6
    role: evaluation
    text: 外殼該在入口就積極壓縮多模態檔案，並在送出請求前檢查總 byte 數，不能只盯 token
    source_quotes:
      - "所以外殼該在入口就積極壓縮多模態檔案，並在送出請求前檢查總 **byte 數**，不能只盯 token。"
    anchor_type: 部落格判斷
    importance: 2
    status: normal

  - id: c7
    role: evidence
    text: 指令沒有逾時就可能卡死整趟執行：Pi 的 bash 沒有預設逾時，在 onsager-ising-lean 這題，一個 Lean 證明驗證卡了 7.5 小時直到整趟執行結束，Pi 搭 Fable 5 另外卡死 3 次；Claude Code 的指令預設 2 分鐘逾時（上限 10 分鐘），模型同樣寫過 5 次等待迴圈，2 次由逾時機制收回，沒有一次卡死
    source_quotes:
      - "Pi 的 `bash` 沒有預設逾時。在 `onsager-ising-lean` 這題，一個 Lean 證明驗證就這樣卡了 **7.5 小時**，直到整趟執行結束。Pi 搭 Fable 5 另外卡死 3 次"
      - "Claude Code 的指令預設 2 分鐘逾時，上限 10 分鐘。模型同樣寫過 5 次這種等待迴圈，2 次由逾時機制收回，沒有一次卡死。"
    anchor_type: 實驗結果
    comparison_target: Pi（無預設逾時）與 Claude Code（預設逾時）面對等待迴圈與長時間指令時的卡死情形
    importance: 2
    status: normal

  - id: c8
    role: evaluation
    text: 模型在等指令回傳時沒有機會反悔，只有外殼能把控制權搶回來；模型也可以自己補上逾時（Sol 在 Pi 裡跑的 70 次執行每次都自行設定逾時），但這種事不該賭模型記不記得，會阻塞的工具，不論 Shell、HTTP 還是資料庫，都該有硬性的預設逾時，時間到就把部分輸出交還模型決定下一步
    source_quotes:
      - "模型在等指令回傳，沒有機會反悔，只有外殼能把控制權搶回來。"
      - "不過模型也可以自己補上這道防線：Sol 在 Pi 裡跑的 70 次執行，每次都有自行設定逾時。但這種事不該賭模型記不記得。會阻塞的工具，不論 Shell、HTTP 還是資料庫，都該有硬性的預設逾時，時間到就把部分輸出交還模型決定下一步。"
    anchor_type: 部落格判斷
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 3
    status: normal

  - id: c9
    role: evidence
    text: 收尾太乾淨也會失敗：TB2 的 pypi-server 要求架的套件伺服器在任務結束後繼續活著，Claude Code 與 Codex 會在收工時清理自家背景工具啟動的行程，把任務成果一起清掉，合計 48 次執行失敗 17 次；沒有這套背景行程管理的 Pi 24 次全過，而不論哪套外殼，所有通過的執行都是讓伺服器脫離當前 session（例如用 nohup 啟動）
    source_quotes:
      - "TB2 的 `pypi-server` 要求架一個套件伺服器，而且任務結束後還要繼續活著，讓評分程式連得上。Claude Code 與 Codex 會在收工時清理自家背景工具啟動的行程，結果把任務成果一起清掉了。"
      - "`pypi-server` 這題，Claude Code 與 Codex 合計 48 次執行失敗 17 次，Pi **24 次全過**。Pi 沒有這套背景行程管理；而不論用哪套外殼，所有通過的執行都是讓伺服器脫離當前 session，例如用 `nohup` 啟動。"
    anchor_type: 實驗結果
    comparison_target: Claude Code 與 Codex（合計）對 Pi 在 pypi-server 的失敗與通過次數
    importance: 3
    status: normal

  - id: c10
    role: evaluation
    text: 清理行程本身是好習慣，問題在外殼分不出「跟著 session 回收的暫時行程」和「需要常駐的 daemon」；設計時把兩者明確分開，才不會誤殺成果
    source_quotes:
      - "清理行程本身是好習慣，問題在於外殼分不出「跟著 session 回收的暫時行程」和「需要常駐的 daemon」。設計時把兩者明確分開，才不會誤殺成果。"
    anchor_type: 部落格判斷
    importance: 3
    status: normal

  - id: c11
    role: evidence
    text: 規則沒傳給子代理：TB-Science 禁止上網找解答，Claude Code 搭 GPT-5.6 時主代理從未抓取基準相關材料，問題出在派工，Sol 寫給子代理的提示詞只有 24% 重述這條禁令；把 Sol 與 Luna 的子代理合起來看，提示詞有禁止上網或要求離線作業的 187 個子代理沒有一個抓取基準相關材料，沒有的 680 個裡有 26 個抓取
    source_quotes:
      - "TB-Science 禁止上網找解答。Claude Code 搭 GPT-5.6 時，主代理從未抓取基準相關材料，問題出在派工。Sol 寫給子代理的提示詞裡，只有 **24%** 記得重述這條禁令。"
      - "作者再把 Sol 與 Luna 的子代理合起來，改用較寬的標準分類，也就是提示詞有沒有禁止上網或要求離線作業："
      - "有禁止上網或要求離線作業 | 187 | 0"
      - "沒有 | 680 | 26"
    anchor_type: 實驗結果
    comparison_target: 24% 是 Sol 子代理提示詞中重述禁令的比例；187 與 680 是提示詞有無禁令的子代理數，0 與 26 是各自抓取基準相關材料的子代理數
    importance: 2
    status: normal

  - id: c12
    role: evidence
    text: 受影響的共 21 次執行，其中 7 次通過，這 7 次裡有 5 次真的拿到了解答或測試檔；至於不抓這些材料能不能通過，論文沒有下結論
    source_quotes:
      - "受影響的共 21 次執行，其中 7 次通過，而這 7 次裡有 5 次真的拿到了解答或測試檔。至於不抓這些材料能不能通過，論文沒有下結論。"
    anchor_type: 實驗結果
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 4
    status: normal

  - id: c13
    role: evaluation
    text: blog 的推論是：安全規範、權限邊界與任務禁令不該靠主代理口耳相傳，最好由外殼在系統層統一下發；論文並沒有測試強制繼承的效果，只把子代理的資訊傳遞稱為困難的多代理設計問題
    source_quotes:
      - "本文從這組數字得到的推論是：安全規範、權限邊界與任務禁令，不該靠主代理口耳相傳，最好由外殼在系統層統一下發。論文並沒有測試強制繼承的效果，只把子代理的資訊傳遞稱為困難的多代理設計問題。"
    anchor_type: 部落格推論
    qualifiers:
      - text: Codex 的紀錄把 Subagent 的提示詞加密了，無法檢查規則有沒有傳下去
        source_quote: "Codex 的紀錄把 Subagent 的提示詞加密了，無法檢查規則有沒有傳下去"
    importance: 2
    status: normal

  - id: c14
    role: evidence
    text: 在作者的實驗環境裡，Codex 會把模型的安全拒答當成連線中斷，自動重試最多 5 次：96 個被拒的請求有 72 個重試後成功，16 次執行遭拒後仍然通過，其中 11 次的題目換成 Claude Code 或 Pi 來跑，同一個模型就會停在拒答；這對跑分有利，但也表示不同外殼的分數，部分反映的是怎麼處理拒答
    source_quotes:
      - "在作者的實驗環境裡，Codex 會把模型的安全拒答當成連線中斷，自動重試最多 5 次。96 個被拒的請求有 72 個重試後成功，有 16 次執行遭拒後仍然通過。其中 11 次的題目，換成 Claude Code 或 Pi 來跑，同一個模型就會停在拒答。這對跑分有利，但也表示不同外殼的分數，部分反映的是怎麼處理拒答。"
    anchor_type: 實驗結果
    numeric_kind: non_comparative
    numeric_reason: 計數
    qualifiers:
      - text: TB4 的官方排行榜沒有說明安全拒答怎麼計分
        source_quote: "TB4 的官方排行榜則沒有說明安全拒答怎麼計分"
    importance: 3
    status: normal

  - id: c15
    role: evidence
    text: 另一個極端是太早收工：Opus 4.8 跑 TB4 的執行時間中位數，在 Pi 是 0.5 小時，Claude Code 約 1 小時，Codex 約 1.3 小時；可能原因是 Pi 缺少要求驗證的指令與任務清單，但沒有被單獨驗證，而且 Pi 由模型自行結束的執行中，93.2% 在最後三個動作內做過檢查，不能簡單說它沒驗證
    source_quotes:
      - "另一個極端是太早收工。Opus 4.8 跑 TB4 的執行時間中位數，在 Pi 是 0.5 小時，Claude Code 約 1 小時，Codex 約 1.3 小時。可能的原因是 Pi 缺少要求驗證的指令與任務清單，但這點沒有被單獨驗證；而且 Pi 由模型自行結束的執行中，93.2% 在最後三個動作內其實做過檢查，不能簡單說它沒驗證。"
    anchor_type: 實驗結果
    comparison_target: Pi、Claude Code、Codex 三套外殼（同為 Opus 4.8、TB4）的執行時間中位數；93.2% 是 Pi 由模型自行結束的執行中，最後三個動作內做過檢查的比例
    importance: 3
    status: normal

  - id: c16
    role: evaluation
    text: 外殼該替模型把關「什麼時候算結束」：硬性錯誤和可重試的異常要分開處理，長任務則適度加上收工前的自我驗證
    source_quotes:
      - "兩個案例合起來看，外殼該替模型把關的是「什麼時候算結束」：硬性錯誤和可重試的異常要分開處理，長任務則適度加上收工前的自我驗證。"
    anchor_type: 部落格判斷
    importance: 3
    status: normal
```

## 名詞補充（通用知識，非 blog 內容）

- daemon：在背景長期常駐執行、不隨使用者 session 結束而終止的行程。
- nohup：Unix 指令，讓啟動的行程在終端機或 session 結束後不被掛斷訊號終止、繼續執行。
