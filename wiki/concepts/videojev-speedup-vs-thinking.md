---
id: videojev-speedup-vs-thinking
title: VideoJev 準確度全面贏過同骨幹 Instruct，但「快 100 倍」只對 Thinking 成立
type_hint: 發現
context_type: bound_to_source
sources:
  - article: videojev
    article_title: "VideoJev 論文：影片理解不逐字生成答案，改用候選打分快上百倍？"
    url: https://datasciocean.com/paper-intro/videojev/
    sections:
      - 影片模型不必逐字寫答案：VideoJev 改成對候選打分
      - 時間定位四步：切格、逐格是非題、補上整段覆蓋、解碼成連續段
      - 準確度：全面勝過同骨幹 Instruct，只在 4B 選擇題微輸 Thinking
      - 速度：「快 100 倍以上」要看對誰比
      - Cached 與 Joint 推論：題目陸續來對一次到齊
      - 讀完帶得走的三件事
    first_appearance: true
parent: null
related:
  - videojev-candidate-scoring
  - soft-iou-surrogate-interval-loss
  - jev-speedup-claims-confounds
  - decisionrag-speedup-deployment-fairness
  - baseline-who-built-it
  - softmax-vs-sigmoid-bias-shift
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: VideoJev 準確度全面贏過同骨幹 Instruct，但論文主打的「快 100 倍以上」是對長推理的 Thinking 模式（129 倍與 100 倍）；對同樣直接答題的 Instruct，選擇題只快 1.2 倍與 1.6 倍
    source_quotes:
      - "VideoJev 準確度全面贏過同骨幹 Instruct，但「快 100 倍以上」是對 Thinking 模式，對 Instruct 選擇題只快 1.2 到 1.6 倍"
      - "論文主打的「快 100 倍以上」指的是對 Thinking 模式（129 倍與 100 倍）。"
      - "同樣直接吐答案的 Instruct，選擇題只快 1.2 倍與 1.6 倍（由表 2 延遲算出）。"
    anchor_type: 部落格考證
    comparison_target: 同骨幹的 Thinking 模式與 Instruct 模式（每題平均前向時間）
    qualifiers:
      - text: 這組頭條延遲是用 Joint 量的，要求所有題目事先到齊；題目陸續出現的 agent 互動情境，實際對應的是 Cached 推論
        source_quote: "還有一層前提：這組頭條延遲是用 Joint 量的，要求所有題目事先到齊；如果換成題目陸續出現的 agent 互動情境，實際對應的是 Cached 推論。"
    importance: 1
    status: normal

  - id: c2
    role: context
    text: VideoJev 把影片的時間定位（找出事件的起訖秒）和選擇題統一改成對候選打分：模型只做一次前向，交給共用打分頭算分數，完全不生成答案
    source_quotes:
      - "VideoJev 則把時間定位和影片選擇題統一改成**對候選打分**。模型只做一次前向，從候選與決策符號的位置讀出**隱藏狀態**（模型在該位置整理出來的特徵向量），交給同一個共用**打分頭**（接在模型末端、專門輸出分數的計分層）算分數，完全不生成答案。"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c3
    role: context
    text: 比較的基線分兩種模式：Instruct 直接輸出答案，Thinking 先生成一長串推理再作答；VideoJev 分 4B 密集模型與 35B-A3B 混合專家（MoE）模型兩種規模
    source_quotes:
      - "基線分兩種模式：**Instruct** 直接輸出答案，**Thinking** 先生成一長串推理再作答。無論 4B 密集模型或 35B-A3B [混合專家（MoE）](../sparse-upcycling/)模型"
    anchor_type: 背景說明
    numeric_kind: non_comparative
    numeric_reason: 名稱
    importance: 2
    status: normal

  - id: c4
    role: anchor
    text: 同一批 LVBench 1,549 道影片選擇題，Qwen3.5-4B Thinking 每題平均前向時間要 144.9 秒，VideoJev-4B 只要 1.12 秒
    source_quotes:
      - "同一批 LVBench 1,549 道影片選擇題，Qwen3.5-4B Thinking 每題平均**前向**（把輸入送進模型算一遍）時間要 144.9 秒，VideoJev-4B 只要 1.12 秒。"
    anchor_type: 實驗結果
    comparison_target: Qwen3.5-4B Thinking
    importance: 2
    status: normal

  - id: c5
    role: qualifier
    text: 延遲表是每題平均前向時間：時間定位測 Charades test 3,363 筆，選擇題測 LVBench 1,549 題；VideoJev 用 Joint 量測，基線共用影片前綴但每題各自生成
    source_quotes:
      - "下表是每題平均前向時間（秒）：時間定位測的是 Charades test 3,363 筆（1,313 部影片），選擇題測的是 LVBench 1,549 題（103 部影片）。VideoJev 用 Joint 量測，基線共用影片前綴但每題各自生成："
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 3
    status: normal

  - id: c6
    role: evidence
    text: 選擇題每題平均前向時間：4B 是 VideoJev 1.123 秒、同骨幹 Instruct 1.355 秒、Thinking 144.929 秒；35B-A3B 是 1.493、2.379 與 149.777 秒
    source_quotes:
      - "QA 4B | 1.123 | 1.355（1.2 倍） | 144.929（129 倍）"
      - "QA 35B-A3B | 1.493 | 2.379（1.6 倍） | 149.777（100 倍）"
    anchor_type: 實驗結果
    comparison_target: 同骨幹 Instruct 與 Thinking
    figures:
      - file: figures/videojev/table2.png
        article: videojev
        src: table2.png
        caption: 表 2 — 影片選擇題（Multiple-choice Video QA）結果（來源：原始論文 Table 2。）
        sha256: 1c406a6882fcf739918446e753959ca3bf3850488674ccf9a894299fa03b1f31
    importance: 3
    status: normal

  - id: c7
    role: evidence
    text: 時間定位每題平均前向時間：4B 是 VideoJev 0.276 秒對同骨幹 Instruct 0.763 秒（2.8 倍），35B-A3B 是 0.336 秒對 1.054 秒（3.1 倍）
    source_quotes:
      - "時間定位 4B | 0.276 | 0.763（2.8 倍） | —"
      - "時間定位 35B-A3B | 0.336 | 1.054（3.1 倍） | —"
    anchor_type: 實驗結果
    comparison_target: 同骨幹 Instruct
    importance: 3
    status: normal

  - id: c8
    role: evaluation
    text: 時間定位快 2.8 到 3.1 倍是比較公平的比較，因為生成時間戳文字本來就比讀分數慢
    source_quotes:
      - "時間定位快 2.8 到 3.1 倍比較公平，因為生成時間戳文字本來就比讀分數慢。"
    anchor_type: 部落格判斷
    comparison_target: 同骨幹 Instruct
    importance: 4
    status: normal

  - id: c9
    role: evidence
    text: 4B 對同骨幹 Instruct：時間定位 mIoU 65.3 對 58.6（+6.7），選擇題準確度 74.3 對 66.3（+8.0）
    source_quotes:
      - "4B：VideoJev 對同骨幹 Instruct | 65.3 對 58.6（+6.7） | 74.3 對 66.3（+8.0）"
    anchor_type: 實驗結果
    comparison_target: 同骨幹（Qwen 4B）Instruct
    importance: 2
    status: normal

  - id: c10
    role: evidence
    text: 35B-A3B 對同骨幹 Instruct：時間定位 mIoU 67.7 對 56.9（+10.8），選擇題準確度 79.5 對 73.8（+5.7）
    source_quotes:
      - "35B-A3B：對同骨幹 Instruct | 67.7 對 56.9（+10.8） | 79.5 對 73.8（+5.7）"
    anchor_type: 實驗結果
    comparison_target: 同骨幹（35B-A3B）Instruct
    importance: 3
    status: normal

  - id: c11
    role: evidence
    text: 對同骨幹 Thinking 的選擇題準確度：4B 是 74.3 對 74.9（−0.6），是唯一落後的地方；35B-A3B 是 79.5 對 78.8（+0.7）。Thinking 的代價是上百倍時間
    source_quotes:
      - "4B 選擇題微輸 Thinking 0.6 分是唯一落後的地方，但 Thinking 的代價是上百倍時間"
      - "4B：對同骨幹 Thinking | — | 74.3 對 74.9（−0.6）"
      - "35B-A3B：對同骨幹 Thinking | — | 79.5 對 78.8（+0.7）"
    anchor_type: 實驗結果
    comparison_target: 同骨幹 Thinking
    figures:
      - file: figures/videojev/table2.png
        article: videojev
        src: table2.png
        caption: 表 2 — 影片選擇題（Multiple-choice Video QA）結果（來源：原始論文 Table 2。）
        sha256: 1c406a6882fcf739918446e753959ca3bf3850488674ccf9a894299fa03b1f31
    importance: 2
    status: normal

  - id: c12
    role: evidence
    text: 時間定位 4B 對最強開源 4B 定位基線 TimeLens2-4B：mIoU 65.3 對 62.0（+3.3）
    source_quotes:
      - "4B：對最強開源 4B 定位基線 TimeLens2-4B | 65.3 對 62.0（+3.3） | —"
    anchor_type: 實驗結果
    comparison_target: TimeLens2-4B
    importance: 4
    status: normal

  - id: c13
    role: context
    text: 準確度橫跨 7 個基準：時間定位看 3 個 benchmark 的平均 mIoU（IoU 是預測區間與標準答案的重疊長度除以聯集長度，所有題目取平均就是 mIoU），選擇題看 4 個 benchmark 的平均準確度
    source_quotes:
      - "準確度橫跨 7 個基準：時間定位看 3 個 benchmark 的平均 mIoU"
      - "選擇題看 4 個 benchmark 的平均準確度"
      - "即預測區間與標準答案的重疊長度除以聯集長度，所有題目取平均就是 **mIoU**"
    anchor_type: 背景說明
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 3
    status: normal

  - id: c14
    role: evaluation
    text: 論文所有實驗都在封閉式設定下完成，題目、選項與事件查詢都是事先給好的；論文宣稱的 agent 工作流只出現在 Future Work，沒有經過驗證
    source_quotes:
      - "論文的所有實驗都在封閉式設定下完成，題目、選項與事件查詢都是事先給好的；論文宣稱的 agent 工作流只出現在 Future Work，沒有經過驗證。"
    anchor_type: 部落格判斷
    importance: 3
    status: normal

  - id: c15
    role: evaluation
    text: 讀速度宣稱要先問「對誰比、用哪種模式測」；Joint 要求題目事先到齊、一次前向算完，Cached 則是影片前綴存成快取、每來一題單獨算，適合題目陸續到來；用在題目陸續冒出的 agent，該看的是 Cached 而非 Joint 的數字
    source_quotes:
      - "讀速度宣稱先問「對誰比、用哪種模式測」"
      - "存成快取，每來一題就從快取分支出去單獨算，適合題目陸續到來的場景。"
      - "一次前向算完，前提是題目必須事先到齊"
      - "若你要用在題目陸續冒出的 agent，該看的是 Cached 而非 Joint。"
    anchor_type: 部落格判斷
    importance: 2
    status: normal
```
