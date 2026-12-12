---
id: always-on-discernment-start-quiet
title: 常駐代理最難的是判斷力而不是架構：讓「什麼都不做」成為合法選項，從安靜起步，靠人類反應與 Evals 慢慢賺取主動權
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
  - article: always-on-agents
    article_title: "Always-on Agent 是什麼？常駐代理的長休眠短喚醒架構、記憶與資安拆解"
    url: https://datasciocean.com/ai-concept/always-on-agents/
    sections:
      - 出口：發訊工具化、延遲工具呼叫與跨天審批
      - 判斷力：為什麼模型很會解題，卻不會閉嘴
      - 結論
    first_appearance: true
parent: null
related:
  - always-on-sleep-wake-event-inbox
  - always-on-memory-anti-rot
  - always-on-deferred-approval-toctou
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 整合 Rubric Labs 與 Anthropic 的實務建議，判斷力的校準方向是讓代理從害羞、安靜起步，靠互動慢慢賺取主動權；沉默不是失敗，而是一個被明確允許的結果
    source_quotes:
      - "整合 Rubric Labs 與 Anthropic 的實務建議，校準的方向是讓代理**從害羞、安靜起步，靠互動慢慢賺取主動權**："
      - "沉默不是失敗，而是一個被明確允許的結果。"
    anchor_type: 部落格判斷
    importance: 1
    status: normal
  - id: c2
    role: context
    text: Rubric Labs 點破一個很少被明講的痛點：架構已經不是最難的部分，最難的是判斷力（Discernment）
    source_quotes:
      - "Rubric Labs 點破了一個很少被明講的痛點：架構已經不是最難的部分，最難的是**判斷力（Discernment）**。"
    anchor_type: 原作者解讀
    importance: 2
    status: normal
  - id: c3
    role: anchor
    text: 'Rubric Labs 的翻車現場：一隻訂閱公司 #engineering 頻道的代理，看到兩位工程師討論模糊的架構問題，沒人 @ 它卻覺得「我應該幫忙」；查了一輪發現沒有權限、也沒有完整背景，最後還是硬寫了一份沒人要看的 Design Doc 貼進頻道，作者形容「又沒用又尷尬（useless and embarrassing）」'
    source_quotes:
      - "一隻訂閱了公司 #engineering 頻道的代理，看到兩位工程師在討論一個模糊的架構問題，對話裡完全沒有 @ 它，它卻覺得「我應該幫忙」。查了一輪，發現自己沒有權限，也沒有完整的背景，最後還是硬寫了一份沒人要看的 Design Doc 貼進頻道。作者形容這個結果「又沒用又尷尬（useless and embarrassing）」。"
    anchor_type: 原作者解讀
    importance: 2
    status: normal
  - id: c4
    role: mechanism
    text: 根本原因在現行模型的訓練範式：RL 訓練環境獎勵的幾乎都是「把明確的任務輾過去」，一旦被放進雜訊很多、職責模糊的真實環境，模型不是過度熱心、到處插嘴，就是在該主動出手的時候反而漏接
    source_quotes:
      - "根本原因在現行模型的訓練範式：RL 訓練環境獎勵的幾乎都是「把明確的任務輾過去」。一旦被放進雜訊很多、職責模糊的真實環境，模型不是過度熱心、到處插嘴，就是在該主動出手的時候反而漏接。"
    anchor_type: 原作者解讀
    importance: 2
    status: normal
  - id: c5
    role: mechanism
    text: Anthropic 與 Rubric Labs 都把發訊改成一個明確的工具呼叫，代理最後輸出的那段文字只當成內部筆記、不會自動送給使用者；因此每個 Run 只有三種合法的收尾方式：保持沉默、請求人類介入（透過延遲工具呼叫）、送出精簡的成果
    source_quotes:
      - "Anthropic 與 Rubric Labs 都把發訊改成一個明確的工具呼叫：代理最後輸出的那段文字，只當成內部筆記，不會自動送給使用者。因此每個 Run 只有三種合法的收尾方式："
      - "保持沉默。"
      - "請求人類介入（透過延遲工具呼叫）。"
      - "送出精簡的成果。"
    anchor_type: 設計參數
    importance: 2
    status: normal
  - id: c6
    role: evaluation
    text: 「每個 Run 只有三種合法收尾，其中之一是保持沉默」的設計，正是判斷力在架構層的落點
    source_quotes:
      - "前面「每個 Run 只有三種合法收尾，其中之一是保持沉默」的設計，正是判斷力在架構層的落點"
    anchor_type: 部落格判斷
    importance: 3
    status: normal
  - id: c7
    role: mechanism
    text: 在 System Prompt 裡讓「什麼都不做」成為合法選項：明確定義代理的責任車道（Lane），並強調不確定這件事歸不歸你管的時候，保持沉默或先問一句，遠勝過亂猜亂做
    source_quotes:
      - "**在 System Prompt 裡讓「什麼都不做」成為合法選項。** 明確定義代理的責任車道（Lane），並強調「不確定這件事歸不歸你管的時候，保持沉默或先問一句，遠勝過亂猜亂做」。"
    anchor_type: 設計參數
    importance: 2
    status: normal
  - id: c8
    role: mechanism
    text: 建立「人類反應記憶」閉環：記錄每次主動出手後人類的反應（感謝、糾正，還是已讀不回），下次遇到類似情境、準備出手之前先查閱這份紀錄
    source_quotes:
      - "**建立「人類反應記憶」閉環。** 記錄每次主動出手後人類的反應：是感謝、糾正，還是已讀不回（Ignored）。下次遇到類似情境、準備出手之前，先查閱這份紀錄。"
    anchor_type: 設計參數
    importance: 3
    status: normal
  - id: c9
    role: mechanism
    text: 兩段式雜訊過濾：先用便宜的小模型擋掉低訊號通知，避免主模型長期泡在雜訊裡、被誘發去亂做事
    source_quotes:
      - "**兩段式雜訊過濾。** 先用前面提過的 System 1 小模型擋掉低訊號通知，避免主模型長期泡在雜訊裡、被誘發去亂做事。"
    anchor_type: 設計參數
    importance: 3
    status: normal
  - id: c10
    role: mechanism
    text: 用 Evals 量化通知的噪音比（Anthropic）：建立專門的評估集，量測該通知的有沒有漏掉（Recall）以及不該吵的有沒有閉嘴（Precision），而不是憑感覺調 Prompt
    source_quotes:
      - "**用 Evals 量化通知的噪音比**（Anthropic）。建立專門的評估集，量測兩件事：該通知的有沒有漏掉（Recall），以及不該吵的有沒有閉嘴（Precision），而不是憑感覺調 Prompt。"
    anchor_type: 設計參數
    importance: 3
    status: normal
  - id: c11
    role: evaluation
    text: 記憶會不會腐爛、代理懂不懂得閉嘴，這兩件事沒有一次到位的解法，只能讓代理從安靜起步，靠人類反應與評估數據慢慢賺取主動權
    source_quotes:
      - "真正難的部分已經不在基礎設施，而在記憶會不會腐爛、代理懂不懂得閉嘴。這兩件事沒有一次到位的解法，只能讓代理從安靜起步，靠人類反應與評估數據慢慢賺取主動權。"
    anchor_type: 部落格判斷
    importance: 3
    status: normal
  - id: c12
    role: evaluation
    text: 站內的 The Tasteful Agent 從評測角度討論過同一件事：任務做完不代表中途的決策有品味
    source_quotes:
      - "從評測角度討論過同一件事：任務做完不代表中途的決策有品味。"
    anchor_type: 部落格判斷
    importance: 5
    status: normal
```

## 名詞補充（通用知識，非 blog 內容）

- Recall／Precision：分類評估指標。Recall 是「該抓的有多少被抓到」，Precision 是「抓到的裡面有多少是真的該抓」。
