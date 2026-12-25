---
id: harness2-two-level-recursion
title: HARNESS² 把解任務的外殼和學改殼的外殼拆開：每題從乾淨外殼重來，跨任務只累積實證過的經驗
type_hint: 方法
context_type: bound_to_source
sources:
  - article: harness2
    article_title: "HARNESS² 論文導讀：開放世界的雙層遞迴 Agent 外殼優化，不靠標準答案也能越改越強"
    url: https://datasciocean.com/paper-intro/harness2/
    sections:
      - 一、問題背景：開放世界的兩道牆
      - 二、執行外殼的編輯面：8 種元件與成本分層
      - 三、核心方法：雙層遞迴架構詳解
      - 3.1 任務層遞迴：對比式改進步驟（Propose → Probe → Compose）
      - 3.2 擴大探索預算（k > 1）：平行遞迴 vs. 序列遞迴
      - 3.3 最後一關：盲選裁判（Final Selector）與渲染盲區
      - 3.4 改殼層遞迴：經驗反思器與 Append-only 經驗庫
      - 4.5 綜合評價：核心強項 vs. 無法迴避的硬傷
    first_appearance: true
parent: null
related:
  - harness-tuning-controlled-experiment
  - harness-component-cost-tiers
  - harness2-results-cost-and-deployment
  - skillzip-zip-on-write-prevent-redundancy
  - rrsi-proposal-acceptance-guardrails
  - activesaddler-curriculum-overview-results
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: HARNESS² 把外殼優化拆成兩層遞迴：面對每個新任務，先重置回乾淨的初始外殼，在改進外殼凍結的條件下做任務層遞迴、當場客製化這題的外殼；交卷後再做改殼層遞迴，把實證有效的元件與教訓更新進改進外殼，跨任務只累積實證經驗
    source_quotes:
      - "核心由兩層耦合的遞迴構成"
      - "系統先重置回乾淨的"
      - "條件下進行**任務層遞迴**；交卷後再啟動**改殼層遞迴**，將實證有效的元件與教訓更新至"
      - "**即時客製化當下外殼，跨任務只累積實證經驗**"
    anchor_type: 設計參數
    importance: 1
    status: normal

  - id: c2
    role: context
    text: 它要解決的是開放世界裡讓 Agent 自主演化外殼會撞上的兩道牆：測試當下沒有標準答案能驗證改得對不對，改殼變成賭博；以及改殼經驗無法跨任務累積——每題重頭來過的方法交卷就丟掉心得，直接繼承上一題執行外殼的方法則會在任務分布偏移時，讓為特定欄位名或單一法規寫死的補丁淪為雜訊
    source_quotes:
      - "**第一道牆：測試時缺乏標準答案（No Ground-Truth Verifiers）**"
      - "缺乏客觀驗證訊號會讓改殼變成賭博"
      - "**第二道牆：改殼經驗無法跨任務累積（Task-Specific RSI Fails to Generalize）**。無狀態的單題改殼（如 Harness Scaling）每題重頭來過，交卷就丟掉所有心得；而直接繼承上一題執行外殼的方法（如 TTHE），一旦任務分布偏移，為特定欄位名或單一法規寫死的特化補丁就會瞬間淪為雜訊"
    anchor_type: 背景說明
    importance: 2
    status: normal

  - id: c3
    role: context
    text: 這裡的「執行外殼」是包在權重凍結模型外的那層：系統提示詞、硬性護欄、記憶、Skills、工具指引、確定性腳本、子代理編排與中介層；HARNESS² 把它暴露成 8 種可編輯元件，每種都掛成執行環境裡的獨立檔案，因此任何一次改殼本質上都是一份檔案 diff
    source_quotes:
      - "即使底層模型權重完全凍結（frozen），包覆在模型外圍的執行外殼——系統提示詞、硬性護欄、記憶、Skills、工具指引、確定性腳本、子代理編排與中介層"
      - 'HARNESS² 將執行期外殼暴露為 **\(K = 8\) 種可編輯元件**。每一項元件都直接掛載為執行環境中的獨立檔案，因此任何一次外殼修改本質上都是一份乾淨的檔案 `diff`'
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 2
    status: normal

  - id: c4
    role: mechanism
    text: 任務層的單次改殼拆成受控 A/B 實驗的三階段：Propose 分成通則派（INV）與領域派（DOM）兩軌提案，Probe 把提案放回同一個凍結模型實跑探測，Compose 只合併有軌跡證據的改動；證據不足時鼓勵直接保留原外殼（KEEP_BASE）
    source_quotes:
      - "HARNESS² 把單次改殼拆成受控 A/B 實驗的三階段——**Propose（分軌提案）→ Probe（控制變因探測）→ Compose（證據導向合成）**"
      - "系統先拆分 **INV 通則派**"
      - "與 **DOM 領域派**"
      - "放回同一凍結模型實跑探測後，再由合成器只合併有軌跡證據的 4 項改動"
      - "證據不足時更鼓勵直接選擇 `KEEP_BASE`"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c5
    role: mechanism
    text: 願意多花測試時算力時，可把探索預算 k 加大，走平行遞迴（先跑 k 次基準形成共享基準池，讓全部編輯器看完整基準池，以區分系統性缺陷與抽樣雜訊，再由 k 個合成器各自混搭）或序列遞迴（把同樣算力改排成一輪接一輪的深度接力）；同一個 k 下兩者算力帳完全對齊，以 k = 3 為例都恰好消耗 12 次執行器 rollout、6 個改殼編輯器與 3 個外殼合成器
    source_quotes:
      - "兩者在相同預算"
      - "下的算力帳完全對齊——以"
      - "為例，兩者都消耗恰好 **12 次執行器 rollout、6 個改殼編輯器與 3 個外殼合成器**"
      - '讓全部 \(2k\) 個編輯器同時看完整 \(B\)，以區分「系統性缺陷」與「抽樣雜訊」'
      - "**序列遞迴（Iterative Refinement）**：將相同算力改排為深度接力"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 3
    status: normal

  - id: c6
    role: mechanism
    text: 平行模式下同模型、同證據池的多個合成器不會產出相同外殼，blog 的解釋是每個合成器都是多步驟的 Agentic Session，加上 Prompt 3 的「反共識」指令（不追求共識答案，而是堅持自己能辯護的外殼），自然產生路徑分化
    source_quotes:
      - "為何同模型、同證據池不會產出相同外殼？因為每個合成器都是多步驟 Agentic Session，在非零採樣溫度下（原文未說明具體 temperature 數值，推論為非零值）加上 Prompt 3 的「**反共識**」指令"
      - "自然產生路徑分化"
    anchor_type: 部落格推論
    numeric_kind: non_comparative
    numeric_reason: 名稱
    qualifiers:
      - text: 原文未說明採樣溫度的具體數值，「非零溫度」是 blog 的推論
        source_quote: "原文未說明具體 temperature 數值，推論為非零值"
    importance: 4
    status: normal

  - id: c7
    role: mechanism
    text: k 大於 1 時，最後由盲選裁判從多份已執行的候選中盲選 1 份交卷：裁判只看得到任務說明、原始輸入素材與匿名洗牌、渲染成 Markdown 的候選成品，看不到外殼、軌跡與分數，必要時可挑回未修改的基準成品；評斷優先序依次是交付完整度、格式服從度、事實忠實度、內部一致性、實務可用性、完成度
    source_quotes:
      - "最終由**盲選裁判**從"
      - "份已執行狀態中盲選 1 份交卷。裁判的工作目錄嚴格隔離，只能看到 `context/task.md`、`context/source/`（原始輸入素材）與匿名洗牌後的 `context/candidates/<random_id>.md`（渲染成 Markdown 的候選成品），完全看不到外殼、軌跡與分數，且 Prompt 5 明確鼓勵在必要時挑回未修改基準成品。裁判嚴格依六條優先序評斷：**交付完整度 → 格式服從度 → 事實忠實度 → 內部一致性 → 實務可用性 → 完成度**"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 計數
    qualifiers:
      - text: 進入盲選的候選精確組成，原文未說明
        source_quote: "**原文未說明**：進入盲選的"
    importance: 3
    status: normal

  - id: c8
    role: evaluation
    text: 盲選只看渲染、過長還會截斷的成品，無法跑隱藏測試，有真實天花板：論文的失敗案例中，WB-code 某題候選有 95、85、85、80、55 分五個版本，裁判卻因 55 分那份外觀最簡潔完整而選了它；WB-web 某題 5 個候選有 4 個滿分 100，裁判卻挑了漏掉全域狀態檢查的 70 分版本；同模型產出的多個候選也容易集體陷入相同的錯誤前提
    source_quotes:
      - "這種「只看渲染截斷成品、無法跑隱藏測試」存在真實天花板：Figure 14 坦承在 WB-code 某題中，候選池有 95、85、85、80 與 55 分五個版本，裁判卻因 55 分外觀「最簡潔完整」而誤選；在 WB-web 某題中，5 個候選有 4 個滿分 100，裁判卻挑了漏掉全域狀態檢查的 70 分版本。"
      - "同模型多個候選也易集體陷入相同錯誤前提"
    anchor_type: 實驗結果
    comparison_target: 同一題候選池中被裁判捨棄的較高分候選
    figures:
      - file: figures/harness2/fig14-failure-cases.png
        article: harness2
        src: fig14-failure-cases.png
        caption: Figure 14｜遞迴改殼的九個失敗案例分析，揭露盲選挑到較弱候選與同模型共享錯誤前提的真實限制（原論文 Figure 14）。
        sha256: 692f7471272250c92fbfc5a47dc1d7aaeec571b007c5dd0483c1f810bc3c464f
    importance: 3
    status: normal

  - id: c9
    role: mechanism
    text: 交卷後由經驗反思器讀取這題的完整紀錄，遵守「被盲選挑中的候選並不是唯一的證據」：不看最終勝負，逐一比對每個候選的 diff 與軌跡，為每個元件標 helped、hurt、no observed effect 或 confounded（同時改多個元件、無法隔離功勞就強制標 confounded）；只有歸因具備紮實的行為對比證據時才提煉最多一條可遷移教訓，否則輸出 NO_ENTRY
    source_quotes:
      - "由**經驗反思器**（Experience Reflector）讀取完整紀錄"
      - "**「被盲選挑中的候選，並不是唯一的證據」**。反思器無視最終勝負，直接比對每個候選的 diff 與軌跡"
      - "標記 `helped`、`hurt`、`no observed effect` 或最關鍵的 **`confounded`（因素混淆）**。只要同時更動多個元件導致無法隔離功勞，就強制標記 `confounded`"
      - "**最多一條可遷移教訓（`<experience>`）**：唯有歸因表具備紮實行為對比證據（不能只靠 `confounded`）才提煉一條粒度適中的跨任務模式，否則輸出 `NO_ENTRY`"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c10
    role: mechanism
    text: 跨任務時模型權重、Prompt 與規則全程凍結，唯一成長的是按領域獨立、只增不改（append-only）的改殼經驗庫：不覆寫也不自動合併舊條目，每個條目存的是那題採納的真實可執行外殼樹（含 Skill 與腳本）加上一份記錄適用情境、可遷移做法、證據與信心度的 EXPERIENCE.md，而不是散文摘要
    source_quotes:
      - "跨任務過程中，模型權重、Prompt 與規則全程凍結，唯一成長的只有**按領域獨立、只增不改（append-only）的改殼經驗庫**（不覆寫也不自動合併舊條目，且存的是真實可執行外殼樹而非散文摘要）"
      - "EXPERIENCE.md   # 記錄適用情境 (cue)、可遷移做法 (lesson)、證據與信心度"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c11
    role: mechanism
    text: 下一題開始時執行外殼重置回初始狀態，經驗庫唯讀掛載給 Propose（主要）與 Compose（輔助）查閱；借用歷史元件有兩條硬紀律：必須把檔案實體複製到當前工作區，且「流程可借、工作區事實必須重驗」——舊元件裡的欄位對照或門檻值，在新任務一律只當待驗證假設
    source_quotes:
      - "經驗庫唯讀掛載供 Propose（主要）與 Compose（輔助）查閱。借用歷史元件必須遵守兩條硬紀律：**必須實體複製檔案到當前工作區**，且嚴守「**流程可借、工作區事實必須重驗**」——舊元件裡的欄位對照或門檻值在新任務一律只能視為待驗證假設。"
    anchor_type: 設計參數
    importance: 3
    status: normal

  - id: c12
    role: evaluation
    text: 經驗庫膨脹的問題還沒解決：目前僅是純 append-only 的檔案櫃，尚未處理去重合併、過時淘汰與大規模檢索
    source_quotes:
      - "**經驗庫膨脹問題未解**：目前僅為純 append-only 檔案櫃，尚未解決去重合併、過時淘汰與大規模檢索。"
    anchor_type: 部落格判斷
    importance: 3
    status: normal
```
