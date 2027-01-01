---
id: context-mgmt-survival-staged-elision
title: 上下文管理的價值幾乎全來自不爆窗；先免費省略、再花錢摘要的分階段策略最省錢
type_hint: 發現
context_type: evidence_from_single_source
sources:
  - article: harness-design-coding-agents
    article_title: "Coding Agent Harness 怎麼設計？176 組實驗拆解上下文管理、規劃與 Bash vs 工具集"
    url: https://datasciocean.com/paper-intro/harness-design-coding-agents/
    sections:
      - 上下文管理：只壓縮中段，三塊積木組成五個等級
      - 視窗越緊，價值越大
      - T4 最省錢：先免費省略，再花錢摘要
      - M2 回溯：幾乎沒人用，也沒有加分
      - 1. 上下文管理預設採分階段策略，可以先省略 M2
      - 結論
    first_appearance: true
parent: null
related:
  - harness-design-conditional-system
  - planning-scaffold-vs-brake
  - toolset-vs-bash-capability-crossover
  - context-chunk-keep-offload-compress-delete
  - compaction-threshold-escape-valve
  - harness-tax-three-cost-sinks
  - intermediate-results-out-of-context
  - short-window-accuracy-two-conditions
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 上下文管理的價值主要是「不爆窗」：SWE-Bench 上，T1 到 T4 管理策略相對無管理 T0 的平均成功率優勢，從 32k 視窗的 +35.7 pp 收斂到 128k 的 +2.7 pp，T0 的爆窗率降多少，優勢就收斂多少；而在準確率相近的管理策略中，先免費省略、再呼叫摘要的分階段 T4 最省錢
    source_quotes:
      - "視窗預算 | 32k | 64k | 96k | 128k"
      - "SWE-Bench：管理策略相對 T0 的優勢 | +35.7 pp | +15.9 pp | +5.5 pp | +2.7 pp"
      - "兩組數字的走勢完全對應：T0 的爆窗率降多少，管理策略的優勢就收斂多少"
      - "T4 先省略、後摘要的分階段設計最省錢"
    anchor_type: 實驗結果
    comparison_target: T1 到 T4 的平均成功率對無管理 T0（四個模型取平均）；成本是 T4 對 T1 到 T3
    figures:
      - file: figures/harness-design-coding-agents/fig3-success-vs-window.png
        article: harness-design-coding-agents
        src: fig3-success-vs-window.png
        caption: 圖 3｜成功率與 T0 爆窗率隨視窗預算的變化。（原論文 Figure 3）
        sha256: 91cbf52b4c83a8e9512e6cff5cb15ad2f7665ff108f445ac134c669b0ccf3e09
    importance: 1
    status: normal

  - id: c2
    role: context
    text: 長程 Coding Agent 每跑一步，工具輸出就往對話歷史裡塞，跑到幾十步之後必定撞上視窗上限；沒有管理的 T0 撞到就直接報錯終止。這篇 Harness 設計研究的上下文管理把歷史切成三段：前言區（任務描述等開頭內容）與近期視窗（最近幾回合，佔可用視窗的 30%、至少保底 2 個回合）永遠保留原文，只壓縮中段區
    source_quotes:
      - "長程任務的痛點很直接：代理每跑一步，工具輸出就往對話歷史裡塞，跑到幾十步之後必定撞上視窗上限。T0（無管理）撞到就直接報錯終止。"
      - "**前言區**（Preamble）：任務描述等開頭內容，永遠保留原文。"
      - "**近期視窗**（Recent Window）：最近幾回合，佔可用視窗的 30%，至少保底 2 個回合，同樣永遠保留原文。"
      - "**中段區**（Middle Region，記為 \\(M\\)）：唯一會被壓縮的區域。"
    anchor_type: 設計參數
    comparison_target: 近期視窗佔可用視窗的比例
    importance: 2
    status: normal

  - id: c3
    role: mechanism
    text: 中段區有三塊可組合的積木：M1 省略是純規則、不呼叫 LLM，把肥大的工具輸出換成一行短的佔位符（Stub），原文直接丟掉；M2 回溯讓 M1 變成可逆，替換前先把原文存進外部檔案系統，模型需要時呼叫 recall_event(id) 取回；M3 摘要用一個獨立、不帶工具的 LLM 呼叫（同一個受測模型），把中段最舊的事件增量整併進一份固定 7 個標題的結構化摘要
    source_quotes:
      - "**Elision（M1，省略）**：純規則、不呼叫 LLM。把中段區裡肥大的工具輸出替換成一行短的佔位符（Stub），原文直接丟掉。"
      - "**Recall（M2，回溯）**：讓 M1 變成可逆的。替換之前先把原文存進外部檔案系統，並在 Stub 附上 `event_id`，模型需要時可以呼叫 `recall_event(id)` 取回。"
      - "**Summarization（M3，摘要）**：用一個獨立、不帶任何工具的 LLM 呼叫（就是正在受測的同一個模型），以增量更新（Incremental Update）的方式，把中段最舊的事件整併進一份固定 7 個標題的結構化摘要"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 2
    status: normal

  - id: c4
    role: mechanism
    text: 三塊積木組成五個等級：T0 無管理、T1 只做 M1、T2 做 M1 加 M2、T3 只做 M3，這三級都只在硬門檻 0.85（可用視窗的比例）觸發；預設的 T4 三者全開、分兩階段：用量超過軟門檻 0.60 時先做 M1 省略並把原文外存（M2），省略完還超過 0.85 才呼叫昂貴的 M3 摘要
    source_quotes:
      - "門檻以「可用視窗的比例」定義。T1 到 T3 都只有一種動作，所以只在硬門檻 \\(B_2 = 0.85\\) 觸發。T4 分兩階段：用量超過軟門檻 \\(B_1 = 0.60\\) 時，先做 M1 省略並把原文外存（M2）；省略完還超過硬門檻 \\(B_2 = 0.85\\)，才呼叫昂貴的 M3 摘要。"
      - "T0 | ✕ | ✕ | ✕ | — | 無管理基準，爆窗即報錯終止"
      - "T2 | ✓ | ✓ | ✕ | \\(B_2\\)（0.85） | 可逆省略（搭配 `recall_event`）"
      - "T4（預設） | ✓ | ✓ | ✓ | \\(B_1\\)（0.60）→ \\(B_2\\)（0.85） | 先免費省略，仍超標再呼叫摘要"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 定義
    importance: 2
    status: normal

  - id: c5
    role: evidence
    text: 32k 的極端情況：SWE-Bench 上沒有管理的 T0 連強模型都撐不住，Nemotron-3 550B 只有 6.4%、Mistral 只有 12.6%，開了管理（T1 到 T4）兩者都落在 51% 到 66% 之間；到了 128k 差距縮得很小，例如 Nemotron-3 30B 的 T0 是 24.8%、T4 是 25.2%
    source_quotes:
      - "32k 的極端情況最能說明問題。"
      - "在 SWE-Bench 上，沒有管理的 T0 連強模型都撐不住：Nemotron-3 550B 只有 6.4%、Mistral 只有 12.6%，開了管理之後（T1 到 T4）兩者都落在 51% 到 66% 之間。到了 128k，差距縮得很小，例如 30B 的 T0 是 24.8%、T4 是 25.2%。"
    anchor_type: 實驗結果
    comparison_target: 同一模型、同一視窗下，無管理 T0 對 T1 到 T4 的 SWE-Bench 成功率
    importance: 2
    status: normal

  - id: c6
    role: evidence
    text: T0 的爆窗率從 32k 到 128k 一路下降（SWE-Bench 78.7% → 8.7%、Terminal-Bench 61.0% → 12.1%），管理策略的優勢跟著收斂（Terminal-Bench 從 +9.5 pp 到 +2.8 pp）；所有管理策略在每一檔視窗下的爆窗率都是 0%
    source_quotes:
      - "視窗預算 | 32k | 64k | 96k | 128k"
      - "Terminal-Bench：管理策略相對 T0 的優勢 | +9.5 pp | +7.5 pp | +4.8 pp | +2.8 pp"
      - "SWE-Bench：T0 爆窗率 | 78.7% | — | — | 8.7%"
      - "Terminal-Bench：T0 爆窗率 | 61.0% | — | — | 12.1%"
      - "而所有管理策略在每一檔視窗下的爆窗率都是 0%。"
    anchor_type: 實驗結果
    comparison_target: 32k 對 128k 視窗；優勢是 T1 到 T4 平均成功率對 T0
    importance: 3
    status: normal

  - id: c7
    role: evidence
    text: 軌跡上，32k 下 T0 在 SWE-Bench 的中位軌跡只有 20 到 30 回合，大多數執行死在「定位問題」階段；開了管理後中位長度拉長到約 50 到 180 回合，執行得以走到驗證階段，各階段的先後順序與比例大致不變；到了 128k，各等級之間的差異幾乎消失
    source_quotes:
      - "32k 下，T0 在 SWE-Bench 的中位軌跡只有 20 到 30 回合，大多數執行死在「定位問題」階段；開了管理之後，中位長度拉長到約 50 到 180 回合，執行得以走到驗證階段，各階段的先後順序與比例大致不變。到了 128k，各等級之間的差異幾乎消失"
    anchor_type: 實驗結果
    comparison_target: 32k 視窗下無管理 T0 對 T1 到 T4 的 SWE-Bench 中位軌跡長度
    importance: 3
    status: normal

  - id: c8
    role: mechanism
    text: 上下文管理做的事是把軌跡拉長，讓模型活得夠久、能走到改檔與驗證，並沒有改變模型的行為模式；管理策略的成功率曲線相對平坦，代表上下文管理降低了成功率對視窗大小的敏感度
    source_quotes:
      - "上下文管理做的事是把軌跡拉長，讓模型活得夠久、能走到改檔與驗證，並沒有改變模型的行為模式。"
      - "管理策略的曲線本身相對平坦，代表**上下文管理降低了成功率對視窗大小的敏感度**。"
    anchor_type: 部落格推論
    importance: 3
    status: normal

  - id: c9
    role: evidence
    text: T1 到 T4 都能防爆窗、準確率也相近；在這四種管理策略之間，T4 在 8 組「模型 × 基準」面板中有 7 組成本最低，對 8 組取平均則在每一檔視窗下的平均每題成本都是最低
    source_quotes:
      - "既然 T1 到 T4 都能防爆窗、準確率也相近，下一個問題就是誰最划算。"
      - "T4 在 8 組「模型 × 基準」面板中有 7 組成本最低。"
      - "對 8 組「模型 × 基準」取平均，T4 在每一檔視窗下的平均每題成本都是最低。"
    anchor_type: 實驗結果
    comparison_target: T4 對 T1 到 T3 其他管理策略的每題成本（不含無管理的 T0）
    figures:
      - file: figures/harness-design-coding-agents/fig4-tier-success-cost.png
        article: harness-design-coding-agents
        src: fig4-tier-success-cost.png
        caption: 圖 4｜各上下文管理等級的成功率範圍與平均成本。（原論文 Figure 4）
        sha256: 480bc5c64e25b79b7db7a952429d79c3c3fb6a478f62544c6f4a22e36183faae
    importance: 2
    status: normal

  - id: c10
    role: evidence
    text: 拆開機制看：32k 下 T1 與 T2 的軌跡仍會頂到幾乎滿窗，T4 在所有視窗下都維持最低的平均峰值上下文比例；T4 在每一檔視窗下呼叫 M3 摘要的平均次數都比 T3 少，在 32k 與 64k 下呼叫 M1 的次數也比 T1、T2 少
    source_quotes:
      - "32k 下，T1 與 T2 的軌跡仍會頂到幾乎滿窗，T3 與 T4 則明顯壓在下面。T4 在所有視窗下都維持最低的平均峰值比例。"
      - "T4 在 32k 與 64k 下呼叫 M1 的次數比 T1、T2 少，更大的視窗下也維持在相近的低水位；同時它在每一檔視窗下呼叫 M3 的平均次數都比 T3 少。"
    anchor_type: 實驗結果
    comparison_target: T4 對 T1、T2、T3 的峰值上下文比例與 M1／M3 呼叫次數
    importance: 3
    status: normal

  - id: c11
    role: mechanism
    text: 論文對 T4 較便宜的解釋：T4 在軟門檻 0.60 先用零成本的 M1 攔下大部分膨脹，很多情況根本走不到需要摘要的地步，昂貴的 M3 呼叫少了，成本自然降下來
    source_quotes:
      - "論文的解釋是：T4 在軟門檻 0.60 先用零成本的 M1 攔下大部分膨脹，很多情況根本走不到需要摘要的地步，昂貴的 M3 呼叫少了，成本自然降下來。"
    anchor_type: 原作者解讀
    numeric_kind: non_comparative
    numeric_reason: 定義
    importance: 2
    status: normal

  - id: c12
    role: evidence
    text: M2 回溯沒有準確率增益：T1 和 T2 唯一差別就是有沒有 M2，32 組「模型 × 基準 × 視窗」對照中 T2 贏 15 組、輸 14 組、平手 3 組，等權平均差異 −0.36 個百分點
    source_quotes:
      - "T1 和 T2 唯一的差別就是有沒有 M2，這構成一組乾淨的對照。"
      - "32 組「模型 × 基準 × 視窗」對照中，T2 贏 15 組、輸 14 組、平手 3 組，等權平均差異 −0.36 個百分點。"
    anchor_type: 實驗結果
    comparison_target: T2（M1 加 M2）對 T1（只有 M1）的成功率
    importance: 2
    status: normal

  - id: c13
    role: evidence
    text: M2 幾乎沒被呼叫：64 組開啟 M2 的設定（T2 與 T4）中有 36 組（56.3%）從頭到尾沒呼叫過 recall_event，中位數是 0，等權平均從 32k 的每題 0.540 次降到 128k 的 0.007 次；呼叫幾乎全是 Nemotron-3 30B，就算呼叫最頻繁的那組（30B、Terminal-Bench、32k、T2，平均每題 4.326 次），成功率仍比 T1 低 3.37 個百分點
    source_quotes:
      - "64 組開啟 M2 的設定（T2 與 T4）中，有 36 組（56.3%）從頭到尾沒呼叫過 `recall_event`，中位數是 0。等權平均從 32k 的每題 0.540 次，降到 128k 的 0.007 次"
      - "呼叫集中在壓力最大的情境，而且幾乎全是 Nemotron-3 30B。就算是呼叫最頻繁的那組（30B、Terminal-Bench、32k、T2，平均每題 4.326 次），成功率仍比 T1 低 3.37 個百分點。"
    anchor_type: 實驗結果
    comparison_target: 開啟 M2 的設定中沒呼叫 recall_event 的占比與每題呼叫次數（32k 對 128k）；成功率是該組 T2 對 T1
    importance: 3
    status: normal

  - id: c14
    role: evaluation
    text: 一般 Coding 場景可以直接做「M1 加 M3 的簡化版 T4」，省下外部事件檢索的複雜度；但論文沒有實際測過不含 M2 的分階段策略，這是從 T2 約等於 T1 與 M2 幾乎沒被呼叫推出來的
    source_quotes:
      - "一般 Coding 場景可以直接做「M1＋M3 的簡化版 T4」，省下外部事件檢索的複雜度。要注意，論文沒有實際測過「不含 M2 的分階段策略」，這是從 T2 ≈ T1 與 M2 幾乎沒被呼叫推出來的。"
    anchor_type: 部落格推論
    importance: 3
    status: normal

  - id: c15
    role: evaluation
    text: 純 Coding 場景下真正的狀態都留在硬碟上、重讀成本很低，可以省掉 Runtime 的 recall_event；但給人類看的可觀測性與評估 log，以及耗時的資料庫查詢或不可重現的外部 API 結果，把大結果落成暫存檔讓模型用熟悉的檔案工具去查，仍然很實用
    source_quotes:
      - "在純 Coding 場景下，真正的狀態都留在硬碟上，重讀成本很低，所以可以省掉 Runtime 的 `recall_event`。但有兩種情況落檔仍然有價值：一是給人類看的可觀測性與評估 log，本來就必須留存；二是工具涉及耗時的資料庫查詢或不可重現的外部 API 時，把大結果落成暫存檔，讓模型用它熟悉的檔案工具去查，仍然很實用。"
    anchor_type: 部落格推論
    importance: 4
    status: normal
```
