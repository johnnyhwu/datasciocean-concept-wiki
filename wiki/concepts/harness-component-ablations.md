---
id: harness-component-ablations
title: 一次只改一個外殼元件，成功率都沒動：放任 Subagent 讓成本暴增 3 到 24 倍，把工具輸出截緊才真的省錢
type_hint: 發現
context_type: bound_to_source
sources:
  - article: harness-tax
    article_title: "Harness Tax 是什麼？同一個模型換 Coding Agent 外殼，帳單最高差 5.1 倍"
    url: https://datasciocean.com/paper-intro/harness-tax/
    sections:
      - Agent Harness 是什麼：模型是 CPU，外殼是作業系統
      - 一次只改一個開關：哪些元件值得留
      - 開啟 Subagent：成本 3 到 24 倍，時間也沒省到
      - 換成四個直呼工具：多半更省，但證據強度有限
      - 精簡工具描述：幾乎無感
      - 工具輸出瘦身：門檻夠緊才有用
      - 自建 Harness 的四個決策準則
      - 什麼時候才開 Subagent：預設關閉，三個條件都成立再開
      - 工具輸出怎麼截：2K 門檻、留頭留尾、完整內容存檔
      - 結論
    first_appearance: true
parent: null
related:
  - harness-tax-success-model-cost-harness
  - harness-tax-three-cost-sinks
  - harness-system-failure-modes
  - compaction-threshold-escape-valve
  - single-loop-progressive-disclosure
  - subagent-boundary-lossy-handoff
  - ptc-batching-vs-reach
  - bash-vs-typed-tools-results
  - harness-design-conditional-system
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 在 Codex 裡一次只改一個外殼元件，24 組比較沒有任何一組的成功率出現可偵測的變化，但其中一部分改動大幅影響成本：加入鼓勵自動派工 Subagent 的指令讓成本變成原版的 3.0 到 24.1 倍，把工具輸出截緊則省到了錢
    source_quotes:
      - "在 Codex 裡一次只改一個元件"
      - "**24 組比較裡，沒有任何一組的成功率出現可偵測的變化，不論變好或變壞；但其中一部分改動大幅影響成本**。"
      - "TB2（high） | 3.0 倍"
      - "SWE-bench Lite（max） | 24.1 倍"
      - "控制實驗裡，自動派工與提早壓縮都沒有通過這一關，把工具輸出截緊則省到了錢。"
    anchor_type: 實驗結果
    comparison_target: 改動單一元件後的 Codex 對原版 Codex 的成本與成功率
    figures:
      - file: figures/harness-tax/fig9-component-studies.png
        article: harness-tax
        src: fig9-component-studies.png
        caption: 圖 9｜Codex 單一元件控制實驗的成本與成功率。（原論文 Figure 7）
        sha256: ee4ed82533a2d2185e589020b8673b04246940d6caed882411d59d4d9ea97b4f
    importance: 1
    status: normal

  - id: c2
    role: context
    text: HarnessTax 論文比較整套 coding agent 外殼（Claude Code、Codex CLI、Pi）時，好幾個元件同時在變，很難說哪個設計造成哪個結果；作者因此做控制實驗，在 Codex 裡一次只改一個元件，測了 Subagent（由主代理派出去、擁有獨立上下文的子代理）、工具集、工具描述、工具輸出處理四類，共 7 種變體、24 組比較
    source_quotes:
      - "調度子行程（Subagent，也就是由主代理派出去、擁有獨立上下文的子代理）"
      - "前面比的是整套外殼，好幾個元件同時在變，很難說哪個設計造成哪個結果。作者因此做了控制實驗：在 Codex 裡一次只改一個元件，測了 Subagent、工具集、工具描述、工具輸出處理四類，共 7 種變體、24 組比較"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 2
    status: normal

  - id: c3
    role: evidence
    text: 加入鼓勵自動派工的指令後，成本倍率在 TB2（high 推理強度）是 3.0 倍、TB2（max）10.0 倍、TB-Science（max）14.2 倍、SWE-bench Lite（max）24.1 倍；SWE-bench Lite 與 TB2 的成功率合計下跌 7.3 個百分點但未達可偵測門檻，TB-Science 扣掉抓取基準材料的執行後同樣沒有增益
    source_quotes:
      - "加入鼓勵自動派工的指令後，成本變化如下（effort 是模型的推理強度設定）："
      - "TB2（high） | 3.0 倍"
      - "TB2（max） | 10.0 倍"
      - "TB-Science（max） | 14.2 倍"
      - "SWE-bench Lite（max） | 24.1 倍"
      - "SWE-bench Lite 與 TB2 合計下跌 7.3 個百分點，未達可偵測門檻"
      - "TB-Science 扣掉抓取基準材料的執行後，同樣沒有增益。"
    anchor_type: 實驗結果
    comparison_target: 開啟鼓勵自動派工 Subagent 的 Codex 對原版 Codex 的成本與成功率
    importance: 2
    status: normal

  - id: c4
    role: evidence
    text: 一般期待 Subagent 能替主代理分擔工作、保持上下文乾淨，TB-Science 的紀錄卻相反：主代理的呼叫數從 135 次增加到 279 次，發生壓縮的執行從 45 次裡的 8 次變成 31 次；子代理還會再生子代理，2,736 個子代理中有 78% 由其他子代理啟動，43% 的啟動請求因撞到併發或深度上限而被拒
    source_quotes:
      - "能替主代理分擔工作、保持上下文乾淨，TB-Science 的紀錄卻相反。主代理的呼叫數從 135 次增加到 **279 次**，發生壓縮的執行從 45 次裡的 8 次，變成 45 次裡的 **31 次**。而且子代理會再生子代理：2,736 個子代理中有 78% 是由其他子代理啟動的，43% 的啟動請求因為撞到併發或深度上限而被拒。"
    anchor_type: 實驗結果
    comparison_target: 開啟 Subagent 前後（TB-Science）主代理呼叫數與發生壓縮的執行數；78% 與 43% 是占全部子代理與全部子代理啟動請求的比例
    importance: 2
    status: normal

  - id: c5
    role: evidence
    text: 平行化也沒有換到速度：在 SWE-bench Lite 與 TB2，開啟子代理後的總耗時（wall-clock time）反而拉長 24% 到 54%
    source_quotes:
      - "平行化也沒有換到速度。在 SWE-bench Lite 與 TB2，開啟子代理後的總耗時（wall-clock time）反而拉長 **24% 到 54%**。"
    anchor_type: 實驗結果
    comparison_target: 開啟子代理的 Codex 對原版 Codex 的總耗時
    importance: 3
    status: normal

  - id: c6
    role: evidence
    text: Codex 搭 GPT-5.6 預設走 Code Mode（Programmatic Tool Calling：模型不直接呼叫工具，而是寫一段 JavaScript 去批次呼叫）；換成 4 個直接呼叫的工具（Native4 沿用 Codex 自家 4 個工具，Pi4 把 Pi 的 read、bash、edit、write 連同截斷輸出方式搬進 Codex）後，12 組對照中有 10 組更省錢，成功率都沒有可偵測的變化，例如 Sol 在 TB2 省下約 21%–22%
    source_quotes:
      - "Codex 搭 GPT-5.6 時預設走 **Code Mode**，也就是 Programmatic Tool Calling：模型不直接呼叫工具，而是寫一段 JavaScript 去批次呼叫。作者把它換成 4 個直接呼叫的工具，做了兩個版本：`Native4` 沿用 Codex 自家的 4 個工具（執行指令、寫入標準輸入、套用 patch、看圖），`Pi4` 則把 Pi 的 `read`、`bash`、`edit`、`write` 搬進 Codex，連 Pi 截斷輸出的方式也一起帶過來。"
      - "12 組對照中有 10 組更省錢，成功率都沒有可偵測的變化。例如 Sol 在 TB2 省下約 21%–22%。"
    anchor_type: 實驗結果
    comparison_target: 換成 4 個直呼工具（Native4／Pi4）的 Codex 對原版 Code Mode Codex 的成本
    importance: 3
    status: normal

  - id: c7
    role: qualifier
    text: 直呼工具的證據強度有限：更省的 10 組裡只有 4 組成本差異可偵測，Holm 校正後只剩 Sol 在 TB4 用 Pi4 這 1 組；那組帳面省 63%，主要來自 Pi4 在 takens-embedding-lean 這道難題上沒花多少錢就失敗（便宜的失敗，不是效率變好），扣掉這題省幅約 23%；變貴的 2 組都是 Luna 用 Pi4（SWE-bench Lite 貴 3%、TB4 貴 67%）
    source_quotes:
      - "10 組裡只有 4 組的成本差異可偵測，Holm 校正後只剩 1 組，也就是 Sol 在 TB4 用 `Pi4`。"
      - "那一組帳面省了 63%，但主要來自單一難題：`Pi4` 在 `takens-embedding-lean` 上沒花多少錢就失敗，拉低了平均成本。這是便宜的失敗，不是效率變好；扣掉這題，省幅約 23%。"
      - "變貴的 2 組都是 Luna 用 `Pi4`：SWE-bench Lite 貴 3%，TB4 貴 67%。"
    anchor_type: 實驗結果
    comparison_target: 換成 4 個直呼工具的 Codex 對原版 Codex 的成本
    importance: 3
    status: normal

  - id: c8
    role: qualifier
    text: 工具集和呼叫方式是一起換的，論文把節省歸功於兩者的組合，不能單獨歸因於拔掉 Code Mode
    source_quotes:
      - "工具集和呼叫方式是一起換的，論文把節省歸功於兩者的組合，不能單獨歸因於拔掉 Code Mode。"
    anchor_type: 原作者解讀
    importance: 3
    status: normal

  - id: c9
    role: evaluation
    text: blog 的推論是，Programmatic Tool Calling 比較適合沒有 Shell 的純 API 管線；Coding Agent 手上已經有 bash，遇到迴圈本來就能直接寫 script，再包一層 JavaScript 執行環境，反而增加轉譯與上下文開銷
    source_quotes:
      - "本文的推論是，Programmatic Tool Calling 比較適合沒有 Shell 的純 API 管線。Coding Agent 手上[已經有 `bash`](../is-bash-all-you-need/)，遇到迴圈本來就能直接寫 script，再包一層 JavaScript 執行環境，反而增加轉譯與上下文開銷。"
    anchor_type: 部落格推論
    importance: 4
    status: normal

  - id: c10
    role: evidence
    text: 精簡工具描述幾乎無感：把 Codex 的工具文字描述刪掉 492 tokens（約佔首通輸入的 5%–6%），並先確認模型的理解力測試維持 100%，結果成本變化是 +2%，和成功率一樣沒有可偵測的差異
    source_quotes:
      - "作者把 Codex 的工具文字描述刪掉 **492 tokens**，約佔首通輸入的 5%–6%，並先確認模型的理解力測試維持 100%。結果成本變化是 +2%，和成功率一樣沒有可偵測的差異。"
    anchor_type: 實驗結果
    comparison_target: 精簡工具描述的 Codex 對原版 Codex 的成本；5%–6% 是刪掉的 token 占首通輸入的比例
    importance: 3
    status: normal

  - id: c11
    role: evaluation
    text: 這和「前綴很貴」並不矛盾，差別在量級：Claude Code 多出來的是幾萬 tokens，這裡刪的是幾百；重複的前綴有快取折扣，命中率 90% 以上時，修剪幾百到 1K tokens 對帳單幾乎沒有影響。blog 認為精簡描述真正的價值在於消除互相衝突的規則、讓模型更聽話，而不是省錢
    source_quotes:
      - "這和「前綴很貴」並不矛盾，差別在量級：Claude Code 多出來的是幾萬 tokens，這裡刪的是幾百。而且重複的前綴有快取折扣，在命中率 90% 以上時，修剪幾百到 1K tokens 對帳單幾乎沒有影響。本文認為精簡描述真正的價值，在於消除互相衝突的規則、讓模型更聽話，而不是省錢。"
    anchor_type: 部落格推論
    comparison_target: 快取命中率門檻與修剪的 token 量（相對於 Claude Code 多出的幾萬 tokens 前綴）
    importance: 3
    status: normal

  - id: c12
    role: evidence
    text: 工具輸出瘦身要門檻夠緊才有用：Codex 預設每筆輸出保留約 10K tokens，作者在 30 題 TB2 上測三種更積極的做法，其中 Cap（每筆輸出只留頭尾共 2,000 tokens，中間直接丟棄）在 180 次執行中的 107 次觸發、共截斷 576 筆，Luna 省 26%、Sol 省 14%，因為確實常常觸發，節省比較可信
    source_quotes:
      - "Codex 預設每筆輸出保留約 10K tokens，作者在 30 題 TB2 上測了三種更積極的做法："
      - "`Cap` | 每筆輸出只留頭尾共 2,000 tokens，中間直接丟棄 | 180 次執行中的 107 次，共截斷 576 筆 | Luna 省 26%、Sol 省 14%"
      - "`Cap` 的節省比較可信，因為它確實常常觸發。"
    anchor_type: 實驗結果
    comparison_target: Cap 變體對原版 Codex（每筆保留約 10K tokens）的成本
    qualifiers:
      - text: 代價是 Sol 的成功率下降 5.6 個百分點，95% 信賴區間 [-14.4, +2.2] 橫跨 0，既不能說它有害，也不能證明它無損
        source_quote: "代價是 Sol 的成功率下降 5.6 個百分點，95% 信賴區間是 [-14.4, +2.2]，橫跨 0，既不能說它有害，也不能證明它無損。"
    importance: 2
    status: normal

  - id: c13
    role: evidence
    text: 另兩種瘦身幾乎沒觸發：Lowfat 依指令種類套用專用過濾器，3,451 次檢查只觸發 3 次，其中有 2,092 次（約 61%）是複合或動態指令，靜態規則對不上；Preview（Pi 風格，超過 2,000 行或 50 KiB 就存檔、只給預覽）只在 180 次執行中的 15 次觸發，Luna 的成本帳面上少了 24%，但 89 次有紀錄的執行中只有 10 次真的被縮短過，論文沒有把這個降幅歸功於截斷
    source_quotes:
      - "`Lowfat` | 依指令種類套用專用過濾器 | 3,451 次檢查只觸發 3 次 | 幾乎等於沒開"
      - "`Preview` | Pi 風格：超過 2,000 行或 50 KiB 就存檔、只給預覽 | 180 次執行中的 15 次，共 18 筆輸出 | 觸發太少，難以評斷"
      - "`Lowfat` 敗在現實太雜亂：3,451 次檢查裡，有 2,092 次（約 61%）是複合或動態指令，靜態規則對不上"
      - "`Preview` 有個容易誤讀的數字：Luna 的成本帳面上少了 24%。但 89 次有紀錄的執行中只有 10 次真的被縮短過，所以論文沒有把這個降幅歸功於截斷。"
    anchor_type: 實驗結果
    comparison_target: Lowfat、Preview 變體對原版 Codex 的觸發次數與成本；61% 是複合或動態指令占全部檢查的比例
    importance: 3
    status: normal

  - id: c14
    role: evaluation
    text: blog 建議 Subagent 預設關閉，三個條件同時成立才開：資訊壓縮比極高（例如消化 50K tokens 的探索雜訊只回傳 5 行結論）、重複探索率極低（子任務和主任務讀的資料幾乎不重疊），以及有硬性的系統邊界，不能靠 Prompt 拜託，要限制深度（例如禁止子代理再生子代理）、併發數與呼叫預算，全域禁令由外殼強制下發
    source_quotes:
      - "要讓它真的划算，必須同時滿足三個條件："
      - "**資訊壓縮比極高**：例如子代理消化 50K tokens 的探索雜訊或 log，最後只回傳 5 行結論，確實替主代理擋掉了雜訊。"
      - "**重複探索率極低**：子任務和主任務讀的資料幾乎不重疊。"
      - "**有硬性的系統邊界**：不能靠 Prompt 拜託。預設關閉，或只由外殼的固定流程、使用者明確要求時觸發；限制深度（例如 `depth = 1`，禁止子代理再生子代理）、併發數與呼叫預算；全域禁令由外殼強制下發。"
    anchor_type: 部落格判斷
    numeric_kind: non_comparative
    numeric_reason: 示範題
    qualifiers:
      - text: 這是 blog 的工程推論：除了明確引用的論文數字，門檻與配方都應當成起點，再用自己的任務校準
        source_quote: "除了明確引用的論文數字，門檻與配方都是本文的工程推論，應該當成起點，再用自己的任務校準。"
    importance: 3
    status: normal

  - id: c15
    role: evaluation
    text: blog 推薦的工具輸出截斷起點：觸發門檻 2,000 tokens；預覽留頭留尾合計約 1,000–1,500 tokens（Shell 類重尾、讀檔類重頭）；完整內容存檔並回傳行數與路徑。預覽不能太短：終端機與測試輸出的關鍵訊息幾乎都在尾巴，只給開頭的話模型得多跑一輪 read，在長任務中後段多一輪就要重送數萬 tokens 的累積上下文
    source_quotes:
      - "這裡的眉角在於預覽不能太短。終端機與測試輸出的關鍵訊息，像是 Traceback 或最後的結論，幾乎都在尾巴。如果只給開頭 100–200 tokens，模型就得多跑一輪 `read` 去查檔；在長任務的中後段，多一輪就要重送數萬 tokens 的累積上下文，省下的預覽費瞬間倒貼。"
      - "**觸發門檻**：2,000 tokens。"
      - "**預覽長度**：留頭留尾，合計約 1,000–1,500 tokens。Shell 類重尾，例如頭 300 加尾 1,000；讀檔類重頭，例如頭 1,000 加尾 300。"
      - "**退路**：完整內容存檔，並回傳行數與路徑。"
    anchor_type: 部落格判斷
    numeric_kind: non_comparative
    numeric_reason: 規格上限
    qualifiers:
      - text: 這是 blog 推薦的起點，不是論文測過的設定；「80%–90% 情境不必再多讀一次」的目標比例也是估計，不是實測
        source_quote: "目標是讓 80%–90% 的情境不必再多讀一次，剩下的少數情況（約一到兩成）有檔案可查。這些比例是估計，不是實測。"
    importance: 3
    status: normal
```

## 名詞補充（通用知識，非 blog 內容）

- wall-clock time：從開始到結束實際經過的時間（牆上時鐘時間），不同於 CPU 時間或 token 數。
- 95% 信賴區間：在重複抽樣下，約有 95% 的機會涵蓋真實差異的區間；區間橫跨 0 代表無法排除「沒有差異」。
