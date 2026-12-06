---
id: noise-band-floor-lenient-vs-strict
title: 先量評分雜訊再決定什麼算進步：「最高分減 δ」的底線只擋連續小退步，擋不住運氣好的假進步
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
- article: rrsi
  article_title: "會自我進化的 AI Agent，只是在背考題？Google RRSI 的護欄設計"
  url: https://datasciocean.com/paper-intro/rrsi/
  sections:
  - 前言
  - Agent、harness 與「進化」
  - E：雜訊帶 δ 與分數底線
  - 進步落在雜訊帶內的候選（Eq. 17）
  - 概念四：雜訊帶 δ 與分數底線，以及一個更嚴格的版本
  - 概念九：雜訊帶內規則的兩個疑問
  first_appearance: true
parent: null
related:
  - rrsi-proposal-acceptance-guardrails
  - adaptive-data-reuse-winners-curse
  - subagent-fold-eval-gated-migration
status: active
---

## 主張

```yaml
claims:
- id: c1
  role: thesis
  text: 進化前先把沒改過的版本重複評分，量出分數自然晃動的幅度 δ，再決定什麼算進步；RRSI 的分數底線「候選 ≥ 歷史最高分 − δ」只擋連續小退步，運氣好的假進步會通過，要擋假進步得要求「≥ 歷史最高分 + δ」，代價是誤殺運氣差的真進步
  source_quotes:
  - "做法本身很通用：進化前先把沒改過的版本重複評分，量出波動幅度，再決定什麼算進步。"
  - "**它防的其實不是「假進步」。** 論文 Section 3.3 用 noise chasing 來描述 E，但 Eq. 5 只設了下限，擋的是連續小退步。一個靠運氣多量到 0.3 分的候選，不會被它擋住。若要真的擋掉運氣造成的假進步，統計上更合理的是要求 \\( \\hat S(H') \\ge S^{\\star} + \\delta \\)，代價是會誤殺運氣差的真進步。"
  anchor_type: 部落格推論
  numeric_kind: non_comparative
  numeric_reason: 示範題
  importance: 1
  status: normal
- id: c2
  role: context
  text: 情境是 Google 的 RRSI：讓 LLM 反覆改寫 agent 的 harness（模型以外的提示詞、控制流程、工具介面、記憶與 context 管理），每輪在同一批 evolve set（進化用題目集）上評分挑選；E 是其中的分數底線關卡。一個系統重複評分，每次分數都不完全一樣（LLM 每次執行結果不同，每題只跑有限次），分數差距小於 δ 就分不清是真的差異還是雜訊
  source_quotes:
  - "讓一個 LLM 自動修改 agent 的 harness（模型以外的提示詞、控制流程、工具介面、記憶與 context 管理），再用任務分數當回饋反覆迭代"
  - "候選們在同一個 evolve set 上重新評分。"
  - "一個系統重複評分，每次的分數都不會完全一樣（LLM 每次執行結果不同，每題只跑有限次）。把「完全沒改過的版本」重複評分幾次，分數自然晃動的幅度，就是雜訊帶 \\( \\delta \\)。分數的差距如果小於 \\( \\delta \\)，就分不清是真的差異還是雜訊。"
  anchor_type: 背景說明
  importance: 2
  status: normal
- id: c3
  role: mechanism
  text: RRSI 的分數底線：任何候選的分數都不准比「整個進化過程中觀察到的最高分減去 δ」還低；它是接受候選的必要條件，不能被其他項目抵銷（例如省成本）
  source_quotes:
  - "之後任何候選的分數，都不准比「歷史最高分減去 \\( \\delta \\)」還低。"
  - "\\( S^{\\star} \\) 是到目前為止，整個進化過程中觀察到的最高 evolve 分數"
  - "它是接受候選的必要條件，而且不能被其他項目抵銷（論文稱 non-compensatory）。"
  anchor_type: 設計參數
  importance: 2
  status: normal
- id: c4
  role: anchor
  text: 論文唯一實例（Coding R8-B）：把原始任務指令釘進完成關卡，分數 −2.81、成本 −13.6%，coding 的 δ 是 1.7 分，退步超過了，省成本也救不回來
  source_quotes:
  - "表 6 的 Coding R8-B 是唯一實例：把原始任務指令釘進完成關卡，分數 \\( -2.81 \\)、成本 \\( -13.6\\% \\)，coding 的 \\( \\delta \\) 是 1.7 分，退步超過了，省成本也救不回來。"
  anchor_type: 實驗結果
  comparison_target: 歷史最高分減去 δ（coding 的 δ 為 1.7 分）
  importance: 3
  status: normal
  figures:
  - file: figures/rrsi/table6.png
    article: rrsi
    src: table6.png
    caption: 表 6 — 代表性的進化決策。證據顯示一個修改能否被留下，不只看分數，還要看特異性、評估穩定度與推論成本。（來源：原始論文。）
    sha256: 3b1774a852ee4b1f82f3806f3ab12231883f747840a4d14bb81dbc4ff1c6595e
- id: c5
  role: mechanism
  text: 底線綁在歷史最高分、而不是在位版本，是為了防止搜尋連續走下坡：每一步的退步都小到可以當作雜訊，累積起來卻很多；綁在歷史最高分時底線只升不降，整個進化過程最多比最高分低 δ
  source_quotes:
  - "底線綁在歷史最高分，而不是在位 harness，是為了防止搜尋「連續走下坡」：每一步的退步都小到可以當作雜訊，累積起來卻很多。"
  - "綁在歷史最高分，底線只會隨最高分上升，不會下降，所以整個進化過程最多比最高分低 \\( \\delta \\)。"
  anchor_type: 設計參數
  importance: 2
  status: normal
- id: c6
  role: anchor
  text: 自編例子（起點 74.2、δ = 1.7）：底線綁在在位版本時，候選 72.6、71.0、69.4 每步退 1.6 都在 δ 內而連續通過，累計退步 4.8 分；綁在歷史最高分時底線固定在 72.5，第 2 輪的 71.0 就被拒絕
  source_quotes:
  - "自編例子，用 coding 的 \\( H_0 = 74.2 \\)、\\( \\delta = 1.7 \\) 分："
  - "| 第 1 輪，候選 72.6 | 通過。在位變成 72.6，底線降到 70.9 | 通過。底線仍是 72.5 |"
  - "| 第 3 輪，候選 69.4 | 通過。累計已退步 4.8 分 | 不會發生 |"
  - "| 第 2 輪，候選 71.0 | 通過。在位變成 71.0，底線降到 69.3 | 拒絕（71.0 \\( < \\) 72.5） |"
  - "每一步的退步（1.6、1.6、1.6）都在 \\( \\delta \\) 內，但累積起來很多。"
  anchor_type: 部落格舉例
  comparison_target: 起點 74.2 分與歷史最高分底線 72.5（自編例子）
  importance: 3
  status: normal
- id: c7
  role: anchor
  text: 寬鬆版與嚴格版的取捨（自編，歷史最高 78.0、δ = 1.7）：真實水準打平、運氣好量到 79.5 的候選，寬鬆版放行成假進步，嚴格版擋下；真實水準高 1 分、運氣差量到 77.5 的候選，寬鬆版放行但不會刷新最高分，嚴格版誤殺
  source_quotes:
  - "兩種規則的取捨如下（數字自編，設 \\( S^{\\star} = 78.0 \\)、\\( \\delta = 1.7 \\)）"
  - "真實水準與現在打平，但這次運氣好量到 79.5 | 通過。若這輪它最高就會被選中，成為假進步 | 不通過（79.5 \\( < \\) 79.7），假進步被擋下"
  - "真實水準高 1 分（真進步），但這次運氣差量到 77.5 | 通過，但低於 \\( S^{\\star} \\) 所以不會刷新 \\( S^{\\star} \\) | 不通過（77.5 \\( < \\) 79.7），真進步被誤殺"
  anchor_type: 部落格舉例
  comparison_target: 歷史最高分 78.0 ± δ 1.7（自編例子）
  importance: 3
  status: normal
- id: c8
  role: evaluation
  text: 寬鬆版的代價是 false positive（放行雜訊撐出來的假進步），嚴格版的代價是 false negative（擋掉運氣差的真進步）；選哪個看更怕哪種錯：搜尋預算充裕、假進步代價高就選嚴格，預算緊、怕搜尋停滯就選寬鬆
  source_quotes:
  - "寬鬆版的代價是 false positive（放行雜訊撐出來的假進步），嚴格版的代價是 false negative（擋掉運氣差的真進步）。"
  - "選哪個，看你更怕哪種錯：搜尋預算充裕、假進步代價高，就選嚴格。預算緊、怕搜尋停滯，就選寬鬆。"
  anchor_type: 部落格判斷
  importance: 2
  status: normal
- id: c9
  role: evaluation
  text: 論文只做了寬鬆版，也沒有為這個選擇辯護；blog 猜測論文可能怕門檻設太嚴，20 輪下來幾乎沒有候選能通過、搜尋卡住，但這只是猜測
  source_quotes:
  - "兩者解決的是不同的問題：寬鬆版防連續小退步，嚴格版防假進步，論文只做了前者。我的推論是論文可能怕門檻設太嚴，20 輪下來幾乎沒有候選能通過，搜尋會卡住，但這只是猜測，論文沒有為這個選擇辯護。"
  anchor_type: 部落格推論
  numeric_kind: non_comparative
  numeric_reason: 計數
  importance: 4
  status: normal
- id: c10
  role: anchor
  text: RRSI 三個領域的 δ：coding 0.017（1.7 分，相當於 178 次試驗中的 3 個 pass）、agentic workspace 0.004（約 14,100 個評分項目中的 60 個）、engineering design 0.020（244 次試驗中的 5 個 pass）
  source_quotes:
  - "coding | 0.017（1.7 分） | 3 個 pass，總共 89 題 × \\( k = 2 \\) = 178 次試驗"
  - "agentic workspace | 0.004（0.4 分） | 60 個評分項目，總共約 14,100 個"
  - "engineering design | 0.020（2.0 分） | 5 個 pass，總共 61 題 × \\( k = 4 \\) = 244 次試驗"
  anchor_type: 設計參數
  comparison_target: 沒改過的原始 harness 重複評分時的自然波動
  qualifiers:
  - text: 論文沒說進化前重複評估幾次，也沒說用什麼統計量當 δ（標準差、全距還是某個分位數）
    source_quote: "論文沒說進化前重複評估幾次，也沒說用什麼統計量當 \\( \\delta \\)（標準差、全距還是某個分位數）。"
  importance: 3
  status: normal
- id: c11
  role: evaluation
  text: 兩個要記得的限制：δ 只在原始版本上量過一次，進化後的版本步數更多，雜訊未必一樣；歷史最高分記的是被選中候選的實測分數，可能被運氣墊高（贏家詛咒），之後的底線也跟著偏高，實力相同的候選可能被誤擋
  source_quotes:
  - "另外兩個要記得的限制：\\( \\delta \\) 是在原始版本上量的，進化後的版本雜訊未必一樣。而且 \\( S^{\\star} \\) 記錄的是被選中候選的實測分數，被選中的是最高的那個，所以 \\( S^{\\star} \\) 本身可能被運氣墊高（概念二），之後的底線也跟著偏高，實力相同的候選可能被誤擋。"
  - "\\( \\delta \\) 只在 \\( H_0 \\) 上量過一次，之後套用到所有候選，論文沒驗證這個假設。進化後的 harness 步驟更多（圖 4（b）：21.2 步增加到 26.3 步），雜訊未必和 \\( H_0 \\) 一樣（推論）。"
  anchor_type: 部落格推論
  importance: 3
  status: normal
- id: c12
  role: mechanism
  text: RRSI 對進步沒超過 δ 的候選（包含小幅退步）不看成本上限，改用加減分算式決定收不收：進步加分、變貴扣分、試了沒人成功過的新結構加分，加總大於 0 就通過；論文寫的目的是避免把小幅分數波動當成充分證據
  source_quotes:
  - "進步沒超過 \\( \\delta \\) 的候選（包含小幅退步），不看成本上限，改用一個加減分數的算式決定要不要收"
  - "白話：進步加分、變貴扣分、試了沒人成功過的新結構加分，加總大於 0 就通過。"
  - "論文寫的目的 | 避免把小幅分數波動當成充分證據"
  anchor_type: 設計參數
  numeric_kind: non_comparative
  numeric_reason: 定義
  qualifiers:
  - text: coding 把分數權重設為 0，雜訊帶內的分數進步不能單獨讓候選通過，只有更便宜或更新奇才留；論文沒說原因，也沒解釋三個領域為何不同
    source_quote: "論文沒有說原因，只寫了結果：coding 的 \\( w_s = 0 \\)，所以雜訊帶內的分數進步不能單獨讓候選通過，要靠省成本或試新結構。agentic 與 engineering 用正的 \\( w_s \\)，也沒解釋為什麼三個領域不一樣。…這條規則更像是「雜訊帶內的候選，只有更便宜或更新奇才留」"
  - text: 三個權重論文說列在表 5，實際的表 5 沒有，加分到底多強無從得知
    source_quote: "論文說 \\( w_s \\)、\\( w_c \\)、\\( w_n \\) 列在表 5，實際的表 5 沒有這三個，所以新奇加分到底多強無從得知。"
  importance: 3
  status: normal
- id: c13
  role: evaluation
  text: 兩個分支在邊界兩側寬鬆度差很多，形成懸崖：coding 裡多過 3 題、多花 26% 被拒；多過 4 題（超過 δ，改走成本規則）允許多花約 110%，多花 80% 也能過，而 3 題和 4 題只差 0.56 分，遠小於雜訊帶本身；設計門檻規則時，要檢查邊界兩側是不是差太多
  source_quotes:
  - "**分支邊界是一個懸崖。** coding 裡多過 3 題、多花 26% 被拒。多過 4 題（\\( \\Delta S \\) 超過 \\( \\delta \\)，改走 Eq. 7）允許多花約 110%，多花 80% 也能過。3 題和 4 題只差 0.56 分，遠小於雜訊帶本身。"
  - "設計門檻規則時，要檢查邊界兩側是不是差太多。"
  anchor_type: 部落格考證
  comparison_target: 多過 3 題（雜訊帶內）對多過 4 題（超過雜訊帶）的候選
  importance: 3
  status: normal
```
