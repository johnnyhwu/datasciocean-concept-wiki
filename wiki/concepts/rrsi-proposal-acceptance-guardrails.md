---
id: rrsi-proposal-acceptance-guardrails
title: RRSI 不限制 harness 能改什麼，只管「怎麼提出修改」和「哪些修改可以被留下」
type_hint: 方法
context_type: bound_to_source
sources:
- article: rrsi
  article_title: "會自我進化的 AI Agent，只是在背考題？Google RRSI 的護欄設計"
  url: https://datasciocean.com/paper-intro/rrsi/
  sections:
  - 前言
  - Agent、harness 與「進化」
  - 核心問題：適應性過擬合
  - 三個造成過擬合的行為
  - 用 code review 的流程來理解
  - 七個零件
  - 轉移規則：和舊規則相比只改了兩處
  - A：退火式編輯預算
  - B：證據感知的功勞分配（歷史紀錄）
  - C：結構化探索
  - 提案端的整體判斷
  - D：leakage screening（洩漏篩檢）
  - E：雜訊帶 δ 與分數底線
  - F：成本規則（進步超過 δ 的候選）
  - G：結構剪枝
  - 領域專屬 guard 與最終選擇規則
  - 研究價值與工程價值
  - 最大的三個疑點
  - 結論
  first_appearance: true
parent: null
related:
  - rrsi-results-transfer-over-evolve
  - adaptive-data-reuse-winners-curse
  - noise-band-floor-lenient-vs-strict
  - l0-l1-l2-regularization-and-metaphor
  - skillopt-bounded-edit-budget
  - skillopt-blind-acceptance-gate
  - selfindex-validation-gate
  - propose-validate-reject-evolution-loop
  - harness2-two-level-recursion
status: active
---

## 主張

