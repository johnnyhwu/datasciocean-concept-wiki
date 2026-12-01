---
id: videojev-candidate-scoring
title: 影片裡的小決定不必逐字生成：VideoJev 讓共用打分頭一次前向替所有候選打分
type_hint: 方法
context_type: bound_to_source
sources:
  - article: videojev
    article_title: "VideoJev 論文：影片理解不逐字生成答案，改用候選打分快上百倍？"
    url: https://datasciocean.com/paper-intro/videojev/
    sections:
      - 影片模型不必逐字寫答案：VideoJev 改成對候選打分
      - 影片裡的小決定，為什麼不該靠生成？
      - 輸入版型與打分頭：影片前綴只算一次，只讀兩個位置
      - 時間定位四步：切格、逐格是非題、補上整段覆蓋、解碼成連續段
      - 選擇題與兩任務對照：候選換成選項，機率改成互相競爭
      - Cached 與 Joint 推論：題目陸續來對一次到齊
      - 兩階段訓練：品質沒比較高，省的是骨幹更新成本
      - Cached 對 Joint：一次算完不只更快，14 組裡 13 組還更準
      - 實驗之外要留心的限制與論文留白
      - 讀完帶得走的三件事
    first_appearance: true
parent: null
related:
  - videojev-speedup-vs-thinking
  - soft-iou-surrogate-interval-loss
  - softmax-vs-sigmoid-bias-shift
  - jev-decision-layer-overview
  - decisionrag-tree-navigation-decision-model
  - shared-context-batched-judgments
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: VideoJev 把影片的時間定位和選擇題統一改成對候選打分：模型只做一次前向，從候選與決策符號的位置讀出隱藏狀態，交給同一個共用打分頭算分數，完全不生成答案；同一支影片的前綴只算一次
    source_quotes:
      - "VideoJev 則把時間定位和影片選擇題統一改成**對候選打分**。模型只做一次前向，從候選與決策符號的位置讀出**隱藏狀態**（模型在該位置整理出來的特徵向量），交給同一個共用**打分頭**（接在模型末端、專門輸出分數的計分層）算分數，完全不生成答案。"
      - "前綴共用：同一支影片的**前綴**（排在輸入最前面的影片畫面資料）只算一次"
    anchor_type: 設計參數
    qualifiers:
      - text: 論文所有實驗都在封閉式設定下完成（題目、選項與事件查詢事先給好）；論文宣稱的 agent 工作流只出現在 Future Work，沒有經過驗證
        source_quote: "論文的所有實驗都在封閉式設定下完成，題目、選項與事件查詢都是事先給好的；論文宣稱的 agent 工作流只出現在 Future Work，沒有經過驗證。"
    figures:
      - file: figures/videojev/figure2.png
        article: videojev
        src: figure2.png
        caption: 圖 2 — VideoJev 的架構總覽：候選打分與共用的影片計算（圖中分數與參考區間僅為示意）（來源：原始論文 Figure 2。）
        sha256: 0d289d2bc5369496ac1ddbc3a1464895f974b36669dee90724346d44af383e94
    importance: 1
    status: normal

  - id: c2
    role: context
    text: 影片理解常做兩種結構化的小決定：時間定位是給一句事件描述，找出它在影片裡的起訖秒；選擇題是給一道問題，從幾個選項裡挑出一個。這兩種答案都很短，現行的多模態大型語言模型（MLLM）卻習慣逐 token 把答案一個字一個字寫出來
    source_quotes:
      - "**時間定位（temporal grounding）**是給一句事件描述，找出它在影片裡的起訖秒；**選擇題（multiple-choice Video QA）**則是給一道問題，從 A 到 D 之類的選項裡挑出一個。"
      - "這兩種答案本身都很短，現行 MLLM 卻讓模型逐字生成出來。"
      - "現在的多模態大型語言模型（MLLM）習慣逐 token 把答案一個字一個字寫出來"
    anchor_type: 背景說明
    importance: 2
    status: normal

  - id: c3
    role: context
    text: 論文指出逐字生成卡在三個瓶頸：生成太貴（光是一個選項字母或幾秒的時間戳，長推理模式就得花上百秒寫出）；傳統判別式分類器雖快，卻只能配固定標籤；同一支影片常被連問多題，每題都重算整支影片的視覺輸入會不斷重複計算
    source_quotes:
      - "論文指出這套做法卡在三個瓶頸："
      - "生成太貴：光是一個選項字母或幾秒鐘的時間戳，長推理模式就得花上百秒逐字寫出"
      - "判別式模型快但綁死任務：傳統判別式分類器只能配固定標籤，缺乏 LLM 用自然語言描述任意事件的彈性。"
      - "同一支影片常被連問多題：如果每問一題都把整支影片的視覺輸入重算一次，計算量會不斷重複。"
    anchor_type: 原作者解讀
    importance: 2
    status: normal

  - id: c4
    role: mechanism
    text: 一次前向讀完整條序列，但模型只從兩個特殊符號的位置讀出隱藏狀態：每個候選結尾的 <|option_end|>，以及整題最後的 <|decide|>。打分頭把兩者各用一組不共用的線性投影投到 512 維、縮成單位向量，量兩者方向有多接近（cosine 相似度），乘上固定的 10 再加上單一可學習偏差，就是該候選的分數
    source_quotes:
      - "一次前向會讀完整條序列，但模型只從兩個特殊符號的位置讀出隱藏狀態：每個候選結尾的 `<|option_end|>`，以及整題最後的 `<|decide|>`。"
      - "打分頭做的事很單純：把整題的決策摘要與每個候選，各自轉成同長度的方向向量，量兩者方向有多接近（越接近分數越高），再放大尺度並加上基準偏移。"
      - "用兩組不共用的線性投影…把它們各自投到 512 維，再除以向量長度縮成單位向量…即範圍在…的 cosine 相似度），乘上固定放大倍數 10，再加上單一可學習偏差"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 定義
    importance: 2
    status: normal

  - id: c5
    role: mechanism
    text: 時間定位的候選是照影片順序切出來的時間格：骨幹把相鄰兩幀壓成一組，一組就是一格；評測以 4 fps 取樣，每格約 0.5 秒。每格各自用 sigmoid 判斷在不在事件裡，再用最大和連續段解碼成一段連續區間
    source_quotes:
      - "時間定位的候選不是模型挑出來的，而是照影片順序切出來的"
      - "骨幹把相鄰兩幀壓成一組（twofold temporal compression），一組就是一格。評測時以 4 fps 取樣，每格約 0.5 秒"
      - "所以每格各自用 sigmoid 算出機率"
      - "時間定位：把影片切成時間格當候選，逐格判斷在不在事件裡，再用最大和連續段解碼出一段區間。"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 定義
    qualifiers:
      - text: 論文寫「訓練影片以 2 fps 取樣」卻沒有分任務，若時間定位訓練也是 2 fps，訓練與測試的格寬就不一致，論文未討論
        source_quote: "但論文 3.1 節留下一個未解疑點，因為它寫「訓練影片以 2 fps 取樣」卻沒有分任務，從文字本身判斷不了是哪一種讀法"
    importance: 3
    status: normal

  - id: c6
    role: mechanism
    text: 選擇題沿用完全一樣的輸入版型、讀出位置與打分頭，只把候選換成題目給定的選項文字；因為恰好只有一個正確答案，改用 softmax 讓選項機率加總為 1、彼此競爭，訓練用 cross-entropy，推論時直接挑機率最高的選項
    source_quotes:
      - "選擇題沿用完全一樣的輸入版型、讀出位置與 Eq.(1) 打分頭，只把後綴的候選換成題目給定的選項文字"
      - "因為題目恰好只有一個正確答案"
      - "改用 softmax 讓"
      - "個選項的機率加總為 1、彼此競爭，再對正確選項的機率取負對數作為 cross-entropy 損失"
      - "推論時保持題目原順序，直接挑機率最高的選項"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 定義
    importance: 3
    status: normal

  - id: c7
    role: mechanism
    text: 為了避免模型背選項位置，訓練時對符合條件的題目套用可重現、與答案無關的洗牌排列並同步更新標籤；題目文字提到選項位置或牽涉前幾輪對話時維持原順序
    source_quotes:
      - "為了避免模型背選項位置，訓練時會對符合條件的題目套用一個可重現、與答案無關的洗牌排列，並同步更新標籤。"
      - "若題目文字本身提到選項位置，或牽涉前幾輪對話，就維持原順序以免改變題意。"
    anchor_type: 設計參數
    importance: 5
    status: normal

  - id: c8
    role: mechanism
    text: 多題時影片前綴只算一次，差別在後綴怎麼接：Cached 先把影片前綴算一次存成快取，每來一題就從快取分支出去單獨算，適合題目陸續到來；Joint 把所有題目接在同一個前綴後面，用標準因果注意力一次前向算完，前提是題目必須事先到齊
    source_quotes:
      - "VideoJev 讓影片前綴"
      - "只算一次，差別在多題後綴怎麼接。**Cached** 先把影片前綴跑一次前向"
      - "存成快取，每來一題就從快取分支出去單獨算，適合題目陸續到來的場景。**Joint** 則是把所有題目（含問題、候選與 `<|decide|>`）接在同一個前綴後面，用標準**因果注意力**（每個位置只能看到自己與前面的內容，看不到後面）一次前向算完，前提是題目必須事先到齊"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c9
    role: evidence
    text: 同一份 checkpoint 比 Joint 與 Cached：2 個模型乘 7 個 benchmark 共 14 組對照，有 13 組是 Joint 分數較高；4B 的時間定位平均 Joint 高 0.8、QA 平均高 0.5，35B-A3B 分別高 0.3 與 0.7
    source_quotes:
      - "把同一份練好的模型權重（**checkpoint**）拿去比 Joint 與 Cached（表 4）：2 個模型乘 7 個 benchmark 共 14 組對照，有 13 組反而是 Joint 分數較高。4B 模型的時間定位平均 Joint 高 0.8、QA 平均高 0.5；35B-A3B 的時間定位平均高 0.3、QA 平均高 0.7。"
    anchor_type: 實驗結果
    comparison_target: 同一份 checkpoint 的 Cached 推論
    figures:
      - file: figures/videojev/table4.png
        article: videojev
        src: table4.png
        caption: 表 4 — Cached 推論與 Joint 推論的比較（來源：原始論文 Table 4。）
        sha256: 528bac6f03afc581fe98caaecd6fb831e6b96debc672c2fa8a12984d44317fc8
    importance: 3
    status: normal

  - id: c10
    role: evidence
    text: 在 LVBench 上，逐字生成的自回歸 Direct 對照模型從 Cached 改 Joint 時準確度從 60.0% 掉到 58.7%，VideoJev 反而從 67.1% 升到 67.9%，blog 據此認為 Joint 沒有傷到準確度
    source_quotes:
      - "對比 LVBench 上的**自回歸**（逐字生成）Direct 對照模型（不展開細部設定），從 Cached 改 Joint 時準確度從 60.0% 掉到 58.7%，而 VideoJev 反而從 67.1% 升到 67.9%，可見 Joint 沒有傷到準確度。"
    anchor_type: 實驗結果
    comparison_target: 各自模型的 Cached 推論
    importance: 4
    status: normal

  - id: c11
    role: evaluation
    text: Joint 裡排在後面的題目看得到前面題目的文字與選項，但看不到任何答案；論文說選用標準因果注意力是為了直接沿用 FlashAttention，但沒有量化這個取捨，也宣稱驗證過不會洩漏答案卻沒交代怎麼驗證
    source_quotes:
      - "Joint 裡排在後面的題目看得到前面題目的文字與選項，但看不到任何答案。論文解釋選用標準因果注意力是為了直接沿用 **FlashAttention**（一種省記憶體、加速注意力計算的底層最佳化 kernel），不過並沒有量化這個設計取捨；論文也宣稱驗證過不會洩漏答案，但沒交代怎麼驗證。"
    anchor_type: 部落格判斷
    importance: 4
    status: normal

  - id: c12
    role: mechanism
    text: 訓練分兩階段，視覺編碼器與連接層全程凍結：階段一只訓練新加的打分頭；階段二放開語言骨幹與兩個新符號的標記嵌入，連同打分頭一起訓練，並替時間定位補上權重為 2 的 Soft IoU 損失
    source_quotes:
      - "負責讀畫面的**視覺編碼器**與把它接進語言模型的 **merger**（連接層）全程**凍結**（權重不更新）"
      - "階段一（30% 影片）：只訓練新加的打分頭，時間定位只算 BCE、選擇題算 CE。"
      - "階段二（70% 影片）：放開語言骨幹與兩個新符號的**標記嵌入**（token 對應的輸入向量），連同打分頭一起訓練，並替時間定位補上權重為 2 的 Soft IoU、選擇題維持 CE。"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 定義
    importance: 4
    status: normal

  - id: c13
    role: evidence
    text: 兩階段訓練在品質上並沒有贏：兩階段平均是 65.3（時間定位）與 74.3（選擇題），在全部影片上直接單階段訓練反而是 65.4 與 74.7
    source_quotes:
      - "不過表 8 的消融給了一個很務實的答案：兩階段在品質上並沒有贏。兩階段平均是 65.3（時間定位）與 74.3（選擇題），單階段在全部影片直接練反而是 65.4 與 74.7。"
    anchor_type: 實驗結果
    comparison_target: 在全部影片上單階段訓練的版本
    qualifiers:
      - text: 這組比較是 VideoJev-4B
        source_quote: "表 8 — 兩階段與單階段訓練的比較（VideoJev-4B，基線先在 30% 影片暖身打分頭、再在 70% 上聯合訓練）（來源：原始論文 Table 8。）"
        source: figure_caption
    figures:
      - file: figures/videojev/table8.png
        article: videojev
        src: table8.png
        caption: 表 8 — 兩階段與單階段訓練的比較（VideoJev-4B，基線先在 30% 影片暖身打分頭、再在 70% 上聯合訓練）（來源：原始論文 Table 8。）
        sha256: 7dc063ed4042d0f3e70128b612113e620494953a6b01ddda2cad6648307c8ddf
    importance: 3
    status: normal

  - id: c14
    role: evaluation
    text: 採用兩階段的真正理由是訓練成本：階段一不必更新語言骨幹，骨幹只在 70% 的影片上更新；至於「可能更穩定」，論文沒有驗證
    source_quotes:
      - "採用兩階段的真正理由是訓練成本：階段一不必更新語言骨幹，骨幹只在 70% 的影片上更新；至於「可能更穩定」，論文沒有驗證。"
    anchor_type: 部落格判斷
    comparison_target: 全部訓練影片
    importance: 3
    status: normal

  - id: c15
    role: evidence
    text: VideoJev 拿掉語言骨幹最後一層 MLP、把預測詞表的輸出頭換成打分頭；消融顯示拿掉 MLP 的平均分數是 65.3（時間定位）與 74.3（選擇題），保留則是 65.1 與 74.1
    source_quotes:
      - "VideoJev 拿掉了語言**骨幹**（原本的主體語言模型）最後一層的 **MLP**（多層感知器），把原本預測詞表的輸出頭換成這個打分頭"
      - "表 7 的消融結果顯示影響很小：拿掉最後一層 MLP 的平均分數是 65.3（時間定位）與 74.3（選擇題），保留則是 65.1 與 74.1。"
    anchor_type: 實驗結果
    comparison_target: 保留最後一層 MLP 的版本
    importance: 5
    status: normal

  - id: c16
    role: evaluation
    text: 結構化小決定不必靠逐字生成，但論文的實驗都在封閉式設定下完成（題目、選項與事件查詢事先給好）；若要用在題目陸續冒出的 agent 情境，該看的是 Cached 而非 Joint
    source_quotes:
      - "結構化小決定不必靠逐字生成"
      - "論文的所有實驗都在封閉式設定下完成，題目、選項與事件查詢都是事先給好的"
      - "若你要用在題目陸續冒出的 agent，該看的是 Cached 而非 Joint。"
    anchor_type: 部落格判斷
    importance: 3
    status: normal
```
