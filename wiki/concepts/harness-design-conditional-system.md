---
id: harness-design-conditional-system
title: Harness 沒有通用最佳解：同一個元件換模型、任務或視窗，效果方向就可能翻轉
type_hint: 發現
context_type: evidence_from_single_source
sources:
  - article: harness-design-coding-agents
    article_title: "Coding Agent Harness 怎麼設計？176 組實驗拆解上下文管理、規劃與 Bash vs 工具集"
    url: https://datasciocean.com/paper-intro/harness-design-coding-agents/
    sections:
      - 上下文管理：只壓縮中段，三塊積木組成五個等級
      - Coding Agent Harness 是什麼？為什麼「整包比較」回答不了怎麼設計
      - 一套從零寫起的模組化 Harness
      - 兩條模型軸、兩套基準、四檔視窗
      - 176 組設定是怎麼算出來的
      - 怎麼判斷差異是真的
      - 視窗越緊，價值越大
      - 實驗二：規劃對弱模型是鷹架，對強模型是煞車
      - 實驗三：工具集還是純 Bash，取決於模型與任務
      - 一張圖看懂交叉點
      - 限制與還沒回答的問題
      - 4. 把固定執行基底的防呆列為標配
      - 5. 評測時加入軌跡階段指標與最早失敗歸因
      - 結論
    first_appearance: true
