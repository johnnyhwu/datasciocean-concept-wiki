---
id: planning-scaffold-vs-brake
title: 同一個規劃開關，對弱模型是防早退的鷹架，對強模型是砍掉過度驗證的省錢煞車
type_hint: 發現
context_type: evidence_from_single_source
sources:
  - article: harness-design-coding-agents
    article_title: "Coding Agent Harness 怎麼設計？176 組實驗拆解上下文管理、規劃與 Bash vs 工具集"
    url: https://datasciocean.com/paper-intro/harness-design-coding-agents/
    sections:
      - 上下文管理：只壓縮中段，三塊積木組成五個等級
      - 176 組設定是怎麼算出來的
      - 任務規劃：每回合重新注入的持久計畫
      - 實驗二：規劃對弱模型是鷹架，對強模型是煞車
      - 弱模型：規劃讓它撐到第一次改檔
      - 強模型：規劃讓它知道什麼時候該停
      - 中等模型與 Terminal-Bench：兩股力量互相拉扯
      - 2. 依模型定位決定要不要開規劃，並把動態狀態放在尾端
      - 5. 評測時加入軌跡階段指標與最早失敗歸因
      - 結論
    first_appearance: true
parent: null
related:
  - harness-design-conditional-system
  - context-mgmt-survival-staged-elision
  - toolset-vs-bash-capability-crossover
  - context-edit-cost-by-position
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 規劃的角色隨模型能力翻轉：SWE-Bench 上開規劃讓會提早放棄的 Nemotron-3 30B 成功率從 13.6% 升到 25.2%，是撐到第一次改檔的鷹架；對 Nemotron-3 550B 與 Mistral，成功率只小降 2.0 與 0.4 個百分點，每題成本卻約省 30% 與 32%，是讓驗證停不下來的軌跡收尾的煞車
    source_quotes:
      - "**規劃的角色隨能力翻轉。** 對會提早放棄的弱模型，它是撐到第一次改檔的鷹架；對驗證停不下來的強模型，它是讓軌跡收尾的煞車。"
      - "Nemotron-3 30B | 13.6% → 25.2%（+11.6 pp）"
      - "Nemotron-3 550B | 67.8% → 65.8%（−2.0 pp） | 3.31 → 2.33 美元（約 −30%）"
      - "Mistral-3.5-128B | 69.0% → 68.6%（−0.4 pp） | 4.65 → 3.14 美元（約 −32%）"
    anchor_type: 實驗結果
    comparison_target: 開規劃對關規劃（T4、128k、全工具集，SWE-Bench）
    qualifiers:
      - text: 規劃只在 T4 上下文管理、128k 視窗下消融，不是全因子設計
        source_quote: "**規劃與動作空間只在 T4／128k 下消融**，不是全因子設計。"
      - text: 強模型省錢主要在 SWE-Bench；550B 在 Terminal-Bench 只省 3.6%，砍掉過度驗證的機制也是在 SWE-Bench 上觀察到的
        source_quote: "強模型開規劃主要是省錢，SWE-Bench 上約省 30% 到 32%（550B 在 Terminal-Bench 只省 3.6%，砍掉過度驗證這個機制也是在 SWE-Bench 上觀察到的）。"
    figures:
      - file: figures/harness-design-coding-agents/fig6-planning-on-off.png
        article: harness-design-coding-agents
        src: fig6-planning-on-off.png
        caption: 圖 6｜規劃開與關的絕對成功率與成本。（原論文 Figure 6）
        sha256: 59463cf9508ae9905ec74f14b0954deb0b9b12d06c3188cb765db3fc928dfdff
    importance: 1
    status: normal

  - id: c2
    role: context
    text: 這篇 Harness 設計研究實作的規劃是一個持久計畫鷹架，核心工具是 update_plan：沒有獨立的 Planner 模型，只是讓同一個模型維護一份待辦清單；計畫只存在 Harness 的記憶體裡、不累積進持久歷史，每回合組裝模型輸入時序列化成一個 <system-reminder> 區塊附加在輸入上；規劃實驗固定在 T4（預設的上下文管理等級：先免費省略，仍超標再呼叫摘要）、128k 視窗、全工具集，只切換規劃開或關
    source_quotes:
      - "論文實作的規劃是一個**持久計畫鷹架**（Persistent Planning Scaffold），核心工具是 `update_plan`。"
      - "沒有獨立的 Planner 模型，只是讓同一個模型維護一份待辦清單。"
      - "**計畫存在哪**：計畫只存在 Harness 的記憶體裡，不寫硬碟，也不累積進持久歷史 \\(H\\)。每回合組裝模型輸入時，Harness 把當前計畫序列化成一個 `<system-reminder>` 區塊，附加在輸入上。"
      - "這組實驗固定在 T4、128k、全工具集，只切換規劃開或關。"
      - "T4（預設） | ✓ | ✓ | ✓ | \\(B_1\\)（0.60）→ \\(B_2\\)（0.85） | 先免費省略，仍超標再呼叫摘要"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 規格上限
    importance: 2
    status: normal

  - id: c3
    role: mechanism
    text: 規劃的使用規則：System Prompt 規定非簡單任務（3 步以上）的第一個動作必須呼叫 update_plan，計畫還是空的就注入催促提醒；每次呼叫都要重送完整清單、直接覆蓋舊清單；同一時間只能有一項 in_progress，完成就立刻勾選
    source_quotes:
      - "**強制起手式**：System Prompt 規定，非簡單任務（3 步以上）的第一個動作必須呼叫 `update_plan`。只要計畫還是空的，Harness 就會注入催促提醒。"
      - "**整份覆寫**：每次呼叫 `update_plan` 都要重送完整清單，直接覆蓋舊清單，沒有局部增刪。"
      - "**執行紀律**：同一時間只能有一項 `in_progress`，完成就立刻勾選，不能累積幾項再一次批次勾選。"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 定義
    qualifiers:
      - text: 執行紀律是程式碼層硬性攔截還是純靠 Prompt 約束，blog 指出原文沒有說明
        source_quote: "程式碼層會不會硬性攔截，還是純粹靠 Prompt 約束，原文沒有說明。"
    importance: 3
    status: normal

  - id: c4
    role: evidence
    text: 弱模型的問題是太早放棄：關掉規劃時，Nemotron-3 30B 在 SWE-Bench 的中位軌跡只有 5 回合，68.6% 的執行沒改任何檔案就結束、58.4% 結束時還停在定位階段；開了規劃後這兩個比例降到 27.8% 和 10.4%，中位回合變成 40，每題成本從 0.02 升到 0.09 美元
    source_quotes:
      - "關掉規劃時，30B 在 SWE-Bench 的中位軌跡只有 5 回合；68.6% 的執行沒改任何檔案就結束，58.4% 結束時還停在定位階段。開了規劃之後，這兩個比例分別降到 27.8% 和 10.4%。"
      - "Nemotron-3 30B | 13.6% → 25.2%（+11.6 pp） | 0.02 → 0.09 美元 | 5 → 40"
    anchor_type: 實驗結果
    comparison_target: Nemotron-3 30B 開規劃對關規劃（T4、128k、全工具集，SWE-Bench）
    importance: 2
    status: normal

  - id: c5
    role: mechanism
    text: 規劃的強制起手式與每回合注入的計畫提醒，讓 30B 撐過最初的探索、至少嘗試一次改檔，多出來的回合就是成本上升的原因；Terminal-Bench 上方向一樣，成功率 +4.5 個百分點、成本上升約 75%
    source_quotes:
      - "白話來說，30B 的問題是「太早放棄」。規劃的強制起手式與每回合注入的計畫提醒，讓它撐過最初的探索、至少嘗試一次改檔，多出來的回合也就是成本上升的原因。Terminal-Bench 上方向一樣：成功率 +4.5 個百分點，成本上升約 75%。"
    anchor_type: 部落格推論
    comparison_target: Nemotron-3 30B 開規劃對關規劃（Terminal-Bench）
    importance: 3
    status: normal

  - id: c6
    role: evidence
    text: 強模型剛好相反：開規劃後 550B 的 SWE-Bench 中位軌跡從 108 回合縮到 74 回合、Mistral 從 68 縮到 53；縮短的部分主要是改檔後的驗證，而不是定位或修補，未改檔就結束的比例與檔案定位失敗的比例幾乎沒變
    source_quotes:
      - "550B 與 Mistral 剛好相反。開規劃後，550B 的 SWE-Bench 中位軌跡從 108 回合縮到 74 回合，Mistral 從 68 縮到 53。按階段拆解，縮短的部分**主要是改檔後的驗證**（Post-edit Verification），而不是定位或修補；未改檔就結束的比例與檔案定位失敗的比例幾乎沒變。"
    anchor_type: 實驗結果
    comparison_target: 開規劃對關規劃的 SWE-Bench 中位軌跡長度（T4、128k、全工具集）
    importance: 2
    status: normal

  - id: c7
    role: mechanism
    text: 論文認為（但只是推測）規劃主要改善了強模型的「停止行為」：它們本來就會改，問題是改完之後反覆驗證停不下來；背後的機制論文沒有說明
    source_quotes:
      - "論文認為（但只是推測）規劃主要改善了強模型的「停止行為」：它們本來就會改，問題是改完之後反覆驗證停不下來。至於背後的機制，論文沒有說明"
    anchor_type: 原作者解讀
    importance: 3
    status: normal

  - id: c8
    role: evidence
    text: 開規劃後的互動量變化（論文 Table 5）：30B 在 SWE-Bench 的回合數 +293.2%、工具呼叫 +474.0%；550B 在 SWE-Bench 的回合數 −24.3%、工具呼叫 −24.5%，在 Terminal-Bench 上變化很小（回合數 +6.8%）；Mistral 在兩套基準上回合數、工具呼叫與每次呼叫平均輸入 tokens 三個指標全部下降
    source_quotes:
      - "論文 Table 5 列出規劃開啟後，回合數、工具呼叫數與每次呼叫平均輸入 tokens 的相對變化"
      - "Nemotron-3 30B | +293.2% | +474.0% | +104.1%"
      - "Nemotron-3 550B | −24.3% | −24.5% | −12.4% | +6.8% | +7.9% | −1.7%"
      - "Mistral 在兩套基準上三個指標全部下降；550B 只在 SWE-Bench 明顯下降，Terminal-Bench 上的變化很小。"
    anchor_type: 實驗結果
    comparison_target: 開規劃對關規劃的相對變化（T4、128k、全工具集）
    importance: 4
    status: normal

  - id: c9
    role: evidence
    text: 中等能力的 Nemotron-3 120B 是過渡區間：SWE-Bench 成功率 46.6% → 44.0%（−2.6 pp，不顯著），開規劃後未改檔就結束的比例反而從 15.6% 升到 24.4%，規劃在中等能力下不是單純的加分；Terminal-Bench 成本則降約 26%
    source_quotes:
      - "Nemotron-3 120B | 46.6% → 44.0%（−2.6 pp，不顯著） | 0.25 → 0.34 美元 | 27 → 33 | 過渡區間；Terminal-Bench 成本反而降約 26%"
      - "開規劃後未改檔就結束的比例反而從 15.6% 升到 24.4%，可見規劃在中等能力下不是單純的加分。"
    anchor_type: 實驗結果
    comparison_target: Nemotron-3 120B 開規劃對關規劃（T4、128k、全工具集）
    importance: 3
    status: normal

  - id: c10
    role: evidence
    text: Terminal-Bench 上規劃同時有兩股相反的效果：一邊把原本會提早結束的軌跡拉長，一邊把過長的長尾截短，兩者誰大決定成本方向：30B 約 +75%、120B 約 −26%、550B 約 −3.6%、Mistral 約 −40%；成功率方面 550B 與 Mistral 分別下降 1.1 與 2.2 個百分點
    source_quotes:
      - "Terminal-Bench 上，規劃同時有兩股相反的效果：一邊把原本會提早結束的軌跡拉長，一邊把過長的長尾截短。兩者誰大，決定了成本方向："
      - "Nemotron-3 30B | 約 +75%"
      - "Nemotron-3 120B | 約 −26%"
      - "Nemotron-3 550B | 約 −3.6%"
      - "Mistral-3.5-128B | 約 −40%"
      - "成功率方面，550B 與 Mistral 在 Terminal-Bench 上分別下降 1.1 與 2.2 個百分點"
    anchor_type: 實驗結果
    comparison_target: 開規劃對關規劃的 Terminal-Bench 每題成本與成功率（T4、128k、全工具集）
    importance: 3
    status: normal

  - id: c11
    role: evaluation
    text: 只看最終 Pass Rate 會誤判規劃：強模型開規劃後分數持平、卻省下大筆成本，光看分數會以為「規劃沒用」
    source_quotes:
      - "只看最終的 Pass Rate 很容易誤判：強模型開規劃後分數持平、卻省下大筆成本，光看分數會以為「規劃沒用」。"
    anchor_type: 部落格判斷
    importance: 3
    status: normal

  - id: c12
    role: evaluation
    text: 把每回合變動的計畫放在輸入尾端，可以保住長歷史的 Prefix Cache（推理服務的 KV Cache 前綴快取，只能重用從頭開始完全相同的那一段）：下一回合換掉計畫時，前面的 System、Tools 與長歷史仍然一字不差、可以全部命中快取；反過來把計畫放在歷史之前，計畫一更新，後面動輒 30k 到 100k tokens 的歷史就全部快取失效，首字延遲與費用都會暴增
    source_quotes:
      - "推理服務的 Prefix Cache（KV Cache 前綴快取）只能重用「從頭開始完全相同」的那一段。動態計畫放在最尾端時，下一回合把舊計畫拔掉、換上新計畫，前面的 System、Tools 與 \\(H_1 \\dots H_{t-1}\\) 長歷史仍然一字不差，可以全部命中快取"
      - "反過來，如果把計畫放在歷史之前，計畫一更新，後面整段動輒 30k 到 100k tokens 的歷史就全部快取失效，首字延遲與費用都會暴增。"
    anchor_type: 部落格推論
    numeric_kind: non_comparative
    numeric_reason: 假設題設
    qualifiers:
      - text: 這是 blog 的工程推論，論文完全沒有討論 KV Cache 命中率；論文的寫法是把計畫附加到模型輸入尾端
        source_quote: "這一段是本文的工程推論，論文完全沒有討論 KV Cache 命中率。不過論文的寫法是「後續回合把計畫附加到模型輸入」，也就是放在尾端，這個位置剛好對快取最友善。"
    importance: 3
    status: normal

  - id: c13
    role: evaluation
    text: 論文沒有交代為什麼計畫不寫進歷史、為什麼要整份覆寫；合理的推斷是不讓一版又一版的舊計畫在歷史裡累積吃掉 token、也不會在壓縮時被誤刪，整份覆寫則避開局部 diff 指錯 index 這類問題
    source_quotes:
      - "論文沒有交代為什麼計畫不寫進歷史、為什麼要整份覆寫。合理的推斷是：不讓一版又一版的舊計畫在歷史裡累積吃掉 token、也不會在壓縮時被誤刪；整份覆寫則避開局部 diff 指錯 index 這類問題。"
    anchor_type: 部落格推論
    importance: 4
    status: normal
```

