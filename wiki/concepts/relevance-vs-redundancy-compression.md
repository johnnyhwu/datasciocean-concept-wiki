---
id: relevance-vs-redundancy-compression
title: 精簡一份文件前先問：有沒有明確的當下查詢？有就按相關性刪，沒有就只能合併重複
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
  - article: skillzip
    article_title: "AI Agent 的技能檔案越演化越肥？拆解 SkillZip 不跑任務也能瘦身的做法"
    url: https://datasciocean.com/paper-intro/skillzip/
    sections:
      - 前言
      - 兩種「長」不是同一種問題
      - 為什麼不能直接套現成的 prompt compression 工具
      - Relevance-based vs Redundancy-based 壓縮
    first_appearance: true
parent: null
related:
  - skillzip-typed-contract-coverage-constraint
  - skillzip-results-compression-vs-fidelity
  - skillzip-zip-on-write-prevent-redundancy
  - discard-history-relevance-at-the-time
  - context-chunk-keep-offload-compress-delete
  - evoontology-query-over-prompt-stuffing
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 判斷一份文件該怎麼壓縮或精簡，先問有沒有一個明確、當下的使用情境可以拿來當篩選依據：有的話用 relevance（相關性）思路，刪掉跟當下無關的；沒有、要對所有未來情境都成立的話，只能用 redundancy（重複性）思路，合併講同一件事的內容
    source_quotes:
      - "這個區分可以用來判斷任何「要不要壓縮或精簡一份文件」的情境該用哪種思路：有沒有一個明確、當下的使用情境可以拿來當篩選依據？有的話用 relevance 思路；沒有的話，也就是要對所有未來情境都成立的情況，只能用 redundancy 思路。"
    anchor_type: 部落格判斷
    importance: 1
    status: normal

  - id: c2
    role: context
    text: prompt compression 工具（例如 LLMLingua）的典型情境是一篇長文件加一個具體問題，依「這段文字跟當下這個查詢的相關性」決定留不留，例如問第二型糖尿病怎麼治療時，保留治療段落、刪掉病因與流行病學段落；這樣做合理，因為有一個明確的「當下問題」可以當篩選依據
    source_quotes:
      - "prompt compression 靠的是「這段文字跟當下這個查詢的相關性」去篩選要不要留"
      - "Prompt compression 的典型情境（例如 LLMLingua）是一篇長文件加一個具體問題"
      - "-> 治療相關段落：保留"
      - "-> 病因、流行病學段落：低相關 -> 刪掉"
      - "這樣做合理，因為有一個明確的「當下問題」可以拿來當篩選依據。"
    anchor_type: 背景說明
    importance: 2
    status: normal

  - id: c3
    role: mechanism
    text: skill 不是配合一個已知問題而寫的，而是配合「未來任何一個屬於這個任務類別的問題」而寫；skill 被載入的當下完全不知道等一下會被問什麼；既然沒有「當下的查詢」可當篩選依據，prompt compression 那套邏輯就用不上
    source_quotes:
      - "Skill 的情境不一樣：skill 不是配合一個已知問題而寫的，是配合「未來任何一個屬於這個任務類別的問題」而寫的。skill 載入的當下，完全不知道等一下會被問什麼。"
      - "既然沒有一個「當下的查詢」可以拿來當篩選依據，prompt compression 那套邏輯在 skill 這個情境下根本用不上。"
    anchor_type: 部落格推論
    importance: 2
    status: normal

  - id: c4
    role: anchor
    text: 論文原文的說法是：可重用的 skill 必須保留那些壓縮當下沒有任何查詢觸發到的要求
    source_quotes:
      - "Skills should be reusable for all queries of certain tasks... a reusable skill must retain requirements that no compression-time query activates."
    anchor_type: 原作者解讀
    importance: 3
    status: normal

  - id: c5
    role: anchor
    text: 套錯邏輯的後果：如果跟當下查詢相關性低就刪，今天問代數題時把跟階乘有關的規則判成低相關刪掉，明天問到階乘題目時，這條必要的規則已經不在了
    source_quotes:
      - "如果套用 prompt compression 的邏輯，跟當下查詢相關性低就刪，今天問代數題時把「跟階乘有關的規則」判斷成低相關刪掉，明天問到階乘題目時，這條規則就是必要的，卻已經被錯誤刪掉了。"
    anchor_type: 部落格舉例
    importance: 2
    status: normal

  - id: c6
    role: mechanism
    text: 論文區分兩種讓 skill 變長的情況。第一種是一般公開、社群寫的教學型 skill，混雜背景說明、多餘範例與跟執行無關的參考資料，判斷依據是 relevance（這裡指跟任務執行相不相關）；第二種是多輪自我演化出來的 skill，每一條新增內容都是被 rollout 回饋驗證過才被接受的，判斷依據是 redundancy
    source_quotes:
      - "論文特別區分了兩種會讓 skill 檔案變長的情況"
      - "第一種情境是一般公開、社群寫的教學型 skill。這種 skill 通常混雜了背景說明、多餘的範例，跟真正執行無關的參考資料"
      - "這種冗餘的判斷依據是 relevance，跟執行相不相關。"
      - "第二種情境是多輪自我演化出來的 skill，情況完全不同。這種 skill 的每一條新增內容，都是被 rollout 回饋驗證過才被接受的"
      - "這種冗餘的判斷依據是 redundancy，有沒有重複，而不是 relevance。"
    anchor_type: 原作者解讀
    importance: 2
    status: normal

  - id: c7
    role: anchor
    text: 教學型 skill 裡「什麼是 API」「為什麼選這個服務」跟怎麼執行任務完全無關，刪掉後 agent 照樣能查天氣，不會漏掉任何執行所需的規則
    source_quotes:
      - "「什麼是 API」「為什麼選這個服務」跟「怎麼執行這個任務」完全無關，刪掉它們，agent 照樣能查天氣，不會漏掉任何執行所需的規則。"
    anchor_type: 部落格舉例
    importance: 3
    status: normal

  - id: c8
    role: anchor
    text: 演化型 skill 裡「城市名要 URL encode」在第 3 輪與第 12 輪各講了一次，兩段都跟執行高度相關，不能靠相關性決定刪誰；能判斷的是「這兩段其實在講同一件事，可以合併」
    source_quotes:
      - "「城市名要 URL encode」跟「空 JSON 要視為失敗」，每一條單獨看都是真的、必要的、跟執行高度相關，不是可以砍掉的離題內容。但同一件事在第 3 輪跟第 12 輪各講了一次。這裡不能靠「這段跟執行有沒有關係」來判斷要刪誰，因為兩段都相關；能判斷的是「這兩段其實在講同一件事，可以合併」。"
    anchor_type: 部落格舉例
    importance: 2
    status: normal

  - id: c9
    role: evaluation
    text: 論文拿來比較的 SkillReducer（用 delta debugging 加任務驗證去蕪存菁）處理的正是第一種情境，SkillZip 瞄準第二種；看兩者的實驗數字時要記得它們原本瞄準的就不是同一種冗餘
    source_quotes:
      - "論文拿來比較的 baseline「SkillReducer」，設計來處理的正是第一種情境：用 delta debugging 去蕪存菁，搭配任務驗證。SkillZip 瞄準的則是第二種情境。這個差異在後面看實驗數字時要一直記著：兩者原本瞄準的就不是同一種冗餘。"
    anchor_type: 部落格判斷
    importance: 3
    status: normal

  - id: c10
    role: evaluation
    text: 「有沒有當下查詢」這個對比是比 SkillZip 這篇論文本身更通用的判斷框架
    source_quotes:
      - "因為它是個比這篇論文本身更通用的判斷框架。"
    anchor_type: 部落格判斷
    importance: 3
    status: normal
```

## 名詞補充（通用知識，非 blog 內容）

- prompt compression：把要餵給模型的長 prompt 刪減變短、同時盡量保留回答所需資訊的一類技術。
- rollout：讓 agent 實際把任務跑一次的完整執行過程。
- delta debugging：反覆刪掉一部分輸入、檢查結果是否仍然成立，藉此找出真正必要部分的經典除錯方法。
