---
id: rule-eval-two-level-average-paired-tests
title: 規則式評測兩個防失真技巧：規則數量懸殊時先型別內平均、再跨型別平均；正反規則成對測試，再用調和平均合成
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
  - article: parsebench
    article_title: "PDF 解析排行榜能信嗎？拆解 ParseBench 的評分設計"
    url: https://datasciocean.com/paper-intro/parsebench/
    sections:
      - 內容正確性：兩層平均，不讓數量決定話語權
      - 格式：抓「有沒有意義的格式」，但公式有一個算反的地方
      - 可以帶走的三個技巧
    first_appearance: true
parent: null
related:
  - parsebench-semantic-correctness-dimensions
  - table-record-match-bag-of-records
  - pairwise-eval-swap-order-twice
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 規則式評測有兩個可以直接搬走的技巧：檢查項數量懸殊時，先按型別內部平均、再跨型別平均，數量就不再等於話語權；「該通過的」跟「不該誤判的」成對測試，再用調和平均合成，任一邊崩掉總分就跟著崩
    source_quotes:
      - "兩層平均，解決規則數量不均的問題。評分底層如果是一堆數量懸殊的檢查項（500 條漏字 vs 3 條幻覺），先按型別內部平均、再跨型別平均，數量就不再等於話語權。"
      - "「該通過的」跟「不該誤判的」要成對測試，像 `is_strikeout` 一定要配 `is_not_strikeout`。只測正向會獎勵「什麼都標」，只測反向會獎勵「什麼都不標」，成對加上調和平均，任一邊崩掉總分就會跟著崩"
    anchor_type: 部落格判斷
    qualifiers:
      - text: ParseBench 格式維度調和平均裡的權重參數 β = 0.5 方向是算錯的，要用成對加調和平均這招得自己重新驗算權重方向
        source_quote: "但要提醒一句，論文那個 \\( \\beta = 0.5 \\) 的方向是算錯的，真的要用這招得自己重新驗算。"
    importance: 1
    status: normal
  - id: c2
    role: context
    text: 兩個技巧都來自 ParseBench（評 PDF 解析品質的基準）：內容正確性維度檢查漏字、幻覺、片段該在或不該在、閱讀順序；格式維度只測帶有語意的格式，例如刪除線標示作廢內容、上下標對應腳註或化學式、粗體標示定義詞或關鍵數值，不測純裝飾
    source_quotes:
      - "規則分兩大類：文字正確性（漏字、幻覺、片段該在或不該在、數字出現頻率分佈）跟閱讀順序"
      - "這個維度只測帶有語意的格式，不測純裝飾：刪除線標示已作廢的內容（丟掉的話 agent 會把舊價當現價），上下標對應腳註或化學式（壓平的話 x² 會變成 x2），粗體標示定義詞或關鍵數值。"
    anchor_type: 設計參數
    importance: 2
    status: normal
  - id: c3
    role: mechanism
    text: 兩層平均要解決的問題：一份密集排版的文件可能有 500 條漏字規則、只有 3 條幻覺規則，全部丟進去平均，漏字會完全淹沒幻覺。做法是先在同一規則型別內平均（500 條漏字先壓成 1 個數），再跨型別等權平均
    source_quotes:
      - "一份密集排版的文件可能有 500 條漏字規則，但只有 3 條幻覺規則，全部丟進去平均的話，漏字會完全淹沒幻覺。做法是先在同一個規則型別內部平均（500 條漏字規則先壓成 1 個數），再跨型別平均（漏字的 1 個數跟幻覺的 1 個數等權平均），數量就不再等於話語權。"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 假設題設
    importance: 2
    status: normal
  - id: c4
    role: evaluation
    text: 兩層平均跟文件解析完全無關，任何規則式評測都能用
    source_quotes:
      - "這個技巧跟文件解析完全無關，任何規則式評測都能用。"
    anchor_type: 部落格判斷
    importance: 3
    status: normal
  - id: c5
    role: evidence
    text: 拆成子分數的價值：在一份聯邦公報範例上，Textract 的問題是內容重複，Haiku 4.5 是幻覺加欄位順序打亂，Extend 是跨欄橫向讀取；三種完全不同的病，只看一個總分看不出是哪一種
    source_quotes:
      - "Textract 的問題是內容重複，Haiku 4.5 是幻覺加欄位順序打亂，Extend 則是跨欄橫向讀取。三種完全不同的病，但如果只看一個總分，你看不出來是哪一種——這正是拆成子分數的價值所在。"
    anchor_type: 部落格考證
    numeric_kind: non_comparative
    numeric_reason: 名稱
    importance: 3
    status: normal
  - id: c6
    role: evaluation
    text: 內容正確性合成總分時，文字正確性權重 1.0、閱讀順序權重 0.5，論文說是因為文字正確性是更關鍵的失效模式，但這個比例沒有任何依據或敏感度分析
    source_quotes:
      - "最後合成總分時，文字正確性權重 1.0、閱讀順序權重 0.5——論文說是因為文字正確性是更關鍵的失效模式，但老實說這個比例沒有任何依據或敏感度分析。"
    anchor_type: 部落格判斷
    comparison_target: 文字正確性與閱讀順序在合成總分中的相對權重
    importance: 4
    status: normal
  - id: c7
    role: mechanism
    text: 閱讀順序規則指定 before 與 after 兩個文字片段，通過條件是 before 的第一次出現早於 after 的最後一次出現；不兩邊都取第一次，是因為有些片段會重複出現（例如標題也出現在目錄裡），這樣才不會因 parser 管不到的重複而誤判正文順序錯誤
    source_quotes:
      - "閱讀順序（每條規則指定兩個文字片段「before」跟「after」，通過條件是 before 的第一次出現要早於 after 的最後一次出現）。用「第一次」對「最後一次」而不是兩邊都取第一次，是因為某些片段會重複出現（例如標題也出現在目錄裡），這樣才不會因為 parser 管不到的重複而誤判正文順序錯誤。"
    anchor_type: 設計參數
    importance: 4
    status: normal
  - id: c8
    role: mechanism
    text: 格式維度每個類別都成對設計正反兩種規則：is_strikeout 抓「該標的沒標」，is_not_strikeout 抓「不該標的卻誤加」；只測正向會獎勵「什麼都標」，只測反向會獎勵「什麼都不標」，成對測試才公平
    source_quotes:
      - "每個類別都成對設計正反兩種規則，`is_strikeout` 抓「該標的沒標」，`is_not_strikeout` 抓「不該標的卻誤加」——只測正向會獎勵「什麼都標」，只測反向會獎勵「什麼都不標」，成對測試才公平。"
    anchor_type: 設計參數
    importance: 2
    status: normal
  - id: c9
    role: mechanism
    text: 格式子分數用加權調和平均，形式跟 F-score 一樣，只是把 precision／recall 換成正向規則與反向規則各自的平均通過率；用意是任一邊很低總分就被拉下來，例如正向 1.0、反向 0.0，算術平均還有 0.5，調和平均會趨近 0
    source_quotes:
      - "子分數用的是加權調和平均，形式跟 F-score 一樣，只是把 precision／recall 換成正向規則跟反向規則各自的平均通過率。用調和平均的用意是對的：任一邊很低，總分就會被拉下來，換成算術平均就不會有這個效果（正向 1.0、反向 0.0，算術平均還有 0.5，調和平均會趨近 0）。"
    anchor_type: 數學推導
    comparison_target: 同一組正反通過率下的算術平均與調和平均
    importance: 2
    status: normal
  - id: c10
    role: evaluation
    text: ParseBench 的格式公式方向算反了：論文說設 β = 0.5 是為了更重罰「誤加格式」，但代數字驗算，正向全對、反向差得 0.833，正向差、反向全對只得 0.556，實際上罰「漏標」比罰「誤加」重；原因是論文把正向通過率放在 β < 1 會加重的位置，想達成宣稱效果 β 應大於 1
    source_quotes:
      - "但仔細代數字驗算後會發現，這個公式本身算反了。論文說設定"
      - "是為了「更重罰誤加格式（false styling），而不是漏標格式」。實際代進去算：正向全對、反向差的情境算出來是 0.833 分，正向差、反向全對的情境卻只有 0.556 分——這代表公式實際上罰「漏標」比罰「誤加」重，跟論文宣稱的完全相反。"
      - "而論文把正向通過率放在那個位置，於是被加重的變成正向規則。想達成論文宣稱的效果"
      - "應該要大於 1 才對。"
    anchor_type: 部落格考證
    comparison_target: 「正向全對、反向差」與「正向差、反向全對」兩個情境的格式分數
    qualifiers:
      - text: 這是論文公式跟文字描述不一致，可能是公式寫錯也可能是說明寫錯，論文沒給數值示範可以判斷
        source_quote: "這是論文本身公式跟文字描述不一致的地方，可能是公式寫錯，也可能是說明寫錯，論文沒給任何數值示範可以判斷。"
    importance: 3
    status: normal
  - id: c11
    role: evaluation
    text: 格式評分把輸出格式跟語意理解混在一起：有個模型文字都抓對，但輸出 HTML 標籤（`<h3>`、`<strong>`）而不是規則期待的 Markdown `**text**`，styling 分數直接歸零；能正確辨識出 `<strong>` 的模型很難說它不理解語意格式，這也部分解釋了主表裡那些接近 0 的分數
    source_quotes:
      - "有個模型把文字都抓對了，但輸出的是 HTML 標籤（`<h3>`、`<strong>`）而不是 Markdown 語法，規則期待的是 `**text**`，於是整個 styling 分數直接歸零。一個能正確辨識出 `<strong>` 的模型，你很難說它「不理解語意格式」——它只是輸出格式不符合規則預期而已，這也部分解釋了主表裡那些接近 0 的分數到底是怎麼來的。"
    anchor_type: 部落格判斷
    numeric_kind: non_comparative
    numeric_reason: 示範題
    importance: 3
    status: normal
  - id: c12
    role: evaluation
    text: 格式維度跟內容正確性共用同一批文件，其中重排版（text_formatting）類別只有 10 份文件，用 10 份文件去評「重度排版」能力，樣本明顯偏薄
    source_quotes:
      - "類別分佈很不平均——重排版（text_formatting）只有 10 份文件，而這批文件同時也拿去評格式維度，用 10 份文件去評「重度排版」能力，樣本明顯偏薄。"
    anchor_type: 部落格判斷
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 5
    status: normal
  - id: c13
    role: evaluation
    text: 數字級檢查 bag_of_digit_percent 統計輸出裡每個數字出現幾次、跟正確答案的分佈比，用來抓 OCR 把 6 看成 8 這類誤認；它不看位置，所以「Revenue 2.0M USD, Cost 0.2M USD」被輸出成「Revenue 0.2M USD, Cost 2.0M USD」會直接放過，而論文開頭正是拿「2.0% 被讀成 0.2%」當核心動機案例
    source_quotes:
      - "`bag_of_digit_percent` 這條規則專門抓數字誤認（例如 OCR 把 6 看成 8），做法是統計輸出裡每個數字出現幾次，跟正確答案的分佈比。"
      - "但這裡有個論文沒提到的更大的洞：這個規則本來就不看位置，所以「Revenue 2.0M USD, Cost 0.2M USD」被輸出成「Revenue 0.2M USD, Cost 2.0M USD」，數字分佈完全一樣，會直接放過。說來諷刺，論文開頭正是拿「2.0% 被讀成 0.2%」當核心動機案例"
    anchor_type: 部落格推論
    comparison_target: 正確值（2.0）與位置互換或誤讀後的值（0.2）
    importance: 4
    status: normal
```
