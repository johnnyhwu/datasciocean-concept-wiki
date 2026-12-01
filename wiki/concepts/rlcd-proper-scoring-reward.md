---
id: rlcd-proper-scoring-reward
title: RLHF 把原本還算誠實的機率訓練壞了；RLCD 把 reward 換成 proper scoring rule 這條數學公式，讓誠實報告機率的期望分數最高，但 Jev 的校準至今只是官方自我宣稱
type_hint: 方法
context_type: evidence_from_single_source
sources:
  - article: jev-overview
    article_title: "TypeSafe AI 的 Jev 號稱快 193.6 倍？第三方實測只到約 25 倍"
    url: https://datasciocean.com/ai-concept/jev-overview/
    sections:
      - 前言
      - 兩條舊路線之間，那塊沒人補上的空隙
      - 三種輸出型別：Choice / Score / Noul
      - 訓練方法：從 RLHF 到 RLCD 的演化
      - Reward model：另外訓練一個模型來打分
      - PPO：reward 分數怎麼實際調整模型參數
      - LLM 的 token 機率不是本來就可以當信心值嗎？為什麼還需要 RLCD？
      - RLHF vs. RLVR：reward 從哪裡來的兩種路線
      - RLCD 本身：reward 怎麼設計成「校準」而不是「討好」
      - RLCD 的訓練資料長什麼樣？模型到底學到什麼？
      - 「一次算完」在技術上說不說得通？
      - Constrained decoding 能不能做到跟 Jev 一樣的效果？
      - Proper scoring rule：誠實預測在數學上有必然優勢
      - RLHF / RLVR / RLCD 的 reward 來源判斷框架
    first_appearance: true