parent: null
related:
  - context-mgmt-survival-staged-elision
  - planning-scaffold-vs-brake
  - toolset-vs-bash-capability-crossover
  - harness-tax-success-model-cost-harness
  - harness-component-ablations
  - harness-tuning-controlled-experiment
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: Harness 沒有通用最佳解：同一個元件，換一個模型、換一種任務、換一檔視窗，效果方向就可能翻轉；規劃在 30B 是「救命」、到 550B 和 Mistral 變成「省錢」，動作空間在 30B、120B 是工具集勝出、到 550B 變成 Bash 勝出，沒有一個元件的開關方向在所有模型上都一樣
    source_quotes:
      - "**Harness 沒有通用最佳解。** 同一個元件，換一個模型、換一種任務、換一檔視窗，效果方向就可能翻轉。"
      - "規劃那一列在 30B 是「救命」，到 550B 和 Mistral 變成「省錢」；動作空間那一列在 30B、120B 是「工具集勝出」，到 550B 變成「Bash 勝出」，Mistral 自己則在兩套任務之間分裂。這就是作者說的條件系統問題：沒有一個元件的開關方向在所有模型上都一樣。"
    anchor_type: 原作者解讀
    comparison_target: 同一個元件（規劃開或關、全工具集或純 Bash）在不同模型上的效果方向
    qualifiers:
      - text: 規劃與動作空間只在 T4 上下文管理、128k 視窗下消融，不是全因子設計
        source_quote: "**規劃與動作空間只在 T4／128k 下消融**，不是全因子設計。"
      - text: 結論綁定這一份實作：規劃只用了一種 Prompt 與更新機制、上下文管理只用一套固定門檻，論文沒有宣稱找到普遍最佳的 Harness
        source_quote: "**結論綁定這一份實作**：規劃只用了一種 Prompt 與更新機制，上下文管理也只用了一套固定門檻。論文估計的是這些具體實作的條件效果，沒有宣稱找到普遍最佳的 Harness。"
    figures:
      - file: figures/harness-design-coding-agents/diagrams/diagram-03-desktop.svg
        article: harness-design-coding-agents
        src: diagrams/diagram-03-desktop.svg
        caption: 圖 9｜規劃與動作空間的效應如何隨模型能力翻轉。（來源：本文依原始論文 Tables 3–7 與 §3.2、§4 整理繪製的概念圖）
        sha256: 1c3440485f4e4d7d61cb03eb50e241fcd0ab695bef610adfecde87c0533b847c
    importance: 1
    status: normal

  - id: c2
    role: context
    text: Coding Agent Harness 是包在語言模型外面、讓它能連續行動的那層執行軟體：組裝每回合的輸入、解析並執行工具呼叫、把結果寫回對話歷史，並在歷史太長時決定保留什麼；目前大多數研究把 Harness 當成單體黑盒子整包評測，混在一起之後，沒辦法判斷差異來自哪個元件，也沒辦法預測換一個模型還成不成立
    source_quotes:
      - "Coding Agent Harness 是包在語言模型外面、讓它能連續行動的那層執行軟體：組裝每回合的輸入、解析並執行工具呼叫、把結果寫回對話歷史，並在歷史太長時決定保留什麼。"
      - "目前大多數研究把 Harness 當成一個單體黑盒子（Monolithic System）整包評測。"
      - "混在一起之後，你沒辦法判斷差異來自哪個元件，也沒辦法預測換一個模型還成不成立。"
    anchor_type: 背景說明
    importance: 2
    status: normal

  - id: c3
    role: context
    text: 這篇論文的做法是把執行基底固定住、一次只動一個元件：作者用 LangGraph 從零打造一個輕量的 ReAct 迴圈 Harness，安全閘門、改檔後診斷、卡死偵測在所有實驗中都不變，只獨立切換三個元件：上下文管理（對話歷史太長時怎麼壓縮；預設等級 T4 是先免費省略，仍超標再呼叫摘要）、任務規劃（要不要讓模型維護一份顯式的待辦計畫）、動作空間（給模型 8 個結構化工具，還是只給一個 Bash）
    source_quotes:
      - "**把執行基底固定住，一次只動一個元件**"
      - "作者用 LangGraph 從零打造一個輕量的 ReAct 迴圈 Harness。"
      - "底層的執行基底（安全閘門、改檔後診斷、卡死偵測）在所有實驗中都不變，只有三個元件會被獨立切換："
      - "**上下文管理**（Context Management）：對話歷史太長時怎麼壓縮。"
      - "T4（預設） | ✓ | ✓ | ✓ | \\(B_1\\)（0.60）→ \\(B_2\\)（0.85） | 先免費省略，仍超標再呼叫摘要"
      - "**任務規劃**（Planning）：要不要讓模型維護一份顯式的待辦計畫。"
      - "**動作空間**（Action Space）：給模型 8 個結構化工具，還是只給一個 Bash。"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 2
    status: normal

  - id: c4
    role: context
    text: 能力軸用同一家族三種規模的 Nemotron-3（30B、120B、550B），再加入另一家族的 Mistral-Medium-3.5-128B 檢查能不能跨家族成立；基準是 SWE-Bench Verified（500 題、全為 Python 專案）與 Terminal-Bench 2.1（89 題命令列任務），視窗預算 32k 到 128k 四檔；每個「模型 × 基準」跑 22 組設定，總共 176 組
    source_quotes:
      - "作者選了同一家族、三種規模的 Nemotron-3（30B、120B、550B）建立縮放軸；再加入另一家族的 Mistral-Medium-3.5-128B（論文表格裡簡寫為 Mistral-3.5-128B），檢查結論能不能跨家族成立。"
      - "基準 | SWE-Bench Verified（500 題經人工驗證的真實 GitHub issue，全為 Python 專案）、Terminal-Bench 2.1（89 題命令列端對端任務）"
      - "視窗預算 | 32k、64k、96k、128k 四檔"
      - "每個「模型 × 基準」組合跑 22 組設定"
      - "22 組乘上 4 個模型、2 套基準，就是 176 組。"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 3
    status: normal

  - id: c5
    role: context
    text: 每題只跑一次，所以作者用雙尾精確 McNemar 檢定比較成對的成功率（只看一邊成功、一邊失敗的題目），再用 Benjamini-Hochberg 程序把假發現率控制在 0.05，調整後 q < 0.05 才算顯著
    source_quotes:
      - "每題只跑一次，所以兩個設定之間的比較是「同一題、兩種結果」的成對資料。作者用**雙尾精確 McNemar 檢定**比較成功率：它只看那些「一邊成功、一邊失敗」的題目"
      - "又用 **Benjamini-Hochberg 程序**把假發現率控制在 0.05（調整後 \\(q < 0.05\\) 才算顯著）。"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 定義
    importance: 4
    status: normal

  - id: c6
    role: evidence
    text: 上下文管理是保命不是加分：SWE-Bench 上，T1 到 T4 管理策略相對無管理 T0 的平均成功率優勢，從 32k 視窗的 +35.7 pp 收斂到 128k 的 +2.7 pp，價值幾乎全來自防止爆窗
    source_quotes:
      - "**上下文管理是保命，不是加分。** 它的價值幾乎全來自防止爆窗，視窗越緊越重要。"
      - "視窗預算 | 32k | 64k | 96k | 128k"
      - "SWE-Bench：管理策略相對 T0 的優勢 | +35.7 pp | +15.9 pp | +5.5 pp | +2.7 pp"
    anchor_type: 實驗結果
    comparison_target: T1 到 T4 的平均成功率對無管理 T0（四個模型取平均）
    importance: 2
    status: normal

  - id: c7
    role: evidence
    text: 規劃的效果隨能力翻轉：SWE-Bench 上開規劃讓 Nemotron-3 30B 成功率從 13.6% 升到 25.2%，Nemotron-3 550B 則是成功率 67.8% → 65.8%、每題成本 3.31 → 2.33 美元（約 −30%），Mistral 成功率 69.0% → 68.6%、成本 4.65 → 3.14 美元（約 −32%）
    source_quotes:
      - "Nemotron-3 30B | 13.6% → 25.2%（+11.6 pp）"
      - "Nemotron-3 550B | 67.8% → 65.8%（−2.0 pp） | 3.31 → 2.33 美元（約 −30%）"
      - "Mistral-3.5-128B | 69.0% → 68.6%（−0.4 pp） | 4.65 → 3.14 美元（約 −32%）"
    anchor_type: 實驗結果
    comparison_target: 開規劃對關規劃（T4、128k、全工具集，SWE-Bench）
    importance: 2
    status: normal

  - id: c8
    role: evidence
    text: 工具集與 Bash 之間有交叉點：SWE-Bench 上 Nemotron-3 30B 全工具 25.2% 對純 Bash 10.2%，Nemotron-3 550B 則是全工具 65.8%（每題 2.33 美元）對純 Bash 69.4%（1.11 美元）；工具集保護 Shell 能力不足的模型，Bash 讓強模型把多個操作打包成一條指令
    source_quotes:
      - "Nemotron-3 30B | 25.2%（0.09 美元）vs 10.2%（0.03 美元）"
      - "Nemotron-3 550B | 65.8%（2.33 美元）vs 69.4%（1.11 美元）"
      - "**工具集與 Bash 之間有交叉點。** 工具集保護 Shell 能力不足的模型；Bash 讓強模型把多個操作打包成一條指令"
    anchor_type: 實驗結果
    comparison_target: 全工具集對純 Bash（T4、128k、開規劃，SWE-Bench）
    importance: 2
    status: normal

  - id: c9
    role: evidence
    text: 失敗點會隨能力往後移：Nemotron-3 30B 沒解出來的 SWE-Bench 執行有 56.3% 最早失敗在檔案定位（關規劃時升到 73.8%、純 Bash 時升到 76.6%），550B 與 Mistral 則大多失敗在修補實作（約 57% 到 65%）；弱模型卡在「找不到該改哪裡」，強模型卡在「改得對不對」
    source_quotes:
      - "失敗點會隨能力往後移。30B 沒解出來的執行有超過一半（56.3%）最早失敗在檔案定位，關規劃時升到 73.8%、純 Bash 時升到 76.6%；550B 與 Mistral 則大多失敗在修補實作（約 57% 到 65%）。弱模型卡在「找不到該改哪裡」，強模型卡在「改得對不對」"
    anchor_type: 實驗結果
    comparison_target: 各模型沒解出來的 SWE-Bench 執行中，最早失敗階段的占比
    importance: 3
    status: normal

  - id: c10
    role: evaluation
    text: 評估 Harness 只看最終 Pass Rate 很容易誤判：強模型開規劃後分數持平、卻省下大筆成本，光看分數會以為「規劃沒用」；可以額外追蹤未改檔就結束的比例、同檔 re-patch 次數、改檔後驗證的回合數，並借用「檔案定位 → 行定位 → 修補實作 → 驗證」的最早失敗歸因找出瓶頸
    source_quotes:
      - "只看最終的 Pass Rate 很容易誤判：強模型開規劃後分數持平、卻省下大筆成本，光看分數會以為「規劃沒用」。本文建議額外追蹤「未改檔就結束的比例」、「同檔 re-patch 次數」、「改檔後驗證的回合數」，並借用論文「檔案定位 → 行定位 → 修補實作 → 驗證」的最早失敗歸因找出瓶頸在哪一段。"
    anchor_type: 部落格判斷
    qualifiers:
      - text: 這是 blog 延伸的建議，論文本身是把這些指標當成分析工具使用
        source_quote: "這是本文延伸的建議，論文本身是把這些當成分析工具使用。"
    importance: 3
    status: normal

  - id: c11
    role: qualifier
    text: 證據強度有限：每題只跑一次、Terminal-Bench 2.1 只有 89 題，許多 Terminal-Bench 的單格對照沒有達到顯著水準，那裡的結論靠的是跨模型、跨預算的方向一致性；模型規模只是能力的粗略代理，SWE-Bench Verified 全是 Python 專案，換到其他語言要先在自己的場景驗證
    source_quotes:
      - "**單次執行與小樣本**：每題只跑一次，Terminal-Bench 2.1 只有 89 題，許多 Terminal-Bench 的單格對照沒有達到顯著水準，那裡的結論靠的是跨模型、跨預算的方向一致性。"
      - "**參數量不等於能力**：模型規模只是能力的粗略代理。"
      - "SWE-Bench Verified 全是 Python 專案，換到其他語言也要先在自己的場景驗證。"
    anchor_type: 部落格判斷
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 3
    status: normal

  - id: c12
    role: evaluation
    text: 176 組設定共用的固定執行基底（四段式工具契約加錯誤導流、file_state 的完整讀取與外部修改雜湊檢查、改檔後即時靜態診斷、連續 5 次提醒且 8 次連敗終止的卡死偵測、24k 字元的工具輸出截斷）值得列為標配，但論文沒有消融它們，效益是工程判斷，不是實驗結論
    source_quotes:
      - "四段式工具契約加錯誤導流、`file_state` 的完整讀取檢查與外部修改雜湊檢查、改檔後即時靜態診斷、防誤殺的卡死偵測（5 次提醒、8 次連敗終止、權限拒絕不計入），以及 24k 字元的工具輸出截斷。"
      - "這些是這套 Harness 能穩定跑完 176 組設定的底座，實作成本也不高；但再強調一次，論文沒有消融它們，效益是工程判斷，不是實驗結論。"
    anchor_type: 部落格判斷
    numeric_kind: non_comparative
    numeric_reason: 規格上限
    importance: 4
    status: normal

  - id: c13
    role: evidence
    text: 軌跡的階段標註由 GPT-5.5 擔任 LLM Judge 完成；與 3 位人類標註者（共 15,610 個標註單位）比對，原始一致率 94.2%、加權平均 Cohen's κ = 0.929，最弱的是 Terminal-Bench 的動作標註（一致率 79.8% 到 97.3%）
    source_quotes:
      - "這些標註由 GPT-5.5 擔任 LLM Judge 完成"
      - "作者另找 3 位人類標註者，把 200 條軌跡分成三份不重疊的部分各自標註（不是三人都標全部 200 條），共 15,610 個標註單位。"
      - "人類與 Judge 的原始一致率是 94.2%，加權平均 Cohen's \\(\\kappa = 0.929\\)"
      - "最弱的是 Terminal-Bench 的動作標註，一致率 79.8% 到 97.3%"
    anchor_type: 實驗結果
    comparison_target: 人類標註者與 LLM Judge 對同一批軌跡的標註一致程度
    importance: 4
    status: normal

  - id: c14
    role: context
    text: 整包評測的困境例子：先前一份跨框架研究（Cao et al., 2026）發現，Claude-Opus-4.5 在 OpenHands 上表現最好，Claude-Sonnet-4.5 卻是在 SWE-Agent 上分數最高，這種結果對工程團隊幾乎沒有指導價值
    source_quotes:
      - "先前一份跨框架研究（Cao et al., 2026）發現，Claude-Opus-4.5 在 OpenHands 上表現最好，Claude-Sonnet-4.5 卻是在 SWE-Agent 上分數最高。"
      - "這種結果對工程團隊幾乎沒有指導價值。"
    anchor_type: 外部研究引用
    numeric_kind: non_comparative
    numeric_reason: 名稱
    importance: 4
    status: normal
```

## 名詞補充（通用知識，非 blog 內容）

- McNemar 檢定：比較兩種處理在同一批成對樣本上的二元結果是否有顯著差異的統計檢定。
- 假發現率（FDR）：同時做多個檢定時，被判為顯著的結果中，實際上是假陽性的預期比例。
