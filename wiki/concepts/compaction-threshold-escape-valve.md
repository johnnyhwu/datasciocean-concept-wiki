---
id: compaction-threshold-escape-valve
title: 壓縮是逃生閥，不是省錢鈕：把壓縮門檻調低想省錢，反而更貴更慢
type_hint: 發現
context_type: evidence_from_single_source
sources:
  - article: harness-tax
    article_title: "Harness Tax 是什麼？同一個模型換 Coding Agent 外殼，帳單最高差 5.1 倍"
    url: https://datasciocean.com/paper-intro/harness-tax/
    sections:
      - 核心迴圈與七類元件
      - 提早壓縮：想省錢，反而更貴更慢
      - 限制與還沒回答的問題
      - 壓縮門檻怎麼設：它是逃生閥，不是省錢鈕
    first_appearance: true
parent: null
related:
  - harness-tax-success-model-cost-harness
  - harness-tax-three-cost-sinks
  - harness-system-failure-modes
  - harness-component-ablations
  - context-chunk-keep-offload-compress-delete
  - context-edit-cost-by-position
  - context-mgmt-survival-staged-elision
  - short-window-accuracy-two-conditions
  - compaction-savings-assumed-discount
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: Claude Code 搭 Opus 5.5 在 15 道 TB4 題目上調整壓縮門檻，把門檻從預設的 167K 調低到 100.8K 或 64.8K 都沒有省到錢：兩種提早壓縮都明顯變慢，100.8K 明顯變貴，64.8K 的成功率明顯下降；壓縮是上下文快爆掉時的逃生閥，不是省錢鈕
    source_quotes:
      - "作者拿 Claude Code 搭 Opus 5.5，在 15 道 TB4 題目上調整壓縮門檻，預設值是 167K tokens："
      - "確定的是：兩種提早壓縮都明顯變慢，100.8K 明顯變貴（但沒通過 Holm 校正），64.8K 的成功率明顯下降（通過 Holm 校正）。"
      - "壓縮是上下文快爆掉時的逃生閥，把門檻調低到 64.8K 或 100.8K 都沒有省到錢。"
    anchor_type: 實驗結果
    comparison_target: 64.8K 與 100.8K 兩種提早壓縮門檻 vs 預設 167K 門檻的成本、耗時與成功率
    qualifiers:
      - text: 100.8K 變貴雖然統計可偵測，但沒通過 Holm 多重比較校正；成功率只有 64.8K 的下降通過 Holm 校正，64.8K 的成本與 100.8K 的成功率差異都不可偵測
        source_quote: "100.8K 明顯變貴（但沒通過 Holm 校正），64.8K 的成功率明顯下降（通過 Holm 校正）"
      - text: 壓縮實驗的範圍很窄：只有一個模型、一套外殼、15 道 TB4 題目，不宜直接外推到其他模型
        source_quote: "**壓縮實驗的範圍很窄**：只有一個模型、一套外殼、15 道 TB4 題目，不宜直接外推到其他模型。"
    importance: 1
    status: normal

  - id: c2
    role: context
    text: 壓縮（Compaction）是指上下文快滿時，把舊歷史摘要成一段短文字、騰出空間繼續跑；HarnessTax 論文比較的 Claude Code、Codex CLI、Pi 三套 coding agent 外殼都依 token 數決定何時壓縮，Claude Code 搭 Opus 5.5 的觸發點約 167K
    source_quotes:
      - "**壓縮（Compaction）**，是指上下文快滿時，把舊歷史摘要成一段短文字、騰出空間繼續跑："
      - "依 token 數（例如 Opus 5.5 約 167K）"
      - "三套外殼決定何時壓縮時都只算 token"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 規格上限
    importance: 2
    status: normal

  - id: c3
    role: context
    text: 直覺是：累積上下文這麼貴，早點壓縮不就好了？blog 認為這組結果是整篇論文最反直覺的
    source_quotes:
      - "累積上下文這麼貴，那早點壓縮不就好了？這是本文認為整篇論文最反直覺的一組結果。"
    anchor_type: 部落格判斷
    importance: 2
    status: normal

  - id: c4
    role: evidence
    text: 實測數字（相對於 167K 預設：平均壓縮 3.6 次、成功率 66.7%、平均成本 13.76 美元、平均耗時 1.18 小時）：64.8K 平均壓縮 19.1 次，成功率 42.2%（-24.4 個百分點），成本 20.17 美元（1.47 倍），耗時 1.84 小時（1.56 倍）；100.8K 壓縮 12.4 次，成功率 53.3%（-13.3 個百分點），成本 23.38 美元（1.70 倍），耗時 1.96 小時（1.66 倍）。其中統計可偵測的是：兩種提早壓縮的耗時、100.8K 的成本，以及 64.8K 的成功率
    source_quotes:
      - "64.8K（激進早壓） | 19.1 | 42.2%（**-24.4 個百分點**） | 20.17 美元（1.47 倍） | 1.84 小時（**1.56 倍**）"
      - "100.8K（提早壓縮） | 12.4 | 53.3%（-13.3 個百分點） | 23.38 美元（**1.70 倍**） | 1.96 小時（**1.66 倍**）"
      - "確定的是：兩種提早壓縮都明顯變慢，100.8K 明顯變貴（但沒通過 Holm 校正），64.8K 的成功率明顯下降（通過 Holm 校正）。"
      - "167K（預設） | 3.6 | 66.7%（基準） | 13.76 美元（1.00 倍） | 1.18 小時（1.00 倍）"
    anchor_type: 實驗結果
    comparison_target: 各壓縮門檻 vs 167K 預設門檻（Claude Code 搭 Opus 5.5、15 道 TB4 題目）
    figures:
      - file: figures/harness-tax/fig11-compaction-thresholds.png
        article: harness-tax
        src: fig11-compaction-thresholds.png
        caption: 圖 11｜各壓縮門檻相對於預設值的成功率、成本與耗時變化。（原論文 Figure 18）
        sha256: d7fc21903c3ce11c0c61564f7334241247950ba18dfb3fd2168209bef943945d
    importance: 2
    status: normal

  - id: c5
    role: evidence
    text: 不壓縮（1M 視窗）看起來又快又省：成功率 64.4%（-2.2 個百分點），成本 12.89 美元（0.94 倍），耗時 0.85 小時（0.72 倍），但所有差異都不可偵測，只能說沒有變差的證據
    source_quotes:
      - "不壓縮（1M 視窗） | 0 | 64.4%（-2.2 個百分點） | 12.89 美元（0.94 倍） | 0.85 小時（0.72 倍）"
      - "不壓縮那一列看起來又快又省，但所有差異都不可偵測，只能說沒有變差的證據。"
    anchor_type: 實驗結果
    comparison_target: 不壓縮（1M 視窗）vs 167K 預設門檻
    importance: 3
    status: normal

  - id: c6
    role: evidence
    text: 以 100.8K 對比預設值拆帳單：原本想省的快取讀取費每次執行只省了 0.22 美元（快取讀取單價本來就低）；主代理輪數從 141 增加到 177；最貴的輸出費變成 1.98 倍（每次執行從 7.25 變成 14.37 美元），快取寫入費變成 1.69 倍
    source_quotes:
      - "以 100.8K 對比預設值："
      - "原本想省的快取讀取費，每次執行只省了 0.22 美元。快取讀取的單價本來就低，省不出多少。"
      - "主代理的輪數從 141 增加到 177。"
      - "最貴的輸出費變成 1.98 倍（每次執行從 7.25 變成 14.37 美元），快取寫入費變成 1.69 倍。"
    anchor_type: 實驗結果
    comparison_target: 100.8K 門檻 vs 167K 預設門檻的每次執行帳單成分與主代理輪數
    importance: 2
    status: normal

  - id: c7
    role: mechanism
    text: 論文只給了數字、沒有解釋成因；blog 的推斷是：摘要遺失了細節，模型只好重做一部分工作，所以輪數和輸出都變多，而每次壓縮都會改寫歷史，既有的快取跟著失效，必須重新寫入
    source_quotes:
      - "論文只給了數字，沒有解釋成因。合理的推斷是：摘要遺失了細節，模型只好重做一部分工作，所以輪數和輸出都變多；而每次壓縮都會改寫歷史，既有的快取跟著失效，必須重新寫入。"
    anchor_type: 部落格推論
    importance: 2
    status: normal

  - id: c8
    role: evidence
    text: 64.8K 的情況更糟：壓完後上下文還剩 28–45K，離門檻太近、很快又撞線，45 次執行裡有 15 次陷入這種反覆壓縮，被防護機制直接終止；它的成本倍率看起來比 100.8K 低，部分就是因為這些執行提早結束；扣掉這些執行，在相同的 13 題上，成功率是 64% 對預設的 77%
    source_quotes:
      - "實測裡，64.8K 的情況更糟。壓完後上下文還剩 28–45K，離門檻太近，很快又撞線。45 次執行裡有 15 次陷入這種反覆壓縮，被防護機制直接終止。它的成本倍率看起來比 100.8K 低，部分就是因為這些執行提早結束了。扣掉這些執行，在相同的 13 題上，成功率是 64% 對預設的 77%。"
    anchor_type: 實驗結果
    comparison_target: 64.8K 門檻 vs 167K 預設門檻（扣除被終止的執行後、相同 13 題）的成功率
    importance: 3
    status: normal

  - id: c9
    role: evidence
    text: 看單一任務的上下文曲線，低門檻是剛清空又很快填滿的密集鋸齒，1M 視窗則一路爬升，在這題漲到約 670K tokens；所有不壓縮的執行，上下文最高點平均是 356K
    source_quotes:
      - "每一次垂直下墜就是一次壓縮。低門檻的曲線是密集的鋸齒，剛清空又很快填滿；1M 視窗則一路爬升，在這題漲到約 670K。以所有不壓縮的執行來看，上下文的最高點平均是 356K。"
    anchor_type: 實驗結果
    numeric_kind: non_comparative
    numeric_reason: 計數
    figures:
      - file: figures/harness-tax/fig12-context-sawtooth.png
        article: harness-tax
        src: fig12-context-sawtooth.png
        caption: 圖 12｜同一道 TB4 任務在四種壓縮設定下的上下文大小變化。（原論文 Figure 20）
        sha256: 60b2a042ae39e7f32d83ca3bb28741f519938f5d79d40bb7b743323aec6f1da4
    importance: 3
    status: normal

  - id: c10
    role: evidence
    text: 不壓縮的帳單組成剛好反過來：和預設值相比，快取讀取費每次多了 2.59 美元，但輸出費少了三分之一、快取寫入費少了四分之一，整體大致打平；輪數差異集中在預設設定下會觸發壓縮的那 10 題，主代理輪數從 201 降到 121，另外 5 題兩種設定的成功率都是 80%、成本也相近
    source_quotes:
      - "不壓縮的帳單組成剛好反過來：和預設值相比，快取讀取費每次多了 2.59 美元，但輸出費少了三分之一、快取寫入費少了四分之一，整體大致打平。輪數的差異集中在預設設定下會觸發壓縮的那 10 題，主代理輪數從 201 降到 121；另外 5 題，兩種設定的成功率都是 80%，成本也相近。"
    anchor_type: 實驗結果
    comparison_target: 不壓縮（1M 視窗）vs 167K 預設門檻的帳單成分、主代理輪數與成功率
    importance: 3
    status: normal

  - id: c11
    role: mechanism
    text: blog 的解讀是，完整保留的歷史讓模型不必回頭重做，又能持續命中快取
    source_quotes:
      - "本文的解讀是，完整保留的歷史讓模型不必回頭重做，又能持續命中快取。"
    anchor_type: 部落格推論
    importance: 3
    status: normal

  - id: c12
    role: evaluation
    text: 反過來說，「開 1M 視窗完全不壓縮也沒變差」是 Opus 5.5 的結果，不能無條件套到較小的模型上
    source_quotes:
      - "但反過來，「開 1M 視窗完全不壓縮也沒變差」是 Opus 5.5 的結果，不能無條件套到較小的模型上。"
    anchor_type: 部落格判斷
    numeric_kind: non_comparative
    numeric_reason: 規格上限
    importance: 2
    status: normal
```

## 名詞補充（通用知識，非 blog 內容）

- 提示快取（Prompt Caching）：API 供應商對與前一次請求相同的開頭內容以較低單價計費（快取讀取）；新內容寫入快取要付快取寫入費，前段內容一改動，其後的快取就失效。
- Holm 校正：一次做多個統計檢定時，依 p 值由小到大逐步收緊顯著門檻的多重比較校正方法。
