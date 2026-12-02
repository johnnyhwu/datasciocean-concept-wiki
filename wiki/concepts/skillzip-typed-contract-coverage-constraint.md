---
id: skillzip-typed-contract-coverage-constraint
title: 不跑任務也能安全瘦身：SkillZip 用「不能弄丟任何規則」的硬約束壓縮 skill
type_hint: 方法
context_type: bound_to_source
sources:
  - article: skillzip
    article_title: "AI Agent 的技能檔案越演化越肥？拆解 SkillZip 不跑任務也能瘦身的做法"
    url: https://datasciocean.com/paper-intro/skillzip/
    sections:
      - 前言
      - 現象：只增不減的筆記本
      - 核心方法：把 Skill 看成一份「打了型別的合約」
      - 六個型別，一份合約
      - 形式化目標：用 MDL（Minimum Description Length，最小描述長度原理——用最短的方式描述東西）寫成一條算式
      - 抓不準的內容：locked residual
      - 四個決策：同一條骨架的四種展開
      - 兩道關卡：六型別怎麼跟四決策接起來
      - 步驟2：還原打了型別的合約
      - 步驟3：提名候選
      - 步驟4：選出最短的涵蓋解釋
      - 步驟5：渲染與結構稽核
      - 這篇論文真正的貢獻是什麼
      - MDL（最小描述長度原理）
      - 「理解」與「決策」分離的架構設計原則
      - 結論
    first_appearance: true