parent: null
related:
  - jev-decision-layer-overview
  - single-pass-wide-cheap-not-deep
  - jev-speedup-claims-confounds
  - lightweight-model-tradeoff-error-cost
  - bradley-terry-pairwise-preference
  - confidence-three-metrics
  - verifier-expected-value-vs-argmax
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: RLCD 想解決的不是「LLM 沒有機率值」，而是「RLHF 這個訓練過程，把原本還算誠實的機率值訓練壞了」；它的 reward 不是由另一個模型的主觀判斷給的，而是直接用一條數學公式（proper scoring rule），根據猜的機率和實際發生的結果計算出來，讓模型在誠實報告自己真實機率的時候拿到的期望分數最高
    source_quotes:
      - "RLCD 想解決的不是「LLM 沒有機率值」這個問題，而是「RLHF 這個訓練過程，把原本還算誠實的機率值訓練壞了」這個問題。"
      - "RLCD 的關鍵設計是，reward 不是由「另一個模型的主觀判斷」給的，而是直接用一條數學公式，根據「猜的機率」和「實際發生的結果」計算出來。這條公式屬於統計與機率論裡一個很老、很紮實的概念，叫 proper scoring rule（適當計分規則）"
      - "一個適當的計分規則，必須讓模型在誠實報告自己真實機率的時候，拿到的期望分數是最高的"
    anchor_type: 部落格推論
    qualifiers:
      - text: Jev 自己的校準曲線沒有公開，「RLCD 訓練出來的機率真的比較準」目前只是 TypeSafe 官方的自我宣稱，還沒有被獨立驗證過
        source_quote: "Jev 自己的校準曲線也沒有公開，所以「RLCD 訓練出來的機率真的比較準」目前只是 TypeSafe 官方的自我宣稱，還沒有被獨立驗證過。"
      - text: 官方沒有公開具體用的是哪一種 proper scoring rule，也沒有公開 reward 怎麼跟 PPO 這類 policy gradient 演算法接軌
        source_quote: "沒有公開具體用的是哪一種 proper scoring rule（是 Brier score、還是 log score，還是其他變體）、reward 怎麼跟 PPO 這類 policy gradient 演算法接軌"
    importance: 1
    status: normal

  - id: c2
    role: context
    text: Jev 是新創公司 TypeSafe AI 在 2026 年 9 月推出的產品，自稱「System One Model」；它的輸出被限制在三種預先定義好的型別。Jev 的核心賣點是「校準過的機率」，而這個能力來自一套叫做 RLCD 的訓練方法
    source_quotes:
      - "2026 年 9 月，新創公司 TypeSafe AI 結束兩年隱身期，推出一款叫做 Jev 的產品，自稱是「System One Model」"
      - "Jev 的輸出被限制在三種預先定義好的型別，型別安全就是靠這個保證的。"
      - "Jev 的核心賣點是「校準過的機率」，而這個能力來自一套叫做 RLCD 的訓練方法。"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 日期
    qualifiers:
      - text: Jev 的信心可不可信，目前是官方宣稱有校準，未經外部驗證
        source_quote: "信心可不可信 | 需自行校準 | 過度自信、不可靠 | 官方宣稱有校準（未經外部驗證）"
    importance: 2
    status: normal

  - id: c3
    role: context
    text: 校準的定義是：如果把模型所有「我 80% 確定」的預測收集起來，這些預測裡應該真的有大約 80% 是對的；校準講的不是「有沒有機率值」，而是「這個機率值準不準」
    source_quotes:
      - "校準的定義是：如果把模型所有「我 80% 確定」的預測收集起來，這些預測裡應該真的有大約 80% 是對的。校準講的不是「有沒有機率值」，而是「這個機率值準不準」。"
    anchor_type: 背景說明
    comparison_target: 模型自己報的信心（我 80% 確定）對照這些預測實際答對的比例
    importance: 3
    status: normal

  - id: c4
    role: mechanism
    text: 標準 RLHF 先訓練一個模仿人類打分的 reward model；它的訓練資料只有人類「A 比 B 好」的相對比較，InstructGPT 用的 Bradley-Terry pairwise ranking loss 只在乎 A 分數大於 B 分數這個相對關係，完全不管絕對數值，所以標準 reward model 訓練出來的分數天生就不是校準過的機率，只是一個排序用的相對分數
    source_quotes:
      - "標準 [RLHF](../llm-fine-tuning-rlhf/) 的解法是先訓練另一個獨立的模型，專門模仿人類打分的行為，這個模型叫 reward model（獎勵模型）。"
      - "所以訓練資料的形式從頭就只有「哪個贏、哪個輸」，沒有目標分數可以拿來算均方誤差。"
      - "InstructGPT 論文實際使用的 loss function 是 Bradley-Terry pairwise ranking loss"
      - "關鍵重點是，這個 loss 只在乎「A 分數大於 B 分數」這個相對關係，完全不管 A、B 的絕對數值是多少"
      - "這代表標準 reward model 訓練出來的分數，天生就不是「校準過的機率」，只是一個排序用的相對分數。"
    anchor_type: 背景說明
    importance: 4
    status: normal

  - id: c5
    role: mechanism
    text: PPO 是 RLHF 標準流程裡實際使用的 policy gradient 演算法，照著 reward 訊號調整每個 token 被選中的機率；因為 reward model 只在乎相對排序、天生鼓勵聽起來篤定的回答風格，整個 RLHF 流程沒有任何一個環節在乎 token 的機率值是不是真實反映了不確定性，模型的過度自信是這整條訓練流程的副作用，不是誰故意設計出來的錯誤
    source_quotes:
      - "這就是 policy gradient（策略梯度）演算法家族的工作，PPO（Proximal Policy Optimization）是 RLHF 標準流程裡實際使用的版本。"
      - "PPO 演算法把生成這個回答的過程中每一個 token 被選中的機率往上或往下調一點點"
      - "因為 reward model 本身只在乎相對排序、天生鼓勵「聽起來篤定、讓人類評分員滿意」的回答風格，PPO 訓練又是照著這個 reward 訊號去調整機率，整個 RLHF 流程從頭到尾都沒有任何一個環節在乎「這個 token 的機率值是不是真實反映了不確定性」。模型的 token 機率之所以變得過度自信，是這整條訓練流程的副作用，不是誰故意設計出來的錯誤"
    anchor_type: 部落格推論
    importance: 5
    status: normal

  - id: c6
    role: evidence
    text: 業界公認、有實證研究支持的現象是，LLM 在做完 RLHF 之後 token 機率會變得過度自信，輸出「是」這個 token 的機率常常被訓練得逼近 1.0 或 0.0，失去中間層次的區分度；OpenAI 自己在 GPT-4 技術報告裡展示過這個現象：預訓練階段的模型 logprob 校準得還不錯，但做完 RLHF 之後校準明顯變差
    source_quotes:
      - "業界公認、有實證研究支持的現象是，LLM 在做完 RLHF 之後，token 機率會變得過度自信——不管模型內心真實的不確定性是高是低，輸出「是」這個 token 的機率常常被訓練得逼近 1.0 或 0.0，失去中間層次的區分度。OpenAI 自己在 GPT-4 技術報告裡展示過這個現象：預訓練階段的模型 logprob 校準得還不錯，但做完 RLHF 之後校準明顯變差"
    anchor_type: 外部研究引用
    numeric_kind: non_comparative
    numeric_reason: 定義
    importance: 6
    status: normal

  - id: c7
    role: anchor
    text: 官方文件（docs.typesafe.ai 的 ML primer）明講立場：「RLHF 會獎勵諂媚與聽起來自信的幻覺」，而 RLCD 訓練目標明確改成「優化校準決策」而非「優化人類偏好」
    source_quotes:
      - "官方文件（docs.typesafe.ai 的 ML primer）明講立場：「RLHF 會獎勵諂媚與聽起來自信的幻覺」；而 RLCD 訓練目標明確改成「優化校準決策」而非「優化人類偏好」。"
    anchor_type: 官方宣稱
    importance: 7
    status: normal

  - id: c8
    role: mechanism
    text: 三種訓練方法的根本差異在 reward 從哪來：RLHF 的 reward 是另一個模型的主觀判斷，訓練出「討好」；RLVR 的 reward 是規則驗證對錯，只適用有標準答案的任務；RLCD 的 reward 是數學公式（proper scoring），訓練出「誠實的機率」。之後遇到任何新的訓練方法，都可以先問「這個方法的 reward 從哪來」
    source_quotes:
      - "用一句話總結三者：RLHF 的 reward 是另一個模型的主觀判斷，訓練出「討好」；RLVR 的 reward 是規則驗證對錯，只適用有標準答案的任務；RLCD 的 reward 是數學公式（proper scoring），訓練出「誠實的機率」。"
      - "之後遇到任何新的訓練方法，都可以先問「這個方法的 reward 從哪來」，套進這張座標圖裡定位——這比記住每個方法的名字更有用，因為新方法會一直冒出來，但「reward 來源」這個分類軸不會過時。"
    anchor_type: 部落格判斷
    importance: 8
    status: normal

  - id: c9
    role: mechanism
    text: RLCD 卡在 RLHF 跟 RLVR 中間的縫隙：它要處理的任務沒有非黑即白、能在生成當下用規則驗證的標準答案，但最終還是有一個實際發生的結果可以拿來當訓練標籤（例如那筆交易最後真的被查出是不是詐欺），只能靠後續觀察或標註取得
    source_quotes:
      - "RLCD 剛好卡在 RLHF 跟 RLVR 中間那個縫隙——它要處理的任務（例如「這筆交易有 65% 機率異常」）沒有非黑即白的標準答案，不像數學題，但又不想像 RLHF 一樣讓 reward model 只學會「討好」而犧牲機率的誠實度。"
      - "RLCD 的任務，在「訓練當下、模型要輸出的那一刻」不能靠固定規則直接驗證對錯，不像 RLVR 的數學題，但這個任務最終還是有一個實際發生的結果可以拿來當訓練標籤——例如那筆交易最後真的被查出是不是詐欺。不是完全沒有真值，而是真值不能在生成當下用規則算出來，只能靠後續觀察或標註取得。"
    anchor_type: 部落格推論
    importance: 9
    status: normal

  - id: c10
    role: mechanism
    text: proper scoring rule 是統計與機率論裡一個很老的概念，不是 RLCD 發明的，RLCD 是把它拿來當 reward 用；核心精神是誠實報告真實機率時期望分數最高，故意誇大或縮小機率、想聽起來自信，期望分數反而會變差；Brier score（機率 p 與結果 y 的平方差，結果發生記 1、沒發生記 0，越低越好）就是一種 proper scoring rule
    source_quotes:
      - "不是 RLCD 發明的，RLCD 是把這個概念拿來當 reward 用。核心精神是：一個適當的計分規則，必須讓模型在誠實報告自己真實機率的時候，拿到的期望分數是最高的；如果模型故意誇大或縮小機率，想討好、想聽起來自信，它的期望分數反而會變差。"
      - "用統計上常見的 Brier score（一種 proper scoring rule）來具體驗證："
      - "其中結果 \\( y \\) 發生記為 1，沒發生記為 0，分數越低代表預測越好。"
      - "\\text{Brier score} = (p - y)^2"
    anchor_type: 背景說明
    numeric_kind: non_comparative
    numeric_reason: 定義
    importance: 10
    status: normal

  - id: c11
    role: anchor
    text: 假設一筆交易真正的異常機率是 65%，模型誠實猜 0.65 的期望 Brier score 是 0.2275，低於過度自信猜 0.97 的期望 Brier score；分數越低越好，誠實反而拿到比較好的分數
    source_quotes:
      - "假設真實世界裡，這筆交易真正的異常機率是 65%——這是上帝視角才知道的真值，模型不知道。"
      - "情況 B:模型想「講得篤定一點討好人」,猜 0.97"
      - "期望 Brier(用真實機率加權) = 0.65×0.1225 + 0.35×0.4225 = 0.2275"
      - "結果是 0.2275（誠實）小於 0.3298（過度自信），分數越低越好，誠實猜 0.65 反而拿到比較好的分數。"
    anchor_type: 數學推導
    comparison_target: 過度自信猜 0.97 的期望 Brier score
    qualifiers:
      - text: 前提是真實世界的結果服從那個 65/35 的分布
        source_quote: "只要真實世界的結果服從那個 65/35 的分布，模型「豁出去亂猜自信值」在期望值上永遠贏不了「誠實講出自己真正認為的機率」。"
      - text: 用 Brier score 示範只因為它是校準訓練最常見、最直覺的代表，不代表 Jev 內部確實用的就是 Brier score
        source_quote: "上面用 Brier score 示範，是因為它是這類「校準訓練」最常見、最直覺的代表，不代表 Jev 內部確實用的就是 Brier score，這點務必跟官方原文分開看。"
    importance: 11
    status: normal

  - id: c12
    role: anchor
    text: 過度自信猜 0.97 的期望 Brier score 約 0.3298
    source_quotes:
      - "情況 B:模型想「講得篤定一點討好人」,猜 0.97"
      - "期望 Brier(一樣用真實機率加權) = 0.65×0.0009 + 0.35×0.9409 ≈ 0.3298"
    anchor_type: 數學推導
    comparison_target: 誠實猜 0.65 的期望 Brier score 0.2275
    importance: 19
    status: pending_author_confirmation

  - id: c13
    role: mechanism
    text: RLCD 的訓練資料是（state、問題、實際發生的結果）三元組；模型是一個函數，沒辦法對每一筆資料量身訂做答案，面對很多筆特徵相似、但實際結果不同的資料，只能學會「看到類似特徵就輸出類似機率」的通用規律
    source_quotes:
      - "訓練資料的形狀是三元組：（state、問題、實際發生的結果）。"
      - "如果 reward 是拿單一一筆的 Brier score 來算，那模型豈不是應該永遠賭「機率 = 1」"
      - "答案的關鍵在於，模型面對的不是「同一筆資料重複出現」，而是「很多筆特徵相似、但實際結果不同的資料」。模型是一個函數，輸入特徵映射到輸出機率，沒辦法對每一筆資料量身訂做答案，只能學會一個「看到類似特徵就輸出類似機率」的通用規律。"
    anchor_type: 部落格推論
    qualifiers:
      - text: 報告完全沒有交代 TypeSafe 是怎麼取得這些實際結果標籤的
        source_quote: "報告完全沒有交代 TypeSafe 是怎麼取得這些實際結果標籤的，這是訓練資料來源上的一塊資訊落差。"
    importance: 12
    status: normal

  - id: c14
    role: anchor
    text: 假設 100 筆特徵幾乎一樣的交易中 65 筆真的異常、35 筆正常：每次都輸出機率 1，這 100 筆的平均 Brier 是 0.35；輸出 0.65 這個誠實的比例，平均 Brier 是 0.2275，贏過每次都賭 1
    source_quotes:
      - "假設訓練資料裡有 100 筆特徵幾乎一樣的交易，但實際結果不同，65 筆最後真的異常、35 筆最後正常"
      - "這100筆的平均 Brier = 35/100 = 0.35"
      - "這100筆的平均 Brier = (7.96+14.79)/100 = 0.2275"
      - "0.2275 小於 0.35，輸出 0.65 這個誠實的比例，平均表現贏過每次都賭 1。"
    anchor_type: 數學推導
    comparison_target: 每次都輸出機率 1（賭最大聲）的平均 Brier 0.35
    importance: 13
    status: normal

  - id: c15
    role: mechanism
    text: Brier score 就是 squared error；用 squared error 當 loss 訓練，在資料量夠大時，模型的最優解會收斂到條件期望值，結果只有 0/1 兩種時就是條件機率，所以模型學到的是「歷史上跟這組特徵相似的案例中，異常發生的比例」
    source_quotes:
      - "Brier score 就是 squared error，兩者是同一條公式。"
      - "用 squared error 當 loss 訓練模型，在資料量夠大時，模型的最優解會收斂到條件期望值（conditional mean）；對於結果只有 0/1 兩種的情況，條件期望值就是條件機率"
      - "所以模型最後學到的，不是「記住某一筆的正確答案」，而是學到一個函數：輸入一組特徵，輸出「歷史上跟這組特徵相似的案例中，異常發生的比例」。"
    anchor_type: 背景說明
    numeric_kind: non_comparative
    numeric_reason: 定義
    importance: 14
    status: normal

  - id: c16
    role: mechanism
    text: 校準在統計上一定要靠大量資料才能成立：它是一個群體層次的性質，不是單筆預測能驗證或訓練出來的，呼應官方文件那句「這些描述的是一群預測，而非對單一答案的保證」
    source_quotes:
      - "這也解釋了為什麼校準在統計上一定要靠大量資料才能成立——它是一個群體層次的性質，不是單筆預測能驗證或訓練出來的，呼應官方文件那句「這些描述的是一群預測，而非對單一答案的保證」。"
    anchor_type: 部落格推論
    importance: 15
    status: normal

  - id: c17
    role: evaluation
    text: 官方只寫「RLCD 訓練 TypeSafe 回傳決策與校準機率」這樣的高層描述，沒有公開具體用的是哪一種 proper scoring rule（Brier score、log score 或其他變體），也沒有公開 reward 怎麼跟 PPO 這類 policy gradient 演算法接軌
    source_quotes:
      - "官方只寫「RLCD 訓練 TypeSafe 回傳決策與校準機率」這樣的高層描述，沒有公開具體用的是哪一種 proper scoring rule（是 Brier score、還是 log score，還是其他變體）、reward 怎麼跟 PPO 這類 policy gradient 演算法接軌。"
    anchor_type: 部落格考證
    importance: 16
    status: normal

  - id: c18
    role: evaluation
    text: RLHF 校準變差是有公開研究（GPT-4 技術報告）支持的既定事實，但「RLCD 訓練出來的機率真的比較準」還停留在廠商自己的說法階段，Jev 自己的校準曲線也沒有公開；另外 RLCD 需要大量實際發生的結果當標籤，報告完全沒有交代 TypeSafe 是怎麼取得的
    source_quotes:
      - "Jev 自己的校準曲線也沒有公開，所以「RLCD 訓練出來的機率真的比較準」目前只是 TypeSafe 官方的自我宣稱，還沒有被獨立驗證過。這跟 RLHF 校準變差那個現象不一樣——後者是有公開研究（GPT-4 技術報告）支持的既定事實，前者還停留在廠商自己的說法階段。"
      - "但 RLCD 需要「大量實際發生的結果」當標籤，例如真的要有人事後確認這筆交易是不是詐欺。報告完全沒有交代 TypeSafe 是怎麼取得這些實際結果標籤的"
    anchor_type: 部落格判斷
    numeric_kind: non_comparative
    numeric_reason: 名稱
    importance: 17
    status: normal

  - id: c19
    role: evaluation
    text: Constrained decoding（在生成時用文法或 schema 限制每一步只能選合法的 token）可以保證輸出符合 schema，但只管格式合不合法，不管答案的信心值可不可信；有開發者只用現成模型加工程技巧就做出接近的效果，代表 Jev 主打的「快 + 型別安全」有一部分可能是 constrained decoding 加 KV cache 重複利用就能達到的，不一定需要 RLCD；RLCD 真正獨有、且尚未被驗證的賣點是「校準機率」
    source_quotes:
      - "Constrained decoding（在生成時用文法或 schema 限制每一步只能選合法的 token）確實可以保證輸出一定符合 schema"
      - "第二是校準機率：constrained decoding 只管格式合不合法，不管這個答案的信心值可不可信，這是後面 RLCD 要解決的問題，兩者是完全不同層次的東西。"
      - "那位開發者只用現成模型加工程技巧就做出接近的效果，代表 Jev 主打的「快 + 型別安全」有一部分可能是 constrained decoding 加 KV cache 重複利用就能達到的，不一定需要 RLCD 這套新訓練方法。RLCD 真正獨有、且尚未被驗證的賣點，是「校準機率」這塊。"
    anchor_type: 部落格推論
    qualifiers:
      - text: constrained decoding 本身還是逐 token 生成，只是每一步候選詞被縮小，問 10 個問題還是得跑 10 次以上的生成流程，不會自動變成一次全部算完
        source_quote: "constrained decoding 本身還是逐 token 生成，只是每一步候選詞被縮小——問 10 個問題，還是得跑 10 次以上的生成流程，不會自動變成「一次全部算完」。"
      - text: 那位開發者的做法是「平行評估 schema」加上「單一 KV cache」這兩個工程技巧
        source_quote: "搭配「平行評估 schema」加上「單一 KV cache」這兩個工程技巧"
    importance: 18
    status: normal
```

## 名詞補充（通用知識，非 blog 內容）

- logprob：模型對某個 token 給出的機率取對數後的值。
- KV cache：Transformer 推論時把已算好的 Key/Value 向量存起來重複使用，避免重算相同的前綴。
