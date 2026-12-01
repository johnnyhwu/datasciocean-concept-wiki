---
id: soft-iou-surrogate-interval-loss
title: 逐格 BCE 看不到整段覆蓋：替時間定位補上 Soft IoU 代理損失，平均 mIoU 多 4.6 分
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
  - article: videojev
    article_title: "VideoJev 論文：影片理解不逐字生成答案，改用候選打分快上百倍？"
    url: https://datasciocean.com/paper-intro/videojev/
    sections:
      - 影片模型不必逐字寫答案：VideoJev 改成對候選打分
      - 輸入版型與打分頭：影片前綴只算一次，只讀兩個位置
      - 時間定位四步：切格、逐格是非題、補上整段覆蓋、解碼成連續段
      - 兩階段訓練：品質沒比較高，省的是骨幹更新成本
      - 實驗之外要留心的限制與論文留白
      - 讀完帶得走的三件事
      - 局部對錯不等於整體品質：為什麼漏抓比多抓更傷 IoU
      - Hard IoU 與 Soft IoU：同一組預測為何算出三個不同數字
    first_appearance: true
parent: null
related:
  - videojev-candidate-scoring
  - videojev-speedup-vs-thinking
  - softmax-vs-sigmoid-bias-shift
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 時間定位只用逐格 BCE，只管每一格各自對不對，看不到整段區間的覆蓋率；VideoJev 加上 Soft IoU 代理損失後，三個時間定位 benchmark 的平均 mIoU 從 60.7 升到 65.3（+4.6）
    source_quotes:
      - "BCE 的缺口是只管每一格各自對不對，看不到整段區間的覆蓋率"
      - "表 6 顯示，加上 Soft IoU 後，三個時間定位 benchmark 的平均 mIoU 從 60.7 跳到 65.3（+4.6）。"
    anchor_type: 實驗結果
    comparison_target: 只用 BCE/CE 的基線
    qualifiers:
      - text: 這組消融是在 VideoJev-4B 上做的
        source_quote: "表 6 — Soft IoU 監督的效果（VideoJev-4B，差值相對於只用 BCE/CE 的基線）（來源：原始論文 Table 6。）"
        source: figure_caption
    figures:
      - file: figures/videojev/table6.png
        article: videojev
        src: table6.png
        caption: 表 6 — Soft IoU 監督的效果（VideoJev-4B，差值相對於只用 BCE/CE 的基線）（來源：原始論文 Table 6。）
        sha256: d1e69fee61e20e5fefbab69bdf8d199d71b47e25420ed43301cf0ae36c3b7993
    importance: 1
    status: normal

  - id: c2
    role: context
    text: VideoJev 是把影片時間定位改成對候選打分的模型：把影片切成時間格當候選，逐格判斷在不在事件裡，再解碼出一段區間。評估時間定位用的是 IoU（預測區間與標準答案的重疊長度除以聯集長度），所有題目取平均就是 mIoU
    source_quotes:
      - "VideoJev 則把時間定位和影片選擇題統一改成**對候選打分**"
      - "時間定位：把影片切成時間格當候選，逐格判斷在不在事件裡，再用最大和連續段解碼出一段區間。"
      - "評估時間定位用的是 **IoU**，即預測區間與標準答案的重疊長度除以聯集長度，所有題目取平均就是 **mIoU**"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c3
    role: mechanism
    text: 事件往往跨越很多格、這些格必須能同時為「是」，所以每格各自用 sigmoid（把實數壓到 0 到 1 之間的機率）算機率，逐格計算二元交叉熵（BCE）扣分再平均；若用 softmax 會逼各格互相搶機率
    source_quotes:
      - "事件往往跨越很多格，這些格必須能同時為「是」，所以每格各自用 sigmoid 算出機率"
      - "逐格計算二元交叉熵扣分再對所有"
      - "**sigmoid**（把實數壓到 0 到 1 之間的機率）"
      - "因為事件涵蓋很多格、這些格要同時為「是」，每格必須獨立用 sigmoid，若用 softmax 會逼它們互相搶機率。"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 定義
    importance: 3
    status: normal

  - id: c4
    role: mechanism
    text: Soft IoU 是 IoU 的可微分版：分子是交集，只有事件內的格貢獻自己的機率；分母是聯集，事件內的格整格計入，事件外的格計入模型多抓的機率。機率全為 0 或 1 時，它和 Hard IoU 完全相同
    source_quotes:
      - "**Soft IoU**（衡量預測區間與標準區間重疊度的 **IoU** 可微分版）"
      - "分子是交集（只有事件內"
      - "的格有貢獻），分母是聯集（事件內的格整格計入，事件外的格計入模型多抓的機率"
      - "當 \\( p \\) 全為 0 或 1 時與 Hard IoU 完全相同"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 定義
    importance: 2
    status: normal

  - id: c5
    role: mechanism
    text: 逐格扣分加起來不等於整體區間品質：標準答案 4 格時，漏抓 2 格與多抓 2 格的 BCE 一樣是 0.54，Hard IoU 卻是 0.50 對 0.67；事件有 g 格時，漏 m 格的 IoU 是 (g−m)/g，多抓 m 格是 g/(g+m)，漏抓比多抓更傷 IoU
    source_quotes:
      - "逐格扣分加起來，不等於整體區間品質。"
      - "兩個模型的 BCE 完全一樣都是 0.54，但 Hard IoU 卻差了一截"
      - "Hard IoU | \\( (4-2)/4 = 0.50 \\) | \\( 4/(4+2) = 0.67 \\)"
      - "也就是漏抓比多抓更傷 IoU"
    anchor_type: 部落格舉例
    comparison_target: 多抓 2 個事件外格的模型 B（同一個假設例子）
    importance: 2
    status: normal

  - id: c6
    role: mechanism
    text: Hard IoU 不能直接拿來訓練（一般知識）：設門檻是階梯函數，幾乎處處梯度為 0，機率從 0.49 跳到 0.51 沒有平滑的訓練訊號；解法是替不可微分的整體指標加上可微分的代理損失，和逐點損失相加
    source_quotes:
      - "它不能直接拿來訓練（一般知識），因為設門檻是階梯函數，幾乎處處梯度為 0，機率從 0.49 跳到 0.51 沒有平滑的訓練訊號。"
      - "解法就是替不可微分的整體指標加上一個可微分的**代理損失（surrogate loss）**和逐點損失相加。"
    anchor_type: 背景說明
    numeric_kind: non_comparative
    numeric_reason: 示範題
    importance: 3
    status: normal

  - id: c7
    role: mechanism
    text: VideoJev 在訓練階段二把時間定位損失設為 BCE ＋ 2 × Soft IoU；權重 2 怎麼挑的，論文沒有交代
    source_quotes:
      - "並替時間定位補上權重為 2 的 Soft IoU"
      - "權重 2 怎麼挑的，論文沒有交代。"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 定義
    importance: 4
    status: normal

  - id: c8
    role: evidence
    text: 同一組 10 格假設預測可以算出三個不同數字：訓練用的 Soft IoU 是 0.64（損失 0.36），門檻 0.5 的 Hard IoU 是 1.00，用 τ=0.25 解碼的 Hard IoU 是 0.80；Soft IoU 還會對「選對但信心只有 0.6 到 0.9」扣分，而評估指標只看最終區間，因此兩者同方向變動但不會相等
    source_quotes:
      - "Soft IoU（訓練用） | IoU 0.64，損失 0.36 | 混合了重疊與信心"
      - "Hard IoU，門檻 0.5 | 1.00 |"
      - "Hard IoU，Eq.(4) 解碼（\\( \\tau=0.25 \\)） | 0.80 |"
      - "Soft IoU 不只看選中哪些格，還會對「選對但信心只有 0.6 到 0.9」扣分，而評估指標只看最終區間，因此兩者同方向變動但不會相等。"
    anchor_type: 部落格舉例
    comparison_target: 同一組假設預測的三種算法
    importance: 4
    status: normal

  - id: c9
    role: mechanism
    text: 解碼時把機率門檻 τ=0.25 換成 logit 空間的基準約 −1.10，每格分數減掉基準得到權重（權重大於 0 等價於機率超過門檻），再用 Kadane 演算法線性時間找出總和最大的連續格子，輸出成一段區間
    source_quotes:
      - "做法是先把機率門檻"
      - "換成 logit 空間的基準"
      - "\\( s=-1.10 \\) 對應門檻 \\( \\tau=0.25 \\)"
      - "每格分數減掉基準得到權重"
      - "接著用 **Kadane 演算法**（一種線性時間"
      - "掃過陣列、找出最大連續子陣列和的演算法）求得最佳連續段"
      - "超過門檻的格算加分、沒過門檻的格算扣分，再挑出總分最高的一段連續格子。"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 定義
    importance: 3
    status: normal

  - id: c10
    role: evaluation
    text: 門檻值和選段規則是兩個獨立選擇；同類選段規則的比較屬一般建模知識，論文沒有拿簡單門檻當對照組，也沒比較不同門檻，不能從論文實驗推出最大和解碼在這些 benchmark 上一定贏過簡單門檻；τ=0.25 怎麼選出來論文也沒交代
    source_quotes:
      - "差別在於門檻值和選段規則其實是兩個獨立選擇。"
      - "以上同類規則的比較屬一般建模知識（並非論文內容）"
      - "論文沒有拿簡單門檻當對照組，也沒比較門檻 0.7 與 0.25 哪個較好，因此不能從論文實驗直接推出 Eq.(4) 在這些 benchmark 上一定贏過簡單門檻。"
      - "怎麼選出來、為何沒拿簡單門檻當對照，論文都沒交代。"
    anchor_type: 部落格判斷
    numeric_kind: non_comparative
    numeric_reason: 定義
    importance: 3
    status: normal

  - id: c11
    role: evaluation
    text: 可帶走的原則是把損失函數對齊真正要評的指標：時間定位只用逐格 BCE 看不到整段覆蓋，要加上 Soft IoU 這類代理損失，再在 logit 空間找最大和連續段解碼
    source_quotes:
      - "把損失函數對齊真正要評的指標"
      - "時間定位只用逐格 BCE 看不到整段覆蓋，加上 Soft IoU 代理損失平均 mIoU 直接多 4.6 分，再在 logit 空間找最大和連續段解碼。"
    anchor_type: 部落格判斷
    importance: 2
    status: normal
```
