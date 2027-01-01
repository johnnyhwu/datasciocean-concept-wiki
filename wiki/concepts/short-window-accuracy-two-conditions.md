---
id: short-window-accuracy-two-conditions
title: "短視窗加壓縮的準確度大致持平，靠的是頂級模型，以及多數題目本來就不長"
type_hint: 發現
context_type: bound_to_source
sources:
  - article: no-need-long-context
    article_title: "你真的需要超長 Context 嗎？NVIDIA 論文拆解交接單壓縮與「省 4–8 倍」帳單真相"
    url: https://datasciocean.com/paper-intro/no-need-long-context/
    sections:
      - "長 Context 為什麼貴？從 KV Cache 到 GPU 吞吐量"
      - "Context Compaction 是什麼？三種歷史管理機制對比"
      - "短視窗壓縮的準確度真的沒掉嗎？13 個基準實測拆解"
      - "RQ1 長流程：6 個基準大致穩住，但多數題目沒怎麼被壓縮"
      - "RQ3 每步交接（SAC）與中小型開源模型的崩潰邊界"
      - "論文沒回答的限制與工程落地建議"
    first_appearance: true
parent: null
related:
  - six-field-handoff-note
  - long-docs-selective-reading
  - compaction-savings-assumed-discount
  - compaction-threshold-escape-valve
  - context-mgmt-survival-staged-elision
  - skillstate-state-replaces-history
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: "用短視窗加上壓縮，準確度在頂級閉源模型上大致持平，但前提是大多數題目原本就只需要交接 0 到 2 次；真正超長、必須反覆交接的題目表現如何，論文沒有拆開報告"
    source_quotes:
      - "在頂級閉源模型上大致持平，但前提是大多數題目原本就只需要交接 0 到 2 次。"
      - "真正超長、必須反覆交接的少數長題表現如何，論文並沒有按題長分桶拆開報告。"
    anchor_type: 部落格判斷
    comparison_target: "同模型保留完整歷史的對照組"
    qualifiers:
      - text: "論文沒有報告重複執行次數或信賴區間，正負 2 到 5 pp 的起伏多半落在抽樣雜訊內"
        source_quote: "論文沒有報告重複執行次數或信賴區間。…因此圖上出現正負 2 到 5 pp 的小幅起伏（包含某些設定看似「壓縮後反而變準」），多半落在抽樣雜訊範圍內"
    importance: 1
    status: normal

  - id: c2
    role: context
    text: "NVIDIA 論文《You don't need long context》把接近 256K 的視窗稱為長、16K 到 50K 稱為短，要驗證 Agent 任務能不能在短視窗裡完成；壓縮（compaction）是指對話快滿時，讓模型寫下交接狀態、丟棄舊歷史並開啟新對話"
    source_quotes:
      - "論文把「長」界定在接近 256K 的量級，「短」則是 16K 到 50K"
      - "長流程能不能在短視窗完成（RQ1）"
      - "Context compaction 是讓模型在對話快滿時寫下交接狀態、丟棄舊歷史並開啟新對話的機制。"
    anchor_type: 背景說明
    comparison_target: "論文界定的長視窗（接近 256K）"
    importance: 2
    status: normal

  - id: c3
    role: context
    text: "論文比較三種歷史管理方式：全程記錄（FHA）不壓縮，當對照組；滿了才交接（EoCC）超過門檻時寫交接單並開新對話；每步交接（SAC）每執行一個動作就更新交接單並換新對話"
    source_quotes:
      - "**全程記錄**（FHA） | Full-History Accumulation | 不壓縮，作為實驗對照組"
      - "**滿了才交接**（EoCC） | End-of-Conversation Compaction | 超過門檻（如 `32K/24K` 的 24K）時寫交接單並開新對話"
      - "**每步交接**（SAC） | Single-Action Compaction | 每執行一個動作、看完結果就立刻更新交接單並換新對話"
    anchor_type: 設計參數
    figures:
      - file: figures/no-need-long-context/fig2-context-regimes.png
        article: no-need-long-context
        src: fig2-context-regimes.png
        caption: "圖 2｜三種 context 管理機制下，每段對話實際放了哪些訊息。留意最右側 SAC 每個動作包含「執行動作」與「更新狀態」兩輪模型呼叫。（來源：原始論文 Figure 3）"
        sha256: 897582e0b02325570654b78a5d3c313b9cb90360a2e9065994e6eb6259af418e
    importance: 2
    status: normal

  - id: c4
    role: anchor
    text: "6 個長流程基準共 44 組短視窗設定裡，準確度掉超過 2 個百分點的有 6 組：Claude Opus 4.5 佔 1 組，GPT 5.6 Sol 佔 5 組"
    source_quotes:
      - "在 6 個長流程基準共 44 組設定裡，掉超過 2 個百分點的僅有 Opus 4.5 的 1 組與 GPT 5.6 Sol 的 5 組"
      - "主力實驗在 Claude Opus 4.5 與 GPT 5.6 Sol 上跑了 13 個基準。"
    anchor_type: 實驗結果
    comparison_target: "同模型的全程記錄對照組"
    qualifiers:
      - text: "論文沒有報告重複執行次數或信賴區間，正負 2 到 5 pp 的起伏多半落在抽樣雜訊內"
        source_quote: "論文沒有報告重複執行次數或信賴區間。…因此圖上出現正負 2 到 5 pp 的小幅起伏（包含某些設定看似「壓縮後反而變準」），多半落在抽樣雜訊範圍內"
      - text: "這是 Opus 4.5 與 GPT 5.6 Sol 的結果；中小型開源模型壓縮門檻收太緊會明顯掉分甚至崩潰"
        source_quote: "前述「大致持平」全都是 Opus 4.5 與 GPT 5.6 Sol 這種頂級模型撐出來的。論文 Appendix D（Table 9、Table 10）換上中小型開源模型後，只要壓縮門檻收太緊，就會明顯掉分甚至整個崩潰。"
    figures:
      - file: figures/no-need-long-context/fig3-long-horizon-results.png
        article: no-need-long-context
        src: fig3-long-horizon-results.png
        caption: "圖 4｜長流程任務（RQ1）在不同總上限下的表現：上排為相對於全程記錄的準確度變化，下排為論文估算的節省倍數。（來源：原始論文 Figure 5）"
        sha256: 115e5d33586e05486a9e5d36b6e7d3fa309d055e5f601fef7f559d5775227c5d
    importance: 2
    status: normal

  - id: c5
    role: evidence
    text: "題目本來就不長：Opus 4.5 跑 SWE-bench Verified，完全不壓縮時中位數題目的整段對話是 32K，最長的一題到 200K；開到 48K 上限時，超過一半的題目從頭到尾碰不到壓縮門檻"
    source_quotes:
      - "以 Opus 跑 SWE-bench Verified 為例，完全不壓縮時，中位數題目的整段對話才 32K，最長的一題才到 200K（論文 Table 3）。因此開到 48K 上限時，超過一半的題目從頭到尾根本碰不到門檻"
      - "掉超過 2 pp 的在 Opus 4.5 只有 1 組"
    anchor_type: 實驗結果
    comparison_target: "中位數題目與最長題目的對話長度，對照 48K 視窗上限"
    importance: 2
    status: normal

  - id: c6
    role: mechanism
    text: "「大致持平」主要靠不需要交接、或交接一兩次的題目撐起來，反覆交接的長題表現如何，論文沒有拆開報告"
    source_quotes:
      - "「大致持平」主要是靠**不需要交接、或只需交接 1 到 2 次的題目**撐起來的。真正超長、必須反覆交接的少數長題表現如何，論文並沒有按題長分桶拆開報告。"
    anchor_type: 部落格判斷
    importance: 3
    status: normal

  - id: c7
    role: evidence
    text: "多跳查證基準 FRAMES 最容易小跌：Opus 4.5 掉超過 2 個百分點的那一組就在 FRAMES（24K 上限，掉 3.7 pp），GPT 5.6 Sol 的 5 組裡 FRAMES 佔 3 組"
    source_quotes:
      - "掉超過 2 pp 的在 Opus 4.5 只有 1 組（FRAMES 24K 掉 3.7 pp），在 GPT 5.6 Sol 有 5 組（FRAMES 佔 3 組、Terminal-Bench 佔 2 組）。FRAMES 是最容易小跌的題型"
      - "FRAMES（多跳查證）"
    anchor_type: 實驗結果
    comparison_target: "同模型的全程記錄對照組"
    qualifiers:
      - text: "論文沒有報告重複執行次數或信賴區間，正負 2 到 5 pp 的起伏多半落在抽樣雜訊內"
        source_quote: "論文沒有報告重複執行次數或信賴區間。…因此圖上出現正負 2 到 5 pp 的小幅起伏（包含某些設定看似「壓縮後反而變準」），多半落在抽樣雜訊範圍內"
    importance: 3
    status: normal

  - id: c8
    role: mechanism
    text: "FRAMES 容易小跌的合理推論是：它必須一路累積多跳證據，交接時最容易遺漏拼圖"
    source_quotes:
      - "FRAMES 是最容易小跌的題型，合理推論是它必須一路累積多跳證據，交接時最容易遺漏拼圖。"
    anchor_type: 部落格推論
    importance: 3
    status: normal

  - id: c9
    role: evidence
    text: "極端的每步交接（SAC）把峰值對話長度從對照組的 130K 到 200K 壓到 15K 到 37K，最多縮小約 12 倍"
    source_quotes:
      - "把交接推到極端的 SAC，成功將峰值對話長度從對照組的 130K–200K 壓低到 15K–37K（最多縮小約 12 倍，中位數僅剩 7K–9K）。"
    anchor_type: 實驗結果
    comparison_target: "全程記錄對照組的峰值對話長度"
    qualifiers:
      - text: "SAC 的準確度僅在兩個寫程式基準測過，且沒有成本數字"
        source_quote: "只在兩個寫程式基準測過準確度，完全沒有成本數字。"
    importance: 3
    status: normal

  - id: c10
    role: evidence
    text: "每步交接在 SWE-bench Verified 的 500 題上，Opus 4.5 從 350 題變 351 題，GPT 5.6 Sol 從 422 題變 412 題（−2 pp），仍在誤差邊緣"
    source_quotes:
      - "Opus／SWE-bench Verified | 500 | 70.0%（350 題） | 70.2%（351 題）"
      - "GPT／SWE-bench Verified | 500 | 84.4%（422 題） | 82.4%（412 題）"
      - "SWE-bench Verified 上 Opus 持平、GPT 少解 10 題（−2 pp），仍在誤差邊緣。"
      - "套用到自家模型前"
      - "前述「大致持平」全都是 Opus 4.5 與 GPT 5.6 Sol"
    anchor_type: 實驗結果
    comparison_target: "同模型全程記錄的答對題數"
    importance: 3
    status: normal

  - id: c11
    role: qualifier
    text: "換模型就要重測壓縮門檻：換上中小型開源模型後，壓縮門檻收太緊會明顯掉分甚至整個崩潰，別把頂級模型的門檻設定直接照抄"
    source_quotes:
      - "論文 Appendix D（Table 9、Table 10）換上中小型開源模型後，只要壓縮門檻收太緊，就會明顯掉分甚至整個崩潰。套用到自家模型前，務必重測可承受的門檻，別直接抄 16K。"
      - "別把 Opus 4.5 的 16K 設定直接複製貼上。"
    anchor_type: 部落格判斷
    importance: 2
    status: normal

  - id: c12
    role: evaluation
    text: "反覆交接五次、十次以上會不會讓錯誤滾雪球，論文沒有按題長分桶的數據可以回答，而這正是最該擔心的超長任務"
    source_quotes:
      - "**最該擔心的超長任務沒有獨立成績**：反覆交接 5 次、10 次以上會不會引發錯誤滾雪球，必須等按題長分桶的數據才能回答。"
    anchor_type: 部落格判斷
    importance: 3
    status: normal
```

## 名詞補充（通用知識，非 blog 內容）

- pp：百分點（percentage point），兩個百分比相減的差
- 中位數：把題目依對話長度排序後，排在正中間那一題的值