parent: null
related:
  - skillzip-results-compression-vs-fidelity
  - skillzip-zip-on-write-prevent-redundancy
  - relevance-vs-redundancy-compression
  - judgment-skill-hard-rules-tool-code
  - policy-split-derive-questions-rules
  - llm-patch-validation-format-not-semantics
  - skillopt-overview
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: SkillZip 先把 skill 文字解析成一份「打了型別的合約」，再用「定義一次、到處引用」的邏輯把重複的部分收斂掉，同時用一條硬性規則保證原本每一條規則的意思壓縮完都還找得到；整個瘦身過程不跑任何一次任務去驗證，論文稱這個特性為 evaluation-free
    source_quotes:
      - "瘦身過程完全不用跑任何一次任務去驗證「壓縮完好不好用」，論文自己稱這個特性為 evaluation-free。做法是先把 skill 文字解析成一份「打了型別的合約」，再用「定義一次、到處引用」的邏輯把重複的部分收斂掉，同時用一條硬性規則保證原本每一條規則的意思壓縮完都還找得到。"
    anchor_type: 設計參數
    qualifiers:
      - text: 保真度保證只保得住解析步驟有抓到的東西；解析步驟本身漏抓的內容，後面沒有任何補救機制
        source_quote: "保真度保證只保得住解析步驟有抓到的東西，解析步驟本身漏抓什麼，後面完全沒有補救機制"
    figures:
      - file: figures/skillzip/figure3.png
        article: skillzip
        src: figure3.png
        caption: 圖2 — SkillZip 的兩種運作模式：一次性壓縮（One-Shot）與持續壓縮（Zip-on-Write）。（來源：原始論文 Figure 3。）
        sha256: 747e3d93315f88121b79d6c7fbdcf40b957de1dcd020758cb6901a0cb46bfe29
    importance: 1
    status: normal

  - id: c2
    role: context
    text: 要解決的問題：自我演化（self-evolving）的 agent 每次更新 skill 檔案都是「加」，沒有人回頭做「減」，skill 被當成一本只增不減的筆記本；新增的文字量遠遠超過新增的「真正新知識」量
    source_quotes:
      - "問題是每一次更新都是「加」，沒有人回頭做「減」，結果 skill 檔案被當成一本只增不減的筆記本在維護，而不是一份被整理過的程式。"
      - "新增的文字量，遠遠超過新增的「真正新知識」量。"
    anchor_type: 原作者解讀
    importance: 2
    status: normal

  - id: c3
    role: context
    text: 一份 skill 不是一段平坦的文字，而是一份合約，被拆成六種型別：介面、流程、工具協定、規則、輸出、佐證；不同的句子管完全不同的東西，這直接決定了改動它們的安全規則不一樣
    source_quotes:
      - "SkillZip 的基本主張是：一份 skill 不是一段平坦的文字，而是一份合約（contract）。合約裡不同的句子管的是完全不同的東西，這件事直接決定了「改動它們的安全規則」不一樣。"
      - "先把 skill 拆解成一份打了型別的合約（介面、流程、工具協定、規則、輸出、佐證六種型別）"
    anchor_type: 設計參數
    figures:
      - file: figures/skillzip/figure2.png
        article: skillzip
        src: figure2.png
        caption: 圖3 — 一份 skill 被拆解成六種型別的合約元件，各自管不同的執行面向。（來源：原始論文 Figure 2。）
        sha256: 42c731ab9cf5378d2de5cd7d24cbf8d6a150fd5257d84d4e432137928625f6e4
    importance: 2
    status: normal

  - id: c4
    role: mechanism
    text: 型別拆解是判斷「兩句話能不能合併」的安全依據：同一個工具但要求參數不同的兩句話不能合併，否則會漏掉其中一個要求；每個分支都有的規則可以搬到共同的父層；只掛在某一個分支上的規則不能搬，搬到父層會讓範圍變大，變成一條錯誤的規則
    source_quotes:
      - "這個拆解不是為了歸檔好看，而是決定「兩句話能不能合併」的安全依據。論文原文舉了三個例子：同一個工具、但要求參數不同的兩句話不能合併，因為要求的參數不同，硬合併會漏掉其中一個要求；每個分支都有的規則，可以搬到共同的父層（這就是後面會講的 scope lifting）；只掛在某一個分支上的規則不能搬，搬到父層會讓範圍變大，變成一條錯誤的規則。"
    anchor_type: 設計參數
    importance: 3
    status: normal

  - id: c5
    role: mechanism
    text: 目標式借用 MDL（最小描述長度原理，奧卡姆剃刀的數學形式化）：壓縮後的 skill 由一個可重用合約元素的庫，加上一個存放獨特、例外或不確定內容的殘差組成；目標是在「不能弄丟任何規則」的前提下，找出總長度最短的表示方式
    source_quotes:
      - "（reusable contract elements，可重用的合約元素）加上一個殘差"
      - "（unique, exceptional, or uncertain content，獨特、例外或不確定的內容）來表示壓縮後的 skill。"
      - "翻成白話：在「不能弄丟任何規則」的前提下，找出總長度最短的表示方式。"
      - "是「奧卡姆剃刀」（越簡單的解釋越好）的數學形式化版本"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c6
    role: mechanism
    text: 「不能弄丟任何規則」是硬性約束，不是可以打折扣的加權項：即使某個合併方案能省下大量 token，只要它讓任何一個原本抽出的必要單元變得沒被涵蓋，這個方案就直接不合法
    source_quotes:
      - "這是硬性約束（hard constraint），不是可以打折扣的加權項。即使某個合併方案能省下大量 token，只要它會導致任何一個原本抽出的必要單元變得沒被涵蓋，這個方案就直接不合法。"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c7
    role: mechanism
    text: 長度計算除了 token 數，還加上定義新規則、引用已定義規則、表達適用範圍各自的成本，用意是防止演算法耍小聰明：如果「定義加引用」比「直接重複寫兩次」還貴，就不合併，原地保留
    source_quotes:
      - "這四項加總的用意是防止演算法耍小聰明：如果「定義加引用」的成本比「直接重複寫兩次」還貴，那乾脆不要合併，原地保留反而比較省。"
    anchor_type: 設計參數
    importance: 3
    status: normal

  - id: c8
    role: mechanism
    text: 同一個目標式展開成四個決策：同義敘述合併、規則搬到共同父層（scope lifting）、重複流程共用（workflow reuse）、通則加例外；共同邏輯是省下的（不合併時各自要付的代價）大於多付的（定義、引用與殘差成本），才值得合併
    source_quotes:
      - "每一條的共同邏輯都是：省下的（不合併時要各自付的代價）大於多付的（定義成本加引用成本加殘差成本），才值得合併。"
      - "決策1：同義敘述合併"
      - "決策2：規則搬到共同父層，Scope lifting"
      - "決策3：重複流程共用，Workflow reuse"
      - "決策4：通則加例外，Guarded variants"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c9
    role: qualifier
    text: scope lifting 只有在「每個相關的子路徑都真的需要這條規則」且「所有局部衝突都被編碼成 exception」時才能搬；如果某個分支其實不需要這條規則，硬搬上去會讓規則錯誤地套用到那個分支，即使數學上划算也不能做
    source_quotes:
      - "安全前提是論文原文明講的：只有「每個相關的子路徑都真的需要這條規則」且「所有局部衝突都被編碼成 exception」時才能搬。如果某個分支其實不需要這條規則，硬搬上去會變成這條規則錯誤地套用到那個分支，即使數學上划算，也不能做。"
    anchor_type: 設計參數
    importance: 3
    status: normal

  - id: c10
    role: mechanism
    text: 六型別決定「這兩個東西夠不夠格被拿來比較」，四個決策才是「比較完之後划不划算」的數學測試；兩者是先後兩道關卡，不是平行的兩套分類
    source_quotes:
      - "六型別決定「這兩個東西夠不夠格被拿來比較」，四個決策才是「比較完之後，划不划算」的數學測試。兩者是先後兩道關卡，不是平行的兩套分類"
    anchor_type: 部落格考證
    importance: 3
    status: normal

  - id: c11
    role: mechanism
    text: 型別或範圍判斷不準的原文不會被硬塞進某一類，而是整段原封不動放進殘差並鎖住（locked residual）：不跟其他內容合併、不被優化、不被刪除，直接出現在最終輸出；這是「保守失敗」的設計，寧可保留一段看不太懂的原文，也不冒險塞錯型別
    source_quotes:
      - "如果某段原文的型別或範圍判斷不準，系統不會勉強把它塞進六型別的某一類，而是整段原封不動放進 `residual`，並標記 `locked=true`"
      - "被鎖住的內容不會被拿去跟其他東西合併、不會被優化、也不會被刪除，會直接原封不動出現在最終輸出裡。這是整個系統「保守失敗」設計哲學的具體實作：寧可保留一段看不太懂的原文，也不要冒險把它硬塞進某個型別，結果塞錯導致資訊遺失或誤判。"
    anchor_type: 設計參數
    importance: 3
    status: normal

  - id: c12
    role: mechanism
    text: 理解與決策分離：語意判斷（該分去哪一類、兩條規則是什麼關係）交給 LLM 抽取器與 relation checker（NLI-like 的分類器）；數學判斷（划不划算、選哪個）交給確定性程式碼。抽取器被刻意要求不做壓縮判斷，好處是抽取品質可以拿人工標註獨立檢驗，而抽取單元一旦固定，優化就是同樣輸入一定得到同樣輸出
    source_quotes:
      - "語意判斷（該分去哪一類）交給 LLM，也就是步驟2的抽取器跟 relation checker；數學判斷（划不划算、選哪個）交給確定性程式碼"
      - "然後用一個 frozen 的 relation checker（NLI-like 的分類器）細判斷關係"
      - "抽取器（步驟2）被刻意要求不做壓縮判斷。這麼做有兩個好處：合約抽取的品質可以獨立被檢驗，拿人工標註去對答案；優化步驟一旦抽取單元固定，就是純數學運算，同樣輸入一定得到同樣輸出，不受 LLM 隨機性影響。"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c13
    role: mechanism
    text: 每選定一個合併候選，立刻重新檢查原本每一條規則的意思在目前的庫裡還找不找得到，找不到就撤銷這個候選；最後用固定樣板（不是 LLM）把合約轉回 skill 文字
    source_quotes:
      - "每選定一個候選，立刻重新檢查 coverage，也就是原本每一條規則的意思，在目前選定的 \\( K \\) 裡還找得到嗎？找不到就撤銷這個候選。"
      - "Render 這一步用固定樣板（不是 LLM）把最終決定的合約"
    anchor_type: 設計參數
    importance: 3
    status: normal

  - id: c14
    role: mechanism
    text: 可選的結構稽核：讓一個看不到原始 skill、也看不到選定合約的盲測 parser，只讀渲染完的最終文字重新解析一次，拿結果跟原合約做 diff；缺了 trigger、guard、workflow edge、tool argument、polarity 或 output field，就從原文補回能涵蓋缺失項的最短片段，並鎖住不准後續刪除
    source_quotes:
      - "找一個「盲測」的 audit parser，完全不給它看原始 skill、也不給它看選定的合約"
      - "只給它看 render 完的最終文字，請它獨立重新解析一次"
      - "缺了某個 trigger、guard、workflow edge、tool argument、polarity 或 output field，代表這些資訊在 render 或抽取過程中被遺失了，就從原文 restore 能涵蓋這個缺失項目的最短片段，補回最終文字，並鎖住不准後續刪除。"
    anchor_type: 設計參數
    importance: 3
    status: normal

  - id: c15
    role: evaluation
    text: 用硬性覆蓋約束取代任務驗證來保證保真度，是這篇論文唯一真正新的理論貢獻：稀有規則能不能被保留，不取決於它在壓縮時的任務分佈裡出現得多頻繁，而取決於它有沒有被解析步驟抓到；反過來說，解析步驟漏抓的內容，後面完全沒有補救機制
    source_quotes:
      - "用硬性覆蓋約束取代任務驗證來保證保真度，這是整篇論文唯一真正新的理論貢獻"
      - "稀有規則的保留不取決於它在壓縮時的任務分佈裡出現頻率多高，而是取決於它有沒有被解析步驟抓到。"
      - "保真度保證只保得住解析步驟有抓到的東西，解析步驟本身漏抓什麼，後面完全沒有補救機制"
    anchor_type: 部落格判斷
    importance: 2
    status: normal

  - id: c16
    role: evaluation
    text: 「通則加例外」這個決策，論文完全沒有給出怎麼從多個版本抽出共同核心的演算法或 prompt；如果幾個分支的規則有隱藏的細微差異沒被抓到、被錯誤合併成同一個通則，某個分支原本的限制會被覆蓋掉，而覆蓋約束抓不到這種錯誤，因為從庫的角度看規則「有被涵蓋」
    source_quotes:
      - "怎麼從多個版本裡抽出這個共同核心 \\( c \\)，論文完全沒有給出具體演算法或 prompt"
      - "如果三個分支的規則其實有隱藏的細微差異，但抽共同核心這一步沒抓到、被錯誤合併成同一個 \\( c \\)，會發生「某個分支原本該有的限制被通則覆蓋掉」的情況。這種錯誤不會被覆蓋約束抓到（因為從 \\( K \\) 的角度看，規則「有被涵蓋」），但實際行為已經跟原本不一樣了。"
    anchor_type: 部落格推論
    importance: 3
    status: normal

  - id: c17
    role: evaluation
    text: 這篇論文的工程價值高於研究價值：底層技巧（重複片段偵測、把共同規則搬到上層、用分類器判斷兩句話的邏輯關係、動態規劃、集合裝箱、分群演算法）全是電腦科學的經典技術，沒有一項是原創；真正的貢獻是把它們組裝成能落地的系統
    source_quotes:
      - "先講結論：這篇論文的工程價值高於研究價值。裡面用到的每一項底層技巧（重複片段偵測、把共同規則搬到上層、拿分類器判斷兩句話的邏輯關係、動態規劃、集合裝箱、分群演算法）全部是電腦科學裡的經典技術，沒有一項是原創。真正的貢獻在於把這些技巧組裝成一個能落地的系統"
    anchor_type: 部落格判斷
    importance: 2
    status: normal
```

## 名詞補充（通用知識，非 blog 內容）

- NLI（Natural Language Inference，自然語言推論）：給兩句話，判斷它們是蘊含、矛盾還是無關的經典 NLP 任務。
