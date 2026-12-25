---
id: activesaddler-failure-pattern-arms
title: 選題的臂要切在失敗症狀層級：類別太粗會淹沒弱點，單題太細會切碎修復
type_hint: 方法
context_type: evidence_from_single_source
sources:
  - article: active-saddler
    article_title: "ActiveSaddler 是什麼？Agent Harness 優化該先修哪道題：用 Bandit 課程學習動態選題"
    url: https://datasciocean.com/paper-intro/active-saddler/
    sections:
      - 和 AutoSaddler 的分工
      - 一輪迴圈的六個步驟
      - 臂該切多細：類別、單題，還是失敗模式？
      - 同一個臂可以反覆重修：tnxtee 與 4bytkx 在 ActiveSaddler 下的命運
      - 兩階段抽取：先盲抽，再正規化
      - pattern CLI：按需查詢，按角色分權
      - 主成績
      - 本文額外指出的盲點
      - 先盲抽、再正規化，低成本消除 LLM 歸類的錨定偏誤
    first_appearance: true
parent: null
related:
  - activesaddler-curriculum-overview-results
  - activesaddler-llm-arm-scoring
  - activesaddler-explore-pull-draw
  - activesaddler-cost-per-patch-vs-accuracy
  - evoontology-query-over-prompt-stuffing
  - single-loop-progressive-disclosure
  - harness-tuning-controlled-experiment
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 把選題的臂切在失敗症狀層級，而不是任務類別或單一題目：一個失敗模式可以橫跨多道題彙整證據，粒度夠細能隔離出具體的修復機會、又夠精簡追得動；用它選題，抽到仍未解決題目的輪次比例在 GAIA2 與 TB2 都明顯領先類別臂與單題臂
    source_quotes:
      - "失敗模式臂切在症狀層級。一個失敗模式可以橫跨多道題彙整證據"
      - "這個粒度夠細，能隔離出具體的修復機會；又夠精簡，每個臂的狀態都追得動。"
      - "失敗模式臂在兩個基準上都明顯領先"
    anchor_type: 實驗結果
    comparison_target: 以任務類別當臂（類別臂）與以單一題目當臂（單題臂）
    importance: 1
    status: normal

  - id: c2
    role: context
    text: 這是 ActiveSaddler 的設計：它不動底層的外殼優化器，只在最外層換掉選題（課程策略），每一輪的失敗都會被轉成「臂」，下一輪的排序器就多了可以挑的目標
    source_quotes:
      - "ActiveSaddler 完全不動這個修殼引擎，只在最外層換掉課程策略"
      - "每一輪的失敗都會被轉成臂，下一輪的排序器就多了可以挑的目標。"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c3
    role: context
    text: 臂是吃角子老虎機（bandit）的概念：每支臂是一個可以反覆選、拉下去才知道報酬的選項，「非平穩」指報酬分布會隨時間改變；在這裡，拉一支臂就是挑一批題目來跑，報酬是這批題目能幫外殼修掉多少弱點，外殼一直在變，報酬也一直在變
    source_quotes:
      - "在 bandit 問題裡，每支「臂」是一個可以反覆選的選項，拉下去才知道這次報酬多少；「非平穩」指的是每支臂的報酬分布會隨時間改變。對應到這裡，拉一支臂就是挑一批題目來跑，報酬就是這批題目能幫外殼修掉多少弱點；外殼一直在變，報酬也就一直在變。"
    anchor_type: 背景說明
    importance: 2
    status: normal

  - id: c4
    role: mechanism
    text: 失敗模式臂的例子：GAIA2 的 P8「跨 App 彙整前沒有把來源列舉完整，導致數字答案錯誤」橫跨 4 道題，一道複雜的題目也可以同時掛在好幾個模式下；整場優化下來 GAIA2 長出 35 個失敗模式臂、TB2 長出 15 個
    source_quotes:
      - "GAIA2 的 P8「跨 App 彙整前沒有把來源列舉完整，導致數字答案錯誤」"
      - "都各自橫跨 4 道題；一道複雜的題目也可以同時掛在好幾個模式下。整場優化下來，GAIA2 長出 35 個失敗模式臂、TB2 長出 15 個"
    anchor_type: 實驗結果
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 3
    status: normal

  - id: c5
    role: evidence
    text: 類別臂太粗，會把不同弱點混成一個狀態：GAIA2 的 tnxtee 和另外 10 道題同屬 category-time 臂，第一批時間類題目過關後，這個臂的嚴重度就從 0.62 驟降到 0.12；它被選中過 3 次，tnxtee 卻一次都沒被抽到，優化器根本沒有機會修它
    source_quotes:
      - "類別臂太粗，會把不同的弱點混成一個狀態。"
      - "和另外 10 道題一起被歸在範圍很廣的 category-time 臂下。第一批被抽到的時間類題目過關之後，這個類別臂的嚴重度"
      - "就從 0.62 驟降到 0.12"
      - "這個臂雖然被選中過 3 次，tnxtee 本身卻一次都沒被抽到。"
      - "優化器根本沒有機會修它。"
    anchor_type: 實驗結果
    comparison_target: 同一個 category-time 臂在第一批時間類題目過關之前的嚴重度（0.62）
    importance: 2
    status: normal

  - id: c6
    role: evidence
    text: 單題臂太細，會把同一個弱點切碎：GAIA2 上單題臂版本維持 75 個獨立臂，是失敗模式臂最多時（35 個）的兩倍以上；4bytkx 在第 31 輪修好後修復又弄丟，之後超過 10 輪沒被重跑，排序器卻判斷「這個臂最近修好了」，嚴重度從 0.80 掉到 0.15、排名從第 6 掉到第 52，直到優化結束都沒再被選中
    source_quotes:
      - "單題臂太細，會把同一個弱點切碎在好幾個孤立的臂裡。單題臂版本在 GAIA2 上維持 75 個獨立的臂，是失敗模式臂最多時（35 個）的兩倍以上"
      - "在單題臂版本裡其實在第 31 輪修好了，但這個修復在之後累積的外殼更新中弄丟了。修復消失後，4bytkx 超過 10 輪沒被重跑，排序器手上沒有新證據，反而判斷「This arm was recently fixed」（這個臂最近修好了），讓它的嚴重度從 0.80 掉到 0.15、排名從第 6 掉到第 52，直到優化結束都沒有再被選中。"
    anchor_type: 實驗結果
    comparison_target: 失敗模式臂最多時的 35 個臂；嚴重度與排名對比同一個單題臂在被判為「最近修好」之前（0.80、第 6 名）
    importance: 2
    status: normal

  - id: c7
    role: evidence
    text: 以失敗命中率（所有輪次中，抽到的 mini-batch 至少有一道題仍未解決的輪次比例）衡量，失敗模式臂在 GAIA2 比類別臂與單題臂分別高 16.5 與 35.3 pp，在 TB2 高 29.9 與 23.8 pp
    source_quotes:
      - "在所有優化輪次中，抽到的 mini-batch 裡「至少有一道題目前仍處於未解決狀態」的輪次比例。這裡的「未解決」指的是這道題最近一次是失敗的，或是之前讓它過關的修復已經不在目前的外殼裡了。"
      - "失敗模式臂在兩個基準上都明顯領先：GAIA2 比類別臂與單題臂分別高 16.5 與 35.3 pp，TB2 則高 29.9 與 23.8 pp。"
    anchor_type: 實驗結果
    comparison_target: 同一預算下的類別臂與單題臂
    figures:
    - file: figures/active-saddler/fig8-failure-hit-rate.png
      article: active-saddler
      src: fig8-failure-hit-rate.png
      caption: 圖 2｜不同臂定義下的失敗命中率，預算為 GAIA2 1,400 次、TB2 490 次 rollout。（原始論文 Figure 8）
      sha256: ac964b61cdf7399c99c98166e493c0c55557ef7a74b25b64439257fcabb06bbc
    importance: 2
    status: normal

  - id: c8
    role: evidence
    text: 兩個基準的次佳者剛好相反（GAIA2 是類別臂、TB2 是單題臂），呼應太粗或太細都會出事；論文沒有解釋原因，blog 推測可能與題庫結構有關
    source_quotes:
      - "兩個基準的次佳者剛好相反（GAIA2 是類別臂、TB2 是單題臂），呼應前面的案例：太粗或太細都會出事。論文沒有解釋兩個基準的次佳者為何相反，本文推測可能與題庫結構有關。"
    anchor_type: 部落格推論
    importance: 4
    status: normal

  - id: c9
    role: evidence
    text: 測試集消融：把失敗模式臂換成類別臂或單題臂，GAIA2 掉 3.0 與 3.6 pp、TB2 掉 10.8 與 6.7 pp；但 GAIA2 上這兩個版本（56.8、56.2）仍略高於固定順序的 AutoSaddler（55.4），TB2 上類別臂版本（69.2）反而比 AutoSaddler（72.5）低 3.3 pp
    source_quotes:
      - "把失敗模式臂換成類別臂或單題臂：GAIA2 掉 3.0 與 3.6 pp、TB2 掉 10.8 與 6.7 pp。這組的情況比較複雜：在 GAIA2 上，類別臂與單題臂版本（56.8、56.2）其實仍略高於 AutoSaddler 的 55.4；在 TB2 上，類別臂版本（69.2）反而比 AutoSaddler（72.5）還低 3.3 pp。"
    anchor_type: 實驗結果
    comparison_target: 完整 ActiveSaddler（GAIA2 59.8、TB2 80.0）；後半句對比固定隨機順序的 AutoSaddler（GAIA2 55.4、TB2 72.5）
    qualifiers:
      - text: TB2 測試集只有 40 題，每一題佔 2.5 pp
        source_quote: "TB2 的測試集只有 40 題，每一題就佔 2.5 pp"
    importance: 3
    status: normal

  - id: c10
    role: mechanism
    text: 失敗模式臂讓一次修不好的補丁還能被重新瞄準：tnxtee 的回信漏掉規定的結語與本名簽名，長出臂 P3；第 3 輪的修復加了執行器 Hook 補上簽名，但觸發條件只認單行草稿、模型實際產出多行回覆，題目照樣失敗；因為弱點仍以臂的形式留在池子裡，第 5 輪又被瞄準，把觸發條件擴大到多行回覆後過關
    source_quotes:
      - "失敗模式臂另一個好處是，一次修不好的補丁還有機會被重新瞄準。"
      - "回覆的信漏掉規定的結語與使用者本名簽名"
      - "這個失敗長出了 P3 這個臂"
      - "第 3 輪的第一次修復加了一個執行器 Hook，偵測這類回覆並自動補上結語與簽名，可是 Hook 的觸發條件只認「單行草稿」，模型實際產出的是多行回覆，Hook 根本沒觸發，題目照樣失敗。因為這個弱點仍然以臂的形式留在池子裡，第 5 輪它又被瞄準：第二次修復把觸發條件擴大到多行的正面回覆，並把內容覆寫成標準格式，題目過關。"
    anchor_type: 實驗結果
    figures:
    - file: figures/active-saddler/fig6-case-tnxtee.png
      article: active-saddler
      src: fig6-case-tnxtee.png
      caption: 圖 3｜tnxtee 案例：同一個失敗模式臂讓第一次失敗的修復能在後續輪次被重新瞄準並修正。（原始論文 Figure 6）
      sha256: 61daddcc05f7a169f9ab07f69d288b6c563b681a1265456f26ed202e31c7bfd1
    importance: 2
    status: normal

  - id: c11
    role: evidence
    text: 4bytkx 在 ActiveSaddler 下是另一種第二次修正：Agent 替 8 個被取消的活動全部建了替代活動，長出臂 P17；第 24 輪的修復在送出澄清訊息前加 Hook，但錯誤的替代活動早已註冊、介入太晚；第 25 輪把介入點移到行事曆活動的預先註冊階段，保留 3 個正確活動後過關
    source_quotes:
      - "Agent 卻幫 8 個被取消的活動全部建了替代活動"
      - "這個失敗長出 P17"
      - "第 24 輪的修復在送出澄清訊息前加了 Hook，但錯誤的替代活動早在建立行事曆時就註冊了，Hook 介入得太晚；第 25 輪把介入點移到行事曆活動的預先註冊階段，擋下無效的替代活動並保留 3 個正確的，題目過關。"
    anchor_type: 實驗結果
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 3
    status: normal

  - id: c12
    role: evaluation
    text: 對照單題臂版本弄丟 4bytkx 修復的故事，失敗模式臂把觀察到的外殼弱點明確表示成優化目標，修不成功的、或修好後又弄丟的，都還留在池子裡等著被重新瞄準
    source_quotes:
      - "失敗模式臂把「觀察到的外殼弱點」明確表示成優化目標，修不成功的或修好後又弄丟的，都還留在池子裡等著被重新瞄準。"
    anchor_type: 部落格考證
    numeric_kind: non_comparative
    numeric_reason: 名稱
    importance: 3
    status: normal

  - id: c13
    role: mechanism
    text: 臂由失敗模式抽取器從失敗紀錄裡長出來，而且強制分兩階段：把既有臂清單直接塞給 LLM，它容易產生錨定偏誤、把新問題硬塞進舊分類；第一階段先逐題盲抽候選症狀，禁止查看既有臂清單，每筆失敗寫成「抽象的症狀標籤」配「具體的根因證據」
    source_quotes:
      - "臂要從失敗紀錄裡長出來，靠的是失敗模式抽取器。"
      - "然後強制分兩個階段處理。"
      - "LLM 很容易產生錨定偏誤（anchoring bias）：一看到現成的分類表，就傾向把新問題硬塞進舊分類。"
      - "階段 1：盲抽候選症狀（symptom-extract）。逐題閱讀診斷與反思報告，替每一筆失敗獨立抽出一個候選症狀"
      - "這個階段禁止查看既有臂清單。每筆失敗以「抽象的候選症狀標籤」配上「具體的根因證據」成對寫進"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c14
    role: mechanism
    text: 第二階段在所有候選症狀盲抽完之後才對照既有臂，對每個候選三選一：Same（根因與行為都一致，連到既有臂）、Composition（好幾個既有原子臂的組合，同時標記多個臂）、New（全新失敗類型，註冊新臂）
    source_quotes:
      - "所有候選症狀都盲抽完之後，才呼叫 pattern list 對照既有臂，對每個候選做三選一判定：(a) Same，根因與行為都一致，連到既有的臂；(b) Composition，是好幾個既有原子臂的組合，同時標記多個 ID；(c) New，全新的失敗類型，呼叫 pattern register 註冊新臂。"
    anchor_type: 設計參數
    importance: 3
    status: normal

  - id: c15
    role: mechanism
    text: 盲抽時保留根因證據，讓表面症狀相似、根因不同的錯誤能被區分開來、不被過度合併；Prompt 也明文要求模式必須原子化（一個補丁應該能修好一個模式），同時不要過度切分
    source_quotes:
      - "盲抽時保留根因證據還有另一層用意：表面症狀相似、根因不同的錯誤，可以靠根因區分開來，不會被過度合併（over-merge）。Prompt 裡也明文要求模式必須原子化（一個補丁應該能修好一個模式），同時不要過度切分。"
    anchor_type: 設計參數
    importance: 3
    status: normal

  - id: c16
    role: mechanism
    text: 模式註冊表沒有整份序列化塞進 Prompt（會讓 context 爆掉、也分散注意力），而是包成一支 pattern CLI 讓 Agent 按需查詢（先看總表、需要時再深挖單一臂）；外層迴圈依 Session 類型替 CLI 安裝一份能力清單，清單以外的寫入指令一律拒絕執行
    source_quotes:
      - "ActiveSaddler 沒有把整份註冊表序列化塞進 Prompt，那樣既會讓 context 爆掉、也會分散注意力；它把註冊表包成一支專屬的 pattern CLI 讓 Agent 按需查詢，也就是漸進式揭露（Progressive Disclosure）的做法：先用輕量的總表掌握全局，需要時再針對單一臂深挖。"
      - "外層迴圈會依抽樣策略決定的 Session 類型，替 CLI 安裝一份能力清單（capability manifest），清單以外的指令一律拒絕執行。"
    anchor_type: 設計參數
    importance: 3
    status: normal

  - id: c17
    role: evaluation
    text: 先盲抽、再正規化可以搬到任何 LLM 歸類任務（自動 trace 摘要、客訴或錯誤工單歸類、知識庫入庫）：先禁止看舊表、獨立抽出抽象標籤加具體根因，再對照舊表做 Same、Composition、New 三選一，幾乎不增加開發成本，卻能讓分類邊界維持乾淨
    source_quotes:
      - "凡是自動 trace 摘要、客訴或錯誤工單歸類、知識庫入庫這類任務，只要把既有分類表直接放進 Prompt，LLM 就很容易偷懶把新問題硬塞進舊分類。把流程拆成兩步：先禁止看舊表，獨立抽出抽象標籤加具體根因；再對照舊表做 Same、Composition、New 三選一。幾乎不增加開發成本，卻能讓分類邊界維持乾淨。"
    anchor_type: 部落格判斷
    importance: 2
    status: normal

  - id: c18
    role: evaluation
    text: tnxtee 的修法是在執行器裡寫一個「偵測正面回覆並覆寫成標準格式」的 Hook；論文把它當成功的迭代修復，但 blog 認為這種為了對齊評測標準答案而寫的高度特化 Hook，在真實環境可能讓外殼變得僵化，呼應論文承認缺乏 specification gaming 偵測
    source_quotes:
      - "tnxtee 的修法，是在執行器裡寫一個「偵測正面回覆並覆寫成標準格式」的 Hook。論文把它當作成功的迭代修復；但從工程角度看，這種為了對齊評測標準答案而寫的高度特化 Hook，在真實環境可能讓外殼變得僵化。這是本文的觀點，不是論文的結論，但它正好呼應附錄 L 承認缺乏 specification gaming 偵測的那一點。"
    anchor_type: 部落格判斷
    importance: 3
    status: normal
```
