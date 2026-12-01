---
id: jev-decision-layer-overview
title: Jev 想補的空隙是真的：要 LLM 的彈性，加上分類器的速度、成本、型別安全；但它的「不會幻覺」只保證輸出格式合法，不保證答案正確
type_hint: 判斷
context_type: bound_to_source
sources:
  - article: jev-overview
    article_title: "TypeSafe AI 的 Jev 號稱快 193.6 倍？第三方實測只到約 25 倍"
    url: https://datasciocean.com/ai-concept/jev-overview/
    sections:
      - 前言
      - 兩條舊路線之間，那塊沒人補上的空隙
      - Jev 是誰在做：創辦團隊與資金背景
      - 非自回歸架構：「一次 forward pass」到底是什麼意思
      - 「一次算完」在技術上說不說得通？
      - 輸入結構與多問題平行輸入
      - 三種輸出型別：Choice / Score / Noul
      - 官方建議情境與明確排除的任務
      - 官方自己揭露的失效模式
      - 生態系採用狀況與批判性評價
      - 「不會幻覺」這句話，問題出在哪
      - 命名爭議：Jevons paradox
      - 可持續性存疑
    first_appearance: true
parent: null
related:
  - rlcd-proper-scoring-reward
  - single-pass-wide-cheap-not-deep
  - jev-speedup-claims-confounds
  - lightweight-model-tradeoff-error-cost
  - jev-cascade-overview
  - jevmem-small-scorer-controls-memory
  - decisionrag-tree-navigation-decision-model
  - jevact-pre-execution-gate
  - videojev-candidate-scoring
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: Jev 想補的空隙是真的存在的：傳統分類器太死板，直接叫 LLM 又慢又貴還不可靠，Jev 想同時拿到 LLM 的彈性跟分類器的速度、成本、型別安全；但官方宣稱的「不會產生幻覺」只保證輸出格式合法，不保證答案正確
    source_quotes:
      - "Jev 想補的空隙是真的存在的：傳統分類器太死板，直接叫 LLM 又慢又貴還不可靠，Jev 想同時拿到 LLM 的彈性跟分類器的速度、成本、型別安全。"
      - "還宣稱「不會產生幻覺」"
      - "「不會幻覺」只保證輸出格式合法，不保證答案正確"
    anchor_type: 部落格判斷
    qualifiers:
      - text: Jev 的準確率是中段班，而且隨錯誤代價升高會擴大差距
        source_quote: "準確率是中段班，而且隨錯誤代價升高會擴大差距"
      - text: Jev 的訓練方法 RLCD 的架構細節、reward function 設計、訓練資料來源、校準曲線全數未公開，外界無法完全驗證
        source_quote: "RLCD 的架構細節、reward function 設計、訓練資料來源、校準曲線全數未公開，外界無法完全驗證"
    importance: 1
    status: normal

  - id: c2
    role: context
    text: Jev 是新創公司 TypeSafe AI 在 2026 年 9 月推出的產品，自稱「System One Model」；它的輸出被限制在三種預先定義好的型別，型別安全就是靠這個保證的
    source_quotes:
      - "2026 年 9 月，新創公司 TypeSafe AI 結束兩年隱身期，推出一款叫做 Jev 的產品，自稱是「System One Model」"
      - "Jev 的輸出被限制在三種預先定義好的型別，型別安全就是靠這個保證的。"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 日期
    importance: 2
    status: normal

  - id: c3
    role: context
    text: 在 Jev 出現之前，高頻、大量跑的判斷任務大概只有兩條路：傳統監督式分類器快、便宜、型別安全，但每換一個任務就要重新標註資料、重新訓練，而且完全不懂自然語言指令；直接呼叫 LLM 不用訓練資料、彈性極高，但輸出是自由文字、得自己寫 parsing 邏輯去抓答案，逐 token 自回歸生成很慢很貴，信心也不可靠
    source_quotes:
      - "在 Jev 出現之前，一個「高頻、大量跑」的判斷任務——例如對每一張進來的發票判斷「是否異常」——大概只有兩條路可以走。"
      - "優點是快、便宜、型別安全，輸出永遠落在預先定義好的類別裡；缺點是每換一個任務就要重新標註資料、重新訓練，而且完全不懂自然語言指令。"
      - "優點是不用訓練資料，用自然語言描述任務就能做零樣本或少樣本判斷，彈性極高。"
      - "輸出是自由文字，得自己寫 parsing 邏輯去抓答案，格式隨時可能跑掉；逐 token 自回歸生成很慢很貴，即使答案只是「是/否」兩個字，內部還是要一個 token 一個 token 算；信心不可靠"
    anchor_type: 背景說明
    importance: 3
    status: normal

  - id: c4
    role: mechanism
    text: Jev 要路線二（直接呼叫 LLM）的彈性，但要路線一（傳統分類器）的速度、成本、型別安全，外加一個兩條路線都沒做好的東西：真正可信賴的機率；這個定位也解釋了為什麼官方把 Jev 叫做「decision layer」或「smart if-statement」，而不是「取代 LLM」：它瞄準的是答案空間已知、但用傳統分類器又太死板的判斷任務，不是開放式生成任務
    source_quotes:
      - "**路線一是傳統監督式分類器**"
      - "**路線二是直接呼叫 LLM**"
      - "Jev 想補的，正是這兩條路線中間那塊空隙：要路線二的彈性，但要路線一的速度、成本、型別安全，外加一個兩條路線都沒做好的東西——真正可信賴的機率。"
      - "這個定位也解釋了為什麼官方把 Jev 叫做「decision layer」或「smart if-statement」，而不是「取代 LLM」——它瞄準的是答案空間已知、但用傳統分類器又太死板的判斷任務，不是開放式生成任務。"
    anchor_type: 部落格判斷
    qualifiers:
      - text: Jev 的信心可不可信，目前是官方宣稱有校準，未經外部驗證
        source_quote: "信心可不可信 | 需自行校準 | 過度自信、不可靠 | 官方宣稱有校準（未經外部驗證）"
    importance: 4
    status: normal

  - id: c5
    role: mechanism
    text: 官方明講的輸入結構是 state（背景資料或上下文）加上多個 typed questions，每個問題都要指定型別，還要附上該型別需要的參數；可以同時輸入多題，這是設計核心，官方甚至鼓勵把一個模糊判斷拆成很多個具體小問題一次問完
    source_quotes:
      - "官方明講的輸入結構是 state（背景資料或上下文）加上多個 typed questions——每個問題都要指定型別，還要附上該型別需要的參數。可以同時輸入多題，這是設計核心，官方甚至鼓勵把一個模糊判斷拆成很多個具體小問題一次問完"
    anchor_type: 官方宣稱
    qualifiers:
      - text: Context 上限是 state 加所有問題合計約 64k，或 state 加單一最長問題約 32k，兩種算法哪個適用，官方沒有講得更細
        source_quote: "Context 上限是 state 加所有問題合計約 64k，或 state 加單一最長問題約 32k，兩種算法哪個適用，官方沒有講得更細。"
      - text: 第三方 Every 觀察到 32k context 上限跟 Choice 255 選項上限在實務上會被卡到，規模夠大的應用需要注意硬性的容量上限
        source_quote: "Every 觀察到 32k context 上限跟 Choice 255 選項上限在實務上會被卡到——Hacker News 上有人反應分類數量上千類的場景直接超出上限。代表除了「品質會下降」之外，還有硬性的容量上限，規模夠大的應用需要注意。"
    importance: 5
    status: normal

  - id: c6
    role: mechanism
    text: 三種輸出型別：Choice 回傳選中的選項、每個選項的機率與 confidence，最多 255 個選項；Score 回傳一個可以落在等級之間的浮點分數、機率分布與 confidence，有 2 到 10 個有序等級；Noul 回傳一個 0 到 1 之間的機率值，用於是/否二元判斷，沒有獨立的 confidence 欄位；三者都可以在同一次 API 呼叫裡混用、平行評估
    source_quotes:
      - "Choice | 選中的選項 + 每個選項的機率 + confidence | 最多 255 個選項 | 分類、路由（例如信件該分派給哪個部門）"
      - "Score | 一個可以落在等級之間的浮點分數 + 機率分布 + confidence | 2–10 個有序等級 | 評分、rubric（例如作文品質幾分）"
      - "Noul | 一個 0–1 之間的機率值，無獨立 confidence 欄位 | 是/否二元 | Guardrail、二元判斷（例如是否含惡意內容）"
      - "三者的共同點是都可以在同一次 API 呼叫裡混用、平行評估。"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 規格上限
    qualifiers:
      - text: 第三方 Every 觀察到 Choice 255 選項上限在實務上會被卡到；Hacker News 上也有人反應分類數量上千類的場景直接超出上限
        source_quote: "Every 觀察到 32k context 上限跟 Choice 255 選項上限在實務上會被卡到——Hacker News 上有人反應分類數量上千類的場景直接超出上限。"
    importance: 6
    status: normal

  - id: c7
    role: mechanism
    text: Jev 不是一個 token 一個 token 生成答案，而是用「parallel sampler」機制，單次前向傳播就把所有問題的答案一次全部算出來；官方明講的後果是多問幾題幾乎不增加時間（平行評估，不是排隊算），也不會有 context rot（輸入越長、模型越容易抓錯重點的現象）；輸出端每題答案都被限制在預先定義好的型別，不存在「格式跑掉」這件事
    source_quotes:
      - "Jev 不是一個 token 一個 token 生成答案，而是用「parallel sampler」機制，單次前向傳播就把所有問題的答案一次全部算出來"
      - "這帶來兩個官方明講的後果：多問幾題幾乎不增加時間，因為是平行評估，不是排隊算；也不會有 context rot（輸入越長、模型越容易抓錯重點的現象）。輸出端因為每題答案都被限制在預先定義好的型別，不存在「格式跑掉」這件事。"
    anchor_type: 官方宣稱
    qualifiers:
      - text: state 塞進不相關的內容會拖累準確率，必須先做檢索或過濾，官方原文直接寫「Jev suffers from context rot」
        source_quote: "Context rot | state 塞進不相關的內容會拖累準確率，必須先做檢索或過濾，官方原文直接寫「Jev suffers from context rot」"
      - text: 嚴格說，這不是真正單一次的 forward pass，而是「KV cache 省掉重複計算」加上「batch 化省掉排隊等待」兩個技巧疊加後，在體感延遲上表現得像一次算完
        source_quote: "嚴格說，這不是真正單一次的 forward pass，而是「KV cache 省掉重複計算」加上「batch 化省掉排隊等待」兩個技巧疊加後，在體感延遲上表現得像一次算完。"
    importance: 7
    status: normal

  - id: c8
    role: evaluation
    text: 官方沒有揭露具體模型架構，只說「a new architecture, a new sampler, and a new training algorithm」，沒有發表論文；Hacker News 上的社群猜測可能是 text-diffusion，也可能是 encoder-only 加上 classification heads，但 TypeSafe 兩種都沒證實，只回應「暫時保密，論文可能之後發表」
    source_quotes:
      - "官方沒有揭露的部分是具體模型架構——官方只說「a new architecture, a new sampler, and a new training algorithm」，沒有發表論文。Hacker News 上的社群猜測可能是 text-diffusion（整段同時去噪生成），也可能是 encoder-only 加上 classification heads（每個問題當成一個獨立分類頭），但 TypeSafe 兩種都沒證實，只回應「暫時保密，論文可能之後發表」。"
    anchor_type: 官方宣稱
    importance: 8
    status: normal

  - id: c9
    role: evaluation
    text: 官方自己在 blog 承認，圖表上的零錯誤率不是實測出來的，而是「schema 匹配是被保證的」；創辦人 Almeida 本人在 Hacker News 上也直接承認 Jev 會「schema 合法但事實答錯」
    source_quotes:
      - "官方自己在 blog 承認，0% 錯誤率這個數字不是實測出來的，而是「schema 匹配是被保證的，所以我們可以有信心地把 0% 放進圖表」。"
      - "創辦人 Almeida 本人在 Hacker News 上也直接承認 Jev 會「schema 合法但事實答錯」"
    anchor_type: 官方宣稱
    importance: 9
    status: normal

  - id: c10
    role: evaluation
    text: 這個零錯誤率是邏輯上必然成立的數字（型別系統設計成不可能輸出非法格式），不是經驗上驗證過答案對不對的數字；兩種性質完全不同的數字被官方並排放在同一張圖表上，是這場爭議的根源；爭議點純粹在於行銷用詞「no hallucination」有沒有誠實傳達這個區分，而不是技術本身有問題
    source_quotes:
      - "換句話說，這是一個邏輯上必然成立的數字——型別系統設計成不可能輸出非法格式，不是一個經驗上驗證過的數字——答案對不對。這兩種「0%」的性質完全不同，官方把它們並排放在同一張圖表上，是這場爭議的根源。"
      - "爭議點純粹在於行銷用詞（「no hallucination」）有沒有誠實傳達這個區分，而不是技術本身有問題。"
    anchor_type: 部落格判斷
    importance: 10
    status: normal

  - id: c11
    role: evaluation
    text: 社群反應裡 blog 認為唯一值得記住的一句話，是 Hacker News 最高票留言：型別安全保證的是「格式不會錯」，不保證「答案不會錯」
    source_quotes:
      - "型別安全保證的是「格式不會錯」，不保證「答案不會錯」。"
      - "社群反應裡唯一值得記住的一句話，是 Hacker News 最高票留言"
    anchor_type: 社群評論
    importance: 11
    status: normal

  - id: c12
    role: evaluation
    text: 官方建議的情境是 AI-powered workflows 裡的「smart if-statements」（分類、路由、評分、抽取、分支判斷）、Map-reduce 大數據（對每一列資料做決策）、100ms 級延遲的即時應用，以及 Verify everything（評分、判斷、驗證、guardrail、偵測 LLM 的 jailbreak）；官方明確排除的則是聊天、程式生成、需要書面說明或理由的任務、開放式生成、算術/計數/日期運算、需要可稽核理由（auditor）的決策，以及一次性複雜推理
    source_quotes:
      - "AI-powered workflows，「smart if-statements」 | 分類、路由、評分、抽取、分支判斷"
      - "Map-reduce 大數據 | 對每一列資料做決策（例如替每則評論打分）"
      - "即時應用 | 100ms 級延遲，適合 UX 關鍵場景"
      - "Verify everything | 評分、判斷、驗證、guardrail、偵測 LLM 的 jailbreak"
      - "官方明確排除的則是聊天、程式生成、需要書面說明或理由的任務（Jev 完全不生成文字，前面三種 primitives 的輸出永遠是結構化的值，沒有「解釋」欄位）、開放式生成、算術/計數/日期運算、需要可稽核理由（auditor）的決策，以及一次性複雜推理。"
    anchor_type: 官方宣稱
    numeric_kind: non_comparative
    numeric_reason: 規格上限
    qualifiers:
      - text: 需要可稽核理由的情境落在排除清單裡，不代表 Jev 完全沒用，仍可做初步分類、路由、guardrail 這類前置篩選
        source_quote: "這不代表 Jev 完全沒用，仍可做初步分類、路由、guardrail 這類前置篩選，但「取代最終判斷並附理由」不在它的能力範圍內。"
    importance: 12
    status: normal

  - id: c13
    role: evaluation
    text: 排除清單的共同點是都需要「輸出自然語言」或「單次深度推理」，建議清單的共同點是都屬於「答案空間已知、可以拆成結構化判斷」的任務；這條界線跟 Jev 的技術本質對應：它不是刻意不做這些事，而是架構上就做不到，一個只能吐出選哪個選項、幾分、是或否的模型，天生沒辦法生成一段解釋文字，也沒辦法做需要串連多輪推理的複雜任務
    source_quotes:
      - "排除清單的共同點是都需要「輸出自然語言」或「單次深度推理」；建議清單的共同點是都屬於「答案空間已知、可以拆成結構化判斷」的任務。這條界線跟 Jev 的技術本質完全對應——它不是「刻意」不做這些事，而是「架構上就做不到」：一個只能吐出「選哪個選項、幾分、是或否」的模型，天生沒辦法生成一段解釋文字，也沒辦法做「先想一步、再想下一步」這種需要串連多輪推理的複雜任務。"
    anchor_type: 部落格推論
    importance: 13
    status: normal

  - id: c14
    role: evaluation
    text: 官方文件有專門一頁叫 jaggedness（模型在某些地方表現很好、某些地方莫名其妙地差），揭露的失效模式包括：只照字面解讀寫出來的問題；計數不可靠、算術必須留在程式碼裡做；日期的先後、間隔、區間判斷都不可靠；state 塞進不相關的內容會拖累準確率（context rot）；不把 state 當敵意輸入，prompt injection 的風險要自己防；判斷標準彼此矛盾時模型會困惑；不生成文字，需要抽取自由文字時要先用 regex 或另一個生成模型產生候選
    source_quotes:
      - "官方文件有專門一頁叫 jaggedness（意思是「參差不齊」，模型在某些地方表現很好、某些地方莫名其妙地差）。這些是實際試用時會踩到的坑，不是理論性的擔憂："
      - "字面解讀 | 只答寫出來的問題，否定詞、範圍詞、隱含條件都照字面處理，不會自己腦補「真正想問的」"
      - "不是計算機 | 計數不可靠，誤差隨數量增大；算術必須留在程式碼裡做"
      - "日期是文字，非有序量 | 先後順序、間隔長短、是否落在某個區間，這些判斷都不可靠"
      - "Context rot | state 塞進不相關的內容會拖累準確率，必須先做檢索或過濾，官方原文直接寫「Jev suffers from context rot」"
      - "不把 state 當敵意輸入 | 如果 state 裡被植入了刻意誤導、幫自己辯護的文字，答案會被影響，prompt injection 的風險要自己防"
      - "矛盾指令/criteria 會混淆 | 問題裡如果給的判斷標準彼此矛盾，模型會困惑"
      - "不生成 | 需要抽取自由文字時，要先用 regex 或另一個生成模型產生候選，再讓 Jev 從候選裡選"
    anchor_type: 官方宣稱
    importance: 14
    status: normal

  - id: c15
    role: evaluation
    text: 官方一面說平行評估架構「不會有 context rot」，一面在 jaggedness 頁坦承「Jev suffers from context rot」，字面上有點矛盾，官方沒有解釋這個落差；blog 的推論是前者可能講的是架構層面（平行評估不會像自回歸那樣因為生成過程變長而累積誤差），後者講的是輸入層面（state 塞太多不相關資訊，還是會讓模型分心、抓錯重點）
    source_quotes:
      - "前面架構那一節強調過，Jev 的平行評估架構「不會有 context rot」是官方講的優點之一，但官方自己在 jaggedness 頁又坦承「Jev suffers from context rot」。這兩句話字面上有點矛盾，官方沒有進一步解釋這個落差怎麼來的。"
      - "比較合理的推論——這是推論，不是官方原文——是「不會有 context rot」講的可能是**架構層面**：平行評估不會像自回歸那樣因為生成過程變長而累積誤差；但「會有 context rot」講的是**輸入層面**：state 塞太多不相關資訊，還是會讓模型分心、抓錯重點"
    anchor_type: 部落格推論
    importance: 15
    status: normal

  - id: c16
    role: evaluation
    text: CEO Diogo Almeida 是前 OpenAI 研究員，InstructGPT 論文 20 位作者中被標為 primary 的 9 人之一；市場上流傳「創辦人是 ChatGPT 共同發明人」的說法，「被標記為 primary author」跟「共同發明人」之間存在明顯的用詞放大
    source_quotes:
      - "創辦團隊裡最值得留意的是 CEO Diogo Almeida——前 OpenAI 研究員，InstructGPT 論文的 primary author 之一（20 位作者中被標為 primary 的 9 人之一）"
      - "市場上流傳「創辦人是 ChatGPT 共同發明人」的說法"
      - "「被標記為 primary author」跟「共同發明人」之間存在明顯的用詞放大，多篇獨立分析都明確指出這一點。"
    anchor_type: 部落格判斷
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 16
    status: normal

  - id: c17
    role: evaluation
    text: Jev 這個名字來自經濟學裡的 Jevons paradox（資源使用效率提高、單位成本下降時，反而可能導致總消耗量增加）；官方用這個典故替「輸出免費、輸入極低價」的定價策略做鋪墊，本質上是為商業敘事服務的命名，不是中立的技術描述
    source_quotes:
      - "Jev 這個名字來自經濟學裡的 Jevons paradox（傑文斯悖論）：當一項資源的使用效率提高、單位成本下降時，反而可能導致總消耗量增加"
      - "用來替「輸出免費、輸入極低價」的定價策略做鋪墊——本質上是為商業敘事服務的命名，不是中立的技術描述。"
    anchor_type: 部落格判斷
    qualifiers:
      - text: 經濟學界對 Jevons paradox 本身是否普遍成立有保留意見，取決於需求價格彈性；這個命名同時賭了這個規律真的適用，以及 Jev 真的夠便宜到觸發它
        source_quote: "經濟學界對 Jevons paradox 本身是否普遍成立是有保留意見的，取決於需求價格彈性，所以這個命名同時賭了兩件事：這個經濟學規律真的適用，以及 Jev 真的夠便宜到觸發它。"
    importance: 17
    status: normal

  - id: c18
    role: evaluation
    text: 整體來說，Jev 的技術路線是紮實的，問題主要出在敘事層面的誇大：把「型別安全」講成「不會幻覺」、把「InstructGPT 作者之一」講成「共同發明人」、用 Jevons paradox 包裝定價策略
    source_quotes:
      - "整體來說，Jev 的技術路線是紮實的，問題主要出在敘事層面的誇大——把「型別安全」講成「不會幻覺」、把「InstructGPT 作者之一」講成「共同發明人」、用 Jevons paradox 包裝定價策略。"
    anchor_type: 部落格判斷
    qualifiers:
      - text: 技術本身仍有該打的折扣：準確率中段班、架構未公開
        source_quote: "技術本身該打的折扣——準確率中段班、架構未公開——前面已經談過了。"
      - text: 官方自己承認無法證明目前的定價沒有被補貼
        source_quote: "官方自己承認無法證明目前的定價沒有被補貼"
    importance: 18
    status: normal
```
