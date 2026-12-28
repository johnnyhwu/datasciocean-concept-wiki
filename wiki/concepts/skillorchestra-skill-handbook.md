---
id: skillorchestra-skill-handbook
title: 不重訓編排器：把多 Agent 派工知識寫成一本可讀、可遷移的技能手冊
type_hint: 方法
context_type: bound_to_source
sources:
  - article: skillorchestra
    article_title: "SkillOrchestra 論文導讀：不靠 RL，用一本技能手冊治好多 Agent 路由崩潰"
    url: https://datasciocean.com/paper-intro/skillorchestra/
    sections:
      - 編排器每一步其實做兩個決定
      - 現有兩條路線卡在哪
      - 手冊長什麼樣子
      - 離線階段：手冊怎麼從軌跡裡長出來
      - 第一步：探索與建檔
      - 第二步：統計精煉
      - 每一輪的四步決策循環
      - 論文附錄的三個真實案例
      - 限制與還沒回答的問題
      - 脫離這篇論文也成立的工程原則
      - 結論
    first_appearance: true
parent: null
related:
  - skill-granularity-match-orchestrator
  - skillorchestra-results-routing-collapse
  - skillopt-overview
  - judgment-skill-hard-rules-tool-code
  - clm-text-steering-and-skill-evolution
  - agent-skill-distill-from-successes
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: SkillOrchestra 不訓練編排器，而是從不到 50 題的成敗對照軌跡學出一本技能手冊；編排器先選模式、再查手冊依技能派工，路由知識成了一份可讀、可版控、可遷移的文件
    source_quotes:
      - "做法：先選模式再選 Agent；從不到 50 題的成敗對照軌跡學出三元件手冊，用統計拆併精煉，再用帕累托篩選挑出貼合編排器的粒度；線上兩層組裝、每輪四步查表派工。"
      - "路由知識可以是一份可讀、可版控、可遷移的文件"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 1
    status: normal

  - id: c2
    role: context
    text: 多輪複合式 AI 系統裡，編排器要決定每一步派哪個模型或工具去做；靜態路由在收到查詢的那一刻就一次決定整題交給誰，跟不上需要交替檢索、寫程式、多步驗證的任務，而用 RL 訓練的編排器能多輪決策，但訓練要燒大量互動軌跡和算力，編排知識隱式綁在權重裡，模型池加一個新模型就得重訓
    source_quotes:
      - "在收到查詢的那一刻就一次決定。這隱含「一個模型能從頭搞定整題」的假設，一旦任務需要交替檢索、寫程式、多步驗證，查詢層級的路由就失效了。"
      - "能做多輪決策，代價是訓練要燒大量互動軌跡和算力，編排知識又隱式地綁在權重裡，模型池加一個新模型就得重訓。"
      - "多輪複合式 AI 系統的派工，靜態路由跟不上狀態變化，RL 編排器又貴、難遷移，還會路由崩潰"
    anchor_type: 背景說明
    importance: 2
    status: normal

  - id: c3
    role: mechanism
    text: 編排器每一步拆成兩個決定：先選操作模式（例如檢索資訊 search、寫程式運算 code、彙整作答 answer），再從這個模式合法的 Agent 裡挑執行者；論文裡的 Agent 是「骨幹模型＋工具子集」的配對
    source_quotes:
      - "**決定做什麼：選操作模式**"
      - "例如該去檢索資訊（search）、寫程式運算（code），還是彙整作答（answer）。"
      - "**決定派誰做：選 Agent**"
      - "論文裡的 **Agent** 是「骨幹模型＋工具子集」的配對"
      - "選好模式後，編排器從這個模式合法的 Agent 集合"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c4
    role: mechanism
    text: 選定模式後，能用的工具組、候選模型池和手冊裡要查的技能子集同時收斂；Agent 檔案也依模式分開建檔：同一個模型在不同模式下表現與成本差很多（GPT-5 在 search 模式又貴又不見得比開源模型準，在 answer 模式卻是解難題的主力），有了模式這一層才能分開估每個模型在各階段的真實勝率和花費
    source_quotes:
      - "選定模式後，能用的工具組"
      - "以及手冊裡要查的技能子集"
      - "同時收斂。"
      - "**同一個模型在不同模式下表現與成本差很多**。SkillOrchestra 的 Agent 檔案是依模式分開建檔的。GPT-5 在 search 模式下又貴又不見得比開源模型準，在 answer 模式下卻是解難題的主力。有了模式這一層，才能分開估每個模型在各階段的真實勝率和花費。"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 名稱
    importance: 3
    status: normal

  - id: c5
    role: mechanism
    text: 手冊有三種元件：模式切換洞察記錄模式之間的切換規律，附證據題號與信心分數（例如遇到多步驟計算或多個日期、時間跨度就切到 code）；技能註冊表把各模式需要的能力整理成階層式目錄，每條技能有自然語言的能力描述和觸發指標；Agent 檔案記錄每個 Agent 在某模式下各技能的預估勝率、預估成本、路由訊號與優缺點摘要。線上時選出的部分序列化成結構化 Markdown 純文字，直接放進編排器的系統 Prompt
    source_quotes:
      - "內容是模式之間的切換規律，附上證據題號與信心分數。"
      - "白話就是：遇到多步驟計算或多個日期、時間跨度，就切到 code，別留在 search。"
      - "把各模式需要的能力整理成階層式目錄。"
      - "是自然語言的能力描述"
      - "是語境觸發指標（關鍵字、題型結構特徵）"
      - "是各技能的預估勝率"
      - "是這個模式下的預估成本"
      - "是模式專屬的路由訊號"
      - "是優缺點摘要。"
      - "系統把選出的子圖序列化成**結構化的 Markdown 純文字**，直接放進編排器的系統 Prompt。"
    anchor_type: 設計參數
    figures:
    - file: figures/skillorchestra/fig4-handbook.png
      article: skillorchestra
      src: fig4-handbook.png
      caption: 圖 2｜一本學好的技能手冊實例，把「需要什麼能力」和「派哪個 Agent」拆開記錄。（原論文 Figure 4）
      sha256: 13d2f80100508ef228fbc27cc42c6e75cfb2a438166c129bbcd2884ddecd0cc1
    importance: 2
    status: normal

  - id: c6
    role: mechanism
    text: 手冊不是請 GPT-5 憑空寫技能清單，而是從真實的成敗軌跡反推：還沒掛手冊的基礎編排器跑完整條多輪軌跡，並在特定模式下輪流換上不同候選 Agent 重跑；同一個模式內比較不同 Agent 的成敗，萃取出細粒度技能，跨模式比較不同切換路徑的成敗，萃取出模式切換洞察
    numeric_kind: non_comparative
    numeric_reason: 名稱
    source_quotes:
      - "最直覺的做法是請 GPT-5 憑空寫一份技能清單，但會踩兩個坑。"
      - "SkillOrchestra 堅持**從真實的成功 vs. 失敗軌跡反推技能**"
      - "**仍由還沒掛手冊的基礎編排器主導跑完整條多輪軌跡**（過程中自然穿插 search、code、answer），並在特定模式下**輪流換上不同候選 Agent 重跑**。"
      - "細粒度技能 | **同一個模式內**比較不同 Agent 的成敗差異"
      - "模式切換洞察 | **跨模式**比較不同切換路徑的成敗"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c7
    role: mechanism
    text: 探索時同步替每個 Agent 累積成績單：在每個模式、每條技能上，成功機率用 Beta 分佈建模，直覺上 α 是贏的次數、β 是輸的次數，每看一批對照軌跡就往上加；同時統計每個 Agent 的平均 Token、延遲和花費
    source_quotes:
      - "探索的同時也在替每個 Agent 累積成績單。"
      - "成功機率用 Beta 分佈建模"
      - "直覺上"
      - "就是贏的次數"
      - "是輸的次數，每看一批對照軌跡就往上加"
      - "同時也統計每個 Agent 的平均 Token、延遲和花費。"
    anchor_type: 設計參數
    importance: 3
    status: normal

  - id: c8
    role: mechanism
    text: 剛長出來的手冊會再交給 LLM 反思者（論文用 GPT-5）統計精煉：同一個 Agent 在某條技能底下表現變異數很高，代表這條技能混了好幾種能力，就拆開；兩條技能上所有候選 Agent 的勝率分佈統計上沒有顯著差異，就併成一條
    numeric_kind: non_comparative
    numeric_reason: 名稱
    source_quotes:
      - "交給 **LLM 反思者**（Reflector，論文用 GPT-5）改寫技能定義並同步更新"
      - "同一個 Agent 在某條技能底下表現**變異數很高**，代表這條技能混了好幾種能力。"
      - "所有候選 Agent 的勝率分佈在**統計上沒有顯著差異**"
      - "就併成一條並合併統計。"
    anchor_type: 設計參數
    qualifiers:
      - text: 觸發拆分的變異數門檻和合併的統計檢定門檻，論文都沒有揭露
        source_quote: "觸發拆分的變異數門檻和合併的統計檢定門檻，論文都沒有揭露。"
    importance: 3
    status: normal

  - id: c9
    role: mechanism
    text: 線上每一輪依序做四步：選模式、寫出當下活躍的技能和各自權重、查 Agent 檔案替每個候選算效用分數、外包執行後檢查品質決定重派或收尾；第三步的直覺是「依技能權重加總各 Agent 的勝率，再扣掉它在這個模式下的預估成本」
    source_quotes:
      - "**Mode Selection**：選定操作模式"
      - "寫出當下活躍的技能"
      - "和各自權重"
      - "**Competence-Aware Routing**：查 Agent 檔案，替每個候選算效用分數。"
      - "外包執行，拿回觀測後由編排器檢查品質、決定重派或收尾"
      - "第 3 步的直覺是「加權勝率扣掉成本」：依這一步需要的技能，把每個 Agent 的勝率按權重加總，再扣掉它在這個模式下的預估成本"
    anchor_type: 設計參數
    qualifiers:
      - text: 論文正文把第三步寫成明確的加權相減公式，但附錄的實際 Prompt 顯示是把勝率表和成本分級印進 Prompt，讓編排器 LLM 自己看表權衡；有沒有外部程式介入算分，原文沒交代
        source_quote: "論文正文和 Algorithm 1 把第 3 步寫成明確的加權相減公式…但附錄 D 的實際 Prompt 與執行紀錄顯示，系統是把勝率表和成本分級（Cost Tiers）直接印進 Prompt，讓編排器 LLM 自己在 `<think>` 裡看表權衡、輸出模型名稱。到底是純靠 LLM 讀表近似，還是有外部程式介入算分，原文沒交代"
    importance: 3
    status: normal

  - id: c10
    role: evidence
    text: 論文附錄三個實驗一（編排器 Qwen2.5-3B）的真實執行紀錄顯示，編排器不只查表挑最高分：第一個派出的模型答錯時會升派更強的模型、簡單題直接自己解完不呼叫外部模型、答案可疑時再派另一個模型交叉驗證
    numeric_kind: non_comparative
    numeric_reason: 名稱
    source_quotes:
      - "附錄還列了三個實驗一（編排器 Qwen2.5-3B）的真實執行紀錄，各自展示一種派工行為。"
      - "三個案例合起來看，編排器不只會查表挑最高分：答錯時會升級，簡單題會自己來，答案可疑時會找第二個意見。"
    anchor_type: 實驗結果
    importance: 3
    status: normal

  - id: c11
    role: evaluation
    text: 離線精煉用的反思者是 GPT-5，某種程度上等於把頂尖商用模型的歸納能力蒸餾進手冊，小編排器的進步可能有一部分來自這裡
    numeric_kind: non_comparative
    numeric_reason: 名稱
    source_quotes:
      - "離線精煉用的反思者是 GPT-5，某種程度上等於把頂尖商用模型的歸納能力蒸餾進手冊，小編排器的進步可能有一部分來自這裡。"
    anchor_type: 部落格推論
    importance: 3
    status: normal

  - id: c12
    role: evaluation
    text: 篩選瘦身後，附錄的 FRAMES 系統 Prompt 仍長達 7 到 8 頁；最多 50 輪的互動中每一步都要重讀這份手冊，會吃掉可觀的輸入上下文、拉長延遲，實務上很依賴 Prefix Cache 或 KV Cache 緩解
    source_quotes:
      - "篩選瘦身後，附錄的 FRAMES 系統 Prompt 仍長達 7 到 8 頁。最多 50 輪的互動中，每一步都要重讀這份手冊，會吃掉可觀的輸入上下文、拉長延遲，實務上很依賴 Prefix Cache 或 KV Cache 來緩解。"
    anchor_type: 部落格推論
    numeric_kind: non_comparative
    numeric_reason: 規格上限
    importance: 4
    status: normal

  - id: c13
    role: evaluation
    text: 探索集不到 50 題很省資料，但附錄 AMC 檔案顯示有些模型的勝率只來自 20 題，細分到單一技能後樣本更少，Beta 估計容易出現全勝或全敗的極端值；blog 建議別只憑一兩題就把某模型在某技能標成全敗（等於永久封殺）或全勝（等於盲目信任），可替 Beta 分佈設保守的初始先驗，並設最小樣本數，不夠時退回該模式的整體勝率
    source_quotes:
      - "探索集不到 50 題很省資料，但附錄 AMC 檔案顯示有些模型的勝率只來自 20 題"
      - "Beta 估計容易出現極端的 0% 或 100%。"
      - "別只憑 1 到 2 題就把某模型在某技能標成 0%（等於永久封殺）或 100%（等於盲目信任）。可以替 Beta 分佈設保守的初始先驗"
      - "並設最小樣本數，不夠時退回該模式的整體勝率。"
    anchor_type: 部落格判斷
    qualifiers:
      - text: 細分到單一技能後常只剩一兩題是 blog 的推斷，論文沒有列出每項技能的樣本數
        source_quote: "合理推斷常只剩 1 到 2 題（論文未列出每項技能的樣本數）"
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 4
    status: normal

  - id: c14
    role: evaluation
    text: 對照探索和帕累托驗證都需要有標準答案或能自動判定成敗的軌跡；面對全新領域、剛接入的工具，或沒有唯一答案的開放式生成任務，還得額外設計試跑與可靠的裁判機制
    source_quotes:
      - "對照探索和帕累托驗證都需要「有標準答案或能自動判定成敗」的軌跡。面對全新領域、剛接入的工具，或沒有唯一答案的開放式生成任務，還得額外設計試跑與可靠的裁判機制。"
    anchor_type: 部落格判斷
    importance: 4
    status: normal

  - id: c15
    role: evaluation
    text: blog 建議把「LLM 判技能」和「程式算分」分開：讓編排器專心輸出結構化的模式與技能權重，再把「加權勝率減成本」的算分和排序交給確定性的程式，決策更穩，也省下大量重複輸入的 Token
    source_quotes:
      - "**把「LLM 判技能」和「程式算分」分開**。與其把整張勝率與價格表塞進 Prompt 讓小編排器心算，不如讓它專心輸出結構化的模式與技能權重"
      - "的算分和排序交給確定性的程式。決策更穩，也省下大量重複輸入的 Token"
    anchor_type: 部落格判斷
    importance: 3
    status: normal

  - id: c16
    role: evaluation
    text: 可遷移原則：多模型、多工具的路由不必急著上 RL 微調，把能力需求、各 Agent 的勝率與成本寫成人讀得懂、能進 Git 的結構化文字，學習與除錯成本都低很多，之後換模型、換工具、升級編排器時只要局部更新檔案
    source_quotes:
      - "**把編排知識從權重搬到可版控的手冊**。多模型、多工具的路由不必急著上 RL 微調。把能力需求、各 Agent 的勝率與成本寫成人讀得懂、能進 Git 的結構化文字，學習與除錯成本都低很多，之後熱插拔新模型、換工具、升級編排器時，只要局部更新檔案就能遷移。"
    anchor_type: 部落格判斷
    importance: 2
    status: normal
```
