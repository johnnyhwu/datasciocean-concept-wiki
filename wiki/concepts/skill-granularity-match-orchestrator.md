---
id: skill-granularity-match-orchestrator
title: 路由技能不是越細越好：最佳粒度要配合讀它的編排器推理能力
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
  - article: skillorchestra
    article_title: "SkillOrchestra 論文導讀：不靠 RL，用一本技能手冊治好多 Agent 路由崩潰"
    url: https://datasciocean.com/paper-intro/skillorchestra/
    sections:
      - 核心想法：把派工知識寫成一本手冊
      - 手冊長什麼樣子
      - 第三步：帕累托篩選，挑出貼合編排器的粒度
      - Step 0：兩層組裝本題專用的手冊
      - 消融實驗：每個元件負責什麼
      - 脫離這篇論文也成立的工程原則
      - 結論
    first_appearance: true
parent: null
related:
  - skillorchestra-skill-handbook
  - skillorchestra-results-routing-collapse
  - skillopt-blind-acceptance-gate
  - evoontology-query-over-prompt-stuffing
  - tree-routing-bounded-by-node-descriptions
  - agentbaton-strong-first-handoff
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 技能不是越細越好，最佳粒度取決於編排器的推理能力；要挑「目標編排器剛好消化得了」的粒度，路由知識的粒度要配合讀它的那個模型
    source_quotes:
      - "**技能不是越細越好，最佳粒度取決於編排器的推理能力。**"
      - "手冊不是越細越好，而是要挑「目標編排器剛好消化得了」的粒度。"
      - "而它的粒度，要配合讀它的那個模型。"
    anchor_type: 原作者解讀
    qualifiers:
      - text: 支撐的消融實驗只在單一編排器（Qwen3-8B、FRAMES 隨機 100 題）上做；「小編排器容易判錯細技能」是論文的解讀與舉例，不是不同大小編排器的對照數據
        source_quote: "論文 Table 2 在 FRAMES 隨機 100 題、編排器 Qwen3-8B 上逐一拿掉元件"
    importance: 1
    status: normal

  - id: c2
    role: context
    text: SkillOrchestra 讓編排器查一本技能手冊來決定多輪任務每一步派哪個 Agent；剛學完的全域手冊可累積上百條細粒度技能（論文例子是 search 98 條、code 43 條、answer 65 條），帕累托篩選再從中替特定編排器挑出粒度剛好的子集
    source_quotes:
      - "剛學完的全域手冊"
      - "可以累積上百條細粒度技能，論文 Figure 3 的例子是 search 98 條、code 43 條、answer 65 條。"
      - "中間的帕累托篩選替特定編排器挑出粒度剛好的基礎子集"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 2
    status: normal

  - id: c3
    role: context
    text: 同時在乎準確率和成本時，帕累托最佳是「找不到另一個選項能同時更準又更省」的選擇；論文實作上用一個權重 λ 把兩個目標合成一個分數來挑
    source_quotes:
      - "同時在乎準確率和成本兩個目標時，**帕累托最佳**（Pareto-optimal）就是「找不到另一個選項能同時更準又更省」的選擇"
      - "實作上，論文用一個權重"
      - "把兩個目標合成一個分數來挑。"
    anchor_type: 背景說明
    importance: 2
    status: normal

  - id: c4
    role: mechanism
    text: 細粒度的前提是編排器能準確判斷「現在屬於哪一條子技能」：強模型分得清 code 模式的符號邏輯和數值逼近，但 Qwen2.5-3B 這種小編排器很容易把「邏輯約束驗證」誤判成「數值逼近」，查錯勝率表、派給只擅長數值計算的模型，端對端反而變差；改用粗一點的 data_processing，小模型不容易判錯，路由反而更穩
    source_quotes:
      - "細粒度的前提是編排器能準確判斷「現在屬於哪一條子技能」。"
      - "強模型分得清楚，但 Qwen2.5-3B 這種小編排器很容易把「邏輯約束驗證」誤判成「數值逼近」，查錯勝率表、派給只擅長數值計算的模型，端對端反而變差。改用粗一點的 `data_processing`，小模型不容易判錯，路由反而更穩。"
    anchor_type: 原作者解讀
    numeric_kind: non_comparative
    numeric_reason: 名稱
    importance: 2
    status: normal

  - id: c5
    role: mechanism
    text: 帕累托篩選的做法：從全域手冊切出多個不同粗細的候選子集，每一版都實際裝到目標編排器上，在獨立驗證集（同樣每個資料集不到 50 題）跑完整條多輪軌跡；每題答對的獎勵是 1、答錯是 0，再扣掉「成本權重 × 這題一路花的錢」，對驗證集取平均，平均分最高的那本手冊勝出
    source_quotes:
      - "不同粗細的候選子圖"
      - "每一版都實際裝到目標編排器"
      - "在獨立驗證集"
      - "（同樣每個資料集"
      - "題）跑完整條多輪軌跡"
      - "白話說：答對得 1 分、答錯 0 分，扣掉「成本權重 × 這題一路花的錢」，對驗證集取平均，平均分最高的那本手冊勝出。"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 定義
    qualifiers:
      - text: 候選子集有幾版、怎麼切分，論文沒說明；blog 推斷是沿技能階層樹做不同深度的截斷，或保留精煉過程中不同時間點的快照
        source_quote: "確切的…值和切分演算法論文沒說明，合理推斷是沿技能階層樹做不同深度的截斷，或保留精煉過程中不同時間點的快照。"
    importance: 2
    status: normal

  - id: c6
    role: evidence
    text: 消融實驗（FRAMES 隨機 100 題、編排器 Qwen3-8B）：完整系統 85.0%、9.3 美元；只拿掉帕累托篩選（No Selection，探索＋精煉）是 79.3%、3.4 美元；只留粗技能（No FG Skills）是 80.4%、15.1 美元
    source_quotes:
      - "論文 Table 2 在 FRAMES 隨機 100 題、編排器 Qwen3-8B 上逐一拿掉元件"
      - "No Selection（探索＋精煉，無篩選） | 79.3% | 3.4 美元"
      - "No FG Skills（只留粗技能） | 80.4% | 15.1 美元"
      - "**Full System** | **85.0%** | **9.3 美元**"
    anchor_type: 實驗結果
    comparison_target: 同一組 100 題上的完整系統（Full System）
    qualifiers:
      - text: 這裡的 85.0% 是隨機 100 題的成績，和主實驗的 84.3% 不是同一組題目
        source_quote: "這裡的 85.0% 是隨機 100 題的成績，和主實驗的 84.3% 不是同一組題目，不必強求一致。"
    importance: 2
    status: normal

  - id: c7
    role: evidence
    text: 完全拿掉手冊（No HB）是 71.0%、122.9 美元；只做探索、沒有精煉與篩選的粗糙手冊就到 79.0%、5.5 美元，省下超過 95% 成本、漲 8 個百分點
    source_quotes:
      - "No HB（完全拿掉手冊） | 71.0% | 122.9 美元"
      - "No Ref + Sel（只有探索） | 79.0% | 5.5 美元 | 光是粗糙的手冊就省下超過 95% 成本，漲 8 個百分點"
    anchor_type: 實驗結果
    comparison_target: 完全拿掉手冊的 No HB（71.0%、122.9 美元）
    qualifiers:
      - text: 這組消融在 FRAMES 隨機 100 題、編排器 Qwen3-8B 上做
        source_quote: "論文 Table 2 在 FRAMES 隨機 100 題、編排器 Qwen3-8B 上逐一拿掉元件"
    importance: 3
    status: normal

  - id: c8
    role: evaluation
    text: 消融的分工很清楚：探索加精煉負責止血省錢（122.9 美元降到 3.4 美元），細粒度技能加帕累托篩選負責把準確率推上去（79.3% 升到 85.0%）
    source_quotes:
      - "分工很清楚：**探索加精煉負責止血省錢**（122.9 美元降到 3.4 美元）**，細粒度技能加帕累托篩選負責把準確率推上去**（79.3% 升到 85.0%）。"
    anchor_type: 部落格考證
    comparison_target: 完全拿掉手冊（No HB）與只拿掉篩選（No Selection）
    importance: 2
    status: normal

  - id: c9
    role: evaluation
    text: 完整系統其實比 No Selection 貴（9.3 對 3.4 美元），它用一點成本換 5.7 個百分點的準確率
    source_quotes:
      - "完整系統其實比 No Selection 貴（9.3 對 3.4 美元），它用一點成本換 5.7 個百分點"
    anchor_type: 部落格考證
    comparison_target: No Selection（79.3%、3.4 美元）
    importance: 3
    status: normal

  - id: c10
    role: evaluation
    text: 只留粗技能（No FG Skills）會掉分，看似和「小編排器適合粗技能」矛盾，其實不衝突：重點不是一律粗或一律細，而是要先有細粒度的選項，再由帕累托篩選替編排器挑出它消化得了的深度；直接砍掉細粒度，等於拿走篩選能挑的選項
    source_quotes:
      - "No FG Skills 掉分看似和「小編排器適合粗技能」矛盾，其實不衝突：重點不是一律粗或一律細，而是要先有細粒度的選項，再由帕累托篩選替編排器挑出它消化得了的深度；直接砍掉細粒度，等於拿走篩選能挑的選項。"
    anchor_type: 部落格推論
    importance: 2
    status: normal

  - id: c11
    role: mechanism
    text: 線上採兩層組裝：先載入離線替這個編排器挑好的常駐底稿；可選地再把題目轉成向量，從全域手冊撈出最接近的幾條技能連同 Agent 檔案臨時拼進去，補上底稿可能漏掉的長尾技能，而不是把上百條技能整本塞進 Prompt
    source_quotes:
      - "系統不會把上百條技能的"
      - "整本塞進 Prompt，而是「常駐口袋手冊＋臨時翻大百科」"
      - "離線替這個編排器量身挑的常駐底稿，粒度剛好匹配它的能力"
      - "**第二層（可選）：語意檢索補上"
      - "怕底稿太精簡漏掉長尾技能，就把"
      - "轉成向量（embedding），從"
      - "撈出最接近的"
      - "條技能連同 Agent 檔案臨時拼進去"
    anchor_type: 設計參數
    importance: 3
    status: normal

  - id: c12
    role: evaluation
    text: 可遷移原則：規則不是越細越好，太細反而讓小編排器判錯子技能、派錯人；用驗證集做帕累托篩選挑出常駐底稿，長尾題再用語意檢索補 2 到 3 條相關技能，是準確率、穩定度和 Token 預算之間最務實的折衷
    source_quotes:
      - "**技能粒度要配合編排器，採兩層組裝**。規則不是越細越好，太細反而讓小編排器判錯子技能、派錯人。用驗證集做帕累托篩選挑出常駐底稿，長尾題再用語意檢索補 2 到 3 條相關技能，是準確率、穩定度和 Token 預算之間最務實的折衷。"
    anchor_type: 部落格判斷
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 2
    status: normal
```
