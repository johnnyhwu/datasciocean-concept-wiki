---
id: jev-speedup-claims-confounds
title: Jev 官方頭條的快 193.6 倍、便宜 444.6 倍是官網最佳案例，不是平均值；看任何效能對比數字之前，先問分母怎麼選、評測方法有沒有讓某一方吃虧、參考答案會不會偏袒某一方
type_hint: 判斷
context_type: bound_to_source
sources:
  - article: jev-overview
    article_title: "TypeSafe AI 的 Jev 號稱快 193.6 倍？第三方實測只到約 25 倍"
    url: https://datasciocean.com/ai-concept/jev-overview/
    sections:
      - 前言
      - 三種輸出型別：Choice / Score / Noul
      - 官方頭條數字怎麼算出來的
      - 「一致率」是什麼意思，為什麼不等於「對不對」？
      - 拆開混淆變因（confound）
      - 第三方獨立驗證的實際數字
      - 可持續性存疑
      - 「一致率」不等於「對不對」
      - Confound（混淆變因）的識別習慣
      - 結論
    first_appearance: true
parent: null
related:
  - jev-decision-layer-overview
  - rlcd-proper-scoring-reward
  - single-pass-wide-cheap-not-deep
  - lightweight-model-tradeoff-error-cost
  - baseline-who-built-it
  - ragu-results-peeling-confounds
  - decisionrag-speedup-deployment-fairness
  - videojev-speedup-vs-thinking
  - parsebench-leaderboard-discount
  - compaction-savings-assumed-discount
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: Jev 官方最常被引用的快 193.6 倍、便宜 444.6 倍，是官網上的最佳案例（best case），不是平均值；任何效能對比數字出現之前，先問三個問題：分母怎麼選的？評測方法本身有沒有讓某一方吃虧？參考答案的選擇會不會系統性偏袒某一方？
    source_quotes:
      - "官方最常被引用的兩個數字是快 193.6 倍、便宜 444.6 倍，這是官網上的最佳案例（best case），不是平均值。"
      - "官方的頭條數字很聳動：比前沿大模型快 193.6 倍、便宜 444.6 倍"
      - "任何效能對比數字出現之前，先問三個問題：分母怎麼選的？評測方法本身有沒有讓某一方吃虧，例如被迫用不自然的方式跑？參考答案的選擇會不會系統性偏袒某一方？"
    anchor_type: 部落格判斷
    comparison_target: 前沿大模型（官網最佳案例）
    qualifiers:
      - text: 官方 4-workflow benchmark 和多個獨立第三方測試也都證實了 Jev 效率優勢的方向不假，只是幅度被大幅美化
        source_quote: "官方公布的 4-workflow benchmark 和多個獨立第三方測試也都證實了它的效率優勢方向不假——只是幅度被大幅美化。"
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
    role: anchor
    text: 官網的速度數字是 Jev 端到端延遲 70 到 500 毫秒，對比前沿模型的 3 到 329 秒；成本是 Jev 輸入 $0.042/MTok、輸出免費，拿去對比某個更貴的模型算出 444.6 倍
    source_quotes:
      - "速度方面，端到端延遲（70 到 500 毫秒）對比前沿模型的 3 到 329 秒"
      - "成本方面，Jev 輸入 $0.042/MTok、輸出免費，拿去對比某個更貴的模型算出 444.6 倍"
    anchor_type: 官方宣稱
    comparison_target: 前沿模型（速度）；某個更貴的模型（成本，確切分母未講清楚）
    qualifiers:
      - text: 官方沒有把 444.6 倍的確切分母模型講清楚，只知道是官網最佳案例
        source_quote: "但官方沒有把這個數字的確切分母模型講清楚，只知道是官網最佳案例。"
      - text: 如果 TypeSafe 之後漲價，238x/444.6x 這類倍數會直接縮水
        source_quote: "如果 TypeSafe 之後漲價，238x/444.6x 這類倍數會直接縮水"
    importance: 3
    status: normal

  - id: c4
    role: anchor
    text: 193.6 倍對應的是拿 Jev 最快的一次去除前沿模型最慢的一次算出來的，分子分母都挑了對自己最有利的極端值
    source_quotes:
      - "193.6 倍對應的是拿 Jev 最快的一次去除前沿模型最慢的一次算出來的，分子分母都挑了對自己最有利的極端值。"
    anchor_type: 部落格考證
    comparison_target: 前沿模型最慢的一次
    importance: 17
    status: pending_author_confirmation

  - id: c5
    role: evidence
    text: 官方自己做的 4-workflow benchmark（security incident、agent-trace observability、invoice processing、customer service）比較接近平均表現：Jev 一致率 67.8%、單次成本 $0.0004、延遲 0.4s；GPT-5.6 Terra 67.9%、$0.0304；GPT-5.6 Sol 74.1%、$0.0836；Claude Opus 5 73.1%、$0.1761；三個前沿模型的延遲在 10–38s 區間內
    source_quotes:
      - "更有意義的數字，是官方自己做的 4-workflow benchmark（security incident、agent-trace observability、invoice processing、customer service），比較接近平均表現，而不是最佳案例："
      - "Jev | 67.8% | $0.0004 | 0.4s"
      - "GPT-5.6 Terra | 67.9% | $0.0304 | 10–38s 區間內"
      - "GPT-5.6 Sol | 74.1% | $0.0836 | 10–38s 區間內"
      - "Claude Opus 5 | 73.1% | $0.1761 | 10–38s 區間內"
    anchor_type: 官方宣稱
    comparison_target: GPT-5.6 Terra、GPT-5.6 Sol、Claude Opus 5
    qualifiers:
      - text: 一致率的參考答案不是人工標註的真值，而是用 GPT-6 Astra 跟 Fable 5.1 兩個模型的平均答案當標準答案
        source_quote: "這張表裡 67.8% 一致率的「參考答案」不是人工標註的真值（ground truth），而是用 GPT-6 Astra 跟 Fable 5.1 兩個模型的平均答案當標準答案。"
      - text: 四個 workflow 是官方自家設計，可能偏向對 Jev 有利的任務類型
        source_quote: "Workflow 自家設計 | 整體 67.8% 一致率 | 可能偏向對 Jev 有利的任務類型"
      - text: System One adapter 拖慢對手這個 confound 影響延遲與成本倍數，可能高估 Jev 相對優勢
        source_quote: "System One adapter 拖慢對手 | 延遲/成本倍數 | 可能高估 Jev 相對優勢"
    importance: 4
    status: normal

  - id: c6
    role: evidence
    text: 從官方 4-workflow 換算，Jev 對比 GPT-5.6 Sol 約快 25–95 倍、便宜約 209 倍，一致率 67.8% 對比 74.1%
    source_quotes:
      - "官方 4-workflow | 自訂 benchmark，對比 Sol | ~25–95x | ~209x | 67.8%（對比 74.1%）"
    anchor_type: 部落格考證
    comparison_target: GPT-5.6 Sol
    qualifiers:
      - text: System One adapter 拖慢對手這個 confound 影響延遲與成本倍數，可能高估 Jev 相對優勢
        source_quote: "System One adapter 拖慢對手 | 延遲/成本倍數 | 可能高估 Jev 相對優勢"
      - text: 一致率的參考答案不是人工標註的真值，而是用 GPT-6 Astra 跟 Fable 5.1 兩個模型的平均答案當標準答案
        source_quote: "這張表裡 67.8% 一致率的「參考答案」不是人工標註的真值（ground truth），而是用 GPT-6 Astra 跟 Fable 5.1 兩個模型的平均答案當標準答案。"
    importance: 5
    status: normal

  - id: c7
    role: mechanism
    text: 官方 benchmark 裡 Jev 的「準確率」本質上量的是 Jev 的答案跟 GPT-6 Astra、Fable 5.1 有多像，不是客觀上對不對；如果 Jev 跟裁判模型因為同樣的原因答錯（shared errors，共享誤差），這個方法完全偵測不出來；任何用另一個模型的輸出當 ground truth 的 benchmark，測出來的都是「像不像裁判」，不是「客觀對不對」
    source_quotes:
      - "這代表 Jev 的「準確率」本質上量的是「Jev 的答案跟這兩個前沿模型有多像」，不是「Jev 的答案客觀上對不對」——如果 Jev 跟這兩個模型都因為同樣的原因答錯（shared errors，共享誤差），這個方法完全偵測不出來。任何用「另一個模型的輸出」當 ground truth 的 benchmark，測出來的都是「像不像裁判」，不是「客觀對不對」。"
      - "而是用 GPT-6 Astra 跟 Fable 5.1 兩個模型的平均答案當標準答案"
    anchor_type: 部落格判斷
    numeric_kind: non_comparative
    numeric_reason: 名稱
    importance: 6
    status: normal

  - id: c8
    role: context
    text: confound（混淆變因）指同時影響你想比較的兩個東西、卻沒有被你控制住的第三方變因，導致觀察到的差異可能根本不是以為的原因造成的；經典例子是喝咖啡的人得心臟病比例較高，但真正病因可能是喝咖啡的人裡吸菸比例也較高
    source_quotes:
      - "精確定義是：一個 confound 指同時影響你想比較的兩個東西、卻沒有被你控制住的第三方變因，導致觀察到的差異可能根本不是以為的原因造成的。經典例子是觀察到「喝咖啡的人得心臟病比例較高」，可能會下結論「咖啡導致心臟病」，但仔細查會發現喝咖啡的人裡吸菸比例也較高——吸菸才是真正病因"
    anchor_type: 背景說明
    importance: 7
    status: normal

  - id: c9
    role: mechanism
    text: blog 列出四個汙染官方數字的 confound：對手用標價、不用 cache/batch 折扣（影響 238x/444.6x 成本倍數，拆掉後真實倍數會顯著縮小）；System One adapter 拖慢對手（影響延遲與成本倍數，可能高估 Jev 相對優勢）；參考答案偏向 OpenAI/Anthropic 系（影響 67.8% 一致率，對 DeepSeek 系模型的差距可能被低估）；workflow 自家設計（可能偏向對 Jev 有利的任務類型）
    source_quotes:
      - "放回 Jev 的情境，有四個 confound 汙染了官方數字："
      - "對手用標價、不用 cache/batch 折扣 | 238x/444.6x 成本倍數 | 真實倍數會顯著縮小"
      - "System One adapter 拖慢對手 | 延遲/成本倍數 | 可能高估 Jev 相對優勢"
      - "參考答案偏向 OpenAI/Anthropic 系 | 67.8% 一致率 | 對 DeepSeek 系模型的差距可能被低估"
      - "Workflow 自家設計 | 整體 67.8% 一致率 | 可能偏向對 Jev 有利的任務類型"
    anchor_type: 部落格判斷
    comparison_target: 用標價計算的前沿模型（成本倍數）；被 System One adapter 包裝的對手模型（延遲倍數）
    importance: 8
    status: normal

  - id: c10
    role: evidence
    text: 官方拿 Jev 的 $0.042/MTok 對比 Claude Fable 5.1 的標價 $10/MTok 算出約 238 倍，但前沿模型廠商實際上都有 cache 折扣跟 batch 折扣，真實應用成本通常遠低於標價
    source_quotes:
      - "官方拿 Jev 的 $0.042/MTok 對比 Claude Fable 5.1 的**標價** $10/MTok 算出約 238 倍，但前沿模型廠商實際上都有 cache 折扣（重複用到的 context 部分算便宜很多，呼應前面提到的 KV cache 概念，這裡是同一個技巧在計費層面的體現）跟 batch 折扣，真實應用成本通常遠低於標價。"
    anchor_type: 部落格考證
    comparison_target: Claude Fable 5.1 的標價 $10/MTok
    qualifiers:
      - text: 如果 TypeSafe 之後漲價，238x/444.6x 這類倍數會直接縮水
        source_quote: "如果 TypeSafe 之後漲價，238x/444.6x 這類倍數會直接縮水"
    importance: 9
    status: normal

  - id: c11
    role: evidence
    text: 官方為了讓前沿模型也能輸出跟 Jev 一樣的機率格式，用了自己開源的 System One adapter 去包裝對手模型（這是相容性工具的名字，跟「System One Model」產品命名沒有實質關聯）；blog 認為這個 adapter 讓對手的呼叫方式變得不自然、顯得比原生使用時更慢更貴，等於拿「Jev 原生跑」對比「對手被迫穿上不合身的衣服跑」
    source_quotes:
      - "官方為了讓前沿模型也能輸出跟 Jev 一樣的機率格式，用了自己開源的 System One adapter 去包裝這些對手模型——這是一個相容性工具的名字，跟前言提到的「System One Model」產品命名沒有實質關聯"
      - "這個 adapter 本身會讓對手模型的呼叫方式變得不自然，讓對手顯得比原生使用時更慢更貴——等於拿「Jev 原生跑」對比「對手被迫穿上不合身的衣服跑」。"
    anchor_type: 部落格推論
    importance: 10
    status: normal

  - id: c12
    role: evidence
    text: 第三方獨立測試的速度與成本：Every（37 份文件、777 判斷）快 25 倍、便宜 580 倍（對比 Fable 5.1）；Good Start Labs（6,003 rubric checks）沒測速度，便宜 1.6 倍（對比 DeepSeek V4.1 Flash）；Near Here（50 筆真實 listing 審核）約快 5 倍
    source_quotes:
      - "Every | 37 份文件、777 判斷 | 25x（對比 Fable 5.1） | 580x（對比 Fable 5.1）"
      - "Good Start Labs | 6,003 rubric checks | （未測速度） | 1.6x（對比 DeepSeek V4.1 Flash）"
      - "Near Here | 50 筆真實 listing 審核 | 約 5x"
    anchor_type: 第三方實測
    comparison_target: Every 對比 Fable 5.1；Good Start Labs 對比 DeepSeek V4.1 Flash；Near Here（速度）對比較輕量的模型
    qualifiers:
      - text: Near Here 的約 5 倍是對比較輕量的模型
        source_quote: "Near Here 只有約 5 倍（對比較輕量的模型）"
      - text: Good Start Labs 的 1.6 倍成本優勢某種程度上是用犧牲一點準確率換來的：一致率比 DeepSeek 低 2 分
        source_quote: "Jev 比 DeepSeek 便宜 1.6 倍，聽起來划算，但一致率反而比 DeepSeek 低 2 分——1.6 倍的成本優勢某種程度上是用犧牲一點準確率換來的"
    importance: 11
    status: normal

  - id: c13
    role: evidence
    text: 第三方獨立測試的準確率：Every 瑕疵抓取 6/7（Fable 5.1 全中 7/7）；Good Start Labs 一致率 91.5%（對比 Fable 5.1），DeepSeek 是 93.5%；Near Here 96%（對比 Mistral Small 4 的 84%、Gemini 3.5 Flash-Lite 的 86%）
    source_quotes:
      - "瑕疵抓取：6/7（Fable 5.1 全中 7/7）"
      - "91.5%（對比 Fable 5.1）；DeepSeek 是 93.5%"
      - "96%（對比 Mistral Small 4 的 84%、Gemini 3.5 Flash-Lite 的 86%）"
    anchor_type: 第三方實測
    comparison_target: Every 對比 Fable 5.1；Good Start Labs 對比 DeepSeek；Near Here 對比 Mistral Small 4 與 Gemini 3.5 Flash-Lite
    importance: 12
    status: normal

  - id: c14
    role: evaluation
    text: 加速倍數高度依賴拿哪個模型當分母：Every 測出 25 倍（對比 Fable 5.1），Near Here 只有約 5 倍（對比較輕量的模型）；分母模型越重越慢，倍數自然越好看，這解釋了官方為什麼挑 193.6 倍這種極端值
    source_quotes:
      - "第一，「加速倍數」高度依賴拿哪個模型當分母——Every 測出 25 倍（對比 Fable 5.1），Near Here 只有約 5 倍（對比較輕量的模型）。分母模型越重越慢，倍數自然越好看，這解釋了官方為什麼挑 193.6 倍這種極端值。"
    anchor_type: 部落格判斷
    comparison_target: Every 對比 Fable 5.1；Near Here 對比較輕量的模型
    importance: 13
    status: normal

  - id: c15
    role: evaluation
    text: 獨立測試的準確率結果是「持平或略遜」，不是「贏過」：目前沒有任何一組獨立測試顯示 Jev 準確率贏過同級距的前沿大模型
    source_quotes:
      - "第二，獨立測試的準確率結果是「持平或略遜」，不是「贏過」——目前沒有任何一組獨立測試顯示 Jev 準確率贏過同級距的前沿大模型。"
    anchor_type: 部落格判斷
    qualifiers:
      - text: Near Here 的測試中 Jev 是 96%，高於 Mistral Small 4（84%）與 Gemini 3.5 Flash-Lite（86%）
        source_quote: "96%（對比 Mistral Small 4 的 84%、Gemini 3.5 Flash-Lite 的 86%）"
    importance: 14
    status: normal

  - id: c16
    role: evaluation
    text: 速度與成本優勢的方向是真的，但第三方獨立測試普遍落在 5 到 25 倍之間，遠不如官方頭條的 193.6 倍與 444.6 倍
    source_quotes:
      - "速度與成本優勢的方向也是真的，但第三方獨立測試普遍落在 5 到 25 倍之間，遠不如官方頭條的 193.6 倍與 444.6 倍。"
    anchor_type: 部落格判斷
    comparison_target: 官方頭條的 193.6 倍與 444.6 倍
    importance: 18
    status: pending_author_confirmation

  - id: c17
    role: evaluation
    text: 官方自己承認無法證明目前的定價沒有被補貼，$0.042/MTok 可能是拿種子輪資金在燒錢換市佔；如果 TypeSafe 之後漲價，238x/444.6x 這類倍數會直接縮水，第三方獨立測試的數字反而比較不受這個風險影響，因為那些是實測延遲與實際判斷品質
    source_quotes:
      - "官方自己承認無法證明目前的定價沒有被補貼——$0.042/MTok 這個價格，可能是拿種子輪資金在燒錢換市佔，不是真實反映服務成本的可持續價格。"
      - "如果 TypeSafe 之後漲價，238x/444.6x 這類倍數會直接縮水，第三方獨立測試的數字反而比較不受這個風險影響，因為那些是實測延遲與實際判斷品質，不是純粹的計費策略。"
    anchor_type: 部落格判斷
    comparison_target: 前沿模型（238x/444.6x 成本倍數的分母）
    importance: 16
    status: normal
```
