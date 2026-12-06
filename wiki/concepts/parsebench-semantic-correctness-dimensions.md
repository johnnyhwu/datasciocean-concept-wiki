---
id: parsebench-semantic-correctness-dimensions
title: PDF 解析的讀者從人換成 agent，評分就得從「文字像不像」改成「意思對不對」；ParseBench 把它拆成五個可執行的維度
type_hint: 方法
context_type: bound_to_source
sources:
  - article: parsebench
    article_title: "PDF 解析排行榜能信嗎？拆解 ParseBench 的評分設計"
    url: https://datasciocean.com/paper-intro/parsebench/
    sections:
      - 前言
      - PDF 解析的讀者換人了，舊指標為什麼失靈
      - ParseBench 的五個維度，以及一個要先說在前面的細節
      - 圖表怎麼評：只抽查資料點的 ChartDataPointMatch
      - 視覺定位：三段全過才算數，以及為什麼用 IoA 不用 IoU
      - 計分方式與 IoA
      - 懸崖效應，以及為什麼刻意用二元判定
      - 可以帶走的三個技巧
      - 結論
    first_appearance: true
parent: null
related:
  - table-record-match-bag-of-records
  - rule-eval-two-level-average-paired-tests
  - parsebench-leaderboard-discount
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 當下游消費者從「人」變成「agent」，評分標準就得從「看起來像不像」改成「意思對不對」；這句話本身不新鮮，ParseBench 真正的貢獻是把它落地成五組可執行的指標
    source_quotes:
      - "當下游消費者從「人」變成「agent」，評分標準就得從「看起來像不像」改成「意思對不對」。這句話本身不新鮮，但論文把它具體化成可執行的指標，這是它真正的貢獻。"
      - "這篇論文把「評分標準要從像不像換成對不對」這句話，落地成五組可執行的指標，這是它真正站得住腳的貢獻。"
    anchor_type: 部落格判斷
    qualifiers:
      - text: 五個維度各用一套不同的評分機制、沒有共同的數學基礎，裡面拍板的常數都沒給依據或敏感度分析，要用得自己重新校準
        source_quote: "五個維度各用一套完全不同的評分機制，彼此沒有共同的數學基礎，每一套裡都塞了拍板決定的常數"
    importance: 1
    status: normal
  - id: c2
    role: context
    text: "ParseBench（《ParseBench: A Document Parsing Benchmark for AI Agents》）不是新的解析模型或解析方法，而是一套新的評分方式，用來衡量「PDF 轉結構化內容」做得好不好；作者來自 LlamaIndex／LlamaParse 團隊，論文也拿自家的 LlamaParse 打了第一名"
    source_quotes:
      - "它不是新的解析模型，甚至也不是新的解析方法——它提出的是新的評分方式，用來衡量「PDF 轉結構化內容」這件事做得好不好。作者來自 LlamaIndex／LlamaParse 團隊，論文裡也拿自家的 LlamaParse 打了個第一名"
    anchor_type: 設計參數
    importance: 2
    status: normal
  - id: c3
    role: context
    text: 論文的核心觀察是文件解析的服務對象變了：以前的標準是「好到能讓人讀懂」，現在要「可靠到能讓 agent 直接拿去做事」；論文把「意思要對」這個要求叫做 semantic correctness（語意正確性），後面所有維度都圍繞它設計
    source_quotes:
      - "論文的核心觀察很直白：文件解析的服務對象變了。以前的標準是「好到能讓人讀懂」，現在要的是「可靠到能讓 agent 直接拿去做事」。"
      - "論文把「意思要對」這個要求取了個名字，叫 semantic correctness（語意正確性）——這是全篇最重要的一個概念，後面所有維度的設計都是圍繞它展開的。"
    anchor_type: 原作者解讀
    importance: 2
    status: normal
  - id: c4
    role: evidence
    text: 論文舉了四個失效例子：表頭錯位讓 agent 核保理賠時抓到錯的數字；圖表被壓成純文字，agent 沒有數字可算；刪除線被丟掉，agent 把作廢的舊報價當現價；上標被壓平，腳註編號被當成數量。這四種錯誤文字相似度指標完全看不出來，字幾乎都對，意思卻全錯
    source_quotes:
      - "表頭錯位，agent 核保理賠時抓到錯的數字。"
      - "圖表被壓成一段純文字，agent 手上沒有數字可以計算。"
      - "刪除線被解析工具丟掉，agent 把已經作廢的舊報價當成現在的價格。"
      - "上標被壓平成一般文字，腳註編號「1」被 agent 當成數量「1」。"
      - "這四個例子有一個共同點：文字相似度指標完全看不出問題。字幾乎都對，意思卻全錯了。"
    anchor_type: 原作者解讀
    importance: 2
    status: normal
  - id: c5
    role: evidence
    text: 論文批評既有基準兩點：文件分佈不對，大多是學術論文或乾淨截圖，不是真正驅動企業自動化的文件；指標也不對，比的是表面文字相似度，抓不到結構性的失效
    source_quotes:
      - "論文對既有基準的批評有兩點：文件分佈不對（大多是學術論文或乾淨截圖，不是真正驅動企業自動化的文件），指標也不對（比表面文字相似度，抓不到結構性的失效）。"
    anchor_type: 原作者解讀
    importance: 3
    status: normal
  - id: c6
    role: evidence
    text: 論文既有基準比較表的註腳顯示：OmniDocBench 只有 6% 是企業文件、62% 是中文；olmOCR-Bench 有 42% 是 arXiv 數學論文；DocLayNet 只做 bounding box 偵測、不做內容抽取。用這些基準衡量「能不能餵給企業 agent 用」本來就文不對題
    source_quotes:
      - "這張表的註腳其實比表格本身更有殺傷力：OmniDocBench 只有 6% 是企業文件，62% 是中文；olmOCR-Bench 有 42% 是 arXiv 數學論文；DocLayNet 只做 bounding box 偵測，根本不做內容抽取。換句話說，用這些基準去衡量「能不能餵給企業 agent 用」，本來就文不對題。"
    anchor_type: 部落格考證
    comparison_target: 各基準自身的全部文件（組成比例）
    importance: 4
    status: normal
  - id: c7
    role: mechanism
    text: ParseBench 把語意正確性拆成五個維度，各對應一種會弄壞 production agent workflow 的失效模式：表格（合併儲存格、階層表頭、跨頁接續）、圖表（還原成精確數值點，不是文字描述）、內容正確性（漏字、幻覺、閱讀順序）、格式（刪除線、上下標、粗體、超連結）、視覺定位（每個抽出的元素能不能追回頁面上的原始位置，動機是稽核）
    source_quotes:
      - "ParseBench 把「語意正確性」拆成五個維度，每個對應一種真的會弄壞 production agent workflow 的失效模式："
      - "表格：合併儲存格、階層表頭、跨頁接續。"
      - "圖表：把圖表還原成精確數值點，不是文字描述。"
      - "內容正確性：漏字、幻覺、閱讀順序。"
      - "格式：刪除線、上下標、粗體、超連結。"
      - "視覺定位：每個抽出的元素能不能追回頁面上的原始位置，這一項的動機是稽核。"
    anchor_type: 設計參數
    figures:
      - file: figures/parsebench/figure1.png
        article: parsebench
        src: figure1.png
        caption: 圖 1 — ParseBench 的五個評測維度總覽，涵蓋約兩千頁人工驗證過的企業文件。（來源：原始論文）
        sha256: 73f2462af4e92435402ad57cd69648032c13a39425778adedec7c915caceae5d
    importance: 2
    status: normal
  - id: c8
    role: evaluation
    text: 規模號稱 2,078 頁、1,180 份文件、169,011 條規則，但內容正確性跟格式兩個維度共用同一批 507 份文件，「五個維度」實際只對應四份資料集；規則有 87% 集中在文字那份資料集，主要是文字比對規則自動展開出來的量，不是 16.9 萬個獨立設計的考點
    source_quotes:
      - "規模上總共有 2,078 頁、1,180 份文件、169,011 條規則。"
      - "內容正確性跟格式這兩個維度共用同一批 507 份文件，只是套不同的規則集，所以「五個維度」實際上只對應四份資料集；而且這 16.9 萬條規則裡有 87% 集中在文字那份資料集，「169K test rules」聽起來很驚人，但主要是文字比對規則自動展開出來的量，不是 169K 個獨立設計出來的考點。"
    anchor_type: 部落格考證
    comparison_target: ParseBench 全部 169,011 條規則
    importance: 3
    status: normal
  - id: c9
    role: mechanism
    text: 圖表維度不標整張正確答案表格（論文認為成本高又脆弱，讀圖本身帶主觀性），改成抽查：每張圖最多標 10 個資料點，每點含要一起出現的標籤、期望數值與容差，指標就是成功驗證的資料點比例；有標數字的圖用完全比對，要目測的用相對容差，預設 1%，但實務上容差是人工在標註時逐點決定的
    source_quotes:
      - "圖表的評分邏輯完全不同，論文的理由是：幫每張圖標出完整的正確答案表格「成本高又脆弱」，畢竟讀圖表本身就帶主觀性"
      - "所以它改成抽查：每張圖標最多 10 個資料點，每個點包含要一起出現的標籤（系列名、x 軸類別、圖表標題）、期望的數值，跟一個容差。指標就是成功驗證的資料點比例，沒有公式。容差怎麼定：有明確標數字的圖表用完全比對，沒標數字要用眼睛估的則用相對容差，預設是 1%，但實務上容差是人工在標註時逐點決定的。"
    anchor_type: 設計參數
    comparison_target: 標註的期望數值（相對容差）
    importance: 3
    status: normal
  - id: c10
    role: evaluation
    text: 圖表評分聰明的地方是對輸出表格的格式完全不敏感，只在乎標籤跟數值有沒有共同出現，四個 provider 用橫式、縱式、Markdown、HTML 輸出同一張圖都不影響評分；要打折的是容差由人工逐點決定、整體分佈沒公布，而且抽查 10 點全對只代表這 10 點對，不等於整張圖都對
    source_quotes:
      - "這套設計聰明的地方在於它對輸出表格的格式完全不敏感——附錄示範四個 provider 用橫式、縱式、Markdown、HTML 四種完全不同的結構輸出同一張圖，評分完全不受影響，因為它只在乎「標籤跟數值有沒有共同出現」。"
      - "要打折的地方也很明顯：容差是人工逐點決定的，論文只給了兩個範例，沒公布整體容差分佈，這是一個沒被量化揭露的自由度；另外抽查 10 個點不等於整張圖都對，一張有 40 個資料點的圖，抽 10 點全對只代表這 10 點對，論文對此沒有討論。"
    anchor_type: 部落格判斷
    numeric_kind: non_comparative
    numeric_reason: 規格上限
    importance: 3
    status: normal
  - id: c11
    role: mechanism
    text: 視覺定位維度測每個抽出的元素能不能追回頁面上正確的區域：一個 parser 可能產出讀起來正確無誤的 Markdown，卻把對的字配到錯的區域。計分是定位（IoA 過關與否）、分類（標籤對錯）、內容歸屬三段相乘，一段掛掉全部歸零；論文不用平均的理由是平均會過度獎勵仍然破壞追溯性的部分成功
    source_quotes:
      - "這個維度測的是每個抽出來的元素能不能追回頁面上正確的區域。論文有句話點得很好：一個 parser 完全可能產出讀起來正確無誤的 Markdown，卻在視覺定位上徹底失敗——因為它把對的字配到了錯的區域。"
      - "計分方式是三段相乘，一段掛掉全部歸零：定位（IoA 過關與否）、分類（標籤對錯）、內容歸屬（適用時，token 是否對得上）。論文明講不用平均的理由是「平均會過度獎勵那些仍然破壞了追溯性的部分成功」。"
    anchor_type: 設計參數
    importance: 3
    status: normal
  - id: c12
    role: mechanism
    text: 定位用 IoA 而不用常見的 IoU：IoU 對稱、分母是兩邊區域的聯集，IoA 分母只看單邊面積。文件解析裡同一大塊文字輸出 1 個框或 3 個小框都不算錯，IoU 會因聯集被撐大而重罰這種切分差異，IoA 能容忍
    source_quotes:
      - "定位方法的選擇是全篇最務實的技術決定：用的是 IoA，而不是常見的 IoU。IoU 是對稱的，分母是兩邊區域的聯集；IoA 是非對稱的，分母只看其中一邊自己的面積。文件解析裡「切開」跟「合併」是家常便飯——同一大塊文字，系統 A 輸出 1 個框、系統 B 輸出 3 個小框，兩種都不算錯，但 IoU 會因為聯集被撐大而重罰這種差異，IoA 用單邊面積當分母就能容忍。"
    anchor_type: 部落格推論
    numeric_kind: non_comparative
    numeric_reason: 示範題
    importance: 3
    status: normal
  - id: c13
    role: evaluation
    text: 二元判定的代價是懸崖效應：IoA 0.51 過關記 1 分、0.49 掛掉記 0 分，兩個幾乎一樣的框分數可以差到 100%；這個維度共有四個門檻（0.50、0.20、0.30、0.80），三段又相乘，任何門檻微調都會被放大，論文沒做敏感度分析，也沒說明門檻怎麼定出來
    source_quotes:
      - "代價是懸崖效應：IoA 算出來 0.51 就過關、記 1 分，算出來 0.49 就掛掉、記 0 分，兩個畫得幾乎一模一樣的框，分數可以差到 100%。而這個維度一共有四個門檻（0.50、0.20、0.30、0.80），三段又是相乘的，任何一個門檻微調都會被放大，論文完全沒做敏感度分析，也沒說明門檻是怎麼定出來的。"
    anchor_type: 部落格判斷
    comparison_target: IoA 0.51（過關）與 0.49（不過關）兩個幾乎相同的框
    importance: 4
    status: normal
  - id: c14
    role: evaluation
    text: 刻意用二元判定仍有道理：分類這一段本來就沒有連續分數，乘法鏈裡只要一段是二元的，整條鏈的連續性就是假的；更根本的是這個指標問的是「可不可用」而不是「有多接近」，稽核本來就是二元問題。連續版本留在附錄當診斷指標、不平均進主分數，這個分工蠻合理
    source_quotes:
      - "因為分類這一段根本沒有連續分數可用"
      - "在乘法鏈裡只要有一段是二元的，整條鏈的連續性其實是假的"
      - "更根本的理由是，這個指標問的是「可不可用」而不是「有多接近」——稽核本來就是二元問題"
      - "附錄倒是保留了連續版本的診斷指標，論文自己說得很清楚，那些是拿來輔助判讀的診斷摘要，不是要平均進主分數的獨立項目——主指標故意選二元，連續資訊留在旁邊當診斷用，這個分工其實蠻合理的。"
    anchor_type: 部落格判斷
    importance: 4
    status: normal
  - id: c15
    role: evaluation
    text: 這篇論文是一份工程產物，不是理論框架：五個維度各用一套不同的評分機制、彼此沒有共同的數學基礎，GTRM 的等權合併、內容正確性的兩個權重、格式維度的 β、視覺定位 IoA 的門檻都是拍板決定，沒有一個給了依據或敏感度分析，讀它的方式是挑幾個有用的技巧帶走
    source_quotes:
      - "先把這篇論文的體質認清楚：它是一份工程產物，不是一個理論框架。五個維度各用一套完全不同的評分機制，彼此沒有共同的數學基礎，每一套裡都塞了拍板決定的常數"
      - "沒有一個給了依據或敏感度分析。所以讀它的方式不是把它當一個整體來記，而是挑幾個有用的技巧帶走。"
    anchor_type: 部落格判斷
    importance: 3
    status: normal
```
