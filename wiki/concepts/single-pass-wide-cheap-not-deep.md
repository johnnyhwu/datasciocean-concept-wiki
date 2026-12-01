---
id: single-pass-wide-cheap-not-deep
title: 單次前向傳播的模型，多問一題幾乎不花錢，但沒有思維鏈的草稿紙：問題不能只拆窄，還要拆淺，需要先算、先比較、先排除干擾的部分交給程式碼
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
  - article: jev-overview
    article_title: "TypeSafe AI 的 Jev 號稱快 193.6 倍？第三方實測只到約 25 倍"
    url: https://datasciocean.com/ai-concept/jev-overview/
    sections:
      - 前言
      - 非自回歸架構：「一次 forward pass」到底是什麼意思
      - 「一次算完」在技術上說不說得通？
      - Constrained decoding 能不能做到跟 Jev 一樣的效果？
      - 三種輸出型別：Choice / Score / Noul
      - 為什麼要把問題拆成很多個具體小題
      - 拆解問題不能只拆「窄」，還要拆「淺」
      - 官方自己揭露的失效模式
      - KV cache 加 batch 化：「感覺像一次算完」的工程原理
    first_appearance: true
parent: null
related:
  - jev-decision-layer-overview
  - rlcd-proper-scoring-reward
  - jev-speedup-claims-confounds
  - lightweight-model-tradeoff-error-cost
  - judge-readable-vs-derive
  - policy-split-derive-questions-rules
  - shared-context-batched-judgments
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 拆解子問題時，不能只拆到「主題夠窄」，還要拆到判斷本身夠淺：凡是需要「先計算、先比較、先排除干擾」這類前置推理的部分，應該用自己的程式碼先做完，只把「最後一步、不需要中間推理的判斷」留給 Jev 這類沒有思維鏈能力的單次前向傳播模型
    source_quotes:
      - "更務實的設計原則是：拆解子問題時，不能只拆到「主題夠窄」，還要拆到判斷本身夠淺——凡是需要「先計算、先比較、先排除干擾」這類前置推理的部分，應該用自己的程式碼先做完，只把「最後一步、不需要中間推理的判斷」留給 Jev。"
      - "如果連拆到最小的那題都需要中間推理草稿（先算、先比較、先排除干擾），就不適合丟給沒有思維鏈能力的單次前向傳播模型，該由程式碼先做掉前置計算。"
    anchor_type: 部落格判斷
    qualifiers:
      - text: Jev 沒有思維鏈草稿紙、直接從輸入一步跳到輸出的說法，是 blog 根據前面已知的機制做的架構推論，報告本身沒有明講
        source_quote: "這段架構推論報告本身沒有明講，是根據前面已知的機制做的推論。"
    importance: 1
    status: normal

  - id: c2
    role: context
    text: Jev 是新創公司 TypeSafe AI 在 2026 年 9 月推出的產品，自稱「System One Model」；它的輸出被限制在三種預先定義好的型別，是非自回歸、單次前向傳播的模型
    source_quotes:
      - "2026 年 9 月，新創公司 TypeSafe AI 結束兩年隱身期，推出一款叫做 Jev 的產品，自稱是「System One Model」"
      - "Jev 的輸出被限制在三種預先定義好的型別，型別安全就是靠這個保證的。"
      - "Jev 是非自回歸、單次前向傳播"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 日期
    qualifiers:
      - text: Jev 沒有思維鏈草稿紙、直接從輸入一步跳到輸出的說法，是 blog 根據前面已知的機制做的架構推論，報告本身沒有明講
        source_quote: "這段架構推論報告本身沒有明講，是根據前面已知的機制做的推論。"
      - text: 嚴格說，這不是真正單一次的 forward pass，而是「KV cache 省掉重複計算」加上「batch 化省掉排隊等待」兩個技巧疊加後，在體感延遲上表現得像一次算完
        source_quote: "嚴格說，這不是真正單一次的 forward pass，而是「KV cache 省掉重複計算」加上「batch 化省掉排隊等待」兩個技巧疊加後，在體感延遲上表現得像一次算完。"
    importance: 2
    status: normal

  - id: c3
    role: context
    text: 自回歸（autoregressive）是指模型一次只產生一個 token，再把它加回輸入產生下一個；每多一個 token 就要多做一次完整的前向傳播計算，這是 LLM 判斷一次要花幾秒到幾十秒的根本原因，不是因為判斷本身難，而是生成文字這個形式本身慢
    source_quotes:
      - "自回歸（autoregressive）是指模型一次只產生一個 token，然後把這個 token 加回輸入裡，再產生下一個 token，如此重複，直到生成結束"
      - "每多一個 token，就要多做一次完整的前向傳播計算。這是 LLM 判斷一次要花幾秒到幾十秒的根本原因，不是因為判斷本身難，而是生成文字這個形式本身慢。"
    anchor_type: 背景說明
    importance: 3
    status: normal

  - id: c4
    role: mechanism
    text: 官方的 meta-rule 是：避免問模型可由程式精確計算的東西；避免把多個判斷藏在一個問題裡
    source_quotes:
      - "官方的 meta-rule 是：避免問模型可由程式精確計算的東西；避免把多個判斷藏在一個問題裡。"
    anchor_type: 官方宣稱
    importance: 4
    status: normal

  - id: c5
    role: mechanism
    text: 這條規則可行，是因為 Jev 是平行評估，KV cache 把 state 只算一次、多個問題 batch 化一起丟進 GPU，「多問一題」的邊際成本極低、幾乎不增加延遲；不需要像對一般 LLM 那樣「省著問」，可以把一個模糊、複合的判斷拆成好幾個各自獨立、範圍很窄的小問題，一次性平行問完
    source_quotes:
      - "這條規則可行的原因，接回前面架構那一節學過的機制——因為 Jev 是平行評估，KV cache 把 state 只算一次、多個問題 batch 化一起丟進 GPU，「多問一題」的邊際成本極低，幾乎不增加延遲。這代表完全不需要像對一般 LLM 那樣「省著問」，可以放心把一個模糊、複合的判斷拆成好幾個各自獨立、範圍很窄的小問題，一次性平行問完。"
    anchor_type: 部落格推論
    qualifiers:
      - text: state 塞進不相關的內容會拖累準確率，必須先做檢索或過濾，官方原文直接寫「Jev suffers from context rot」
        source_quote: "Context rot | state 塞進不相關的內容會拖累準確率，必須先做檢索或過濾，官方原文直接寫「Jev suffers from context rot」"
      - text: 第三方 Every 觀察到 32k context 上限跟 Choice 255 選項上限在實務上會被卡到，還有硬性的容量上限
        source_quote: "Every 觀察到 32k context 上限跟 Choice 255 選項上限在實務上會被卡到——Hacker News 上有人反應分類數量上千類的場景直接超出上限。代表除了「品質會下降」之外，還有硬性的容量上限，規模夠大的應用需要注意。"
      - text: 不是每個任務都能乾淨拆成多個獨立子判斷
        source_quote: "任務能不能被拆成多個獨立子判斷，不是每個任務都能乾淨拆開"
      - text: Jev 用 KV cache 加 batch 化做到「像一次算完」是 blog 根據一般電腦科學知識的推論，原始報告完全沒有解釋這個機制細節
        source_quote: "這一段是根據一般電腦科學知識的推論，不是官方報告的內容——原始報告完全沒有解釋這個機制細節。"
    importance: 5
    status: normal

  - id: c6
    role: mechanism
    text: KV cache（業界通常叫 prefix caching 或 prompt caching）是把 Transformer 每層算好的 Key、Value 向量存起來重複使用，只要輸入內容不變就不用重算；假設 state 500 個 token、3 個問題各 10 個 token，沒有 KV cache 時總計算量約 1,530，用單一 KV cache 約 530，省了將近三倍，問題越多、state 越長，省下的比例越大
    source_quotes:
      - "**機制一是 KV cache 重複利用**，業界通常叫 prefix caching 或 prompt caching。"
      - "這些向量一旦算出來，只要輸入內容不變就不用重算——KV cache 就是把算好的向量存起來重複使用。"
      - "帶數字走一次：假設 state（背景資料）是 500 個 token，有 3 個問題各 10 個 token。"
      - "總計算量約 510 x 3 = 1,530"
      - "總計算量約 500 + 10 + 10 + 10 = 530"
      - "省了將近三倍，問題越多、state 越長，省下的比例就越誇張。"
    anchor_type: 數學推導
    comparison_target: 沒有 KV cache、每題都把 state 全部重算的做法（總計算量約 1,530）
    qualifiers:
      - text: 這一段是 blog 根據一般電腦科學知識的推論，不是官方報告的內容，原始報告完全沒有解釋這個機制細節
        source_quote: "這一段是根據一般電腦科學知識的推論，不是官方報告的內容——原始報告完全沒有解釋這個機制細節。"
    importance: 6
    status: normal

  - id: c7
    role: mechanism
    text: 平行評估是把多個問題疊成一個 batch 一起送進 GPU 算，幾乎跟丟一題所花的時間差不多；嚴格說這不是真正單一次的 forward pass，而是「KV cache 省掉重複計算」加上「batch 化省掉排隊等待」兩個技巧疊加後，在體感延遲上表現得像一次算完
    source_quotes:
      - "**機制二是平行評估**，把多個問題一起送進 GPU 算，而不是排隊一題一題算。GPU 本質上擅長「同時對一堆數字做一樣的運算」，把三題疊成一個 batch，幾乎跟丟一題所花的時間差不多。"
      - "嚴格說，這不是真正單一次的 forward pass，而是「KV cache 省掉重複計算」加上「batch 化省掉排隊等待」兩個技巧疊加後，在體感延遲上表現得像一次算完。"
    anchor_type: 部落格推論
    qualifiers:
      - text: 這一段是 blog 根據一般電腦科學知識的推論，不是官方報告的內容，原始報告完全沒有解釋這個機制細節
        source_quote: "這一段是根據一般電腦科學知識的推論，不是官方報告的內容——原始報告完全沒有解釋這個機制細節。"
    importance: 7
    status: normal

  - id: c8
    role: evidence
    text: 開發者 Harsha Gundala 沒有重新訓練模型，只用現成的 Qwen2.5，搭配「平行評估 schema」加上「單一 KV cache」，就做出比逐 token 解碼快 5.6 到 7.0 倍、100% schema 合法的效果；blog 認為這顯示部分速度與型別優勢可能來自工程手法，而不是 RLCD 訓練本身
    source_quotes:
      - "開發者 Harsha Gundala 沒有重新訓練模型，只用現成的 Qwen2.5，搭配「平行評估 schema」加上「單一 KV cache」這兩個工程技巧，就做出比逐 token 解碼快 5.6 到 7.0 倍、100% schema 合法的效果。這顯示部分速度與型別優勢，可能來自工程手法，而不是 RLCD 訓練本身。"
    anchor_type: 第三方實測
    comparison_target: 逐 token 解碼
    importance: 8
    status: normal

  - id: c9
    role: mechanism
    text: Constrained decoding（在生成時用文法或 schema 限制每一步只能選合法的 token）可以保證輸出符合 schema，但本身還是逐 token 生成，只是每一步候選詞被縮小：問 10 個問題，還是得跑 10 次以上的生成流程，不會自動變成一次全部算完
    source_quotes:
      - "Constrained decoding（在生成時用文法或 schema 限制每一步只能選合法的 token）確實可以保證輸出一定符合 schema"
      - "第一是速度：constrained decoding 本身還是逐 token 生成，只是每一步候選詞被縮小——問 10 個問題，還是得跑 10 次以上的生成流程，不會自動變成「一次全部算完」。"
    anchor_type: 部落格推論
    numeric_kind: non_comparative
    numeric_reason: 假設題設
    importance: 9
    status: normal

  - id: c10
    role: anchor
    text: 例子：貿易公司授信風險評估，與其問籠統的「這家貿易公司的授信風險高不高？」（財務體質、產業景氣、供應商集中度、過去還款紀錄全部混在一起），不如拆成營收成長穩定度評分、單一供應商集中度、產業景氣週期位階、過去延遲付款紀錄、整體風險分級五題；問 5 題跟問 1 題的延遲幾乎沒有差，換來每個判斷的來源都可追溯、可拆解，可以自己寫程式碼用權重去組合這些子分數
    source_quotes:
      - "假設情境是一家貿易公司的授信風險評估：與其問一個籠統的問題「這家貿易公司的授信風險高不高？」——這個問題藏了太多子判斷，財務體質、產業景氣、供應商集中度、過去還款紀錄全部混在一起，模型很難給出乾淨、可拆解的答案——不如拆成："
      - "Q1 (Score, 1-5): 近三年營收成長穩定度評分"
      - "Q2 (Noul):       是否有單一供應商佔比超過 60% 的集中度風險"
      - "Q3 (Score, 1-5): 產業景氣週期位階評分(景氣循環底部=1,高點=5)"
      - "Q4 (Noul):       過去 12 個月是否有延遲付款紀錄"
      - "Q5 (Choice):     整體風險分級 -> [低風險, 中風險, 高風險, 需人工覆核]"
      - "因為平行評估，問 5 題跟問 1 題的延遲幾乎沒有差，但換來的是每個判斷的來源都可追溯、可拆解，可以自己寫程式碼用權重去組合這些子分數，而不是把整個判斷邏輯的黑盒子丟給模型。"
    anchor_type: 部落格舉例
    numeric_kind: non_comparative
    numeric_reason: 示範題
    qualifiers:
      - text: blog 後文回頭檢查 Q1「近三年營收成長穩定度評分」：判斷「穩定」通常需要比較多年數字的變動幅度、排除單次異常值，可能已經藏了推理，該由程式碼先算好統計量（例如變異係數），Jev 只做更淺層的判斷
        source_quote: "重新檢查前面舉的 Q1「近三年營收成長穩定度評分」——要判斷「穩定」通常需要比較多年數字的變動幅度、排除單次異常值的干擾，這可能已經藏了推理。如果是這樣，該由程式碼先算好統計量（例如變異係數），Jev 只負責「看到這個已經算好的統計量，判斷算不算穩定」這種更淺層的判斷。"
    importance: 10
    status: normal

  - id: c11
    role: mechanism
    text: 拆解有兩件獨立的事：任務能不能被拆成多個獨立子判斷（不是每個任務都能乾淨拆開）；拆出來的每一個子問題，本身要不要做多步驟推理，即使只是單一小問題
    source_quotes:
      - "這是兩件獨立的事：任務能不能被拆成多個獨立子判斷，不是每個任務都能乾淨拆開；拆出來的每一個子問題，本身要不要做多步驟推理，即使只是單一小問題。"
    anchor_type: 部落格判斷
    importance: 11
    status: normal

  - id: c12
    role: mechanism
    text: Jev 是非自回歸、單次前向傳播，不像自回歸 LLM 那樣可以先生成一段思考過程（chain-of-thought：先把中間推理步驟講出來，當作暫存的草稿紙）；它直接從輸入一步跳到輸出，結構上更接近一個分類器，而不是一個會「想過一輪」才回答的推理引擎
    source_quotes:
      - "接回前面的架構機制——Jev 是非自回歸、單次前向傳播，它不像自回歸 LLM 那樣，可以先生成一段思考過程（業界說的 chain-of-thought，思維鏈：先把中間推理步驟講出來，當作一個暫存的草稿紙，再根據這個草稿紙生成最終答案）。Jev 沒有這個草稿紙機制，它是直接從輸入一步跳到輸出，結構上更接近一個分類器（input 特徵映射到 output 標籤），而不是一個會「想過一輪」才回答的推理引擎。"
    anchor_type: 部落格推論
    qualifiers:
      - text: 這段架構推論報告本身沒有明講，是 blog 根據已知機制做的推論
        source_quote: "這段架構推論報告本身沒有明講，是根據前面已知的機制做的推論。"
    importance: 12
    status: normal

  - id: c13
    role: evidence
    text: 獨立測試方 Every 明確觀察到，Jev 在「需要注意到主張不成立」這種深思型判斷上會漏掉：需要反覆推敲、質疑表面說法這種多步驟推理的子任務，Jev 表現不好
    source_quotes:
      - "有一個第三方觀察可以佐證這個推論方向：Every 這個獨立測試方明確觀察到，Jev 在「需要注意到主張不成立」這種深思型判斷上會漏掉——需要反覆推敲、質疑表面說法這種多步驟推理的子任務，Jev 表現不好。"
    anchor_type: 第三方實測
    importance: 13
    status: normal

  - id: c14
    role: mechanism
    text: 一個任務適不適合拆給單次前向傳播的模型做，取決於拆出來的每一個原子問題，是不是可以在不需要中間推理草稿的情況下直接判斷；如果連拆到最小的那個子問題都需要「先這樣想、再那樣想」，那不管拆得多細都不適合
    source_quotes:
      - "更精確的判斷規則是：一個任務適不適合拆給 Jev 這種單次前向傳播的模型做，取決於拆出來的每一個原子問題，是不是可以在「不需要中間推理草稿」的情況下直接判斷。如果連拆到最小的那個子問題，答案本身都需要「先這樣想、再那樣想」才能得出，那不管拆得多細，Jev 都不適合。"
    anchor_type: 部落格判斷
    importance: 14
    status: normal

  - id: c15
    role: anchor
    text: 回頭看「近三年營收成長穩定度評分」這題：判斷「穩定」通常需要比較多年數字的變動幅度、排除單次異常值的干擾，可能已經藏了推理；這時該由程式碼先算好統計量（例如變異係數），Jev 只負責看到這個算好的統計量、判斷算不算穩定
    source_quotes:
      - "重新檢查前面舉的 Q1「近三年營收成長穩定度評分」——要判斷「穩定」通常需要比較多年數字的變動幅度、排除單次異常值的干擾，這可能已經藏了推理。如果是這樣，該由程式碼先算好統計量（例如變異係數），Jev 只負責「看到這個已經算好的統計量，判斷算不算穩定」這種更淺層的判斷。"
    anchor_type: 部落格舉例
    importance: 15
    status: normal

  - id: c16
    role: mechanism
    text: 拆淺是官方 meta-rule「避免問可由程式計算的東西」的延伸，只是從「數量」的角度推進到「深度」的角度
    source_quotes:
      - "這其實是官方 meta-rule「避免問可由程式計算的東西」這條原則的延伸，只是從「數量」的角度推進到「深度」的角度。"
    anchor_type: 部落格判斷
    importance: 16
    status: normal

  - id: c17
    role: evaluation
    text: blog 認為思維鏈能力來自「能不能生成中間過程」這個架構特性，不是模型大小或訓練方法決定的：任何非自回歸、單次映射的模型，不只 Jev，天生都缺乏這個能力；遇到這類模型時，第一件事就是檢查任務是否偷偷藏了需要多步驟推理的部分
    source_quotes:
      - "這條規則的更底層原理是，思維鏈能力來自「能不能生成中間過程」這個架構特性，不是模型大小或訓練方法決定的——任何非自回歸、單次映射的模型，不只 Jev，天生都缺乏這個能力，遇到這類模型時，第一件事就是檢查任務是否偷偷藏了需要多步驟推理的部分。"
    anchor_type: 部落格推論
    importance: 17
    status: normal

  - id: c18
    role: evaluation
    text: KV cache 加 batch 化不是魔法，而是兩個業界通用技巧疊加的體感效果；vLLM、Anthropic API 等任何需要處理大量帶共同前綴請求的系統都用得到，之後評估任何宣稱「超快」的 AI 服務時，都可以先猜測背後是不是靠這個組合技
    source_quotes:
      - "不是魔法，是「共用部分只算一次」（KV cache）加上「多個請求疊在一起丟進 GPU」（batch 化）兩個業界通用技巧疊加的體感效果。這個原理不只 Jev 用得到，vLLM、Anthropic API 等任何需要處理大量帶共同前綴請求的系統都用得到——理解這個原理，之後評估任何宣稱「超快」的 AI 服務時，都可以先猜測背後是不是靠這個組合技。"
    anchor_type: 部落格判斷
    qualifiers:
      - text: 對 Jev 而言，用 KV cache 加 batch 化解釋它的速度是 blog 根據一般電腦科學知識的推論，原始報告完全沒有解釋這個機制細節
        source_quote: "這一段是根據一般電腦科學知識的推論，不是官方報告的內容——原始報告完全沒有解釋這個機制細節。"
    importance: 18
    status: normal
```

## 名詞補充（通用知識，非 blog 內容）

- 變異係數（coefficient of variation）：標準差除以平均值，用來衡量一組數字相對於平均值的波動程度。