```yaml
claims:
- id: c1
  role: thesis
  text: RRSI 想管住 harness 自動進化的過擬合：它不限制 harness 能改什麼，而是管「怎麼提出修改」（提案端 A、B、C）和「哪些修改可以被留下」（篩選端 D、E、F、G），用一整包規則降低過擬合
  source_quotes:
  - "它不限制 harness 能改什麼，而是管「怎麼提出修改」和「哪些修改可以被留下」，用一整包規則降低過擬合。"
  - "它用提案端（A、B、C）加篩選端（D、E、F、G）一整包護欄來管"
  anchor_type: 設計參數
  qualifiers:
  - text: 表 2 的 ablation 只有整組拿掉（提案端一組、篩選端一組），沒有任何零件單獨的驗證；論文的賣點是「這一整包護欄有效」，不是「這個零件有效」
    source_quote: "論文的核心賣點是「這一整包護欄有效」，不是「這個零件有效」。"
  importance: 1
  status: normal
  figures:
  - file: figures/rrsi/figure2.png
    article: rrsi
    src: figure2.png
    caption: 圖 2 — RRSI 總覽。左邊是提案端 A、B、C，右邊是篩選端 D、E、F、G，中間是把兩邊串起來的轉移規則。（來源：原始論文。）
    sha256: e4b219e977c97470184e1d3218aa32e2a3270f9a752b58b6ff3a33bdece10b7a
- id: c2
  role: context
  text: RRSI 是 Google Cloud AI Research 的論文。它處理的是 harness 進化：agent 由權重完全不動的 backbone 模型加上外面的 harness（提示詞、控制流程、工具介面、記憶與 skill 檔案、context 管理）組成；harness 進化是讓另一個 LLM（proposer）讀失敗紀錄、提出修改，再用任務分數挑選，每一輪都在同一個 evolve set（進化用題目集）上評分
  source_quotes:
  - "Google Cloud AI Research 的 RRSI（*Regularized Recursive Self-Improvement of Agent Harnesses*"
  - "論文把 **agent** 拆成兩塊：權重完全不動的 backbone 模型，加上包在外面的 **harness**。"
  - "**Harness evolution（harness 進化）** 就是把這個人工迴圈自動化：讓另一個 LLM（稱為 proposer）讀失敗紀錄、提出修改，再用任務分數挑選。"
  - "每一輪都拿同一批有限的題目評分"
  - "目前的 harness \\( H_t \\) 在 **evolve set**（進化用題目集）上執行。"
  - "候選們在同一個 evolve set 上重新評分。"
  anchor_type: 背景說明
  importance: 2
  status: normal
- id: c3
  role: context
  text: 問題在於每一輪都重複使用同一個 evolve set，下一輪改什麼又取決於前幾輪在同一批題目上的結果（adaptive data reuse，適應性資料重用）；結果是 evolve set 的分數一直漲，換到沒看過的任務，進步大幅縮水，甚至比什麼都沒改的原始 harness 還差
  source_quotes:
  - "上面第 1 到 4 步一直重複使用同一個 evolve set，而且下一輪要改什麼，取決於前幾輪在同一批題目上量到的結果。這在統計上叫 adaptive data reuse（適應性資料重用）"
  - "結果是 evolve set 的分數一直漲，換到沒看過的任務，進步大幅縮水，甚至比什麼都沒改的原始 harness（記作 \\( H_0 \\)）還差。"
  anchor_type: 原作者解讀
  importance: 2
  status: normal
- id: c4
  role: mechanism
  text: 論文歸納出三個造成過擬合、互相耦合的行為，並對應到篩選端的護欄：針對特定 benchmark 的擬合（修改記住這批題目的特徵）對應 D 洩漏篩檢；追逐雜訊（選中的候選只是這次評分運氣好）對應 E 分數底線；複雜度累積（越改越肥、分數靠多花運算換來）對應 F 成本規則與 G 結構剪枝
  source_quotes:
  - "論文歸納出三個互相耦合的行為"
  - "benchmark-specific fitting（針對特定 benchmark 的擬合） | 修改內容直接記住了這批題目的特徵"
  - "noise chasing（追逐雜訊） | 選中的候選只是這次評分運氣好"
  - "complexity accumulation（複雜度累積） | 越改越肥，分數靠多花運算換來，不是靠更好的機制"
  - "D 到 G 與三個行為的對應，是論文在 Section 3.3 開頭自己講的。"
  anchor_type: 原作者解讀
  qualifiers:
  - text: blog 反駁「E 擋追逐雜訊」的對應：E 的分數底線只設下限，實際擋的是連續小退步，一個靠運氣多量到 0.3 分的候選不會被它擋住
    source_quote: "**它防的其實不是「假進步」。** 論文 Section 3.3 用 noise chasing 來描述 E，但 Eq. 5 只設了下限，擋的是連續小退步。一個靠運氣多量到 0.3 分的候選，不會被它擋住。"
  - text: 論文只用一小段文字介紹這三個行為，沒有各自做實驗量出它們各佔多少
    source_quote: "論文只用一小段文字介紹這三個行為，沒有各自做實驗量出它們各佔多少"
  importance: 2
  status: normal
- id: c5
  role: mechanism
  text: 轉移規則和舊規則相比只改了兩處：提案分布從無限制換成受限（proposer 多拿到歷史紀錄、編輯預算、探索指令與剪枝目標），挑最高分的範圍從全部候選縮成通過所有關卡的候選；全部候選都沒通過就維持原樣，這一輪什麼都不改
  source_quotes:
  - "所以只改了兩處：提案分布從無限制的 \\( P_0 \\) 換成受限的 \\( P_{\\text{reg}} \\)，挑最高分的範圍從全部候選縮成通過關卡的候選，全滅就維持原樣。"
  - "也就是通過所有關卡的候選"
  - "如果 Z 也沒通過，\\( H_{t+1} = H_t \\)，這一輪什麼都不改。"
  - "\\( P_{\\text{reg}} \\)：受限的提案分布。它其實就是 proposer LLM，只是輸入多了下面幾項。"
  anchor_type: 設計參數
  importance: 2
  status: normal
- id: c6
  role: anchor
  text: 自編例子：在位 harness 90.0 分，本輪三個候選 X（91.0，寫死題目資訊被 D 擋下）、Y（90.8，成本漲太多被 F 擋下）、Z（90.5，全部通過）；舊規則會選 X，RRSI 選 Z
  source_quotes:
  - "自編例子：\\( H_t \\) 的分數是 90.0，本輪有三個候選。X 是 91.0，被 D 擋下（寫死題目資訊）。Y 是 90.8，被 F 擋下（成本漲太多）。Z 是 90.5，全部通過。舊規則會選 X，RRSI 選 Z。"
  anchor_type: 部落格舉例
  comparison_target: 在位 harness 的 90.0 分（自編例子）
  importance: 3
  status: normal
- id: c7
  role: mechanism
  text: A（退火式編輯預算）規定一個候選最多綁 b_t 個「獨立可歸因的修改」，b_t 隨輪數以餘弦形狀遞減：早期允許綁多個修改去探索新機制，後期逐步收緊；理由是綁越多越容易擬合眼前 feedback 的特例，分數變了也不知道是哪個修改造成的
  source_quotes:
  - "RRSI 的做法是每一輪規定一個候選最多能綁 \\( b_t \\) 個「獨立可歸因的修改」，而且 \\( b_t \\) 隨輪數遞減。早期允許綁多個修改去探索新機制，後期逐步收緊。"
  - "綁越多，越容易擬合眼前這批 feedback 的特例（容量高），而且分數變了也不知道是哪個修改造成的（難歸因）。"
  anchor_type: 設計參數
  importance: 3
  status: normal
- id: c8
  role: evaluation
  text: 用 coding 設定（T = 20、b_max = 4、b_min = 1）把公式算出來，取整後整個排程只剩 4、3、2 三個台階，預算永遠到不了 b_min = 1，最後幾輪仍可綁兩個修改；餘弦形狀只決定台階在哪一輪切換，換成直線遞減會得到幾乎一樣的結果，論文也沒有單獨對排程形狀或「退火」做 ablation
  source_quotes:
  - "用表 5 的 coding 設定（\\( T = 20 \\)、\\( b_{\\max} = 4 \\)、\\( b_{\\min} = 1 \\)）把 20 輪全部算出來"
  - "**預算永遠到不了 \\( b_{\\min} = 1 \\)。**"
  - "照公式字面，最後幾輪仍可綁兩個修改，歸因沒有論文宣稱的那麼乾淨。或者實作的取整方式或輪數編號不同，最後一輪真的是 1。論文文字無法判定。"
  - "**餘弦形狀幾乎是包裝。** 取整之後整個排程只剩 4、3、2 三個台階"
  - "餘弦只決定台階在哪一輪切換，換成直線遞減會得到幾乎一樣的結果（推論）。論文也沒有單獨對排程形狀或「退火」做 ablation。"
  anchor_type: 部落格考證
  numeric_kind: non_comparative
  numeric_reason: 規格上限
  qualifiers:
  - text: 也可能是實作的取整方式或輪數編號不同，最後一輪真的是 1，論文文字無法判定
    source_quote: "或者實作的取整方式或輪數編號不同，最後一輪真的是 1。論文文字無法判定。"
  importance: 4
  status: normal
- id: c9
  role: mechanism
  text: B（證據感知的功勞分配）替每個被評估過的修改寫一筆實驗紀錄（輪次、元件類別、假設、程式碼差異、分數變化、成本變化、有沒有被採用），之後每一輪都讓 proposer 讀這份紀錄，避免重試已失敗的點子；blog 認為「credit assignment」用得有點過頭，實際只是保留紀錄，並沒有計算每個修改各自的貢獻
  source_quotes:
  - "B 的做法是替每個被評估過的候選寫一筆「實驗紀錄」，之後每一輪都讓 proposer 讀這份紀錄，避免重試已失敗的點子，也記得已成功的點子。"
  - "這篇論文用得有點過頭：實際只是「保留一份實驗紀錄給 proposer 看」，並沒有計算每個修改各自的貢獻。"
  anchor_type: 部落格判斷
  qualifiers:
  - text: 一個候選綁了多個修改時，各筆紀錄共用同一組分數與結果，看起來像各自進步，實際只是合起來的進步
    source_quote: "一個候選如果綁了多個修改，每個修改各寫一筆，但這些紀錄共用同一組 \\( \\Delta S \\)、\\( \\Delta C \\) 和結果。"
  - text: 「沒被採用」混了「被規則擋下」與「輸給同輪更好的候選」兩種意思，後者不代表點子失敗，論文沒說 proposer 怎麼區分
    source_quote: "**\\( a_i = 0 \\) 混了兩種意思**：「規則擋下」與「輸給更好的同輪候選」。後者不代表點子失敗。"
  importance: 3
  status: normal
  figures:
  - file: figures/rrsi/table6.png
    article: rrsi
    src: table6.png
    caption: 表 6 — 代表性的進化決策。證據顯示一個修改能否被留下，不只看分數，還要看特異性、評估穩定度與推論成本。（來源：原始論文。）
    sha256: 3b1774a852ee4b1f82f3806f3ab12231883f747840a4d14bb81dbc4ff1c6595e
- id: c10
  role: mechanism
  text: C（結構化探索）在搜尋連續幾輪沒有進展時，把停滯訊號與「還沒碰過的元件類別」清單（全集共 9 類，例如 prompt、memory、subagent）交給 proposer，並保留一個候選名額給探索；但論文沒有描述怎麼確保 proposer 照做，用詞只有 reserved、redirect，沒有任何強制機制
  source_quotes:
  - "C 是一條防偏食規則：搜尋連續幾輪沒有進展時，把停滯訊號與「這次進化裡還沒碰過的元件類別」清單交給 proposer，並保留一個候選名額給探索。"
  - "\\( \\mathcal{K} \\)：元件類別的全集，共 9 類：prompt、control_flow、config、output_plumbing、context_mgmt、client_tool、skill、memory、subagent。"
  - "論文沒有描述怎麼確保 proposer 照做，用詞只有 reserved、redirect，沒有任何強制機制（概念七）。"
  anchor_type: 設計參數
  numeric_kind: non_comparative
  numeric_reason: 計數
  importance: 3
  status: normal
- id: c11
  role: mechanism
  text: D（洩漏篩檢）在候選被評分之前，由 critic LLM 讀程式碼差異，擋下寫死任務名稱、實體名稱、任務特定數值、答案，或只對 evolve benchmark 成立的邏輯，也擋加了但沒作用的程式；放在評分之前，是讓被擋的候選永遠拿不到那個會讓它顯得有吸引力的高分
  source_quotes:
  - "在候選被拿去評分之前，先由一個 critic（專門負責審查的 LLM）讀它的程式碼差異（diff），把「寫死題目資訊」的修改擋在門外。"
  - "擋的東西：明確寫進任務名稱、實體名稱、任務特定數值、答案，或其他只對 evolve benchmark 成立的邏輯。另外也擋 \"inert machinery\"（加了但沒有作用的程式）。"
  - "時機在評分之前。理由是被擋的候選永遠拿不到那個會讓它顯得有吸引力的 evolve set 高分。"
  anchor_type: 設計參數
  qualifiers:
  - text: critic 與 proposer 是同一個模型，盲點可能高度重疊；沒有寫死名稱卻恰好貼合 evolve 題目分布的修改，critic 不太可能抓到（皆為 blog 推論）
    source_quote: "沒有寫死名稱卻恰好貼合 evolve 題目分布的修改（例如假設每題都要附摘要表），critic 不太可能抓到（推論）。…critic 與 proposer 是同一個模型，盲點可能高度重疊（推論）。"
  - text: 表 6 的案例裡沒有任何一個是被 critic 擋下的，也沒報告擋掉的比例
    source_quote: "表 6 的案例裡沒有任何一個是被 critic 擋下的，也沒報告擋掉的比例。"
  importance: 3
  status: normal
- id: c12
  role: mechanism
  text: F（成本規則）要求多花的 token 用分數進步來換：進步超過雜訊帶的候選，允許增加的成本 = 基本額度 + 換算率 × 分數進步；以 coding 的設定，換算率相當於每多過 1 題允許多 25% token
  source_quotes:
  - "F 的原則是：多花的 token 要用分數進步來換，進步越多，允許多花越多。"
  - "白話：允許增加的成本 = 基本額度 + 換算率 × 分數進步。實際增加的成本沒超過這個額度就通過，超過就拒絕。"
  - "coding 的 \\( \\beta_1 = 44.5 \\) 相當於每多過 1 題允許多 25% token。"
  anchor_type: 設計參數
  comparison_target: 在位 harness（每多過 1 題）
  qualifiers:
  - text: 額度很寬，而且是相對在位版本算的，沒有對原始 harness 的絕對上限；連續接受三次各多 30% 的候選，累計約 2.2 倍
    source_quote: "額度很寬，而且是相對在位版本算的，沒有對 \\( H_0 \\) 的絕對上限。連續接受三次各多 30% 的候選，累計是 \\( 1.3^3 \\)，約 2.2 倍（算術）。"
  importance: 3
  status: normal
- id: c13
  role: mechanism
  text: G（結構剪枝）把最近幾輪修改都沒帶來進步的元件類別列為刪除目標，交給 proposer 提出「把這類東西拿掉」的修改；它只是建議，不是強制刪除，刪除的候選還是要走完全部關卡，誤列的代價只是白花一個提案名額
  source_quotes:
  - "如果某類元件最近幾輪的修改都沒有帶來進步，就把它列為刪除目標，交給 proposer，請它提出「把這類東西拿掉」的修改。"
  - "**它只是建議，不是強制刪除。**"
  - "程式不會直接刪任何東西，proposer 提出刪除的候選之後，還是要走完全部關卡。所以誤列的代價只是 proposer 白白花了一個提案名額"
  anchor_type: 設計參數
  importance: 3
  status: normal
- id: c14
  role: evaluation
  text: 提案端 A、B、C 是三份給 LLM 的軟性指示，只有編輯預算是明確的數字；方向都合理、工程上也容易實作，但整個提案端唯一的證據是表 2 的一列「w/o proposal regularizers」；blog 推論 B 最可能有用，A 和 C 的效果最不確定
  source_quotes:
  - "A、B、C 是三份給 LLM 的軟性指示，只有 \\( b_t \\) 是明確的數字。方向都合理，工程上也容易實作，但論文沒有證明每一個各自有效。整個提案端唯一的證據是表 2 的一列 \"w/o proposal regularizers\"。我的推論是 B 最可能有用，因為把過去的結果給 proposer 看，是所有基線都在做的事，A 和 C 的效果最不確定。"
  anchor_type: 部落格判斷
  numeric_kind: non_comparative
  numeric_reason: 名稱
  importance: 3
  status: normal
- id: c15
  role: evaluation
  text: 用 code review 比喻：任何檔案都能改，但 PR 要過關卡才能 merge 進 main，選錯一次錯誤會疊在後面每一輪；比喻不成立的地方是 RRSI 的「CI」就是同一批 evolve set 的評分，本身有雜訊、還被反覆使用，所以 D、E、F 只是補洞，不能取代獨立的驗證
  source_quotes:
  - "repo 裡任何檔案都可以動"
  - "**永久狀態**就是 merge 進 main：被選中的 \\( H_{t+1} \\) 會成為下一輪所有提案的起點，選錯一次，錯誤會疊在後面每一輪。"
  - "這個比喻有個不成立的地方：真實的 code review 有獨立的人和獨立的測試，而 RRSI 的「CI」就是同一批 evolve set 的評分，這批評分本身有雜訊，還會被反覆使用。所以 D、E、F 只是補洞，不能取代獨立的驗證（推論）。"
  anchor_type: 部落格推論
  importance: 2
  status: normal
- id: c16
  role: evaluation
  text: 最後一步仍然是「在倖存者裡挑分數最高的」，所以贏家詛咒並沒有被完全消除，只是前面的關卡先把明顯有問題的候選濾掉了
  source_quotes:
  - "最後一步仍然是「挑分數最高的」，所以贏家詛咒（概念二）並沒有被完全消除，只是前面的關卡先把明顯有問題的濾掉了。"
  anchor_type: 部落格推論
  importance: 3
  status: normal
- id: c17
  role: evaluation
  text: blog 的整體判斷是研究價值偏低、工程參考價值中等偏上：各零件大多是常見做法的組合（評分前審查、雜訊底線、成本換分數、保留歷史紀錄），沒有新的演算法或理論；但規則具體、可以照著實作，每個護欄各自對應一個明確的失敗模式，出問題時比較好排查
  source_quotes:
  - "我的判斷是研究價值偏低，工程參考價值中等偏上。"
  - "各個零件大多是常見做法的組合：評分前審查、雜訊底線、成本換分數、保留歷史紀錄（這是判斷）。"
  - "研究貢獻接近「一個好的問題定義加上一組合理的工程規則」，沒有新的演算法或理論。"
  - "每個護欄各自對應一個明確的失敗模式，出問題時比較好排查"
  anchor_type: 部落格判斷
  qualifiers:
  - text: 關鍵超參數有的沒交代、有的沒列出（β 怎麼選、δ 怎麼量、guard 門檻、雜訊帶內規則的權重）
    source_quote: "關鍵超參數有的沒交代、有的沒列出（\\( \\beta \\) 怎麼選、\\( \\delta \\) 怎麼量、guard 門檻、\\( w \\) 權重）。"
  importance: 2
  status: normal
```
