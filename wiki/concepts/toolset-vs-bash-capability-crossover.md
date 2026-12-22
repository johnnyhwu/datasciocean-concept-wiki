---
id: toolset-vs-bash-capability-crossover
title: 工具集保護不熟 Shell 的弱模型，精通 Bash 的強模型只給一個 Shell 反而更準也更省
type_hint: 發現
context_type: evidence_from_single_source
sources:
  - article: harness-design-coding-agents
    article_title: "Coding Agent Harness 怎麼設計？176 組實驗拆解上下文管理、規劃與 Bash vs 工具集"
    url: https://datasciocean.com/paper-intro/harness-design-coding-agents/
    sections:
      - 上下文管理：只壓縮中段，三塊積木組成五個等級
      - 176 組設定是怎麼算出來的
      - 動作空間：8 個預定義工具，還是只給 Bash
      - 實驗三：工具集還是純 Bash，取決於模型與任務
      - 弱模型：工具集是它唯一說得清楚的語言
      - 中等模型：工具集讓執行更有效率
      - 強模型：Bash 讓它一次做完一大段
      - 跨家族的 Mistral：同一個模型，依任務翻轉
      - 限制與還沒回答的問題
      - 3. 動作空間依「Bash 熟練度 × 任務型態」配置
      - 結論
    first_appearance: true
