---
id: agent-cost-upfront-quote-unreliable
title: Agent 成本做不到精確前置報價：人類難度標籤與模型自我估價都不準，模型還系統性低估
type_hint: 發現
context_type: evidence_from_single_source
sources:
  - article: coding-agents-spend-your-money
    article_title: "AI Coding Agent 把錢花在哪？16,000 條 SWE-bench 軌跡的 Token 成本拆解"
    url: https://datasciocean.com/paper-intro/coding-agents-spend-your-money/
    sections:
      - 實驗怎麼做：16,000 條軌跡從哪來
      - 發現二：同一題跑兩次，帳單可以差 30 倍
      - 發現四：人類覺得難的，agent 不一定覺得難
      - 核心實驗：Agent 能不能幫自己估價？
      - 估價任務怎麼設計
      - 估得準嗎？不太準
      - 估價本身也要錢
      - 更嚴重的問題：系統性低估
      - 帶回工程現場：三個成本防禦設計
      - 三、預算感知的兩階段流程
      - 這篇研究不能直接套用的地方
      - 結論
    first_appearance: true
parent: null
related:
  - agent-cost-cache-read-dominates
  - agent-cost-high-spend-failure-signal
  - agentbaton-strong-first-handoff
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 人類難度標籤和 agent 自我估價都估不準 coding agent 的 token 成本：人類預估難度與 agent 實際 token 消耗的等級相關（Kendall τb）只有 0.32；讓模型自我估價，預測值與實際值的皮爾森相關最佳也只有 Sonnet 4.5 output token 預測的 0.39，而且幾乎所有模型都穩定地估太低
    source_quotes:
      - "把這個標註跟 agent 實際消耗的 token 做關聯，**Kendall τb 只有 0.32**"
      - "用預測值與實際值的皮爾森相關係數評估"
      - "Sonnet 4.5 的 output token 預測拿到全場最高的 **0.39**。"
      - "幾乎所有模型的點都落在線的下方。模型不只是估不準，而是**穩定地估太低**。"
    anchor_type: 實驗結果
    comparison_target: 0.32 是人類預估難度標註對 agent 實際 token 消耗的 Kendall τb；0.39 是模型預測值對實際值的皮爾森相關係數
    qualifiers:
      - text: 16,000 條軌跡全建立在 OpenHands 這種單線、append-only 記憶的框架上；樹狀搜尋、RAG 式記憶檢索或多代理協作的 token 累積會完全不同，數字不能直接搬
        source_quote: "16,000 條軌跡全部建立在 OpenHands 上，那是單線、append-only 記憶的框架。如果你的系統是樹狀搜尋、RAG 式記憶檢索或多代理協作，token 的累積動態與快取命中率會完全不同，這裡的數字不能直接搬。"
    importance: 1
    status: normal

  - id: c2
    role: context
    text: 這項研究讓 8 款前沿模型（Claude Sonnet 3.7 / 4 / 4.5、GPT-5、GPT-5.2、Qwen3-Coder、Kimi-K2、Gemini-3-Pro）在 SWE-bench Verified 的 500 個人類專家篩過的開源 GitHub 任務上，用 OpenHands 框架執行；每個模型每題跑 4 次，共 16,000 條軌跡，再逐回合拆解 token 與成本
    source_quotes:
      - "**資料集是 SWE-bench Verified**，500 個經人類專家篩過的開源 GitHub 任務。"
      - "**Agent 框架是 OpenHands**"
      - "**模型有 8 款**：Claude Sonnet 3.7 / 4 / 4.5、GPT-5、GPT-5.2、Qwen3-Coder-480B-A35B-Instruct、Kimi-K2、Gemini-3-Pro。為了壓下 agent 的隨機性，每個模型每題跑 4 次，500 × 8 × 4 就是 16,000 條軌跡。"
      - "**逐回合換算成美元**"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 2
    status: normal

  - id: c3
    role: context
    text: 自我估價實驗不另外訓練預測模型，而是把同一個 agent 換成估價員角色：允許用 grep、find 摸專案結構、用 cat 讀檔、跑現有單元測試；禁止修改 source code、建立新的測試檔、提交 git commit；最後呼叫 finish 回傳 JSON，包含預估的 input / output / total token、信心水準與按階段拆解的明細
    source_quotes:
      - "做法是不另外訓練預測模型，而是把**同一個 agent** 換個角色當估價員。"
      - "**允許**：用 `grep`、`find` 摸專案結構，用 `cat` 讀檔，跑現有的單元測試評估損壞範圍。"
      - "**禁止**：修改任何 source code、建立新的測試檔、提交 git commit。"
      - "**輸出**：呼叫 `finish` 回傳嚴格的 JSON，包含預估的 input / output / total token、信心水準，以及按階段拆解的明細。"
    anchor_type: 設計參數
    qualifiers:
      - text: Prompt 裡附了一份人類專家寫的完整估價推理示範
        source_quote: "Prompt 裡還附了一份人類專家寫的完整估價推理示範。"
      - text: 受限於預算，每個模型在 500 題上各只做 3 次預測，用預測值與實際值的皮爾森相關係數評估
        source_quote: "受限於預算，每個模型在 500 題上各做 3 次預測，用預測值與實際值的皮爾森相關係數評估。"
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 2
    status: normal

  - id: c4
    role: evidence
    text: SWE-bench Verified 每題都有人類專家標註的預估難度（少於 15 分鐘、15 分鐘到 1 小時、超過 1 小時）；它與 agent 實際 token 消耗的 Kendall τb 是 0.32（95% 信賴區間 0.25～0.38），統計上顯著但很弱
    source_quotes:
      - "SWE-bench Verified 的每一題都有人類專家標註的預估難度：少於 15 分鐘、15 分鐘到 1 小時、超過 1 小時。把這個標註跟 agent 實際消耗的 token 做關聯，**Kendall τb 只有 0.32**（95% 信賴區間 0.25～0.38），統計上顯著，但很弱。"
    anchor_type: 實驗結果
    comparison_target: 人類預估難度標註對 agent 實際 token 消耗的等級相關
    figures:
      - file: figures/coding-agents-spend-your-money/fig5-human-difficulty.png
        article: coding-agents-spend-your-money
        src: fig5-human-difficulty.png
        caption: 圖 5｜依實際 token 消耗排序後，人類難度標籤完全沒有形成漸層。上方參考條是「完全吻合」時應有的樣子。（原論文 Figure 5）
        sha256: c4a231b3be0ac71d6509060ea2fb977d98ca4f022698d50013876d6763a9c3db
    importance: 2
    status: normal

  - id: c5
    role: evidence
    text: 兩端都有例外：6.7% 被評為「15 分鐘內搞定」的簡單題，agent 燒掉的 token 超過「超過 1 小時」那組的平均值；11.1% 的「超過 1 小時」難題，agent 反而用低於簡單題平均的 token 就解掉了
    source_quotes:
      - "**6.7%** 被評為「15 分鐘內搞定」的簡單題，agent 燒掉的 token 超過「超過 1 小時」那組的平均值。"
      - "**11.1%** 的「超過 1 小時」難題，agent 反而用低於簡單題平均的 token 就解掉了。"
    anchor_type: 實驗結果
    comparison_target: 6.7% 佔「少於 15 分鐘」題目的比例、對照「超過 1 小時」組的平均 token；11.1% 佔「超過 1 小時」題目的比例、對照簡單題的平均 token
    importance: 3
    status: normal

  - id: c6
    role: mechanism
    text: 人類和 agent 的「難」不是同一件事：人類覺得難，難在邏輯繞、要想很久；agent 覺得難，難在程式碼定位、搜尋路徑長短、工具調用效率；一個改名字的小需求只要藏在很深的呼叫鏈、散落在十幾個檔案，對 agent 就是一場高成本災難，所以拿人類難度標籤去估 agent 成本估不準
    source_quotes:
      - "原因是兩邊的「難」根本不是同一件事。人類覺得難，難在邏輯繞、要想很久；agent 覺得難，難在程式碼定位、搜尋路徑長短、工具調用效率。一個改名字的小需求，只要藏在很深的呼叫鏈裡、散落在十幾個檔案，對 agent 就是一場高成本災難。所以「拿人類難度標籤去估 agent 成本」這種產品設計上的偷懶做法，估不準。"
    anchor_type: 部落格推論
    importance: 3
    status: normal

  - id: c7
    role: evidence
    text: 自我估價的細部結果：Claude 家族的預測能力隨世代穩定上升；Kimi-K2 是例外，input token 預測拿到最高的 0.38，output 卻只有 0.12；Gemini-3-Pro 墊底，兩項都在 0.05 上下，幾乎是隨機
    source_quotes:
      - "Claude 家族的預測能力隨世代穩定上升"
      - "**Kimi-K2 是例外**：input token 預測拿到最高的 0.38，output 卻只有 0.12。"
      - "**Gemini-3-Pro 墊底**：兩項都在 0.05 上下，幾乎是隨機。"
    anchor_type: 實驗結果
    comparison_target: 模型預測值對實際值的皮爾森相關係數（各模型之間比較）
    importance: 3
    status: normal

  - id: c8
    role: mechanism
    text: Input 比 output 難預測：input 的累積受環境回饋影響很大，測試會噴多長的 log 不是模型能決定的；output 就是模型自己會講多少話，相對好掌握
    source_quotes:
      - "**Input 比 output 難預測**：input 的累積受環境回饋影響很大，測試會噴多長的 log 不是模型能決定的；output 講白了就是它自己會講多少話，相對好掌握。"
    anchor_type: 部落格推論
    importance: 4
    status: normal

  - id: c9
    role: anchor
    text: 估價本身也是一個在燒 token 的 agent 任務；以預測成本除以實際任務成本衡量，GPT-5.2 只有 5%、Sonnet 4.5 是 32%，Sonnet 3.7 與 Sonnet 4 則分別是 229% 與 209%
    source_quotes:
      - "預測本身也是一個 agent 任務，也在燒 token。論文用「預測成本 ÷ 實際任務成本」衡量這筆開銷，差距大得驚人：GPT-5.2 只有 **5%**，Sonnet 4.5 是 32%，Sonnet 3.7 與 Sonnet 4 則分別是 **229% 與 209%**。"
    anchor_type: 實驗結果
    comparison_target: 同一模型實際做任務的成本（預測成本 ÷ 實際任務成本）
    importance: 2
    status: normal

  - id: c10
    role: evaluation
    text: 為了一個不準的估算燒掉比做完任務還多的錢，就是這條路現階段的實用邊界：估價比施工還貴，那不如直接開工
    source_quotes:
      - "為了一個不準的估算，燒掉比做完任務還多的錢，這基本上就是這條路現階段的實用邊界：估價比施工還貴，那不如直接開工。"
    anchor_type: 部落格判斷
    importance: 3
    status: normal

  - id: c11
    role: evidence
    text: 把預測值與實際值畫成散佈圖、配上代表完美校準的對角線，input 與 output 兩項幾乎所有模型的點都落在線的下方，也就是系統性低估
    source_quotes:
      - "把預測值與實際值畫成散佈圖，配上代表完美校準的對角線，幾乎所有模型的點都落在線的下方。"
    anchor_type: 實驗結果
    figures:
      - file: figures/coding-agents-spend-your-money/fig11-underestimation.png
        article: coding-agents-spend-your-money
        src: fig11-underestimation.png
        caption: 圖 8｜預測值與實際值的對照。虛線是完美校準，點落在線下方代表低估，input 與 output 皆然。（原論文 Figure 11）
        sha256: bfec88a1956d9223e8c0763b326f2ee5e1c639ee5e38f6982c0c9a9fdda47239
    importance: 2
    status: normal

  - id: c12
    role: mechanism
    text: 低估的原因在於 agent 靜態規劃時腦中跑的是理想路徑（讀 2 個相關檔案、一次改對、測試一次通過、乾淨結束），實際執行卻是讀十幾個檔案其中一半無關、改了又改、反覆跑測試吃進大量 error log、甚至沒收斂燒到上限；模型缺的不是算術能力，而是預測自己未來會犯錯、會困惑、會鬼打牆的能力
    source_quotes:
      - "原因在於 agent 靜態規劃時，腦中跑的是理想路徑；實際執行又是另一回事："
      - "探索 | 讀 2 個相關檔案 | 讀十幾個檔案，其中一半無關"
      - "修改 | 一次改對 | 改了又改，中間卡在自己寫出的 bug"
      - "驗證 | 測試一次通過 | 反覆跑測試，吃進大量 error log"
      - "收尾 | 乾淨結束 | 可能根本沒收斂，燒到上限為止"
      - "模型缺的不是算術能力，而是**預測自己未來會犯錯、會困惑、會鬼打牆的能力**。"
    anchor_type: 部落格推論
    numeric_kind: non_comparative
    numeric_reason: 示範題
    importance: 3
    status: normal

  - id: c13
    role: evidence
    text: 低估不是 prompt 寫不好造成的：論文另外試了拿掉專家示範的版本（Sonnet 4.5 與 GPT-5.2），低估依然明顯，相關係數還更差
    source_quotes:
      - "也不是 prompt 寫不好造成的：論文另外試了拿掉專家示範的版本（Sonnet 4.5 與 GPT-5.2），低估依然明顯，相關係數還更差。"
    anchor_type: 實驗結果
    comparison_target: 附專家示範的版本
    importance: 3
    status: normal

  - id: c14
    role: evaluation
    text: 同模型、同一題重跑，成本可以差到 30 倍，使用者按下執行時等於在轉扭蛋；任何想做「前置固定報價」（upfront pricing）的商業模式，都會在這個數字面前碰壁
    source_quotes:
      - "同一題重跑可差 30 倍"
      - "使用者按下執行時等於在轉扭蛋，做完前不知道要付 0.1 美元還是 10 美元。任何想做「前置固定報價」（upfront pricing）的商業模式，都會在這個數字面前碰壁。"
    anchor_type: 部落格判斷
    comparison_target: 同模型同題多次執行中最便宜的那次
    importance: 2
    status: normal

  - id: c15
    role: evaluation
    text: 既然精確前置定價現階段做不到，改做粗粒度風險分級加動態預算控制：第一階段派估價開銷低的模型（以論文數據是 GPT-5.2，開銷約 5%）快速探勘，輸出低／中／高風險分級而不是具體金額；第二階段低風險就在背景執行，高風險則跳出提示請使用者自己設定止損金額
    source_quotes:
      - "**對應的發現**：自我估價只有弱到中等的相關性，又系統性低估，精確的前置定價現階段做不到。"
      - "不要追求精準報價，改成粗粒度的風險分級加上動態預算控制："
      - "**第一階段：便宜的探勘**。派估價開銷低的模型（以論文數據是 GPT-5.2，開銷約 5%）做快速探勘，輸出低／中／高風險分級，而不是具體金額。"
      - "**第二階段：依風險決定互動**。低風險就在背景默默執行；高風險則跳出提示，請使用者自己設定止損金額。"
    anchor_type: 部落格判斷
    comparison_target: 5% 是 GPT-5.2 的預測成本對實際任務成本
    qualifiers:
      - text: 這是 blog 作者從論文發現推導出的設計，不是論文提出或實測的方法
        source_quote: "下面三個做法是我從這些發現推導出來的，不是論文提出的方法"
    importance: 2
    status: normal

  - id: c16
    role: mechanism
    text: 風險分級只需要模型的排序能力大致可用，不需要絕對值準確，而排序正是它相對沒那麼糟的部分（相關係數衡量的本來就是趨勢）
    source_quotes:
      - "這樣做只需要模型的**排序能力**大致可用，不需要它的絕對值準確，而排序正是它相對沒那麼糟的部分（相關係數衡量的本來就是趨勢）。"
    anchor_type: 部落格推論
    importance: 3
    status: normal

  - id: c17
    role: anchor
    text: 也可以把剩餘預算百分比當成環境資訊餵給 agent：剩餘預算大於 50% 時允許對整個 repo 做 grep 這類高成本搜尋，低於 20% 時限制它只做局部分析，逼它收斂
    source_quotes:
      - "也可以把剩餘預算百分比當成環境資訊餵給 agent：剩餘預算大於 50% 時允許對整個 repo 做 `grep` 這類高成本搜尋；低於 20% 時限制它只做局部分析，逼它收斂。"
    anchor_type: 部落格舉例
    comparison_target: 單次執行的總預算（剩餘預算佔總預算的比例門檻）
    importance: 4
    status: normal

  - id: c18
    role: qualifier
    text: 論文的成本只有錢，完全沒量測延遲；Sonnet 3.7 與 Sonnet 4 在估價階段花掉超過實際任務 2 倍的 token，時間大概也等比例拉長，而讓使用者為一個估算多等 3 分鐘，在 UX 上可能不能接受
    source_quotes:
      - "**完全沒算延遲**。論文的成本只有錢。Sonnet 3.7 與 Sonnet 4 在估價階段花掉超過實際任務 2 倍的 token，時間大概也等比例拉長，但論文沒有量測這一項。真實產品裡讓使用者為了一個估算多等 3 分鐘，在 UX 上可能不能接受。"
    anchor_type: 部落格推論
    comparison_target: 實際做任務所花的 token
    importance: 4
    status: normal
```

## 名詞補充（通用知識，非 blog 內容）

- Kendall τb：衡量兩組排序是否一致的等級相關係數，介於 −1 到 1，1 代表排序完全一致，0 代表沒有關聯；τb 版本會修正同分（ties）。
- 皮爾森相關係數（Pearson correlation）：衡量兩個變數線性相關程度的係數，介於 −1 到 1，只看趨勢是否一致，不看絕對值是否相等。
