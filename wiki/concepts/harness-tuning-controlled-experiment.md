---
id: harness-tuning-controlled-experiment
title: 調校 Agent 外殼要像做受控實驗：分軌診斷、實跑留證據，無法歸因就老實標 confounded
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
  - article: harness2
    article_title: "HARNESS² 論文導讀：開放世界的雙層遞迴 Agent 外殼優化，不靠標準答案也能越改越強"
    url: https://datasciocean.com/paper-intro/harness2/
    sections:
      - 一、問題背景：開放世界的兩道牆
      - 三、核心方法：雙層遞迴架構詳解
      - 3.1 任務層遞迴：對比式改進步驟（Propose → Probe → Compose）
      - 3.4 改殼層遞迴：經驗反思器與 Append-only 經驗庫
      - 4.1 主戰果與基線對照
      - 4.2 最具工程價值的消融實驗
      - 4.4 線上算力帳與工程逃生通道
      - 五、值得帶走的 3 項實務工程啟發
    first_appearance: true
parent: null
related:
  - harness2-two-level-recursion
  - harness-component-cost-tiers
  - harness2-results-cost-and-deployment
  - evoontology-evolution-loop-gate-first
  - propose-validate-reject-evolution-loop
  - skillopt-batch-evidence-minibatch
  - adaptive-data-reuse-winners-curse
  - harness-design-conditional-system
  - activesaddler-curriculum-overview-results
  - activesaddler-failure-pattern-arms
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 調校 Agent 要像做受控實驗：把流程工具問題（INV）和領域專業知識問題（DOM）分開修補；每條新改動都要能指認出軌跡出錯的瞬間，沒證據就維持原外殼（KEEP_BASE）；一次改多處、無法隔離功勞時，誠實標記 confounded 或 NO_ENTRY，絕不把假因果寫進團隊知識庫
    source_quotes:
      - "**調校 Agent 要像做受控實驗：分軌診斷、留證據、承認 `confounded`**"
      - "將流程工具問題（INV）與領域專業知識問題（DOM）分開修補；每條新改動都要能指認出軌跡出錯瞬間，沒證據就維持 `KEEP_BASE`；一次改多處導致無法隔離功勞時，誠實標記 `confounded` 或 `NO_ENTRY`，絕不把假因果寫進團隊知識庫。"
    anchor_type: 部落格判斷
    importance: 1
    status: normal

  - id: c2
    role: context
    text: 這個原則來自 HARNESS²：它在不重播已完成任務的線上任務流中，於測試當下、沒有標準答案的情況下自動修改 Agent 的執行外殼（系統提示詞、硬性護欄、Skills、確定性腳本、中介層等包在凍結模型外的那層），每題交卷後再把實證有效的元件與教訓存進改殼經驗庫，供之後的任務借用
    source_quotes:
      - "HARNESS² 在不重播已完成任務的線上任務流（one-pass deployment stream）中運行"
      - "**第一道牆：測試時缺乏標準答案（No Ground-Truth Verifiers）**"
      - "交卷後再啟動**改殼層遞迴**，將實證有效的元件與教訓更新至"
      - "經驗庫唯讀掛載供 Propose（主要）與 Compose（輔助）查閱"
      - "即使底層模型權重完全凍結（frozen），包覆在模型外圍的執行外殼——系統提示詞、硬性護欄、記憶、Skills、工具指引、確定性腳本、子代理編排與中介層"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c3
    role: context
    text: 直接讓單一編輯器讀完失敗軌跡就改外殼，最常遇到兩個災難：一是把「通用流程疏失」和「專業領域缺漏」混在一起亂改；二是改完未經實測就上線，常駐文字過肥，導致模型提早耗盡步數而空交卷
    source_quotes:
      - "直接讓單一編輯器讀完失敗軌跡就改外殼，最常遇到兩個災難：一是把「通用流程疏失」與「專業領域缺漏」混在一起亂改；二是改完未經實測就上線，常駐文字過肥導致模型提早耗盡步數而空交卷。"
    anchor_type: 原作者解讀
    importance: 2
    status: normal

  - id: c4
    role: mechanism
    text: HARNESS² 的對策是把單次改殼拆成受控 A/B 實驗的三階段：Propose（分軌提案）、Probe（控制變因探測：把提案放回同一個凍結模型實跑）、Compose（證據導向合成：只合併有軌跡證據的改動）
    source_quotes:
      - "HARNESS² 把單次改殼拆成受控 A/B 實驗的三階段——**Propose（分軌提案）→ Probe（控制變因探測）→ Compose（證據導向合成）**"
      - "放回同一凍結模型實跑探測後，再由合成器只合併有軌跡證據的 4 項改動"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c5
    role: anchor
    text: 論文的 JobBench 影視製片對帳任務中，基準外殼只拿 43.1 分，軌跡暴露出沒先跨檔對帳、也沒重開驗收；通則派補上硬護欄與檢查空白公式的腳本，領域派補上對帳 SOP 與字串金額清洗提醒，實跑探測後合成器只合併有軌跡證據的 4 項改動，分數拉到 77.8（+34.7）
    source_quotes:
      - "以論文中的 **JobBench 影視製片對帳任務**（Producers task1）為例：基準外殼"
      - "最初只拿到 **43.1 分**，軌跡暴露出沒先跨檔對帳、也沒重開驗收兩大問題；系統先拆分 **INV 通則派**（補上硬護欄 C2 與檢查空白公式的腳本 C7）與 **DOM 領域派**（補上對帳 SOP C6 與字串金額清洗提醒 C4），放回同一凍結模型實跑探測後，再由合成器只合併有軌跡證據的 4 項改動，一舉將分數拉升至 **77.8 分（+34.7）**。"
    anchor_type: 實驗結果
    comparison_target: 同一題的基準外殼（43.1 分）
    qualifiers:
      - text: 這是單一任務的案例
        source_quote: "以論文中的 **JobBench 影視製片對帳任務**（Producers task1）為例"
    importance: 2
    status: normal

  - id: c6
    role: mechanism
    text: 合成器明確拒絕「看起來像好習慣」的空泛理由：某項改動若造成交白卷就直接丟棄，證據不足時更鼓勵直接保留原外殼（KEEP_BASE）
    source_quotes:
      - "合成器明確拒絕「看起來像好習慣」的空泛理由——若某項改動造成交白卷直接丟棄，證據不足時更鼓勵直接選擇 `KEEP_BASE`。"
    anchor_type: 設計參數
    importance: 3
    status: normal

  - id: c7
    role: evidence
    text: 機制消融證實分軌、合成與經驗庫缺一不可：把 INV／DOM 分軌換成通用編輯器，WorkBuddy 掉 2.9 分、JobBench 掉 3.7 分；拔掉改殼經驗庫掉 3.1 與 1.8 分；跳過合成直接二選一掉 1.6 與 1.9 分
    source_quotes:
      - "機制消融（Table 3，"
      - "證實三個核心設計缺一不可：拔掉**改殼經驗庫**使 WorkBuddy 掉 **3.1 分**、JobBench 掉 **1.8 分**；把 INV/DOM 分軌換成通用編輯器（w/o scoping）使 WorkBuddy 掉 **2.9 分**、JobBench 狂掉 **3.7 分**；跳過合成直接二選一（w/o composition）則掉 **1.6** 與 **1.9 分**。"
    anchor_type: 實驗結果
    comparison_target: 同配置下的完整版 HARNESS²
    qualifiers:
      - text: 這組消融以 Gemini 3.5 Flash 加 OpenCode 外殼、探索預算 k = 1 測得
        source_quote: "以 Gemini 3.5 Flash + OpenCode 為例，機制消融（Table 3，"
    importance: 2
    status: normal

  - id: c8
    role: evidence
    text: 缺乏對比探測與經驗庫的線上基線容易翻車：只檢索記憶、不改外殼的 ReasoningBank 在程式任務最低倒扣 6.6 分；沒有分軌也沒有經驗庫的 Harness Scaling，在 12 組配置中有 7 組輸給未改版基準
    source_quotes:
      - "在缺乏標準答案下，缺乏對比探測與經驗庫的線上基線極易翻車——只檢索記憶不改外殼的 ReasoningBank 在程式任務最低倒扣 **6.6 分**，無分軌無經驗庫的 Harness Scaling 更在 12 組配置中有 **7 組輸給未改版基準**。"
    anchor_type: 實驗結果
    comparison_target: 未改版的基準外殼
    importance: 3
    status: normal

  - id: c9
    role: evidence
    text: 不跑實測、也沒有經驗庫就直接盲改基礎外殼，WorkBuddy-Bench Code 從 73.4 掉到 63.2（-10.2）、Web 從 69.9 掉到 65.0（-4.9）；同樣直接改殼、但掛上累積好的經驗庫，三個領域都高於基準
    source_quotes:
      - "沒有執行證據與經驗庫就盲改基礎外殼，WorkBuddy-Bench Code 的分數反而從 **73.4 暴跌至 63.2（-10.2）**"
      - "初始基準外殼（Base harness） | 73.4 | 69.9 | 74.0"
      - "無經驗庫直接盲改（w/o library） | 63.2（**-10.2**） | 65.0（**-4.9**） | 77.1（**+3.1**）"
      - "掛載"
      - "累積之經驗庫 | 73.8（**+0.4**） | 72.6（**+2.7**） | 77.5（**+3.5**）"
    anchor_type: 實驗結果
    comparison_target: 初始基準外殼（WB-code 73.4、WB-web 69.9、WB-office 74.0）
    qualifiers:
      - text: 盲改並非每個領域都退步：Office 反而從 74.0 升到 77.1（+3.1）
        source_quote: "無經驗庫直接盲改（w/o library） | 63.2（**-10.2**） | 65.0（**-4.9**） | 77.1（**+3.1**）"
      - text: 這組數字是 Gemini 3.5 Flash 加 OpenCode、完全不跑基準與 Probe 的線上直接改殼設定
        source_quote: "線上直接改殼設定（完全不跑基準與 Probe，3.5 Flash + OpenCode）"
    figures:
      - file: figures/harness2/fig7-library-transfer.png
        article: harness2
        src: fig7-library-transfer.png
        caption: Figure 7｜改殼層遞迴效果：左圖為不跑探測、直接查經驗庫改殼的表現；右圖為將 JobBench 經驗庫跨基準遷移至 WorkBuddy-Bench 的收益（原論文 Figure 7）。
        sha256: 5dc0e09a9234b873b3a973ae0cd18ae1745553429f805626e28b5a5cb78989b0
    importance: 3
    status: normal

  - id: c10
    role: mechanism
    text: 交卷後的經驗反思器不只看被盲選裁判挑中交卷的那份，而是比對每個候選的 diff 與軌跡，逐元件標 helped、hurt、no observed effect 或 confounded；只要同時更動多個元件、無法隔離功勞就強制標 confounded，只有歸因有紮實的行為對比證據時才寫一條教訓，否則輸出 NO_ENTRY
    source_quotes:
      - "**「被盲選挑中的候選，並不是唯一的證據」**。反思器無視最終勝負，直接比對每個候選的 diff 與軌跡"
      - "標記 `helped`、`hurt`、`no observed effect` 或最關鍵的 **`confounded`（因素混淆）**。只要同時更動多個元件導致無法隔離功勞，就強制標記 `confounded`"
      - "唯有歸因表具備紮實行為對比證據（不能只靠 `confounded`）才提煉一條粒度適中的跨任務模式，否則輸出 `NO_ENTRY`"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c11
    role: evaluation
    text: 老實承認無法歸因很有價值，瞎猜出來的假因果會毒害後續所有任務
    source_quotes:
      - "老實承認無法歸因很有價值，瞎猜假因果會毒害後續所有任務。"
    anchor_type: 部落格判斷
    importance: 3
    status: normal
```