parent: null
related:
  - harness-design-conditional-system
  - context-mgmt-survival-staged-elision
  - planning-scaffold-vs-brake
  - bash-vs-typed-tools-results
  - bash-add-ons-no-detectable-gain
  - ptc-batching-vs-reach
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 工具集與 Bash 之間有交叉點：對 Nemotron-3 30B，預定義工具集讓成功率在 SWE-Bench 提升 15.0 個百分點、Terminal-Bench 提升 10.1 個百分點；到了 Nemotron-3 550B 情況翻轉，純 Bash 在 SWE-Bench 成功率提升 3.6 個百分點、Terminal-Bench 提升 5.6 個百分點，成本分別下降 53% 與 30%
    source_quotes:
      - "**工具集與 Bash 之間有交叉點。** 工具集保護 Shell 能力不足的模型；Bash 讓強模型把多個操作打包成一條指令"
      - "對 30B，預定義工具集讓成功率在 SWE-Bench 提升 15.0 個百分點、在 Terminal-Bench 提升 10.1 個百分點。"
      - "到了 550B，情況翻轉。純 Bash 在 SWE-Bench 上成功率提升 3.6 個百分點、Terminal-Bench 提升 5.6 個百分點，成本分別下降 53% 與 30%"
    anchor_type: 實驗結果
    comparison_target: 全工具集對純 Bash（T4、128k、開規劃）
    qualifiers:
      - text: 切到純 Bash 時，工具數量、System Prompt、file_state 追蹤與改檔後診斷一起改變，測到的是整套介面的總和效應，不能解讀成工具數量或動作粒度單獨的效應
        source_quote: "**動作空間是整組綁定的介入**：切到純 Bash 時，工具數量、System Prompt、`file_state` 追蹤與改檔後診斷是一起改變的。測到的是整套互動介面的總和效應，不能解讀成「工具數量」或「動作粒度」單獨的效應。"
      - text: 動作空間只在 T4 上下文管理、128k 視窗下消融，不是全因子設計
        source_quote: "**規劃與動作空間只在 T4／128k 下消融**，不是全因子設計。"
    figures:
      - file: figures/harness-design-coding-agents/fig7-action-space.png
        article: harness-design-coding-agents
        src: fig7-action-space.png
        caption: 圖 8｜動作空間的效果：成功率、成本與 Bash 依賴度。（原論文 Figure 7）
        sha256: 5595061597af5fe0d1c5722b887862837490ac0f4022f7895e9f01dc66952b9a
    importance: 1
    status: normal

  - id: c2
    role: context
    text: 這篇 Harness 設計研究比較兩種動作空間：預定義工具集有 8 個工具（read_file、write_file、edit_file、list_files、glob_files、grep_text、web_fetch、bash），單回合最多平行執行 8 個唯讀工具，並受 file_state 追蹤與改檔後自動診斷保護；純 Bash 介面只保留 bash 與當下有開啟的輔助工具（update_plan、recall_event），繞過先讀後寫檢查與自動靜態診斷，Prompt 改為要求模型改檔後自己讀回確認
    source_quotes:
      - "可用工具 | 8 個：`read_file`、`write_file`、`edit_file`、`list_files`、`glob_files`、`grep_text`、`web_fetch`、`bash` | 只保留 `bash`（底層是 `/bin/sh -c`），以及當下有開啟的輔助工具（`update_plan`、`recall_event`）"
      - "平行執行 | 單回合最多平行執行 8 個唯讀工具 | 只有 `bash`"
      - "改檔保護 | 受 `file_state` 追蹤與改檔後自動診斷保護 | 繞過先讀後寫檢查與自動靜態診斷，Prompt 改為要求模型改檔後自己讀回確認"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 2
    status: normal

  - id: c3
    role: context
    text: 這組實驗固定在 T4（預設的上下文管理等級：先免費省略，仍超標再呼叫摘要）、128k 視窗、開規劃，只比較全工具集與純 Bash；切到純 Bash 時 System Prompt 也會換成 Bash 專用版本並附加「只有 Shell 時怎麼工作」的說明
    source_quotes:
      - "同樣固定在 T4、128k、開規劃，這次比較全工具集與純 Bash："
      - "T4（預設） | ✓ | ✓ | ✓ | \\(B_1\\)（0.60）→ \\(B_2\\)（0.85） | 先免費省略，仍超標再呼叫摘要"
      - "System Prompt 會換成 Bash 專用版本並附加一段「只有 Shell 時怎麼工作」的說明，`file_state` 追蹤和改檔後診斷也一起消失。"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 規格上限
    importance: 3
    status: normal

  - id: c4
    role: evidence
    text: 弱模型在純 Bash 下會越界呼叫：拿掉預定義工具後，30B 沒有把想做的操作翻譯成 Bash 指令，而是退回訓練時學到的工具呼叫模式，去呼叫根本不存在的工具；Terminal-Bench 上有 66% 的純 Bash 軌跡在這種越界呼叫之後中斷，平均軌跡長度從 71 回合縮到 15 回合，SWE-Bench 上 30B 純 Bash 未改檔就結束的比例高達 75.4%
    source_quotes:
      - "拿掉預定義工具之後，30B 並沒有把想做的操作翻譯成 Bash 指令，而是退回訓練時學到的工具呼叫模式，去呼叫那些在純 Bash 模式下根本不存在的工具。Harness 無法執行這些呼叫，Terminal-Bench 上有 66% 的純 Bash 軌跡就在這種「越界呼叫」之後中斷，平均軌跡長度從 71 回合縮到 15 回合；SWE-Bench 上，30B 純 Bash 未改檔就結束的比例高達 75.4%。"
    anchor_type: 實驗結果
    comparison_target: Nemotron-3 30B 純 Bash 對全工具集；66% 是純 Bash 軌跡中因越界呼叫中斷的占比
    importance: 2
    status: normal

  - id: c5
    role: mechanism
    text: 論文的解釋是「模型學到的動作詞彙」要和 Harness 介面對得上
    source_quotes:
      - "論文的解釋是「模型學到的動作詞彙」要和 Harness 介面對得上。"
    anchor_type: 原作者解讀
    importance: 3
    status: normal

  - id: c6
    role: evidence
    text: 對中等模型 Nemotron-3 120B，工具集的準確率增益縮小到 SWE-Bench 1.6 個百分點、Terminal-Bench 4.5 個百分點，但執行更有效率：平均軌跡從 101 回合縮到 77 回合（SWE-Bench）、96 回合縮到 70 回合（Terminal-Bench），成本沒有增加；120B 不是靠「跑更久」得分
    source_quotes:
      - "對 120B，工具集的準確率增益縮小到 SWE-Bench 1.6 個百分點、Terminal-Bench 4.5 個百分點，但執行更有效率：平均軌跡從 101 回合縮到 77 回合（SWE-Bench）、96 回合縮到 70 回合（Terminal-Bench），成本卻沒有增加。和 30B 不同，120B 不是靠「跑更久」得分。"
    anchor_type: 實驗結果
    comparison_target: Nemotron-3 120B 全工具集對純 Bash
    importance: 3
    status: normal

  - id: c7
    role: evidence
    text: 550B 改用純 Bash 後，工具呼叫次數在 SWE-Bench 與 Terminal-Bench 分別少了 32% 與 24%，SWE-Bench 每題成本從 2.33 美元降到 1.11 美元；對它來說預定義工具集不是鷹架，而是增加了「選工具」與來回互動的開銷
    source_quotes:
      - "工具呼叫次數也分別少了 32% 與 24%。對它來說，預定義工具集不是鷹架，而是增加了「選工具」與來回互動的開銷。"
      - "Nemotron-3 550B | 65.8%（2.33 美元）vs 69.4%（1.11 美元）"
    anchor_type: 實驗結果
    comparison_target: Nemotron-3 550B 純 Bash 對全工具集
    importance: 2
    status: normal

  - id: c8
    role: evidence
    text: 改檔粒度變粗（論文 Table 7）：所有模型改用純 Bash 後，對同一檔案反覆修補（re-patch）的次數都下降，例如 550B 在 SWE-Bench 從 4.6 次降到 1.5 次；Terminal-Bench 上的寫檔動作都往「建立或整檔取代」移動（550B 從 51% 到 76%）；最大單次編輯的變化依模型而異（550B 中位數從 18 行變 54 行）
    source_quotes:
      - "改檔粒度最能說明發生了什麼（論文 Table 7）："
      - "Nemotron-3 550B | 4.6 → 1.5 | 18 → 54 | 51% → 76%"
      - "所有模型改用純 Bash 後，對同一檔案反覆修補的次數都下降，Terminal-Bench 上的寫檔動作也都往「建立或整檔取代」這種較粗的粒度移動；最大單次編輯的變化則依模型而異。"
    anchor_type: 實驗結果
    comparison_target: 全工具集對純 Bash 的 re-patch 次數、SWE 最大單次編輯中位數與 TB 建立／整檔取代佔寫檔動作比例
    importance: 3
    status: normal

  - id: c9
    role: evidence
    text: 550B 在 Terminal-Bench 上換成純 Bash 後，中位軌跡從 47 個動作縮到 31 個，「寫程式」動作的佔比從 16% 升到 27%
    source_quotes:
      - "550B 在 Terminal-Bench 上的軌跡把這件事講得更白：換成純 Bash 後，中位軌跡從 47 個動作縮到 31 個，「寫程式」動作的佔比從 16% 升到 27%。"
    anchor_type: 實驗結果
    comparison_target: Nemotron-3 550B 純 Bash 對全工具集（Terminal-Bench）
    importance: 4
    status: normal

  - id: c10
    role: mechanism
    text: 論文的推斷是，Shell 讓有能力的模型把好幾個低階操作打包成一條複合指令或一支腳本，結構化介面則把同樣的工作拆成許多小互動；預定義工具降低了每個動作的複雜度，代價往往是更多的互動次數與更多輪增量修補
    source_quotes:
      - "論文的推斷是，Shell 讓有能力的模型把好幾個低階操作打包成一條複合指令或一支腳本；結構化介面則把同樣的工作拆成許多小互動。預定義工具降低了每個動作的複雜度，代價往往是更多的互動次數與更多輪增量修補。"
    anchor_type: 原作者解讀
    importance: 2
    status: normal

  - id: c11
    role: evidence
    text: 同一個模型也會依任務翻轉：Mistral-Medium-3.5-128B 在 SWE-Bench 上全工具集領先 23.2 個百分點，純 Bash 卻在 Terminal-Bench 上多拿 6.7 個百分點；即使所有工具都可用，Mistral 在 Terminal-Bench 上有 71.9% 的工作區動作透過 Bash 發出，在 SWE-Bench 上只有 40.4%
    source_quotes:
      - "Mistral-Medium-3.5-128B 揭露了交叉點的另一條邊界：任務型態。"
      - "全工具集在 SWE-Bench 上領先 23.2 個百分點，純 Bash 卻在 Terminal-Bench 上多拿 6.7 個百分點。"
      - "即使所有工具都可用，Mistral 在 Terminal-Bench 上有 71.9% 的工作區動作透過 Bash 發出，在 SWE-Bench 上只有 40.4%。"
    anchor_type: 實驗結果
    comparison_target: Mistral-Medium-3.5-128B 全工具集對純 Bash；71.9% 與 40.4% 是全工具集下工作區動作透過 Bash 發出的占比
    figures:
      - file: figures/harness-design-coding-agents/fig7-action-space.png
        article: harness-design-coding-agents
        src: fig7-action-space.png
        caption: 圖 8｜動作空間的效果：成功率、成本與 Bash 依賴度。（原論文 Figure 7）
        sha256: 5595061597af5fe0d1c5722b887862837490ac0f4022f7895e9f01dc66952b9a
    importance: 2
    status: normal

  - id: c12
    role: evidence
    text: Terminal-Bench 本來就以 Shell 為中心，拿掉互相競爭的工作區工具反而更貼近模型自己偏好的動作；SWE-Bench 上預定義的讀檔、搜尋、編輯仍然很重要：Mistral 有 32.8% 的純 Bash 執行沒改任何檔案就結束（全工具時只有 1.2%），沒解出來的執行中最早失敗於「找不到正確檔案」的比例從 16.0% 升到 41.4%
    source_quotes:
      - "Terminal-Bench 本來就以 Shell 為中心，拿掉互相競爭的工作區工具，反而更貼近模型自己偏好的動作；SWE-Bench 上，預定義的讀檔、搜尋、編輯仍然很重要。純 Bash 在 SWE-Bench 上的失敗大多發生在修補之前：Mistral 有 32.8% 的純 Bash 執行沒改任何檔案就結束（全工具時只有 1.2%），沒解出來的執行中最早失敗於「找不到正確檔案」的比例從 16.0% 升到 41.4%。"
    anchor_type: 實驗結果
    comparison_target: Mistral-Medium-3.5-128B 純 Bash 對全工具集（SWE-Bench）
    importance: 3
    status: normal

  - id: c13
    role: evaluation
    text: 動作空間依「Bash 熟練度 × 任務型態」配置：對 Shell 不熟的模型，或需要在大型專案中精準定位的任務，保留結構化工具集與它附帶的護欄；面對精通複合 Shell 指令的強模型與命令列密集的任務，精簡工具能放大動作粒度；換模型前先在自己的任務上跑一輪「全工具 vs 純 Bash」對照，比照抄任何框架的預設值更可靠
    source_quotes:
      - "對 Shell 不熟的模型，或需要在大型專案中精準定位的任務，保留結構化工具集與它附帶的護欄；面對精通複合 Shell 指令的強模型與命令列密集的任務，精簡工具能放大動作粒度，減少來回重修與呼叫次數。實務上，換模型前先在自己的任務上跑一輪「全工具 vs 純 Bash」對照，比照抄任何框架的預設值更可靠。"
    anchor_type: 部落格判斷
    importance: 2
    status: normal

  - id: c14
    role: qualifier
    text: 模型規模只是能力的粗略代理，訓練過程、先前對工具介面的接觸程度與 Shell 熟練度都可能影響趨勢，Mistral 依基準反轉的介面偏好就是一例
    source_quotes:
      - "**參數量不等於能力**：模型規模只是能力的粗略代理。訓練過程、先前對工具介面的接觸程度與 Shell 熟練度都可能影響趨勢，Mistral 依基準反轉的介面偏好就是一例。"
    anchor_type: 部落格判斷
    importance: 3
    status: normal
```
