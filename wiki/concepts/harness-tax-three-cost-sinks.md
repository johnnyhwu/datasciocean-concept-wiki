---
id: harness-tax-three-cost-sinks
title: 外殼的錢燒在三處：短任務替沒用到的工具定義買單、長任務重送累積歷史、愛派工的模型再疊上 Subagent
type_hint: 發現
context_type: bound_to_source
sources:
  - article: harness-tax
    article_title: "Harness Tax 是什麼？同一個模型換 Coding Agent 外殼，帳單最高差 5.1 倍"
    url: https://datasciocean.com/paper-intro/harness-tax/
    sections:
      - Agent Harness 是什麼：模型是 CPU，外殼是作業系統
      - 核心迴圈與七類元件
      - 怎麼量才公平
      - 錢燒在哪：三個成本黑洞
      - 短任務：替沒用過的工具買單
      - 長任務：累積上下文的平方級滾雪球
      - Subagent 失控：模型與外殼的交互作用
      - 自建 Harness 的四個決策準則
      - 工具要不要延後載入：看冷門工具的總 token
      - 結論
    first_appearance: true
parent: null
related:
  - harness-tax-success-model-cost-harness
  - harness-system-failure-modes
  - harness-component-ablations
  - compaction-threshold-escape-valve
  - agent-cost-cache-read-dominates
  - intermediate-results-out-of-context
  - harness-component-cost-tiers
  - context-mgmt-survival-staged-elision
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 同一個模型換外殼多付的錢，各有各的燒法：短任務多付的通常是沒用到的工具定義，長任務多付的是反覆重送的歷史，遇到愛派工的模型，還要再加上 Subagent 的重複勞動
    source_quotes:
      - "拆開之後，短任務、長任務與 Subagent 各有各的燒錢方式。"
      - "短任務多付的通常是沒用到的工具定義，長任務多付的是反覆重送的歷史，遇到愛派工的模型，還要再加上 Subagent 的重複勞動。"
    anchor_type: 部落格考證
    importance: 1
    status: normal

  - id: c2
    role: context
    text: HarnessTax 論文固定模型、抽換 coding agent 的執行外殼（Claude Code、Codex CLI、Pi），並把 SWE-bench Lite、TB2、TB4 的帳單拆成三塊：每次呼叫都一樣的前綴（指令加工具定義）、隨對話越滾越大的累積上下文，以及模型新寫出來的輸出；Subagent 指由主代理派出去、擁有獨立上下文的子代理。整個研究留下超過 60 萬通 API 呼叫的紀錄
    source_quotes:
      - "實驗的骨架是固定模型、抽換外殼。"
      - "調度子行程（Subagent，也就是由主代理派出去、擁有獨立上下文的子代理）"
      - "整個研究留下超過 60 萬通 API 呼叫的紀錄。作者把 SWE-bench Lite、TB2、TB4 的帳單拆成三塊：每次呼叫都一樣的**前綴（Prefix）**，也就是指令加工具定義；隨著對話越滾越大的**累積上下文（Accumulated Context）**；以及模型新寫出來的**輸出（Output）**。"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 2
    status: normal

  - id: c3
    role: context
    text: 重送不等於付全價：提示快取讓和上次請求相同的開頭以很低的單價計費（快取讀取），這 8 個模型的快取讀取單價都在一般輸入價格的十分之一以下；新加進來的內容要付快取寫入費，前面的內容一旦被改動，後面的快取就會失效、得重新寫入。所以這裡說的重複付費，多半是單價低、但次數一多仍然可觀的打折重複付費
    source_quotes:
      - "看帳單之前要先知道，重送不等於付全價。**提示快取**（Prompt Caching）會讓和上次請求相同的開頭以很低的單價計費，這叫快取讀取（Cache Read）；這 8 個模型的快取讀取單價，都在一般輸入價格的十分之一以下。新加進來的內容則要付快取寫入（Cache Write）的費用，而一旦前面的內容被改動，後面的快取就會失效、得重新寫入。所以下文說的重複付費，多半是打折後的重複付費：單價低，但次數一多仍然可觀。"
    anchor_type: 背景說明
    comparison_target: 快取讀取單價 vs 一般輸入價格
    importance: 2
    status: normal

  - id: c4
    role: context
    text: 三套外殼的前綴差了一個數量級：指令加工具定義的總量，Pi 約 2.1K tokens（只有 read、write、edit、bash 4 個工具），Codex 約 14.2K（13 個工具），Claude Code 約 32K（23 個工具，含 Subagent 與 Task）
    source_quotes:
      - "第一，指令加工具定義的總量，Pi 約 2.1K tokens，Codex 約 14.2K，Claude Code 約 32K，差了一個數量級。"
      - "只有 `read`、`write`、`edit`、`bash` 4 個（約 1.1K） | 13 個工具（約 6.1K）"
      - "23 個工具，含 Subagent 與 Task（約 26.9K，部分可延後載入）"
    anchor_type: 實驗結果
    comparison_target: Pi、Codex CLI、Claude Code 三套外殼彼此的指令加工具定義 token 數
    qualifiers:
      - text: token 數是搭配 Claude Fable 5 的首通請求
        source_quote: "token 數為搭配 Claude Fable 5 的首通請求"
    importance: 3
    status: normal

  - id: c5
    role: evidence
    text: 短任務的累積上下文還小，多花的錢通常來自每次重送的前綴：Fable 5 跑 SWE-bench Lite，Claude Code 和 Pi 都呼叫約 15 次，前者卻花了 2.0 倍的錢（1.33 對 0.67 美元）；整趟平均下來 Claude Code 單通請求夾帶的 input tokens 是 Pi 的 3.7 倍，多出來的花費有 94% 來自指令與工具定義
    source_quotes:
      - "短任務的累積上下文還很小，多花的錢通常來自每次都要重送的前綴。Fable 5 跑 SWE-bench Lite 是最清楚的例子：Claude Code 和 Pi 都呼叫約 15 次，前者卻花了 2.0 倍的錢（1.33 對 0.67 美元）。原因是整趟平均下來，Claude Code 單通請求夾帶的 input tokens 是 Pi 的 3.7 倍，多出來的花費有 **94%** 來自指令與工具定義。"
    anchor_type: 實驗結果
    comparison_target: Claude Code 對 Pi（同為 Fable 5、SWE-bench Lite）的單次成本與單通請求 input tokens；94% 是 Claude Code 多花費用中的占比
    importance: 2
    status: normal

  - id: c6
    role: anchor
    text: Claude Code 的第一通輸入在 SWE-bench Lite 是 33.5K tokens，其中真正的題目只有約 600 tokens、約 6K 是行為準則與防呆指令，其餘幾乎都是工具的 schema；Pi 的首通輸入只有約 2.5K，相差約 13 倍
    source_quotes:
      - "Claude Code 的第一通輸入在 TB4 是 32K tokens、在 SWE-bench Lite 是 33.5K，其中真正的題目只有約 600 tokens，約 6K 是行為準則與防呆指令，其餘幾乎都是工具的 schema。Pi 的首通輸入只有約 2.5K，在 SWE-bench Lite 上相差約 13 倍"
    anchor_type: 實驗結果
    comparison_target: Claude Code 對 Pi 在 SWE-bench Lite 的首通輸入 tokens
    importance: 3
    status: normal

  - id: c7
    role: anchor
    text: 這些工具大半沒人用：Fable 5 在 90 次 SWE-bench Lite 執行裡，Claude Code 宣告了 23 個工具，模型只呼叫過 5 個；其餘 18 個從未被呼叫的工具，光是定義就佔了整筆帳單的 31.2%，單單一個 Workflow 就吃掉 10.2%
    source_quotes:
      - "更尷尬的是，這些工具大半沒人用。Fable 5 在 90 次 SWE-bench Lite 執行裡，Claude Code 宣告了 23 個工具，模型實際只呼叫過 5 個"
      - "**其餘 18 個從未被呼叫的工具，光是定義就佔了整筆帳單的 31.2%**，單單一個 `Workflow` 就吃掉 10.2%。"
    anchor_type: 實驗結果
    comparison_target: 占 Claude Code 搭 Fable 5 跑 SWE-bench Lite 整筆帳單的比例
    importance: 2
    status: normal

  - id: c8
    role: qualifier
    text: 前綴主導是常態但不是鐵律：換成 GPT-5.6 模型，前綴只佔 Claude Code 在 SWE-bench Lite 多花成本的 25%–41%；以 Luna 為例，多花的成本有 72% 來自 Subagent
    source_quotes:
      - "前綴主導是常態，但不是鐵律。換成 GPT-5.6 模型，前綴只佔 Claude Code 在 SWE-bench Lite 多花成本的 25%–41%，以 Luna 為例，多花的成本有 72% 來自 Subagent"
    anchor_type: 實驗結果
    comparison_target: 占 Claude Code 在 SWE-bench Lite 比 Pi 多花成本的比例
    importance: 3
    status: normal

  - id: c9
    role: mechanism
    text: 任務一拉長，主角就換成累積上下文：LLM API 是無狀態的，每次呼叫都得把前面的歷史整包重送，直到觸發壓縮為止；把總輸入 token 寫成通式，前綴那一項隨輪數線性成長，歷史那一項則隨輪數的平方成長（算的是 token 量，快取折扣還沒算進去）
    source_quotes:
      - "任務一拉長，主角就換人了。LLM API 是**無狀態**（Stateless）的，伺服器不會記得上一輪講過什麼，每次呼叫都得把前面的歷史整包重送。"
      - "直到觸發壓縮為止。"
      - "這條公式算的是 token 量，不是金額，快取折扣還沒算進去。前綴那一項隨輪數線性成長，歷史那一項則隨輪數的平方成長。"
    anchor_type: 數學推導
    importance: 2
    status: normal

  - id: c10
    role: anchor
    text: 示意例子：每輪新增 100 tokens 的歷史，從 4 輪拉到 40 輪，前綴總量變 10 倍，重送的歷史總量卻從 600 變成 78,000 tokens，是 130 倍
    source_quotes:
      - "假設跑 4 輪，每輪新增 100 tokens 的歷史。"
      - "把示意例子從 4 輪拉到 40 輪，前綴總量變 10 倍，歷史總量卻從 600 變成"
      - "78{,}000"
      - "是 130 倍"
    anchor_type: 部落格舉例
    comparison_target: 40 輪對 4 輪的前綴總量與重送歷史總量
    importance: 4
    status: normal

  - id: c11
    role: evidence
    text: 實測中，同一筆工具輸出在 TB4 平均會被送進模型 20 到 112 次（含第一次），在 SWE-bench Lite 與 TB2 是 7 到 40 次；一開始不小心塞進去的超大 log，後面會被反覆收費幾十次
    source_quotes:
      - "實測中，同一筆工具輸出在 TB4 平均會被送進模型 **20 到 112 次**（含第一次），在 SWE-bench Lite 與 TB2 則是 7 到 40 次。一開始不小心塞進去的超大 log，後面會被反覆收費幾十次。"
    anchor_type: 實驗結果
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 3
    status: normal

  - id: c12
    role: evidence
    text: Fable 5 跑 TB4，Claude Code 平均 52 輪、Pi 40 輪，只多 1.3 倍；帳單卻是 26.26 對 12.24 美元，差了 2.1 倍，成功率沒有可偵測的差距，輪數解釋不了這麼大的價差
    source_quotes:
      - "Claude Code 平均跑 52 輪，Pi 跑 40 輪，只多 1.3 倍；帳單卻是 26.26 對 12.24 美元，差了 **2.1 倍**，成功率沒有可偵測的差距。輪數解釋不了這麼大的價差"
    anchor_type: 實驗結果
    comparison_target: Claude Code 對 Pi（同為 Fable 5、TB4）的平均輪數與單次成本
    qualifiers:
      - text: 這個 2.1 倍只是單純的成本倍率，沒有通過「成功率相近」的檢定，不算外殼稅
        source_quote: "TB4 上的 2.1 倍與 6.1 倍是單純的成本倍率。這兩組沒有通過「成功率相近」的檢定，所以不算在 36 組外殼稅裡"
    figures:
      - file: figures/harness-tax/fig5-fable5-tb4.png
        article: harness-tax
        src: fig5-fable5-tb4.png
        caption: 圖 5｜Claude Fable 5 在三套外殼上跑 TB4 的成功率、輪數與成本。（原論文 Figure 1）
        sha256: 076f58dbc0f9363ba87829f010d5913bdd812a33f85a03865793d2e3bc49241b
    importance: 2
    status: normal

  - id: c13
    role: evidence
    text: 在 TB4 上，Claude Code 的首通呼叫大多是工具定義，但整趟跑下來三套外殼的成本都以累積上下文與輸出為大宗；Fable 5 下 Claude Code 比 Pi 多花的錢，51% 來自累積上下文、25% 來自新輸出，輸出變多是因為在相同推理強度下，Claude Code 讓模型每輪多寫了 36% 的字
    source_quotes:
      - "Claude Code 的首通呼叫大多是工具定義，但整趟跑下來，三套外殼的成本都以累積上下文與輸出為大宗。Claude Code 比 Pi 多花的錢，**51% 來自累積上下文，25% 來自新輸出**。輸出會變多，是因為在相同的推理強度下，Claude Code 讓模型每輪多寫了 36% 的字。"
    anchor_type: 實驗結果
    comparison_target: 51% 與 25% 是 Claude Code 比 Pi 多花成本中各成分的占比；36% 是 Claude Code 對 Pi 的每輪輸出量
    figures:
      - file: figures/harness-tax/fig6-cost-composition.png
        article: harness-tax
        src: fig6-cost-composition.png
        caption: 圖 6｜TB4 單次執行的成本組成，以 Fable 5 與 GPT-5.6 Sol 為例。（原論文 Figure 6）
        sha256: f0e55f6c1e1831bcaad834f3566fe0dfaa7591c1e00e1f22eea40037856491f0
    importance: 3
    status: normal

  - id: c14
    role: evidence
    text: 累積上下文裡最肥的是 Shell 指令的輸出和讀檔：跨全部 24 組模型與外殼的組合，這兩者佔了工具輸出成本的 90.7% 以上，編輯檔案不到 5.1%；想瘦身該從這兩個地方下手
    source_quotes:
      - "跨全部 24 組模型與外殼的組合，**Shell 指令的輸出和讀檔（`Read`）佔了工具輸出成本的 90.7% 以上**，編輯檔案（`Edit`）不到 5.1%。想瘦身，該從這兩個地方下手。"
    anchor_type: 實驗結果
    comparison_target: 各類工具輸出占全部工具輸出成本的比例
    importance: 3
    status: normal

  - id: c15
    role: evidence
    text: Subagent 失控是模型與外殼的交互作用：Claude Code 給所有模型同一個 Subagent 工具，Claude 系列模型在 TB4 的 63 次執行裡最多只有 7 次開子代理，GPT-5.6 Sol 則 63 次全開；Sol 的主代理平均 162 輪，子代理另外打了 291 通呼叫，每次執行 27.81 美元，Pi 只要 4.56 美元，差 6.1 倍，其中子代理就佔 62.4%
    source_quotes:
      - "第三個黑洞不能單怪模型，也不能單怪外殼。Claude Code 給所有模型同一個 Subagent 工具，Claude 系列模型在 TB4 幾乎不用，63 次執行裡最多只有 7 次開了子代理。換成 GPT-5.6 Sol，**63 次全部都開**。"
      - "Sol 的主代理平均跑 162 輪，子代理另外打了 **291 通呼叫**，比主代理還忙。結果每次執行 27.81 美元，Pi 只要 4.56 美元，差了 **6.1 倍**。這 27.81 美元裡，子代理就佔了 62.4%。"
    anchor_type: 實驗結果
    comparison_target: Claude Code 對 Pi（同為 GPT-5.6 Sol、TB4）的單次成本；62.4% 是子代理占 Claude Code 單次成本的比例
    qualifiers:
      - text: 這個 6.1 倍只是單純的成本倍率，沒有通過「成功率相近」的檢定，不算外殼稅
        source_quote: "TB4 上的 2.1 倍與 6.1 倍是單純的成本倍率。這兩組沒有通過「成功率相近」的檢定，所以不算在 36 組外殼稅裡"
    figures:
      - file: figures/harness-tax/fig7-subagent-calls.png
        article: harness-tax
        src: fig7-subagent-calls.png
        caption: 圖 7｜主代理輪數、各角色的呼叫數與單次成本。（原論文 Figure 5）
        sha256: f3ba0344a5e85bf98809344f8a2d1bba22e1cd22fa2c04a2f0c371c099aaedf1
    importance: 2
    status: normal

  - id: c16
    role: evidence
    text: 子代理的開銷很多是白工：子代理從空白的上下文啟動，得重付一次前綴、重新摸索環境；紀錄顯示，Sol 的子代理有 73% 的讀檔動作，是在重讀另一個代理早就讀過的檔案
    source_quotes:
      - "而且其中很多是白工。子代理從空白的上下文啟動，得重付一次前綴、重新摸索環境。紀錄顯示，Sol 的子代理有 **73% 的讀檔動作，是在重讀另一個代理早就讀過的檔案**。"
    anchor_type: 實驗結果
    comparison_target: 占 Sol 子代理全部讀檔動作的比例
    importance: 3
    status: normal

  - id: c17
    role: evaluation
    text: 工具要不要延後載入（ToolSearch），關鍵不在工具數量，而在冷門工具總共佔多少 token，以及 ToolSearch 自己的隱性代價：多一輪搜尋就多重送一次累積上下文、中途改 tools 陣列可能讓前綴快取失效、模型可能忘記去搜尋；建議工具不超過 10 個且冷門 schema 合計低於 3K tokens 就全部直接載入，工具達 20 個以上或冷門定義合計超過 5K–10K tokens，才核心留 3–5 個高頻工具、其餘延後載入或改走 CLI
    source_quotes:
      - "該不該做，關鍵不在工具數量，而在**冷門工具總共佔多少 token**，以及 ToolSearch 自己的隱性代價："
      - "多跑一輪搜尋，就多重送一次累積上下文，延遲和費用都會增加。"
      - "中途修改 `tools` 陣列，可能讓前綴快取失效。"
      - "模型可能忘記去搜尋，該用的工具就沒用上。"
      - "工具不超過 10 個，且冷門工具的 schema 合計低於 3K tokens | 全部直接載入。"
      - "工具達 20 個以上（例如接了大量 MCP Server），或冷門定義合計超過 5K–10K tokens | 核心留 3–5 個高頻工具，其餘延後載入，或改走 CLI"
    anchor_type: 部落格判斷
    comparison_target: 建議門檻（工具數量與冷門工具 schema 合計 token 數）
    qualifiers:
      - text: 這是 blog 的工程推論：除了明確引用的論文數字，門檻與配方都應當成起點，再用自己的任務校準
        source_quote: "除了明確引用的論文數字，門檻與配方都是本文的工程推論，應該當成起點，再用自己的任務校準。"
    importance: 4
    status: normal
```

## 名詞補充（通用知識，非 blog 內容）

- schema（工具 schema）：描述一個工具的名稱、用途與參數格式的結構化定義，會隨請求一起送給模型。
