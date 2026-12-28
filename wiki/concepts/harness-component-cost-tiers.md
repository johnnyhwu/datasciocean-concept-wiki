---
id: harness-component-cost-tiers
title: 別把規矩都塞進 System Prompt：外殼元件要按成本分層，常駐提示留作最後手段
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
  - article: harness2
    article_title: "HARNESS² 論文導讀：開放世界的雙層遞迴 Agent 外殼優化，不靠標準答案也能越改越強"
    url: https://datasciocean.com/paper-intro/harness2/
    sections:
      - 一、問題背景：開放世界的兩道牆
      - 二、執行外殼的編輯面：8 種元件與成本分層
      - 4.2 最具工程價值的消融實驗
      - 五、值得帶走的 3 項實務工程啟發
    first_appearance: true
parent: null
related:
  - harness2-two-level-recursion
  - harness-tuning-controlled-experiment
  - harness2-results-cost-and-deployment
  - judgment-skill-hard-rules-tool-code
  - single-loop-progressive-disclosure
  - evoontology-query-over-prompt-stuffing
  - harness-tax-three-cost-sinks
  - agent-skill-procedural-anchor
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 外殼設計要做「成本分層」，別再把所有規矩都往 System Prompt 塞：有明確觸發情境的流程做成按需載入的 Skill，重複的格式清洗與輸出驗收交給確定性腳本，屢教不改的行為改用中介層程式攔截，常駐提示留作最後手段
    source_quotes:
      - "**外殼設計的「成本分層」：別再把所有規矩都往 System Prompt 塞**"
      - "有明確觸發情境的流程首選獨立 `SKILL.md`"
      - "重複的格式清洗與輸出驗收一律外包給確定性 **Scripts**"
      - "遇到模型屢教不改的行為，改用 **Middleware Plugin** 程式攔截"
      - "Always-on Prompt 留作最後手段。"
    anchor_type: 部落格判斷
    importance: 1
    status: normal

  - id: c2
    role: context
    text: 證據來自 HARNESS²：即使模型權重凍結，系統提示詞、硬性護欄、記憶、Skills、工具指引、確定性腳本、子代理編排與中介層這層外殼，仍足以讓同一個模型在相同任務上成敗懸殊；HARNESS² 把外殼暴露成 8 種可編輯元件，每種都是執行環境裡的獨立檔案
    source_quotes:
      - "即使底層模型權重完全凍結（frozen），包覆在模型外圍的執行外殼——系統提示詞、硬性護欄、記憶、Skills、工具指引、確定性腳本、子代理編排與中介層——依然足以讓同一個模型在相同任務上出現懸殊的成敗差距。"
      - 'HARNESS² 將執行期外殼暴露為 **\(K = 8\) 種可編輯元件**。每一項元件都直接掛載為執行環境中的獨立檔案'
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 2
    status: normal

  - id: c3
    role: evidence
    text: 元件消融（外殼以探索預算 k = 5 改完後，拔除某類元件重跑）顯示：拔除 Skills 三領域平均掉 5.3 分，傷害最重；拔除 Scripts 平均掉 3.7 分，在 Office 報表任務單項掉 7.4 分；拔除所有 Prompt 類元件，三領域平均僅微降 1.5 分
    source_quotes:
      - "**元件消融（Table 6，於"
      - "改完後拔除元件重跑）**"
      - "拔除 **Skills（C6）**：三領域平均暴跌 **-5.3 分**（傷害最重）"
      - "拔除 **Scripts（C7）**：平均掉 **-3.7 分**，且在 Office 報表任務單項暴跌 **-7.4 分**"
      - "拔除所有 **Prompt 類元件**：三領域平均僅微降 **-1.5 分**"
    anchor_type: 實驗結果
    comparison_target: 同一份 k = 5 改完、保留全部元件的外殼
    importance: 2
    status: normal

  - id: c4
    role: evaluation
    text: 這組消融直接打破「調校 Agent 就是不斷加長 System Prompt」的迷思
    source_quotes:
      - "這直接打破了「調校 Agent 就是不斷加長 System Prompt」的迷思"
    anchor_type: 部落格判斷
    importance: 2
    status: normal

  - id: c5
    role: mechanism
    text: 有明確觸發情境的流程，首選做成獨立的 SKILL.md，並在常駐文字補上具名觸發行；沒被觸發時零成本
    source_quotes:
      - "有明確觸發情境的流程首選獨立 `SKILL.md`（並在常駐文字補上具名觸發行，未觸發零成本）"
    anchor_type: 部落格判斷
    importance: 2
    status: normal

  - id: c6
    role: mechanism
    text: 具名觸發行不是可有可無：HARNESS² 的靜態驗證器規定每份 Skill 必須在 systemprompt.md 或 guardrails.md 寫明載入條件與精確目錄名，否則模型永遠不會主動開啟它，違反就整份改殼提案作廢
    source_quotes:
      - "違反以下任一條即整份提案作廢"
      - "**每份 Skill 必須在常駐文字具名觸發行**：必須於 `systemprompt.md` 或 `guardrails.md` 寫明載入條件與精確目錄名，否則模型永遠不會主動開啟它。"
    anchor_type: 設計參數
    importance: 3
    status: normal

  - id: c7
    role: mechanism
    text: 重複的格式清洗與輸出驗收，一律外包給確定性腳本
    source_quotes:
      - "重複的格式清洗與輸出驗收一律外包給確定性 **Scripts**"
    anchor_type: 部落格判斷
    importance: 3
    status: normal

  - id: c8
    role: mechanism
    text: 子代理（Subagent）僅用在「大輸入、小輸出」的調查任務
    source_quotes:
      - "僅在「大輸入、小輸出」調查任務使用 **Subagent**"
    anchor_type: 部落格判斷
    importance: 3
    status: normal

  - id: c9
    role: mechanism
    text: 模型屢教不改的行為，改用中介層外掛（Middleware Plugin）程式攔截，例如論文的 deliverable_watchdog.ts：工具呼叫達 25 次、output/ 目錄仍為空，就直接把警告貼在工具回傳結果的尾端——寫在 Prompt 裡的指令模型可以無視，掛在工具結果後面的警告它躲不掉
    source_quotes:
      - "遇到模型屢教不改的行為，改用 **Middleware Plugin** 程式攔截（如 Figure 19 的 `deliverable_watchdog.ts`，工具呼叫達 25 次且 `output/` 為空就直接把警告貼在工具回傳尾端——*寫在 Prompt 裡的指令模型可以無視，掛在工具結果後面的警告它躲不掉*）"
    anchor_type: 部落格判斷
    numeric_kind: non_comparative
    numeric_reason: 規格上限
    importance: 2
    status: normal

  - id: c10
    role: context
    text: 反面是把所有領域規則硬塞進常駐外殼：只會讓 context 膨脹、規則互相衝突
    source_quotes:
      - "把所有領域規則硬塞進常駐外殼只會讓 context 膨脹且規則衝突"
    anchor_type: 部落格判斷
    importance: 3
    status: normal
```
