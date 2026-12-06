---
id: skillzip-zip-on-write-prevent-redundancy
title: 冗餘預防比事後清除便宜：Zip-on-Write 每收到一個修補就局部整理，越早開啟膨脹越少
type_hint: 方法
context_type: bound_to_source
sources:
  - article: skillzip
    article_title: "AI Agent 的技能檔案越演化越肥？拆解 SkillZip 不跑任務也能瘦身的做法"
    url: https://datasciocean.com/paper-intro/skillzip/
    sections:
      - 為什麼需要一個「持續」模式
      - Sidecar 機制
      - 四種操作：ABSORB / REFINE / EXTEND / REFACTOR
      - 候選搜尋範圍限縮
      - 什麼時候觸發全域 repack
      - RQ5：Zip-on-Write 的效果，直接驗證持續壓縮機制
      - 這篇論文真正的貢獻是什麼
    first_appearance: true
parent: null
related:
  - skillzip-typed-contract-coverage-constraint
  - skillzip-results-compression-vs-fidelity
  - relevance-vs-redundancy-compression
  - clm-text-steering-and-skill-evolution
  - skillopt-overview
  - harness2-two-level-recursion
  - ctx2skill-cross-time-replay
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 論文的 takeaway 是「redundancy is cheaper to prevent than to remove」：冗餘「預防」比「事後清除」便宜；SkillZip 的持續壓縮模式 Zip-on-Write 在新增時就順手整理，越早開啟效果越好，不用等膨脹了才回頭處理
    source_quotes:
      - "這個 RQ 最值得記住的一句話，是論文原文的 takeaway：「redundancy is cheaper to prevent than to remove」。冗餘「預防」比「事後清除」便宜，越早開啟持續壓縮，效果越好，不用等到膨脹了才回頭處理。"
    anchor_type: 原作者解讀
    qualifiers:
      - text: 支撐這個結論的實驗是在 LiveMath 上跑 16 輪自我演化、三個模型
        source_quote: "在 LiveMath 上跑 16 輪自我演化，三個模型的結果是"
    importance: 1
    status: normal

  - id: c2
    role: context
    text: 自我演化 agent 實際上是不斷收到小 patch，不是整份重寫；每次都重跑一次完整的一次性壓縮，成本會隨 skill 變大而越來越貴。Zip-on-Write 只處理這次新增的 patch，不把整份 skill 重新分析一次
    source_quotes:
      - "Self-evolving agent 實際運作是不斷收到小 patch，一次修正、一次新增，不是整份重寫。如果每次都重跑一次完整的 One-Shot 流程，成本會隨 skill 越變越大而越來越貴。Zip-on-Write 要解決的問題是：只處理這次新增的 patch，不用把整份 skill 重新分析一次。"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c3
    role: mechanism
    text: SkillZip 另存一個 sidecar 檔 skillzip.json，放目前的合約、來源對應、scope tree、workflow graph 與候選索引，agent 不讀它；agent 實際載入的只有渲染出來的 SKILL.md，每次 sidecar 更新後重新渲染
    source_quotes:
      - "SkillZip stores a sidecar, skillzip.json, containing the current contract, source provenance, scope tree, workflow graph, and candidate indices. The rendered SKILL.MD remains the only artifact loaded by the agent."
      - "agent 本身不會讀這個檔案，這是 SkillZip 自己維護的工作記憶；`SKILL.md` 是渲染出來的最終文字，是 agent 實際載入、實際讀取的東西，每次 sidecar 更新後都要重新 render 一次。"
    anchor_type: 設計參數
    importance: 3
    status: normal

  - id: c4
    role: mechanism
    text: 每個新 patch 被歸成四種操作之一：ABSORB（只是重述現有規則，沒有新內容）、REFINE（替現有單元加上 guard、tool argument、validation 或 exception）、EXTEND（引入真正全新的規則）、REFACTOR（讓某個舊規則或流程「現在」變得值得共用）
    source_quotes:
      - "ABSORB 表示 patch 只是重述現有規則，沒有增加任何新的合約內容；REFINE 表示 patch 幫現有單元加了 guard、tool argument、validation 或 exception；EXTEND 表示 patch 引入一個真正全新的規則；REFACTOR 表示 patch 讓某個舊有的規則或流程「現在」變得值得共用。"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c5
    role: mechanism
    text: REFACTOR 是四種操作裡唯一一種不是因為新內容本身、而是因為新內容改變了周邊環境「划不划算」而觸發的操作：例如兩個分支各寫一次的驗證-修復流程還不夠划算共用，新 patch 讓第三個分支也加上同樣流程後，就可能值得重構成一份共用流程
    source_quotes:
      - "REFACTOR 的情況是目前分支 A、B 各自寫了一次「驗證-修復」流程"
      - "還不夠划算共用），新 patch 讓分支 C 也新增完全一樣的流程"
      - "於是 REFACTOR，把三份獨立流程重構成一份共用流程。"
      - "REFACTOR 是四種操作裡唯一一種「不是因為新內容本身，而是因為新內容改變了周邊環境的划算與否」而觸發的操作。"
    anchor_type: 部落格考證
    importance: 3
    status: normal

  - id: c6
    role: mechanism
    text: host 先篩掉不可行的操作，再從可行的操作裡選讓總長度目標增加最少的那一個；論文強調沒有任何操作是因為提升任務分數而被接受，維持 evaluation-free
    source_quotes:
      - "The host selects the feasible operation with the smallest increase in Eq. (4)."
      - "實際運作是先篩掉不可行的操作"
      - "論文也特別強調：「No operation is accepted because it improves a task score.」"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c7
    role: evaluation
    text: 比的是「增加最少」，不是「哪個變小最多」：持續壓縮處理的是新增內容，除非觸發 REFACTOR，總長度原則上只會持平或增加；一次性壓縮是壓掉既有的胖，持續壓縮是新增時盡量少長胖
    source_quotes:
      - "比的是「增加最少」，不是「哪個變小最多」。因為 Zip-on-Write 處理的是新增內容，資訊量原則上只會持平或增加，不會無中生有地減少，除非觸發了 REFACTOR"
      - "一個是壓縮既有的胖，一個是新增時盡量少長胖。"
    anchor_type: 部落格考證
    importance: 3
    status: normal

  - id: c8
    role: mechanism
    text: 候選搜尋只限同型別、目前 scope、其祖先 scope 與前後相鄰的 workflow 節點；複雜度只跟這個 patch 抽出的單元數與檢索出的少量候選有關，不會隨整份 skill 的歷史長度變大
    source_quotes:
      - "Candidate search is restricted to the matching type, current scope, ancestor scopes, and adjacent workflow nodes."
      - "複雜度是 \\( O(d \\cdot k) \\)，\\( d \\) 是這個 patch 抽出的單元數，\\( k \\) 是檢索出的候選數量（一個小常數），不會隨著整份 skill 的歷史長度增加而變大。"
    anchor_type: 設計參數
    importance: 3
    status: normal

  - id: c9
    role: evaluation
    text: 只看附近的代價，是可能漏掉跨 scope 才能發現的共用機會：兩個原本無關的分支各自累積 patch 後才出現一模一樣的流程，單次的局部比對抓不到
    source_quotes:
      - "代價是可能漏掉「跨 scope」才能發現的共用機會。例如兩個原本毫無關聯的分支，各自累積 patch 之後，現在才發現有一段一模一樣的流程，但因為每次只看「附近」，這種跨越不相關分支的共用機會不會被單次的局部比對抓到。"
    anchor_type: 部落格推論
    importance: 3
    status: normal

  - id: c10
    role: mechanism
    text: 為了補上局部搜尋的盲點，sidecar 追蹤約略計數，三個條件任一滿足就觸發全域 repack：估計可回收的省下空間超過門檻、自上次 repack 以來合約成長超過一定比例、累積了一定數量的 patch；repack 只整理精簡的合約，不重新分析歷史文字
    source_quotes:
      - "三個觸發條件任一滿足就觸發：條件一是估計可回收的省下空間超過門檻值"
      - "條件二是合約成長超過 \\( \\rho \\)（自從上次 repack 以來）；條件三是累積了 \\( B \\) 個 patch。"
      - "Repacking operates on the compact contract rather than all historical prose."
    anchor_type: 設計參數
    importance: 3
    status: normal

  - id: c11
    role: mechanism
    text: 論文證明了局部更新的等價性：在沒有跨 scope 新 reuse 機會時，局部優化等於全域重跑，讓「只看附近」有理論支撐，而不只是工程捷徑
    source_quotes:
      - "在沒有跨 scope 新 reuse 機會時，局部優化等於全域重跑，這個證明讓「只看附近」這件事有理論支撐，不只是一個工程捷徑。"
    anchor_type: 原作者解讀
    importance: 3
    status: normal

  - id: c12
    role: evidence
    text: 三個模型在 LiveMath 上自我演化 16 輪：不壓縮時 skill 膨脹到 2.5 倍到 3.7 倍；Zip-on-Write 從第 1 輪就開啟，能控制在 1.6 倍到 1.9 倍；到第 8 輪才開啟只能追回部分膨脹，例如 Kimi-K2.6 是 2.6 倍對 1.9 倍
    source_quotes:
      - "在 LiveMath 上跑 16 輪自我演化，三個模型的結果是"
      - "不壓縮的情況下膨脹到 2.5 倍到 3.7 倍；Zip-on-Write 從第 1 輪就開啟的話，能控制在 1.6 倍到 1.9 倍"
      - "Zip-on-Write 到第 8 輪才開啟的話，只能追回部分膨脹，追不上「從第 1 輪就開啟」的效果，例如 Kimi-K2.6 的情況是 2.6 倍對 1.9 倍。"
    anchor_type: 實驗結果
    comparison_target: 不壓縮（2.5–3.7 倍）與第 1 輪就開啟（1.6–1.9 倍）兩種情境；倍數相對自我演化前的初始 skill 長度
    figures:
      - file: figures/skillzip/figure6.png
        article: skillzip
        src: figure6.png
        caption: 圖5 — 在 LiveMath 上跑 16 輪自我演化，比較不壓縮、第 8 輪才啟動、第 1 輪就啟動 Zip-on-Write 三種情境下的 skill 長度變化。（來源：原始論文 Figure 6。）
        sha256: ae5233c9d137af80401464e7c3815402a2f9cea54850acf4f228e309dd5616cc
    importance: 2
    status: normal

  - id: c13
    role: evidence
    text: 準確率方面，從頭就壓縮的配置最終準確率跟完全不壓縮的版本打平或略高，沒有新增額外的準確率疑慮
    source_quotes:
      - "準確率方面，從頭就壓縮的配置，最終準確率跟完全不壓縮的版本打平或略高，沒有新增額外的準確率疑慮。"
    anchor_type: 實驗結果
    comparison_target: 完全不壓縮的版本
    importance: 2
    status: normal
```

## 名詞補充（通用知識，非 blog 內容）

- sidecar：和主檔案放在一起、由工具自己維護的輔助檔案，主程式不直接使用它。
