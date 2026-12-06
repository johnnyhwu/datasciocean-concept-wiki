---
id: rrsi-results-transfer-over-evolve
title: RRSI 刻意用進化題的分數換取轉移能力：進化題進步最小，沒看過的 benchmark 進步最大
type_hint: 發現
context_type: bound_to_source
sources:
- article: rrsi
  article_title: "會自我進化的 AI Agent，只是在背考題？Google RRSI 的護欄設計"
  url: https://datasciocean.com/paper-intro/rrsi/
  sections:
  - 前言
  - 後面會用到的名詞
  - RRSI 方法總覽
  - 實驗與結果
  - 實驗設置
  - 主結果：與既有方法比較
  - 主結果：三個領域
  - Ablation：正則化本身的貢獻
  - 其餘實驗：換模型、換成本、換評分方式
  - 扣掉包裝後，它真正做到什麼
  - 最大的三個疑點
  - 值得留下的東西，依耐久度排序
  first_appearance: true
parent: null
related:
  - rrsi-proposal-acceptance-guardrails
  - adaptive-data-reuse-winners-curse
  - ctx2skill-results-transfer
  - baseline-who-built-it
status: active
---

## 主張

```yaml
claims:
- id: c1
  role: thesis
  text: 最扎實的證據是 agentic 領域的表 1 與表 2：RRSI 在進化用題目上進步最小，在沒看過的 benchmark 上進步最大，而且拿掉正則化後這個優勢就消失；進化時進步越多的方法，換題目後越不穩，RRSI 刻意用 evolve 分數換取轉移能力
  source_quotes:
  - "最扎實的證據是 agentic 領域的表 1 與表 2：RRSI 在進化用題目上進步最小，在沒看過的 benchmark 上進步最大，而且拿掉正則化後這個優勢就消失。"
  - "換句話說，進化時進步越多的方法，換題目後越不穩，RRSI 刻意用 evolve 分數換取轉移能力。"
  anchor_type: 部落格判斷
  numeric_kind: non_comparative
  numeric_reason: 名稱
  qualifiers:
  - text: 所有數字都沒有變異數：每個數字是一次進化的結果，沒說重跑幾次
    source_quote: "**沒有變異數。** 每個數字都是一次進化的結果，沒說重跑幾次。"
  - text: 「OOD」只是同一個領域內的換題，沒有測跨領域
    source_quote: "這裡的「OOD」只是同一個領域內的換題"
  importance: 1
  status: normal
- id: c2
  role: context
  text: RRSI 是 Google Cloud AI Research 讓 LLM（proposer）反覆修改 agent harness（模型以外的提示詞、控制流程、工具介面、記憶與 context 管理）的方法，在提案端與篩選端加了一整包護欄降低過擬合。實驗涵蓋三個領域、八個 benchmark：每個領域只在一個 benchmark 上進化（evolve），再把 harness 原封不動拿去跑其他 benchmark；ID held-out 是同一個 benchmark 裡進化時沒用到的題目，OOD 是進化時完全沒看過的 benchmark
  source_quotes:
  - "讓一個 LLM 自動修改 agent 的 harness（模型以外的提示詞、控制流程、工具介面、記憶與 context 管理）"
  - "Google Cloud AI Research 的 RRSI"
  - "RRSI 完全不縮小 harness 能改的範圍，它只管兩件事：proposer 怎麼提出修改（提案端），以及哪些量到的進步可以變成永久狀態（篩選端）。"
  - "論文在三個領域、八個 benchmark 上實驗。每個領域只在一個 benchmark 上進化，然後把 harness 原封不動拿去跑其他 benchmark。"
  - "**ID held-out（in-distribution held-out）**：同一個 benchmark 裡，進化時沒用到的題目。"
  - "**OOD（out-of-distribution）**：進化時完全沒看過的 benchmark。"
  anchor_type: 設計參數
  numeric_kind: non_comparative
  numeric_reason: 計數
  importance: 2
  status: normal
- id: c3
  role: context
  text: 實驗中執行任務的 policy 固定為 Claude Opus 4.8，proposer、analyst、critic 也都是 Opus 4.8；四個基線 Meta-Harness、AHE、TTHE、HarnessX 都從同一個原始 harness 出發，共用 policy、evolve set 與候選預算
  source_quotes:
  - "其他設定：policy 固定為 Claude Opus 4.8，proposer、analyst（寫失敗回饋的）、critic 也都是 Opus 4.8。"
  - "四個基線 Meta-Harness、AHE、TTHE、HarnessX 都從同一個 \\( H_0 \\) 出發，共用 policy、evolve set 與候選預算。"
  anchor_type: 設計參數
  numeric_kind: non_comparative
  numeric_reason: 名稱
  qualifiers:
  - text: 對手是作者自己重跑的，論文沒說對手有沒有調參
    source_quote: "對手是作者自己重跑的，論文沒說對手有沒有調參"
  importance: 3
  status: normal
- id: c4
  role: evidence
  text: 在 agentic 領域（用法律工作 benchmark Harvey LAB 進化），相對沒進化的原始 harness：進化用題目上 RRSI 進步最小（+1.1），Meta-Harness 最大（+3.6）；同一 benchmark 沒用過的題上 RRSI 與 Meta-Harness 並列最高（+2.3）；在三個完全沒看過的 benchmark 上 RRSI 平均進步 +3.9，比最強對手 Meta-Harness 高 3.0 分，另外兩個對手掉到原始 harness 以下
  source_quotes:
  - "在進化用的題目上，RRSI 進步最小（+1.1），Meta-Harness 最大（+3.6）。在同一個 benchmark 沒用過的題上，大家差不多，RRSI 與 Meta-Harness 並列最高（+2.3）。差距出現在完全沒看過的 benchmark：RRSI 平均進步 +3.9，比最強對手 Meta-Harness 高 3.0 分，另外兩個對手掉到 \\( H_0 \\) 以下。"
  - "agentic | Harvey LAB | evolve（120 題）與 ID held-out（40 題） | 法律工作"
  anchor_type: 部落格考證
  comparison_target: 沒進化的原始 harness（H0）；四個既有方法 Meta-Harness、HarnessX、AHE、TTHE
  qualifiers:
  - text: OOD 平均是 blog 自己由表 1 算的；三個 OOD 分數的意思不同（加權評分表、勝率、任務成功率），平均只是方便的摘要，沒有單一含義
    source_quote: "三個 OOD 分數的意思不同（加權評分表、勝率、任務成功率），所以 OOD 平均只是方便的摘要，沒有單一含義。"
  - text: 只有 agentic 這個領域有逐一對手的數字
    source_quote: "只有 agentic 這個領域有逐一對手的數字"
  importance: 2
  status: normal
  figures:
  - file: figures/rrsi/table1.png
    article: rrsi
    src: table1.png
    caption: 表 1 — 與既有 harness 進化方法在 agentic workspace 任務上的比較。（來源：原始論文。）
    sha256: bb2bcb760d156f5a38af9d2d880c9698d0b5928a5f867b16346264a0fb4ebe73
- id: c5
  role: evidence
  text: 三個沒看過的 benchmark 上 RRSI 都是第一，比各自最強的對手高 3.5（JobBench）、3.2（GDPval）、2.2（APEX-Agents）分；blog 推論差距比對手彼此的差距還大，比較不像單純運氣，但這不是統計檢定
  source_quotes:
  - "三個 benchmark 上 RRSI 都是第一，比各自最強的對手高 3.5（JobBench）、3.2（GDPval）、2.2（APEX-Agents）分。"
  - "推論：三個 benchmark 全部第一，而且差距比對手彼此的差距（最好 40.6 對最差 38.0）還大，比較不像單純運氣，但這不是統計檢定。"
  anchor_type: 部落格考證
  comparison_target: 各 benchmark 上分數最高的既有方法
  importance: 3
  status: normal
- id: c6
  role: evidence
  text: 正則化本身的貢獻（表 2，agentic）：沒有任何正則化的進化對上 RRSI，加上護欄後進化用題目少拿 2.3 分（92.8 到 90.5），沒看過的題目多拿 3.3 分（40.3 到 43.6），每次試驗的 token 從 3.80M 降到 2.42M，省 36%，ID held-out 只差 0.3
  source_quotes:
  - "加上護欄後，進化用的題目少拿 2.3 分（92.8 到 90.5），沒看過的題目多拿 3.3 分（40.3 到 43.6），每次試驗的 token 從 3.80M 降到 2.42M，省了三分之一。"
  - "Unregularized 到 RRSI（正則化的貢獻） | \\( -2.3 \\) | +0.3 | +3.3 | 3.80M 到 2.42M（\\( -36\\% \\)）"
  anchor_type: 部落格考證
  comparison_target: 沒有任何正則化（拿掉 A 到 G）的進化
  qualifiers:
  - text: 只在 agentic 一個領域做了 ablation，每一列都只有一個數字、沒有標準差，3.3 分的差距有多穩無從判斷
    source_quote: "每一列都只有一個數字，沒有標準差，3.3 分的 OOD 差距有多穩無從判斷。…只在 agentic 一個領域做了 ablation，coding 與 engineering 沒有。"
  - text: 論文摘要寫「少 30% token」，blog 由這組對照算出來是少 36%，論文沒說 30% 拿什麼比
    source_quote: "論文摘要寫「少 30% token」，這個對照我算出來是少 36%，論文沒說 30% 拿什麼比。"
  importance: 2
  status: normal
  figures:
  - file: figures/rrsi/table2.png
    article: rrsi
    src: table2.png
    caption: 表 2 — 正則化的 ablation（agentic workspace）。OOD 平均是 JobBench、GDPval、APEX-Agents 的平均，Tokens/trial 是每次試驗平均消耗的 policy tokens（百萬）。（來源：原始論文。）
    sha256: b43ed8a5878ef46b2e7885ff291f7ed047e01678c1e4d041aed1d94c7068107a
- id: c7
  role: evidence
  text: 把正則化一組一組拿掉，規律很整齊：拿掉的越多，進化用題目分數越高（90.5、90.7、91.5、92.8），沒看過的題目越低（43.6、41.9、41.0、40.3）
  source_quotes:
  - "規律很整齊：拿掉的正則化越多，evolve 分數越高（90.5、90.7、91.5、92.8），OOD 越低（43.6、41.9、41.0、40.3）。"
  anchor_type: 實驗結果
  comparison_target: 完整 RRSI、拿掉提案端、拿掉篩選端、全部拿掉四個變體彼此
  qualifiers:
  - text: 仍然沒有單一零件的 ablation，只有提案端與篩選端兩大組
    source_quote: "仍然沒有單一零件的 ablation，只有兩大組。"
  importance: 3
  status: normal
  figures:
  - file: figures/rrsi/table2.png
    article: rrsi
    src: table2.png
    caption: 表 2 — 正則化的 ablation（agentic workspace）。OOD 平均是 JobBench、GDPval、APEX-Agents 的平均，Tokens/trial 是每次試驗平均消耗的 policy tokens（百萬）。（來源：原始論文。）
    sha256: b43ed8a5878ef46b2e7885ff291f7ed047e01678c1e4d041aed1d94c7068107a
- id: c8
  role: evidence
  text: 三個領域相對原始 harness 的結果：coding 進化用的 Terminal-Bench 2.1 +6.0、沒看過的 SWE-bench Verified +1.8；agentic 進化用的 Harvey LAB +1.1、三個沒看過的 benchmark +3.5 到 +4.7；engineering 進化用的 EngDesign +4.9、沒看過的 Frontier-Eng +4.3
  source_quotes:
  - "coding | Terminal-Bench 2.1：74.2 到 80.2 | +6.0 | SWE-bench Verified：82.0 到 83.8 | +1.8"
  - "agentic | Harvey LAB：89.4 到 90.5 | +1.1 | JobBench、GDPval、APEX-Agents | +3.5 到 +4.7"
  - "engineering | EngDesign：50.0 到 54.9 | +4.9 | Frontier-Eng：17.7 到 22.0 | +4.3"
  anchor_type: 實驗結果
  comparison_target: 同一時段量測的未進化原始 harness（H0）
  qualifiers:
  - text: coding 的 SWE-bench +1.8 與 coding 的雜訊帶 1.7 分差不多大，很難跟雜訊分開（blog 推論，兩者是不同 benchmark，不能直接當檢定）
    source_quote: "coding 的 OOD 進步很小：SWE-bench 的 +1.8 分，與 coding 的雜訊帶 1.7 分差不多大。兩者是不同的 benchmark，不能直接當檢定，但這個進步很難跟雜訊分開（推論）。"
  - text: Frontier-Eng 的 +4.3 來自很小的基期，大約只是 1.6 到 2 個金牌的分量
    source_quote: "Frontier-Eng 的 +4.3 來自很小的基期：4.3% 大約是 1.6 到 2 個金牌的分量（分母取 38 或 47 題）"
  importance: 3
  status: normal
  figures:
  - file: figures/rrsi/figure3.png
    article: rrsi
    src: figure3.png
    caption: 圖 3 — 三個領域的主要結果。每個數字都是相對同一時段量測的未進化 \( H_0 \)。（來源：原始論文。）
    sha256: 4ab876bda788b2b38b8befa859e0cd8e8d85c53ac84a273c40c2f0df4a2951ea
- id: c9
  role: evaluation
  text: 論文摘要的數字是挑最好看的：「最多進步 14.1 分」是較弱模型在進化用題目上的進步，「OOD 最多 4.7 分」是三個 benchmark 裡最好的一個，「比既有方法高 22.9%」是 Frontier-Eng 17.9 到 22.0，基期很小、相對百分比被放大
  source_quotes:
  - "論文摘要的數字是挑最好看的：「最多進步 14.1 分」是表 3 較弱模型在進化用題目上的進步，「OOD 最多 4.7 分」是三個 benchmark 裡最好的一個，「比既有方法高 22.9%」是 Frontier-Eng 的 17.9 到 22.0（圖 1（d）），基期很小，相對百分比被放大。"
  anchor_type: 部落格判斷
  comparison_target: 論文摘要宣稱的數字所對應的原表條件
  qualifiers:
  - text: 這裡的基期 17.9 與圖 3 的 17.7 略有出入，論文沒說明差在哪
    source_quote: "這裡的基期 17.9 與圖 3 的 17.7 略有出入，論文沒說明差在哪。"
  importance: 3
  status: normal
- id: c10
  role: evidence
  text: 換一個不同家族的 policy（Gemini 3.5 Flash）重新進化，coding 的進化用題目從 64.6 到 78.7（+14.1），SWE-bench Verified 從 76.8 到 79.0（+2.2）；SWE-bench 的進步都只有 +2 左右，與 coding 雜訊帶同量級，只測兩個模型、沒有標準差
  source_quotes:
  - "Gemini 3.5 Flash | 64.6 到 78.7（+14.1） | 76.8 到 79.0（+2.2）"
  - "表 3 要驗證的是換一個不同家族的模型重新進化，效果是否仍在。"
  - "SWE-bench 的進步都只有 +2 左右，與 coding 雜訊帶同量級。只測兩個模型，沒有標準差。"
  anchor_type: 實驗結果
  comparison_target: 同一 policy 的未進化原始 harness（H0）
  importance: 4
  status: normal
- id: c11
  role: evidence
  text: 把 Gemini 3.5 Flash 進化出的 harness 原封不動搬到沒參與進化的較弱模型 Gemini 3.1 Flash Lite，分數從 11.2 到 14.6（+3.4）；論文寫相對進步 30.4%，但絕對進步約只保留進化用模型 +14.1 的四分之一
  source_quotes:
  - "Gemini 3.1 Flash Lite 從 11.2 到 14.6（+3.4）。論文寫相對進步 30.4%，但絕對進步只有 +3.4，約保留進化用模型 +14.1 的四分之一。"
  anchor_type: 實驗結果
  comparison_target: Gemini 3.1 Flash Lite 搭配未進化原始 harness；進化用模型 Gemini 3.5 Flash 的 +14.1
  qualifiers:
  - text: 測的是進化用的同一批題目，只驗證了換模型、沒驗證換題目；Flash Lite 與 Flash 同屬 Gemini，不是跨家族，且只有一個弱模型
    source_quote: "測的是進化用的同一批題目，只驗證了換模型，沒驗證換題目。Flash Lite 與進化用的 Flash 同屬 Gemini，不是跨家族。只有一個弱模型，且只測往弱的方向。"
  importance: 4
  status: normal
- id: c12
  role: evidence
  text: 最終 harness 的成本：RRSI 是所有進化方法裡花得最少的，每次試驗 2.42M tokens、26.3 步，對手 27.3 到 34.6 步；AHE 最貴（3.82M tokens，多 58%），OOD 還少 4.4 分
  source_quotes:
  - "圖 4 要說的是 RRSI 是所有進化方法裡花得最少的。RRSI 每次試驗 2.42M tokens、26.3 步，對手是 27.3 到 34.6 步。AHE 最貴，3.82M tokens（多 58%），OOD 還少 4.4 分。"
  anchor_type: 實驗結果
  comparison_target: 四個既有 harness 進化方法的最終 harness
  qualifiers:
  - text: 這組成本比較只在 agentic workspace 的 evolve split 量測
    source_quote: "圖 4 — 各進化方法最終 harness 的成本（agentic workspace 的 evolve split）。"
    source: figure_caption
  - text: RRSI 仍比沒進化的原始 harness（1.56M、21.2 步）貴 55%；只量最後 harness 跑一次的成本，進化過程本身花多少論文沒報
    source_quote: "RRSI 仍比沒進化的 \\( H_0 \\)（1.56M、21.2 步）貴 55%。…這裡只量最後 harness 跑一次的成本，進化過程本身（20 輪、每輪多個候選、三個 LLM）花多少，論文沒報。"
  importance: 3
  status: normal
  figures:
  - file: figures/rrsi/figure4.png
    article: rrsi
    src: figure4.png
    caption: 圖 4 — 各進化方法最終 harness 的成本（agentic workspace 的 evolve split）。（a）的陰影區是 RRSI 完全勝過的區域：花更多 token，OOD 平均卻更低。（來源：原始論文。）
    sha256: 26616bd47fe21a051b574d0c61d9924ab5813154a4f14948d9cfae5faf4bc26b
- id: c13
  role: evidence
  text: 工程領域的 EngDesign 與 Frontier-Eng 由模擬器確定性評分，進步仍在（+4.9、+4.3），用來說明進步不是靠迎合 LLM judge 的口味；但這只證明工程領域，JobBench 的評審之一與 policy 同為 Opus 4.8，論文未討論評審偏好自家模型的可能
  source_quotes:
  - "EngDesign 與 Frontier-Eng 由模擬器確定性評分，進步仍在（+4.9、+4.3），用來說明進步不是靠迎合 LLM judge 的口味。疑點：這只證明工程領域。JobBench 的評審之一與 policy 同為 Opus 4.8，GDPval 評審之一同為 Claude 家族，論文未討論評審偏好自家模型的可能。"
  anchor_type: 原作者解讀
  comparison_target: 同一時段量測的未進化原始 harness（H0）
  importance: 4
  status: normal
- id: c14
  role: evaluation
  text: blog 指出的三大疑點：沒有變異數（每個數字都是一次進化的結果）；「泛化」只是同類任務之間換題，沒有測跨領域（例如拿 coding 進化的 harness 去測 workspace 任務）；每個零件都沒有單獨的證據
  source_quotes:
  - "**沒有變異數。** 每個數字都是一次進化的結果，沒說重跑幾次。"
  - "**「泛化」只是同類任務之間換題。** 沒有測跨領域，例如用 coding 進化的 harness 去測 workspace 任務。"
  - "**每個零件都沒有單獨的證據。**"
  anchor_type: 部落格判斷
  importance: 2
  status: normal
- id: c15
  role: evaluation
  text: 扣掉包裝後，真正穩的只有「沒有任何正則化的進化」對「RRSI」這一組對照，而且只在 agentic 一個領域；具體數字（OOD +3.3、省 36% token）耐久度低，只在一個領域、沒有變異數，會隨新模型過期
  source_quotes:
  - "這是這篇最扎實的證據。論文摘要裡其他數字都是挑最好看的那個，真正穩的只有這一組，而且只在 agentic 一個領域。"
  - "低 | 具體數字（OOD +3.3、省 36% token）與 L0 / L1 / L2 的命名 | 數字只在一個領域、沒有變異數，會隨新模型過期。"
  anchor_type: 部落格判斷
  comparison_target: 沒有任何正則化的進化
  importance: 3
  status: normal
```
