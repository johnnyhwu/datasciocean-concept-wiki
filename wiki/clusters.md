# 觀念庫圖譜聚落與跨文章樞紐（程式產生，不手改）

有效觀念卡：**184** 張｜圖譜連線：**515** 條｜跨文章聚落：**1** 個｜單篇聚落：**1** 個

## 1. 高跨文章橋接樞紐（最適合當跨論文綜述 Blog／大片核心）

依「連到的外部文章數」排序，顯示連通度最高的節點（至少連到 2 篇以上外部文章）：

| 樞紐卡 id | 連到外部文章數 | 跨篇鄰居數 | 總度數 | 一句話論點 | 跨篇鄰居卡 |
|---|---|---|---|---|---|
| `context-chunk-keep-offload-compress-delete` | 9 | 10 | 11 | context 滿了，要決定對哪一塊做什麼：之後要逐字用到而且不大的，留在 context；之後要逐字用到但很大的，存到檔案，context 只留指標，要用時再 grep；只需要大意的，壓成摘要；已經沒用的，直接刪；結構固定、常常只改一小處的，原地編輯 | agent-cost-cache-read-dominates, always-on-sleep-wake-event-inbox, claude-code-extension-and-context, compaction-threshold-escape-valve, context-mgmt-survival-staged-elision, discard-history-relevance-at-the-time …（共 10） |
| `baseline-who-built-it` | 9 | 9 | 13 | 任何「新做法 A 贏過舊做法 B」的結果，都等於方法本身的功勞，加上 B 被做得多弱；當 B 是提案者自己設計的，第二項常被低估 | decisionrag-speedup-deployment-fairness, jev-speedup-claims-confounds, parsebench-leaderboard-discount, pg-results-and-expert-graph-collapse, ragu-results-peeling-confounds, rrsi-results-transfer-over-evolve …（共 9） |
| `ragu-results-peeling-confounds` | 8 | 9 | 14 | 把 RAGU 的實驗混淆變因一層層剝掉之後，扣掉答案格式，RAGU 對 HippoRAG 2 是追平或落後、沒有任何一項贏；整套 GraphRAG 相對於純向量檢索（NaiveRAG）的淨貢獻只有 1.2 到 4.3 pp；最漂亮的 cross-over 敘事拆開來看，主要是對手掉下去，不是它爬上來 | baseline-who-built-it, clm-results-tight-budget-not-across-the-board, decisionrag-results-gain-source, jev-speedup-claims-confounds, jevact-results-gain-source, multihop-vector-vs-graphrag-pain-points …（共 9） |
| `judgment-skill-hard-rules-tool-code` | 8 | 9 | 13 | 需要判斷的交給模型或 skill，絕對不能違反的寫進 tool 程式碼，固定的機械式步驟留給一般程式碼 | agent-skill-fixes-slips-not-judgment, always-on-security-insider-threat, claude-code-permission-blast-radius, harness-component-cost-tiers, jevact-pre-execution-gate, policy-split-derive-questions-rules …（共 9） |
| `single-loop-progressive-disclosure` | 8 | 9 | 13 | 當初拆 subagent 的主要理由，是「所有專業知識塞進一個 prompt 會太長」；知識改成按需載入之後，這個理由就不成立了 | activesaddler-failure-pattern-arms, always-on-memory-anti-rot, claude-code-agentic-loop-and-tools, claude-code-extension-and-context, evoontology-query-over-prompt-stuffing, harness-component-ablations …（共 9） |
| `evoontology-query-over-prompt-stuffing` | 8 | 8 | 12 | 知識該不該整包塞給 agent，取決於量有多大。可操作的判準是：任何要給 agent 的領域知識，只要量大到可能超出單輪任務需要的範圍，就該做成「agent 可以主動查、按需展開」的工具，而不是無條件塞進系統提示 | activesaddler-failure-pattern-arms, agent-skill-procedural-anchor, always-on-memory-anti-rot, harness-component-cost-tiers, pg-local-subgraph-vs-full-graph, relevance-vs-redundancy-compression …（共 8） |
| `propose-validate-reject-evolution-loop` | 8 | 8 | 11 | blog 認為 Procedural Graphs 最值得帶走的不是圖，而是它的改進迴圈——「提案、獨立驗證集把關、被拒記錄回灌」：讓 LLM 提出對文字資產（prompt、規則、skill、圖）的修改，用沒看過的資料量化新舊版本、沒變差才採用，被拒的記下來下次提案時一併給它看；這個做法與圖無關，任何可編輯的文字資產都能套 | clm-text-steering-and-skill-evolution, ctx2skill-cross-time-replay, evoontology-evolution-loop-gate-first, harness-tuning-controlled-experiment, rrsi-proposal-acceptance-guardrails, selfindex-validation-gate …（共 8） |
| `skillopt-blind-acceptance-gate` | 7 | 8 | 11 | SkillOpt 整套設計裡最重要的工程紀律是資料隔離：優化器只能看到訓練集 D_tr 的執行軌跡，候選技能必須在它完全看不到的 D_sel 上，平均分數嚴格大於目前技能才被接受，平手不算 | adaptive-data-reuse-winners-curse, clm-text-steering-and-skill-evolution, evoontology-evolution-loop-gate-first, propose-validate-reject-evolution-loop, rrsi-proposal-acceptance-guardrails, selfindex-validation-gate …（共 8） |
| `intermediate-results-out-of-context` | 6 | 7 | 11 | 模型每一輪都要把前面的全部內容重新讀一遍，所以進了上下文的每個 token，之後每一輪都要再付一次錢；讓大量的中間資料留在模型之外，是最直接的省法 | agent-cost-cache-read-dominates, context-chunk-keep-offload-compress-delete, context-edit-cost-by-position, context-mgmt-survival-staged-elision, harness-tax-three-cost-sinks, long-docs-selective-reading …（共 7） |
| `jevact-pre-execution-gate` | 6 | 7 | 11 | LLM agent 說錯一句話，下一輪還能更正；做錯一件事就難了。JevAct 在 agent「提出動作」和「執行動作」之間加了一道閘門，只攔兩類難以挽回的動作：寫入型工具呼叫（write call，會改變資料庫的呼叫），以及放棄或轉接真人（hand-off）；上線時 Kev 只有在很有把握時才擋下，並附上回饋，讓 agent 在有限次數內修正 | always-on-deferred-approval-toctou, claude-code-permission-blast-radius, confidence-three-metrics, jev-cascade-overview, jev-decision-layer-overview, judgment-skill-hard-rules-tool-code …（共 7） |
| `harness-tuning-controlled-experiment` | 6 | 7 | 10 | 調校 Agent 要像做受控實驗：把流程工具問題（INV）和領域專業知識問題（DOM）分開修補；每條新改動都要能指認出軌跡出錯的瞬間，沒證據就維持原外殼（KEEP_BASE）；一次改多處、無法隔離功勞時，誠實標記 confounded 或 NO_ENTRY，絕不把假因果寫進團隊知識庫 | activesaddler-curriculum-overview-results, activesaddler-failure-pattern-arms, adaptive-data-reuse-winners-curse, evoontology-evolution-loop-gate-first, harness-design-conditional-system, propose-validate-reject-evolution-loop …（共 7） |
| `verifier-expected-value-vs-argmax` | 6 | 7 | 10 | LLM 打分數時內部的信念是連續的，是 argmax 把它壓扁的；把 argmax 換成期望值，平手率從 27% 降到 0%，排序能力就回來了 | bradley-terry-pairwise-preference, cer-critical-token-confidence, confidence-three-metrics, jev-cascade-overview, rlcd-proper-scoring-reward, shared-context-batched-judgments …（共 7） |
| `clm-text-steering-and-skill-evolution` | 6 | 7 | 9 | 既然 context 管理變成模型自己的行為，想改變它的策略，不必改 harness 程式，直接用文字告訴模型就行；再進一步，讓另一個模型看 agent 的成功與失敗紀錄，自動把這段文字改寫得更好，一輪輪重複；演化的目標是模型權重和 harness 都不動，只搜尋「哪段文字讓 agent 平均得分最高」 | agent-skill-distill-from-successes, ctx2skill-self-play-method, propose-validate-reject-evolution-loop, skillopt-blind-acceptance-gate, skillopt-overview, skillorchestra-skill-handbook …（共 7） |
| `decisionrag-tree-navigation-decision-model` | 6 | 6 | 10 | 檢索器漏掉的段落，生成答案的 LLM 再強也看不到；DecisionRAG 的做法是乾脆不讓檢索器先篩：把語料整理成一棵樹，從上往下每一層都由一個模型判斷哪些分支值得往下翻，而且全程不生成任何 token | corpusmap-entity-map-method, jev-decision-layer-overview, jevmem-small-scorer-controls-memory, rag-planner-single-round-vs-agentic, universalrag-router-design-and-rollout, videojev-candidate-scoring |
| `jev-speedup-claims-confounds` | 6 | 6 | 10 | Jev 官方最常被引用的快 193.6 倍、便宜 444.6 倍，是官網上的最佳案例（best case），不是平均值；任何效能對比數字出現之前，先問三個問題：分母怎麼選的？評測方法本身有沒有讓某一方吃虧？參考答案的選擇會不會系統性偏袒某一方？ | baseline-who-built-it, compaction-savings-assumed-discount, decisionrag-speedup-deployment-fairness, parsebench-leaderboard-discount, ragu-results-peeling-confounds, videojev-speedup-vs-thinking |
| `subagent-boundary-lossy-handoff` | 6 | 6 | 10 | 多 subagent 架構的毛病很多，但最根本的是每次交接都經過一份別人寫的摘要，被省略的細節就此消失 | claude-code-extension-and-context, discard-history-relevance-at-the-time, handoff-readiness-signals-external-judge, harness-component-ablations, persistent-agent-goal-engineering, six-field-handoff-note |
| `context-edit-cost-by-position` | 6 | 6 | 8 | 改 context 的成本由位置決定：成本幾乎就是「要重算的 token 數加生成的 token 數」，編輯越靠前，要重算的越多 | always-on-sleep-wake-event-inbox, compaction-savings-assumed-discount, compaction-threshold-escape-valve, intermediate-results-out-of-context, planning-scaffold-vs-brake, prompt-repetition-free-lunch-latency |
| `shared-context-batched-judgments` | 6 | 6 | 8 | 多題共用一個 context 時，題目之間彼此看不到，但所有候選都寫在同一個 context 裡，每一題都是在「看過全部對手」的條件下作答，有更好的候選在場時，原本看起來還不錯的候選分數就會被壓低；再用「位置編號重疊 + 遮罩」消除題目順序偏差 | confidence-three-metrics, jevmem-small-scorer-controls-memory, pairwise-eval-swap-order-twice, single-pass-wide-cheap-not-deep, verifier-expected-value-vs-argmax, videojev-candidate-scoring |
| `confidence-three-metrics` | 6 | 6 | 7 | 評估一個會給信心的分類器，要分三件事看：準確度看判決對不對；AUROC 只看 q 的順序；Brier 與 NLL 看 q 的數字大小；而溫度縮放（一種校準）只動數字這一件，二選一時不動排序與判決 | cer-process-confidence-weighted-voting, jevact-pre-execution-gate, jevmem-small-scorer-controls-memory, rlcd-proper-scoring-reward, shared-context-batched-judgments, verifier-expected-value-vs-argmax |
| `tree-routing-bounded-by-node-descriptions` | 6 | 6 | 7 | 上層做決定時，審查員只看得到節點的短描述，看不到底下的內容；描述看不出某個分支有答案，那個分支就會被剪掉，而且救不回來，所以描述的品質直接決定整個系統的召回上限 | agent-skill-library-precision-vs-success, discard-history-relevance-at-the-time, rag-planner-single-round-vs-agentic, single-loop-progressive-disclosure, skill-granularity-match-orchestrator, universalrag-router-design-and-rollout |

## 2. 跨文章連通聚落（Connected Components，涵蓋 ≥ 2 篇文章）

### 聚落 1：以 `ragu-results-peeling-confounds` 為中心（179 張卡，橫跨 41 篇文章）

- **涵蓋文章**：`active-saddler`, `agent-baton`, `always-on-agents`, `bitter-lesson-tool-calling`, `cer`, `cerebras-rag`, `claude-code`, `coding-agents-spend-your-money`, `context-language-models`, `corpusmap`, `ctx2skill`, `decision-rag`, `demystifying-agent-skills`, `evoontology`, `harness-design-coding-agents`, `harness-tax`, `harness2`, `is-bash-all-you-need`, `jev-as-a-judge`, `jev-mem`, `jev-overview`, `jevact`, `llm-as-a-verifier`, `no-need-long-context`, `parsebench`, `persona-aware-d2s`, `procedural-graphs`, `prompt-repetition`, `ragu`, `rrsi`, `sag`, `self-index`, `skill-state`, `skillopt`, `skillorchestra`, `skillzip`, `subagent-fold`, `tasteful-agent`, `universal-rag`, `videojev`, `vision-as-a-tool`
- **成員卡（依連線度排序）**：
  - `ragu-results-peeling-confounds`（來源：`ragu`）— 把 RAGU 的實驗混淆變因一層層剝掉之後，扣掉答案格式，RAGU 對 HippoRAG 2 是追平或落後、沒有任何一項贏；整套 GraphRAG 相對於純向量檢索（NaiveRAG）的淨貢獻只有 1.2 到 4.3 pp；最漂亮的 cross-over 敘事拆開來看，主要是對手掉下去，不是它爬上來
  - `baseline-who-built-it`（來源：`is-bash-all-you-need`）— 任何「新做法 A 贏過舊做法 B」的結果，都等於方法本身的功勞，加上 B 被做得多弱；當 B 是提案者自己設計的，第二項常被低估
  - `judgment-skill-hard-rules-tool-code`（來源：`subagent-fold`）— 需要判斷的交給模型或 skill，絕對不能違反的寫進 tool 程式碼，固定的機械式步驟留給一般程式碼
  - `single-loop-progressive-disclosure`（來源：`subagent-fold`）— 當初拆 subagent 的主要理由，是「所有專業知識塞進一個 prompt 會太長」；知識改成按需載入之後，這個理由就不成立了
  - `evoontology-query-over-prompt-stuffing`（來源：`evoontology`）— 知識該不該整包塞給 agent，取決於量有多大。可操作的判準是：任何要給 agent 的領域知識，只要量大到可能超出單輪任務需要的範圍，就該做成「agent 可以主動查、按需展開」的工具，而不是無條件塞進系統提示
  - `context-chunk-keep-offload-compress-delete`（來源：`context-language-models`）— context 滿了，要決定對哪一塊做什麼：之後要逐字用到而且不大的，留在 context；之後要逐字用到但很大的，存到檔案，context 只留指標，要用時再 grep；只需要大意的，壓成摘要；已經沒用的，直接刪；結構固定、常常只改一小處的，原地編輯
  - `intermediate-results-out-of-context`（來源：`is-bash-all-you-need`）— 模型每一輪都要把前面的全部內容重新讀一遍，所以進了上下文的每個 token，之後每一輪都要再付一次錢；讓大量的中間資料留在模型之外，是最直接的省法
  - `jevact-pre-execution-gate`（來源：`jevact`）— LLM agent 說錯一句話，下一輪還能更正；做錯一件事就難了。JevAct 在 agent「提出動作」和「執行動作」之間加了一道閘門，只攔兩類難以挽回的動作：寫入型工具呼叫（write call，會改變資料庫的呼叫），以及放棄或轉接真人（hand-off）；上線時 Kev 只有在很有把握時才擋下，並附上回饋，讓 agent 在有限次數內修正
  - `propose-validate-reject-evolution-loop`（來源：`procedural-graphs`）— blog 認為 Procedural Graphs 最值得帶走的不是圖，而是它的改進迴圈——「提案、獨立驗證集把關、被拒記錄回灌」：讓 LLM 提出對文字資產（prompt、規則、skill、圖）的修改，用沒看過的資料量化新舊版本、沒變差才採用，被拒的記下來下次提案時一併給它看；這個做法與圖無關，任何可編輯的文字資產都能套
  - `skillopt-blind-acceptance-gate`（來源：`skillopt`）— SkillOpt 整套設計裡最重要的工程紀律是資料隔離：優化器只能看到訓練集 D_tr 的執行軌跡，候選技能必須在它完全看不到的 D_sel 上，平均分數嚴格大於目前技能才被接受，平手不算
  - `decisionrag-tree-navigation-decision-model`（來源：`decision-rag`）— 檢索器漏掉的段落，生成答案的 LLM 再強也看不到；DecisionRAG 的做法是乾脆不讓檢索器先篩：把語料整理成一棵樹，從上往下每一層都由一個模型判斷哪些分支值得往下翻，而且全程不生成任何 token
  - `harness-tuning-controlled-experiment`（來源：`harness2`）— 調校 Agent 要像做受控實驗：把流程工具問題（INV）和領域專業知識問題（DOM）分開修補；每條新改動都要能指認出軌跡出錯的瞬間，沒證據就維持原外殼（KEEP_BASE）；一次改多處、無法隔離功勞時，誠實標記 confounded 或 NO_ENTRY，絕不把假因果寫進團隊知識庫
  - `jev-speedup-claims-confounds`（來源：`jev-overview`）— Jev 官方最常被引用的快 193.6 倍、便宜 444.6 倍，是官網上的最佳案例（best case），不是平均值；任何效能對比數字出現之前，先問三個問題：分母怎麼選的？評測方法本身有沒有讓某一方吃虧？參考答案的選擇會不會系統性偏袒某一方？
  - `subagent-boundary-lossy-handoff`（來源：`subagent-fold`）— 多 subagent 架構的毛病很多，但最根本的是每次交接都經過一份別人寫的摘要，被省略的細節就此消失
  - `verifier-expected-value-vs-argmax`（來源：`llm-as-a-verifier`）— LLM 打分數時內部的信念是連續的，是 argmax 把它壓扁的；把 argmax 換成期望值，平手率從 27% 降到 0%，排序能力就回來了
  - `bash-vs-typed-tools-results`（來源：`is-bash-all-you-need`）— 只給 agent 一個 bash shell，比只給 typed tools，在兩個企業工作 benchmark 上分數反而更高，而且用更少 token；方向可信，幅度不能直接搬
  - `clm-text-steering-and-skill-evolution`（來源：`context-language-models`）— 既然 context 管理變成模型自己的行為，想改變它的策略，不必改 harness 程式，直接用文字告訴模型就行；再進一步，讓另一個模型看 agent 的成功與失敗紀錄，自動把這段文字改寫得更好，一輪輪重複；演化的目標是模型權重和 harness 都不動，只搜尋「哪段文字讓 agent 平均得分最高」
  - `compaction-threshold-escape-valve`（來源：`harness-tax`）— Claude Code 搭 Opus 5.5 在 15 道 TB4 題目上調整壓縮門檻，把門檻從預設的 167K 調低到 100.8K 或 64.8K 都沒有省到錢：兩種提早壓縮都明顯變慢，100.8K 明顯變貴，64.8K 的成功率明顯下降；壓縮是上下文快爆掉時的逃生閥，不是省錢鈕
  - `discard-history-relevance-at-the-time`（來源：`skill-state`）— 要不要丟掉歷史，關鍵問題不是模型夠不夠強，而是相關性能不能在資訊出現的當下就被正確判斷；架構如果拿掉了「回頭核對原始資料」這條路，就等於把賭注全押在當下的判斷上
  - `evoontology-evolution-loop-gate-first`（來源：`evoontology`）— 自我演化系統的四步循環是 diagnose（找反覆失敗模式）、attribute（先分類問題屬於哪個子系統）、patch（局部修補、一次只動一層）、gate（配對驗證，候選與父版本同條件比較）；其中 gate 是整個骨架裡最不能省的一步，對任何想做「agent 自我優化知識庫或 skill 庫」的系統，可以直接借用的優先順序是先確保有一個嚴謹的驗收閘門，再談怎麼把 diagnose 與 attribute 做細
  - `harness-component-ablations`（來源：`harness-tax`）— 在 Codex 裡一次只改一個外殼元件，24 組比較沒有任何一組的成功率出現可偵測的變化，但其中一部分改動大幅影響成本：加入鼓勵自動派工 Subagent 的指令讓成本變成原版的 3.0 到 24.1 倍，把工具輸出截緊則省到了錢
  - `jev-decision-layer-overview`（來源：`jev-overview`）— Jev 想補的空隙是真的存在的：傳統分類器太死板，直接叫 LLM 又慢又貴還不可靠，Jev 想同時拿到 LLM 的彈性跟分類器的速度、成本、型別安全；但官方宣稱的「不會產生幻覺」只保證輸出格式合法，不保證答案正確
  - `rrsi-proposal-acceptance-guardrails`（來源：`rrsi`）— RRSI 想管住 harness 自動進化的過擬合：它不限制 harness 能改什麼，而是管「怎麼提出修改」（提案端 A、B、C）和「哪些修改可以被留下」（篩選端 D、E、F、G），用一整包規則降低過擬合
  - `always-on-sleep-wake-event-inbox`（來源：`always-on-agents`）— Always-on 是使用者的體感，休眠才是系統的常態：常駐代理絕大部分時間都在休眠、Token 消耗是零，只有事件抵達或計時器到期時才醒來執行一個回合（Run），結束後馬上沉睡
  - `claude-code-permission-blast-radius`（來源：`claude-code`）— 一個能無人看管地執行任意 shell 指令、修改檔案的 Agent，需要一層不能單純仰賴模型「每次都猜對」的安全機制；目標不是讓 Agent 完全不可能犯錯，而是讓犯錯的代價變得低廉且可逆，使迴圈得以持續運作，而不需要人類在每一次失誤時都出手介入
  - `clm-context-as-editable-file`（來源：`context-language-models`）— CLM 把模型當前的 context 鏡像成一個檔案，模型用 Bash 想改哪裡就改哪裡，改完立刻同步回它的 live context（下一輪真正餵給模型的那份 context）。何時做與怎麼做是兩件事，過去的方法把其中一件或兩件鎖在人手裡，CLM 兩件都交給模型
  - `clm-results-tight-budget-not-across-the-board`（來源：`context-language-models`）— 可以相信的是「緊預算下，CLM 以較低成本達到相當或稍好的準確率」，不能相信的是論文摘要給人的那種「全面大幅領先」的印象；blog 把論文摘要的宣稱逐列換成乾淨版本，表中每一列，論文摘要用的都是當下最好看的相對值或設定
  - `context-edit-cost-by-position`（來源：`context-language-models`）— 改 context 的成本由位置決定：成本幾乎就是「要重算的 token 數加生成的 token 數」，編輯越靠前，要重算的越多
  - `context-mgmt-survival-staged-elision`（來源：`harness-design-coding-agents`）— 上下文管理的價值主要是「不爆窗」：SWE-Bench 上，T1 到 T4 管理策略相對無管理 T0 的平均成功率優勢，從 32k 視窗的 +35.7 pp 收斂到 128k 的 +2.7 pp，T0 的爆窗率降多少，優勢就收斂多少；而在準確率相近的管理策略中，先免費省略、再呼叫摘要的分階段 T4 最省錢
  - `harness-component-cost-tiers`（來源：`harness2`）— 外殼設計要做「成本分層」，別再把所有規矩都往 System Prompt 塞：有明確觸發情境的流程做成按需載入的 Skill，重複的格式清洗與輸出驗收交給確定性腳本，屢教不改的行為改用中介層程式攔截，常駐提示留作最後手段
  - `harness-tax-success-model-cost-harness`（來源：`harness-tax`）— 固定模型、只換執行外殼，成功率幾乎不變，成本卻常有可偵測的差異：在 72 組同模型對照中，成本差異可偵測的有 51 組（Holm 校正後 37 組），成功率只有 2 組（校正後 0 組）；能力幾乎由模型決定，帳單則是模型和外殼都有份
  - `harness-tax-three-cost-sinks`（來源：`harness-tax`）— 同一個模型換外殼多付的錢，各有各的燒法：短任務多付的通常是沒用到的工具定義，長任務多付的是反覆重送的歷史，遇到愛派工的模型，還要再加上 Subagent 的重複勞動
  - `jev-cascade-overview`（來源：`jev-as-a-judge`）— 用 JEV 的最大標籤機率 q 當信心，沿著「有把握就採用、沒把握就轉給 GPT-6」分流，在答案能從文字讀出的任務上又準又省，在難任務與新任務上，門檻選對時準確度不掉、但省得有限
  - `jevact-results-gain-source`（來源：`jevact`）— 增益主要來自程式檢查；Kev 的額外貢獻依 agent 而定；Telecom 的大幅進步要打折看
  - `policy-split-derive-questions-rules`（來源：`jevact`）— 把「能不能做」拆成程式算得出的事實、模型讀得出的意圖、規則組得起來的邏輯，各交給擅長的一方
  - `ptc-batching-vs-reach`（來源：`is-bash-all-you-need`）— Bash 與 PTC 都能把多個動作合成一次模型呼叫，它們的真正差別是能碰到什麼環境；PTC 是折衷：比只給 typed tools 省 token，分數大致持平，整體輸給 Bash，其中有一部分可能只是目錄覆蓋不夠
  - `retrieval-recall-not-answer-quality`（來源：`ragu`）— 檢索指標好不等於答案好：Evidence Recall 只測「該撈的撈到沒有」，完全不測「不該撈的有沒有撈進來」；只盯著 recall 類指標（撈回率、hit rate）會系統性地把系統推向「撈更多」，而最終答案品質可能不動甚至下降，所以至少要同時看 context precision，最好直接看 end-to-end 的答案指標
  - `shared-context-batched-judgments`（來源：`decision-rag`）— 多題共用一個 context 時，題目之間彼此看不到，但所有候選都寫在同一個 context 裡，每一題都是在「看過全部對手」的條件下作答，有更好的候選在場時，原本看起來還不錯的候選分數就會被壓低；再用「位置編號重疊 + 遮罩」消除題目順序偏差
  - `skillopt-overview`（來源：`skillopt`）— blog 總結 SkillOpt 真正主張的，是一種思維上的轉變：提示詞/技能的迭代，不該是黑盒子式的試錯，而應該是一套真正的優化管線，擁有深度學習領域早已視為理所當然的紀律——用成批的證據取代單一的軼事、用有界的步伐取代不受約束的重寫、用真正盲測的驗證切分取代憑感覺判斷，再加上一個較長時程的機制，防止短期的補丁侵蝕掉先前學到的教訓
  - `skillstate-state-replaces-history`（來源：`skill-state`）— SKILL.state 把「現在的世界狀態」和「歷史文字」分開，prompt 就不再隨步數變長：模型每一步只看任務指令、結構化狀態、最新觀察，思考過程用完就丟，整體成本從隨步數平方成長，變成線性成長
  - `stateful-and-budget-matched-controls`（來源：`skill-state`）— Stateful 是最關鍵的對照組，只有這一組比較，才真正驗證了「丟掉歷史」這個決定有沒有價值；預算對齊控制組則專門排除「贏只是因為 prompt 比較短」，證明贏的是「結構化」，而不只是「變短」，這個方法論比論文的核心主張更值得留在腦子裡
  - `subagent-fold-eval-gated-migration`（來源：`subagent-fold`）— 遷移的原則是一次只改一件事，每一步都用 eval 確認沒有退步；要不要折，由分數決定，不由直覺決定
  - `activesaddler-curriculum-overview-results`（來源：`active-saddler`）— 外殼一演化，題目的價值就跟著變；ActiveSaddler 只換掉選題，就在同一個優化器、同一份 rollout 預算下，比固定隨機順序多拿 4.4 pp（GAIA2）與 7.5 pp（TB2），選題本身就是一個優化維度
  - `activesaddler-failure-pattern-arms`（來源：`active-saddler`）— 把選題的臂切在失敗症狀層級，而不是任務類別或單一題目：一個失敗模式可以橫跨多道題彙整證據，粒度夠細能隔離出具體的修復機會、又夠精簡追得動；用它選題，抽到仍未解決題目的輪次比例在 GAIA2 與 TB2 都明顯領先類別臂與單題臂
  - `adaptive-data-reuse-winners-curse`（來源：`rrsi`）— 每一輪的決定都建立在同一批題目的結果上，這批題目的分數就不再可信；再加上每輪都從有雜訊的分數裡挑最高的（贏家詛咒），什麼都沒改進，看起來也會進步，而且看的次數越多，假進步越大
  - `agent-cost-cache-read-dominates`（來源：`coding-agents-spend-your-money`）— 在 OpenHands 上跑 SWE-bench 的 coding agent，成本幾乎完全由 input token 驅動，input 與 output 比例是 153.85 比 1；帳單的主角是 cache read 而不是 output，雖然 output token 的單價大約是 cache read 的 80 倍
  - `agent-skill-distill-from-successes`（來源：`demystifying-agent-skills`）— 來源案例的組成對 skill 的成敗很關鍵：在兩種 agent、三個基準的比較裡，以成功案例為主、標明成敗的 skill 穩定贏過什麼都不給；只用失敗案例做的，全部輸
  - `compaction-savings-assumed-discount`（來源：`no-need-long-context`）— 論文宣稱短視窗省 4 到 8 倍，在現行商業 API 下不成立：倍數幾乎全來自假設 16K 視窗打兩折，照官方價實算，Opus 4.5 省 1.3 倍，GPT 5.6 Sol 反而貴 21%
  - `confidence-three-metrics`（來源：`jev-as-a-judge`）— 評估一個會給信心的分類器，要分三件事看：準確度看判決對不對；AUROC 只看 q 的順序；Brier 與 NLL 看 q 的數字大小；而溫度縮放（一種校準）只動數字這一件，二選一時不動排序與判決
  - `corpusmap-entity-map-method`（來源：`corpusmap`）— CorpusMap 離線把文件之間「誰跟誰有關」先算好：把反覆出現的人、專案、事件解析成實體，每個實體寫成一頁 Entity Page，再連到所有提到它的文件；查詢時 agent 沿著這些連結跳，不必每題重新發現同樣的關係
  - `ctx2skill-cross-time-replay`（來源：`ctx2skill`）— 自我演化的系統很容易走向過擬合或對抗性崩潰，不能盲目信任最後一個版本；Ctx2Skill 在演化過程裡動態建立「基本功題庫」與「極限挑戰題庫」的雙重會考，用乘法公式挑出最穩健的版本，而不是只看單一指標的分數
  - `decisionrag-speedup-deployment-fairness`（來源：`decision-rag`）— 和 reranker、GPT-5 重排比的加速，部署條件不對等，只能當參考；同一棵樹上把逐字生成換成判斷的那組比較才乾淨，準確度互有勝負，延遲差 34 到 145 倍
  - `entity-resolution-not-clustering`（來源：`ragu`）— 去重（entity resolution）跟分群（clustering）其實是兩種性質不同的任務；blog 對 RAGU 的評價是，DBSCAN 在這裡不是必要的，「門檻加 union-find」能做到同樣的事，而且更好調、更好 debug
  - `graph-vs-vector-clustering-modularity`（來源：`ragu`）— 社群偵測就是分群，只是輸入是圖而不是向量，差別在用什麼定義「像」：向量分群（k-means / DBSCAN）的「像」是向量距離近（語意相似），會分到一起的是同類的東西；圖分群（Leiden）的「像」是連得多（結構相關），會分到一起的是有關係的東西；向量分群給你「分類」，圖分群給你「主題」
  - `jevmem-read-plan-expand-stop`（來源：`jev-mem`）— Jev-Mem 的讀取是「訂計畫、逐輪展開、判斷停止」的迴圈：出發前只看問題，就決定好開哪幾種邊、每種邊有幾張票、最多走幾層；每輪沿邊找鄰居、Jev 打分、只留前 10 名；每輪開始前，「證據夠了」或「再找也沒用」就停。一條規則防找太少、一條防找不停，再加上硬上限兜底
  - `jevmem-small-scorer-controls-memory`（來源：`jev-mem`）— agent 記憶裡的這些判斷，答案都是「是／否」或一個分數，不是一段文字；判斷很多、又卡在使用者要等的路上，blog 認為這正好是一個只會打分數的小模型能接手的工作。Jev-Mem 的主張是把這些判斷全部交給一個只輸出 0 到 1 之間的分數的小模型 Jev，大 LLM 只在最後負責寫答案
  - `llm-patch-validation-format-not-semantics`（來源：`skill-state`）— 驗證只擋得住格式：任何「LLM 產生結構化輸出、程式自動套用」的設計，都要記得驗證擋不住「格式對、內容錯」
  - `rag-planner-single-round-vs-agentic`（來源：`cerebras-rag`）— Planner 負責路由，不負責思考夠不夠：LLM 被用來動態決定「這次該用哪些工具」，但整條處理線是決策一次、平行執行一次、synthesis 一次，沒有「證據不夠、回頭再查一輪」的迴圈，本質上是單輪 pipeline，不是 agentic loop
  - `rlcd-proper-scoring-reward`（來源：`jev-overview`）— RLCD 想解決的不是「LLM 沒有機率值」，而是「RLHF 這個訓練過程，把原本還算誠實的機率值訓練壞了」；它的 reward 不是由另一個模型的主觀判斷給的，而是直接用一條數學公式（proper scoring rule），根據猜的機率和實際發生的結果計算出來，讓模型在誠實報告自己真實機率的時候拿到的期望分數最高
  - `selfindex-validation-gate`（來源：`self-index`）— SELF-INDEX 最實用的設計是「選擇性修訂加驗證閘門」：消融實驗顯示把整個驗證機制拿掉，效果甚至比原始索引還差，所以把關不是加分項，而是讓整套機制成立的前提
  - `single-pass-wide-cheap-not-deep`（來源：`jev-overview`）— 拆解子問題時，不能只拆到「主題夠窄」，還要拆到判斷本身夠淺：凡是需要「先計算、先比較、先排除干擾」這類前置推理的部分，應該用自己的程式碼先做完，只把「最後一步、不需要中間推理的判斷」留給 Jev 這類沒有思維鏈能力的單次前向傳播模型
  - `six-field-handoff-note`（來源：`no-need-long-context`）— 壓縮 Agent 對話時，好的交接單要寫成給下一班的工作簡報，而不是按時間記的流水帳摘要；舊對話是真的直接丟掉，漏寫的線索就回不來了
  - `skillzip-typed-contract-coverage-constraint`（來源：`skillzip`）— SkillZip 先把 skill 文字解析成一份「打了型別的合約」，再用「定義一次、到處引用」的邏輯把重複的部分收斂掉，同時用一條硬性規則保證原本每一條規則的意思壓縮完都還找得到；整個瘦身過程不跑任何一次任務去驗證，論文稱這個特性為 evaluation-free
  - `skillzip-zip-on-write-prevent-redundancy`（來源：`skillzip`）— 論文的 takeaway 是「redundancy is cheaper to prevent than to remove」：冗餘「預防」比「事後清除」便宜；SkillZip 的持續壓縮模式 Zip-on-Write 在新增時就順手整理，越早開啟效果越好，不用等膨脹了才回頭處理
  - `taste-fork-outcome-labels`（來源：`tasteful-agent`）— 同一個任務的多次嘗試，在中途分歧之前完全相同，最後的結果就是岔路口那個決策的標籤：軌跡的後半段，就是前半段決策的答案卷
  - `toolset-vs-bash-capability-crossover`（來源：`harness-design-coding-agents`）— 工具集與 Bash 之間有交叉點：對 Nemotron-3 30B，預定義工具集讓成功率在 SWE-Bench 提升 15.0 個百分點、Terminal-Bench 提升 10.1 個百分點；到了 Nemotron-3 550B 情況翻轉，純 Bash 在 SWE-Bench 成功率提升 3.6 個百分點、Terminal-Bench 提升 5.6 個百分點，成本分別下降 53% 與 30%
  - `tree-routing-bounded-by-node-descriptions`（來源：`decision-rag`）— 上層做決定時，審查員只看得到節點的短描述，看不到底下的內容；描述看不出某個分支有答案，那個分支就會被剪掉，而且救不回來，所以描述的品質直接決定整個系統的召回上限
  - `activesaddler-cost-per-patch-vs-accuracy`（來源：`active-saddler`）— 動態選題的帳要這樣算：ActiveSaddler 每個補丁的優化器端費用比 AutoSaddler 貴 45% 到 68%，但達到同樣驗證集準確率的總成本低很多——GAIA2 達到 58.5% 只要 298 美元，AutoSaddler 要 1,360 美元
  - `agent-skill-library-precision-vs-success`（來源：`demystifying-agent-skills`）— 別只盯著檢索準確率：skill 庫放大後，實際使用的 precision 掉了近 9 倍，成功率幾乎不動，要先問你的指標量的是「選得準」還是「做得成」
  - `agent-skill-procedural-anchor`（來源：`demystifying-agent-skills`）— 在這批終端機任務裡，skill 主要扮演程序錨點：告訴 agent 先做什麼、照什麼順序呼叫工具、中間檢查什麼；靠補知識起作用的只佔少數
  - `always-on-security-insider-threat`（來源：`always-on-agents`）— 對照 OpenAI、Anthropic 與 LangChain 的治理設計，三家用的詞不一樣，方向卻一致：權限要靠系統外部、確定性的機制強制執行，而不是寄望模型自己守規矩
  - `bash-add-ons-no-detectable-gain`（來源：`is-bash-all-you-need`）— 在 Bash 上再加東西，沒看到分數好處：typed tools 與自造工具都只是讓 token 變多；但「看不出差異」不等於「沒有差異」，加 typed tools 或自造工具在分數上「看不出差異」，能排除的只是「大於約 2 到 3 pp 的好處」，比這小的效果，這個實驗不能證明也不能否定
  - `claude-code-extension-and-context`（來源：`claude-code`）— Claude Code 的摘要、範圍化委派、專案設定檔這三個機制單獨拿出來看都不算新穎，真正讓它們成為「Harness」而非單純「功能」的，是它們能自動彼此組合；結語也說，包含 Skills、Hooks、MCP 在內的這些機制單獨拿出來看都不算特殊技術，真正讓它能運作的，是它們被設計成可以彼此組合
  - `ctx2skill-results-transfer`（來源：`ctx2skill`）— Ctx2Skill 的主結果全面超越無技能基準與其他自動化技能生成方法，技能也可以跨模型遷移，達成低成本的知識蒸餾；但它不是萬靈丹，前期建構成本、只適用於規則明確的情境、過嚴的評判機制，都是落地前得算清楚的成本
  - `decisionrag-results-gain-source`（來源：`decision-rag`）— DecisionRAG 和 GPT-5 重排大約打平，混合版小勝；光是讓 Jev 直接重排向量檢索的結果，就已經勝過專用 reranker（這是模型本身還是打分方式的功勞，論文沒拆開）；沿樹導航的額外貢獻只在 CQA 和 NQ 上看得到，而且贏在排序，不在召回
  - `evoontology-three-layer-ontology`（來源：`evoontology`）— EvoOntology 想解決的是 data agent 事前不認識資料、每次都要重新摸索的問題，做法是在 agent 與資料之間放一層可查詢、會演化的 ontology，由 Schema、Content、Tool 三層組成
  - `harness-design-conditional-system`（來源：`harness-design-coding-agents`）— Harness 沒有通用最佳解：同一個元件，換一個模型、換一種任務、換一檔視窗，效果方向就可能翻轉；規劃在 30B 是「救命」、到 550B 和 Mistral 變成「省錢」，動作空間在 30B、120B 是工具集勝出、到 550B 變成 Bash 勝出，沒有一個元件的開關方向在所有模型上都一樣
  - `harness-system-failure-modes`（來源：`harness-tax`）— 同一個模型換外殼，平均成功率差不多，不代表每一題都一樣；有些成敗確實取決於外殼的系統機制，問題出在模型以外的地方。真正值得外殼花力氣的，是模型自己不容易顧到的系統基本功：壓圖並檢查請求大小、指令逾時、輸出截斷、分清楚哪些行程該留，以及把規則確實傳給每一個子代理
  - `harness2-two-level-recursion`（來源：`harness2`）— HARNESS² 把外殼優化拆成兩層遞迴：面對每個新任務，先重置回乾淨的初始外殼，在改進外殼凍結的條件下做任務層遞迴、當場客製化這題的外殼；交卷後再做改殼層遞迴，把實證有效的元件與教訓更新進改進外殼，跨任務只累積實證經驗
  - `lightweight-model-tradeoff-error-cost`（來源：`jev-overview`）— 小幅準確率損失換取數量級的速度或成本優勢，在「錯誤代價低、量大」的任務上是划算的工程決策；在「錯誤代價高」的任務上，同樣的權衡就變得危險
  - `pg-results-and-expert-graph-collapse`（來源：`procedural-graphs`）— 同一個模型、同一個 solver 對比沒有記憶的 ReAct，Procedural Graph（PG）在 24 個「模型 × benchmark」格子中有 23 格為正，但要打三個折扣（HotpotQA 幾乎沒增益、對每格最強 baseline 的部分勝利是對手退步造成的、blog 推測存在論文未承認的驗證集潛在混淆）；實驗三最站得住的訊號則是手寫專家圖在 MultiChallenge 上可能讓成績崩掉，有驗證閘門的分批演化可以救回來
  - `ragu-pipeline-two-stage-extraction-consolidation`（來源：`ragu`）— RAGU 的六個步驟跟 Microsoft GraphRAG、LightRAG 相比，差別只有 Step 3（去重與摘要，consolidation）這一格，其他每一格都是既有做法，而論文從頭到尾沒有做「有 Step 3 vs 沒 Step 3」的 ablation；blog 認為它的兩階段 typed extraction 是個可以單獨拿走用的好 pattern
  - `relevance-vs-redundancy-compression`（來源：`skillzip`）— 判斷一份文件該怎麼壓縮或精簡，先問有沒有一個明確、當下的使用情境可以拿來當篩選依據：有的話用 relevance（相關性）思路，刪掉跟當下無關的；沒有、要對所有未來情境都成立的話，只能用 redundancy（重複性）思路，合併講同一件事的內容
  - `short-window-accuracy-two-conditions`（來源：`no-need-long-context`）— 用短視窗加上壓縮，準確度在頂級閉源模型上大致持平，但前提是大多數題目原本就只需要交接 0 到 2 次；真正超長、必須反覆交接的題目表現如何，論文沒有拆開報告
  - `skill-granularity-match-orchestrator`（來源：`skillorchestra`）— 技能不是越細越好，最佳粒度取決於編排器的推理能力；要挑「目標編排器剛好消化得了」的粒度，路由知識的粒度要配合讀它的那個模型
  - `skillorchestra-skill-handbook`（來源：`skillorchestra`）— SkillOrchestra 不訓練編排器，而是從不到 50 題的成敗對照軌跡學出一本技能手冊；編排器先選模式、再查手冊依技能派工，路由知識成了一份可讀、可版控、可遷移的文件
  - `skillstate-results-cost-vs-accuracy`（來源：`skill-state`）— SKILL.state 這篇論文省錢的證據很硬，變準的證據沒那麼穩：「準確率全面提升」會隨環境的關聯密度出現反例，跨所有環境都穩定成立的優勢，只有 token 節省
  - `verifier-results-how-to-read`（來源：`llm-as-a-verifier`）— 主表只有「同一候選池」那一半能歸功給 verifier，而機器人這一列是同一個模型只改解碼方式，是最乾淨的因果證據；論文說這個分數可以兼作進度預警，但它自己的統計（成功與失敗軌跡只差 0.079）並不支持
  - `videojev-candidate-scoring`（來源：`videojev`）— VideoJev 把影片的時間定位和選擇題統一改成對候選打分：模型只做一次前向，從候選與決策符號的位置讀出隱藏狀態，交給同一個共用打分頭算分數，完全不生成答案；同一支影片的前綴只算一次
  - `videojev-speedup-vs-thinking`（來源：`videojev`）— VideoJev 準確度全面贏過同骨幹 Instruct，但論文主打的「快 100 倍以上」是對長推理的 Thinking 模式（129 倍與 100 倍）；對同樣直接答題的 Instruct，選擇題只快 1.2 倍與 1.6 倍
  - `activesaddler-explore-pull-draw`（來源：`active-saddler`）— 探索控制器依未解決弱點的多寡切換修補與探索：弱點多時傾向回頭修（PULL）、弱點少時傾向探新題（DRAW）；做 PULL 決策時臂池裡的未解決臂數，是做 DRAW 決策時的 2.0 倍（GAIA2）與 6.9 倍（TB2），固定每 5 輪探索一次的排程則為 0.8 與 1.3 倍，幾乎與還剩多少弱點無關
  - `activesaddler-llm-arm-scoring`（來源：`active-saddler`）— 只看殘餘失敗率決定優先度，會把「沒下補丁的隨機過關」與「修好了卻因驗證集退化被回滾」都誤判成不用再修；ActiveSaddler 改讓 LLM 讀完整證據替每個失敗模式臂評分，分得出真修好與運氣好，再用低溫 Softmax 聚焦但不貪婪地分配修補預算
  - `agent-skill-fixes-slips-not-judgment`（來源：`demystifying-agent-skills`）— Skill 有明確的天花板：環境設置這類容易漏掉的失誤幾乎消失，演算法錯誤和驗證不足幾乎沒動；把步驟固定下來，沒辦法讓錯的演算法變對
  - `agent-skill-gain-vs-raw-uncertain`（來源：`demystifying-agent-skills`）— 論文的配對檢定只支持「skill 比直接塞執行紀錄好」；skill 對什麼都不給的優勢很可能存在，但沒有達到顯著，大小也高度取決於你拿什麼案例去做它
  - `claude-code-agentic-loop-and-tools`（來源：`claude-code`）— Claude Code 以 CLI(以及 SDK)行程的形式運作，其核心其實只有一個原語：一個能呼叫工具、觀察結果、並決定下一步該做什麼的 LLM——如此反覆，直到它自己判斷任務已經完成
  - `conway-law-agent-org-chart`（來源：`subagent-fold`）— 多切一個 agent 之前，先問：「如果整個系統只由一個團隊負責，這條邊界還會存在嗎？」會存在，代表有技術理由，這種邊界可以留；不會存在，這條邊界只是組織圖的投影，應該改掉
  - `ctx2skill-self-play-method`（來源：`ctx2skill`）— Ctx2Skill 讓一對會協同進化的 Agent——出題的 Challenger 與解題的 Reasoner——在沒有人類標註、沒有外部反饋的前提下，透過自我對弈與文字修改，自動為特定文本提煉出推理技能
  - `harness2-results-cost-and-deployment`（來源：`harness2`）— HARNESS² 的主結果傳達：弱模型配上優化後的外殼，足以反超強模型的原廠基準——GLM-5 在 WorkBuddy-Bench 單步改進（k = 1）就從 64.2 升到 75.7，超過 Gemini 3.5 Flash 的基準 72.4；同模型自己改自己，五個模型在三個基準上也全數正成長；代價是探索預算 k = 5 時單題超過 1,000 萬 tokens
  - `jevmem-results-gain-source`（來源：`jev-mem`）— 和架構相同的 MAGMA 相比，Jev-Mem 建構快約 8.9 倍、查詢延遲少 37%，總分 +0.077；準確度的提升大半來自對抗題
  - `judge-readable-vs-derive`（來源：`jev-as-a-judge`）— 判官的工作是比對，不是從頭解題：答案能直接從文字讀出，小模型就夠；需要自己重新推導才知道對錯，小模型就不及；而且判官沒有證據可核對時，仍然會給一個很有把握的答案
  - `pg-local-subgraph-vs-full-graph`（來源：`procedural-graphs`）— 局部子圖加生成式提示在 MultiChallenge、GDPval、ALFWorld 三個 benchmark 上都是最高，整張圖會傷害（尤其是需要嚴格動作順序的 ALFWorld）；不過就算只取附近，局部子圖的 token 成本一直比無圖高，是無圖的 1.33 到 1.85 倍
  - `pg-structure-and-inference`（來源：`procedural-graphs`）— Procedural Graph（以下簡稱 PG）把 agent 的做事流程存成可編輯的有向圖，推論時每一步只取 agent 目前所在位置往後 2 跳的子圖，由另一個 LLM 翻成提示附加到 solver 的 prompt；這像導航只報下一兩個路口，但提示只是偏向 solver 的下一步動作，不會強制
  - `rag-narrow-waist`（來源：`cerebras-rag`）— 窄腰的價值不在於「統一」這件事本身好看，而在於腰以上和腰以下可以各自獨立演化，互不干擾
  - `sag-latent-hyperedge-one-hop`（來源：`sag`）— 要在檢索階段做穩健的多步推理，不一定要在線下建一個昂貴、脆弱、難維護的全域知識圖譜：把知識存成「事件 + 實體標籤」的關聯式表格，把圖的具現化推遲到查詢當下，用 SQL JOIN 取代圖走訪，一樣做得到
  - `skillzip-results-compression-vs-fidelity`（來源：`skillzip`）— SkillZip 平均壓縮率 31.2%、整體準確率持平甚至略升、壓縮速度比 SkillReducer 快 3.5 倍，且不用任何 task rollout；但九個測試設定裡有四個其實是退步的，最差的案例（Kimi-K2.6 在 BFCL-V4）從 0.772 掉到 0.747，相對跌幅約 3.2%
  - `small-extractor-saturation-not-scale`（來源：`ragu`）— blog 認為實務推論是一樣的——pipeline 內部負責「讀懂並搬運資訊」的元件，小模型通常夠用；但理由是「任務簡單」（任務難度低到落在 scaling 的飽和區），不是「規模無效」；搞錯理由，會把它錯誤地套用到真正需要推理的環節上
  - `typed-visual-tools-over-freeform-query`（來源：`vision-as-a-tool`）— 包裝本身就有價值：同一個外接看圖模型讓寫碼者自由提問，外觀相似度（DINOv2）只拿到約四成的進步，剩下約六成要靠五個固定工具；形狀改善（Chamfer）則約七成光靠多一雙眼睛就拿到
  - `universalrag-router-design-and-rollout`（來源：`universal-rag`）— UniversalRAG 的 Router 分析 Query 的意圖，從 7 個 Pathways 中選出最佳組合，它做的不是單選題而是多選題；Router 有訓練型與免訓練型兩種做法，blog 建議企業私有數據在初期先採用免訓練路由器並結合混合檢索，之後再訓練專屬於企業環境的輕量化路由器
  - `agentbaton-strong-first-handoff`（來源：`agent-baton`）— 長任務 Agent 中途換模型，划算的方向是強模型先跑、便宜模型收尾；反過來讓便宜模型先跑，做太久會把現場弄亂、強模型接手也救不回，做太短又省不到錢
  - `always-on-deferred-approval-toctou`（來源：`always-on-agents`）— 延遲工具呼叫解決了「等人類時不卡死」，卻打開了一個新問題：人類可能好幾天後才按同意，而這段期間外部世界已經變了，當初檢查時成立的條件，執行時已經不成立（TOCTOU）
  - `always-on-memory-anti-rot`（來源：`always-on-agents`）— 常駐代理的記憶只存「查不回來的東西」，依內容分類、只有非帶不可的每次載入、其餘索引先行按需讀取；再靠過時覆寫鏈與離線整理（Dreaming）兩招維護，不讓記憶隨時間腐爛
  - `bradley-terry-pairwise-preference`（來源：`persona-aware-d2s`）— Bradley-Terry model 的核心假設是每個項目都有一個看不見的「實力值」，而比較結果只是這個實力值的機率反映，不是絕對保證；它是 RLHF 領域最廣泛採用的偏好模型
  - `evoontology-limits-backbone-and-cold-start`（來源：`evoontology`）— EvoOntology 是值得借用的設計，不是建一次到處通用的系統；換 backbone 要重新演化，冷啟動與停止規則等細節也要自己補上
  - `handoff-checklist-not-discussed-not-ruled-out`（來源：`jevact`）— 放棄前清單的規則「沒談過，不算已排除」堵住了最容易漏的洞：檢查有前提的步驟時，「或前提不成立」這種逃生口，只能寫成「對話已確認前提不成立」，因為前提可能從頭到尾都沒被確認過
  - `handoff-readiness-signals-external-judge`（來源：`agent-baton`）— Agent 能不能中途交給便宜模型，看的是三個就緒徵兆有沒有同時成立，不是已經跑了幾輪；這個判斷應該交給外部的輕量裁判，不要讓執行者自己決定什麼時候退場
  - `jevmem-write-fixed-cost-coarse-filter`（來源：`jev-mem`）— Jev-Mem 寫入每一句話時，先用便宜的訊號替所有舊記憶打粗分，規則挑出最多 10 個候選，Jev 再仔細判斷這 10 個要不要建邊（先粗篩、再精排）；所以每句最多 2 次 Jev 呼叫，不會隨記憶庫變大而增加。好處是每句的 Jev 成本固定，代價是粗篩沒選上的舊記憶永遠建不了邊
  - `long-docs-selective-reading`（來源：`no-need-long-context`）— 超長文件不必整份塞進 context：改放檔案，讓 Agent 先搜尋再讀小窗口，在真實長文件基準上準確度大致持平或更好；但文件不長時，來回查詢可能讓總對話比原文還長
  - `multihop-vector-vs-graphrag-pain-points`（來源：`sag`）— 多步推論（multi-hop）是 RAG 系統最難落地的一塊：純向量檢索只看語意相似度，推理走到一半常常斷鏈；GraphRAG 這類做法能建立關聯，但線下建置成本高，資料一直進來的時候更難維護
  - `pairwise-eval-swap-order-twice`（來源：`tasteful-agent`）— LLM 做二選一時有 position bias；二選一的評測要每題考兩次，第二次把兩個選項的順序完全對調，兩次都答對才算對
  - `persistent-agent-goal-engineering`（來源：`always-on-agents`）— 代理的職責切在「回饋真正適用的範圍」上，糾正才不會被困在某隻代理裡；按客戶切之所以失敗，是因為一封開發信寫得好不好，取決於公司整體的品味與商業策略，而這些不屬於任何單一客戶
  - `persona-d2s-training-design-flaws`（來源：`persona-aware-d2s`）— Persona-Aware-D2S 的訓練設計有站不住腳的地方：訓練資料規模很小、reward model 沒做容量消融、四種 persona 各訓一個模型的架構無法隨 persona 維度擴展；偏好微調的關鍵細節也沒有交代，效果並非無條件的提升
  - `planning-scaffold-vs-brake`（來源：`harness-design-coding-agents`）— 規劃的角色隨模型能力翻轉：SWE-Bench 上開規劃讓會提早放棄的 Nemotron-3 30B 成功率從 13.6% 升到 25.2%，是撐到第一次改檔的鷹架；對 Nemotron-3 550B 與 Mistral，成功率只小降 2.0 與 0.4 個百分點，每題成本卻約省 30% 與 32%，是讓驗證停不下來的軌跡收尾的煞車
  - `policy-checks-blind-to-user-request`（來源：`jevact`）— 從政策編出的題目，最多只能抓到約 58% 的錯誤呼叫，因為 101 個錯誤中有 42 個一題都沒違反；問題不在 Kev 答錯，而是根本沒有題目在問那件事；論文的解釋是，題目編碼的是政策，不是使用者的要求
  - `prompt-repetition-free-lunch-latency`（來源：`prompt-repetition`）— 輸入長度變兩倍卻幾乎不變慢，答案在於 LLM 推理過程的 Prefill 與 Decode 兩個階段差異：多出來的輸入落在 GPU 可以高度平行化運算的 Prefill 階段，對使用者幾乎無感；造成延遲的主要元兇是序列化的 Decode 階段，而 Prompt Repetition 沒有改變 Prompt 的語意，模型生成的 Output 長度保持不變
  - `retrieval-reasoning-decoupling`（來源：`cerebras-rag`）— 檢索與推理必須解耦：把推理徹底移出檢索路徑，只在管線末端的單次 synthesis 發生，才能同時解決「跨領域難共用」與「新資料類型要重複開發」這兩個問題
  - `rrf-rank-fusion`（來源：`cerebras-rag`）— RRF 最核心的巧思在於它只用「名次」不用「分數」：名次是所有檢索器都天然具備、而且天然可以互相比較的整數，這一招直接繞開了「分數尺度不可比」這個難題，不需要正規化，也就沒有正規化帶來的飄移問題
  - `rrsi-results-transfer-over-evolve`（來源：`rrsi`）— 最扎實的證據是 agentic 領域的表 1 與表 2：RRSI 在進化用題目上進步最小，在沒看過的 benchmark 上進步最大，而且拿掉正則化後這個優勢就消失；進化時進步越多的方法，換題目後越不穩，RRSI 刻意用 evolve 分數換取轉移能力
  - `sag-tradeoffs-price-paid`（來源：`sag`）— SAG 的代價很清楚：固定剪枝預算會漏掉長尾罕見實體，不做別名合併會稀釋跨文件連結密度，而且目前還處理不了知識的更新與失效；這些都是為了換取系統簡潔性與寫入吞吐量而付的帳
  - `self-generated-rubric-feedback-loop`（來源：`ctx2skill`）— 沒有外部編譯器或標準答案可用時，可以讓出題者在出題當下自己定義好二元檢核表（Rubrics），人為創造出內部反饋迴圈；這個「出題兼定義判準」的思路不只限於情境學習，任何缺乏 ground truth 的自動化評估場景都可以套用
  - `selfindex-diagnose-revise-loop`（來源：`self-index`）— SELF-INDEX 把「人工診斷、人工改策略、全量重跑」的索引進化迴圈自動化：讓 LLM 自己找出索引哪裡寫得不好、只修有問題的那一小部分，修完先驗證，通過才寫進索引
  - `selfindex-results-confound-checks`（來源：`self-index`）— SELF-INDEX 在 BRIGHT、表格檢索、BrowseComp-Plus 與 LongMemEval-V2 上都有穩定的提升，且論文主動把 SPIKE 換成同一套計分方式，排除了「贏在計分方式」這個疑慮；但 DCI 的比較條件沒有完全對齊
  - `skill-pack-vs-ontology-graph`（來源：`evoontology`）— 可以遷移的判斷規則是：領域之間幾乎不互相引用，用 skill-per-domain 這種扁平做法就夠，維護也簡單；領域之間有衍生或依賴關係，圖狀結構的優勢就會顯出來，因為關係定義一次，到處都能沿著走，不用在每個用到的地方重複兜同一套推導邏輯
  - `skillopt-batch-evidence-minibatch`（來源：`skillopt`）— 如果讓優化器只對單一失敗的執行軌跡做出反應，它往往會對造成那次失敗的特定雜訊過度擬合；SkillOpt 刻意用大批次（一批 40 個任務），提供足夠的統計份量去分辨「系統性的弱點」與「單一的偶發狀況」
  - `skillopt-bounded-edit-budget`（來源：`skillopt`）— 合併完成之後，提案的修改數量可能還是遠超過一次套用的安全上限；SkillOpt 用編輯預算 L_t 來限制單一步驟能套用多少修改，這是學習率在文字空間裡的直接對應。一次套用太多修改，就跟梯度下降時踩了太大的步伐一樣，技能文件可能因此陷入不穩定的狀態，並丟失先前辛苦累積下來的教訓
  - `skillopt-epoch-level-control`（來源：`skillopt`）— 逐步的修改在設計上本來就是短視的，每一步都只針對最近這一批任務做出反應；為了抓住更長時程的退步，SkillOpt 加入第二層、比較慢的控制迴圈，每個 Epoch 才跑一次，而不是每個 Step 都跑
  - `softmax-vs-sigmoid-bias-shift`（來源：`videojev`）— sigmoid 與 softmax 都是把分數轉成機率，差別在候選之間是否互相競爭；所有分數同加一個常數對 softmax 毫無影響，對各自獨立判斷的 sigmoid 卻等於平移門檻
  - `agent-cost-upfront-quote-unreliable`（來源：`coding-agents-spend-your-money`）— 人類難度標籤和 agent 自我估價都估不準 coding agent 的 token 成本：人類預估難度與 agent 實際 token 消耗的等級相關（Kendall τb）只有 0.32；讓模型自我估價，預測值與實際值的皮爾森相關最佳也只有 Sonnet 4.5 output token 預測的 0.39，而且幾乎所有模型都穩定地估太低
  - `agentbaton-results-cost-vs-noise`（來源：`agent-baton`）— AgentBaton 在 22 組設定上平均降低 65.9% 的 API 成本，其中 12 組準確率維持或相對降幅小於 5%；省錢有證據，交棒後偶爾變準則不能當成交棒本身會提分
  - `always-on-discernment-start-quiet`（來源：`always-on-agents`）— 整合 Rubric Labs 與 Anthropic 的實務建議，判斷力的校準方向是讓代理從害羞、安靜起步，靠互動慢慢賺取主動權；沉默不是失敗，而是一個被明確允許的結果
  - `bipartite-shared-neighbor-over-edges`（來源：`corpusmap`）— 二部圖裡兩個同類節點的關係，用「共同鄰居」表達就夠了：兩個實體相關，就是它們連到的文件有交集；CorpusMap 另外加上實體之間直接的邊，文件召回率幾乎沒變，頁面卻明顯變大
  - `cer-critical-token-confidence`（來源：`cer`）— CER 認為一句話中大部分的詞都是雜訊（填充詞），只有推理的結點才是訊號；所以它不算整句的機率，而是用 Regex 抓出 Prompt 定義好的標籤（如 Answer: 或 Response:）後面的內容當關鍵字，讓自信度分數純粹反映模型對「推理結果」的把握
  - `cer-process-confidence-weighted-voting`（來源：`cer`）— CER 的核心理念是「不要只數人頭，要看信心」：Self-Consistency 假設每一條推理路徑的權重都是平等的，CER 則計算支持某個答案的所有路徑的自信度總和；論文的核心貢獻在於證明了推理過程中的自信度比單純看最終答案的自信度更具參考價值，而且整個框架完全不需要訓練
  - `cer-results-how-to-read`（來源：`cer`）— CER 是用來增強「推理能力」的，而不是用來彌補「知識庫存」的：自信度可以過濾「邏輯謬誤」，但無法憑空創造「缺失的知識」
  - `corpusmap-results-gain-source`（來源：`corpusmap`）— CorpusMap 在四個 GPT 模型的整體品質都最高，同時平均 token 較低；但領先幅度是「穩定」而不是「碾壓」，且集中在兩個基準，增益有一部分來自「找得到」而不是「答得好」
  - `multi-document-vs-multi-hop`（來源：`corpusmap`）— multi-document 與 multi-hop 是兩種不同的問題：multi-document 問的是「答案要合併幾份文件」，multi-hop 問的是「是否必須先讀完上一份，才知道下一份要找什麼」
  - `noise-band-floor-lenient-vs-strict`（來源：`rrsi`）— 進化前先把沒改過的版本重複評分，量出分數自然晃動的幅度 δ，再決定什麼算進步；RRSI 的分數底線「候選 ≥ 歷史最高分 − δ」只擋連續小退步，運氣好的假進步會通過，要擋假進步得要求「≥ 歷史最高分 + δ」，代價是誤殺運氣差的真進步
  - `parsebench-leaderboard-discount`（來源：`parsebench`）— LlamaParse Agentic 在 ParseBench 以 84.9% 居冠，但這個第一名要打折：這是廠商自家出題的 benchmark、拿 agent pipeline 打單次呼叫，而 Overall 是五維未加權平均；只看大家都真的有在做的三個維度，領先從 13.9 分縮到 5.4 分，領先仍是真的，只是沒有排行榜看起來那麼誇張
  - `parsebench-semantic-correctness-dimensions`（來源：`parsebench`）— 當下游消費者從「人」變成「agent」，評分標準就得從「看起來像不像」改成「意思對不對」；這句話本身不新鮮，ParseBench 真正的貢獻是把它落地成五組可執行的指標
  - `ptc-vs-json-tool-calling-audit`（來源：`bitter-lesson-tool-calling`）— 在《The Bitter Lesson of Tool Calling》這篇論文中，多個看似 PTC 落後或反超的頭條結論混雜著同一個 \n 逃逸字元軟體 bug；真正站得住腳的是高扇出下的結構性斷崖與依任務封閉度決定的範式選型規則
  - `query-abstraction-bottleneck`（來源：`self-index`）— 用抽象化當資訊瓶頸，避免生成內容照抄原文用詞：刻意把原文從生成那一步藏起來，只留一層抽象描述，逼內容在通過窄通道時被重新表達；可推廣到生成測試案例、訓練用查詢、paraphrase 等合成資料任務
  - `rule-eval-two-level-average-paired-tests`（來源：`parsebench`）— 規則式評測有兩個可以直接搬走的技巧：檢查項數量懸殊時，先按型別內部平均、再跨型別平均，數量就不再等於話語權；「該通過的」跟「不該誤判的」成對測試，再用調和平均合成，任一邊崩掉總分就跟著崩
  - `sag-results-and-gain-source`（來源：`sag`）— 論文的招牌是超邊，但績效的大頭其實來自管線設計；SAG 的結構收益主要來自字串精確匹配的 SQL JOIN，跟 embedding 品質基本無關
  - `skillorchestra-results-routing-collapse`（來源：`skillorchestra`）— SkillOrchestra 在 FRAMES 上以 84.3% 準確率、72.7 美元總花費，同時贏過 RL 編排器 ToolOrchestra 和三個頂級商用模型；同一本手冊不重訓就讓其他編排器骨幹提升 14.8 到 24.3 個百分點，呼叫分佈也明顯分散
  - `soft-iou-surrogate-interval-loss`（來源：`videojev`）— 時間定位只用逐格 BCE，只管每一格各自對不對，看不到整段區間的覆蓋率；VideoJev 加上 Soft IoU 代理損失後，三個時間定位 benchmark 的平均 mIoU 從 60.7 升到 65.3（+4.6）
  - `success-gated-efficiency-advantage`（來源：`context-language-models`）— 想同時優化「答對」和「便宜」時，如果對所有軌跡都獎勵便宜，最便宜的做法是什麼都不做、直接放棄；做法是先分對錯，再只在答對的軌跡之間比成本。CLM 的 RL 就只在「已經答對」的軌跡之間，依成本（prefix-reuse FLOPs）排序加減分，這種設計叫 success-gated
  - `table-record-match-bag-of-records`（來源：`parsebench`）— TableRecordMatch（TRM）把表格從「格子的排列」重新理解成「以表頭為 key 的一袋記錄」：袋子無序，列、欄怎麼排都不影響；表頭一旦掉了或錯位，每個值的 key 都變了，整袋記錄就對不上。這是 ParseBench 全篇唯一真正新的看事情方式
  - `taste-advice-deployment-gap`（來源：`tasteful-agent`）— 端到端實驗用的岔路口與候選，是事先從同一任務的舊執行挖出來的；所以 33.7% 能證明的是「建議品質夠好時，executor 會受益」，不是「這套方法能在新任務上直接提升成功率」
  - `taste-bench-frontier-results`（來源：`tasteful-agent`）— 14 個前沿模型在 Taste-Bench 上最高只有 59.7%（隨機基準 25%），沒有模型接近解完；而且決定性證據出現得越晚，模型越答不準
  - `taste-privileged-teacher-distillation`（來源：`tasteful-agent`）— 同一個模型當老師與學生，老師多看到答案；學生先用 forward KL 學老師的推理，再在自己的推理後面校準最後的選擇。學生在沒見過的任務上，準確率從 30.0% 升到 47.9%，但這個數字目前只能當方向性的訊號
  - `universalrag-routing-over-unified-embedding`（來源：`universal-rag`）— UniversalRAG 的核心思維是：與其強行將所有模態對齊到同一個混亂的向量空間，不如建立一個聰明的 Router，實現「先診斷、後抓藥」的精準檢索；它成功的關鍵在於解耦，不追求一個萬能的向量空間，而是讓每種數據在自己最擅長的索引空間裡被檢索
  - `vaat-comparison-bottleneck-visual-toolbox`（來源：`vision-as-a-tool`）— 看圖寫程式的迴圈裡，寫程式和渲染都有確定的工具，卡住的是比對；VHarness 不改、不訓練寫碼者，用同一個 Gemini-3.8-Flash 加五份提示詞做成五個視覺工具，透過 MCP 讓寫碼者自由呼叫
  - `agent-cost-high-spend-failure-signal`（來源：`coding-agents-spend-your-money`）— 把同一題的 4 次執行依 token 消耗由低到高分成四組（MinCost、LowerCost、UpperCost、MaxCost）比較成功率，成功率在中等成本那組達到高點，之後在最貴的兩組停滯、甚至往下掉；成本暴增的軌跡，對同一個檔案重複 view 與重複 modify 的頻率在最貴的 MaxCost 組急劇竄高
  - `cascade-threshold-and-failure-mode`（來源：`jev-as-a-judge`）— 串接的門檻 τ 是第一階段判官、強判官、任務三者的函數，換任何一個都要用自己的標註資料重選；門檻選對時，好的串接設計失敗時是把成本推高，而不是把錯誤放行
  - `corpusmap-build-reuse-incremental`（來源：`corpusmap`）— CorpusMap 工程上比較實用的訊息是：地圖全部離線建、可以增量更新、可以用便宜模型建一次給貴模型重用，甚至把抽取、解析、渲染三階段換成現成工具而不用 LLM
  - `decision-transformer-reward-conditioning`（來源：`persona-aware-d2s`）— Decision Transformer 的提案是把強化學習（RL）問題重新包裝成序列預測問題，用 GPT 式的監督學習訓練，完全不估計價值函數、不做 bootstrapping；訓練時是「觀察別人怎麼走、最後拿多少分，學會兩者的關聯」，使用時是「你先設定想要的分數，模型回推該怎麼走」
  - `forward-kl-truncation-teacher-topk`（來源：`tasteful-agent`）— forward KL 截斷時，保留老師機率最高的前 K 名；判斷規則是截斷時保留「加權那一方」的高機率項
  - `persona-d2s-task-and-pipeline`（來源：`persona-aware-d2s`）— Persona-Aware-D2S 把受眾（專家／非專家）和長度（長版／短版）變成模型的輸入條件，讓同一份文件長出四種投影片內容；它的貢獻主要在這個任務定義與對應的平行資料集，方法本身是現成技術的拼裝
  - `persona-d2s-what-to-borrow`（來源：`persona-aware-d2s`）— Persona-Aware-D2S 可以直接借鑑的是兩個不需要訓練的部分：Stage 2 第一步的兩段式檢索，以及 Stage 3 的摘要重排，遷移成本接近零；但章節過濾的篩選不可逆，摘要重排的證據樣本偏小、評分者也不是獨立第三方
  - `ppt-pivot-tournament`（來源：`llm-as-a-verifier`）— PPT 用環狀比較便宜地挑出 pivot，再集中預算在頂端；但它的省錢效果要 N 夠大才明顯，主實驗的 N 其實很小
  - `prompt-repetition-causal-bottleneck-and-fix`（來源：`prompt-repetition`）— 在 Decoder-only 架構中，Token 的表徵品質受限於它出現的時間點；Prompt Repetition 把輸入的 Prompt 複製一遍，第二遍中的每一個位置都能完整地「看見」整個第一遍，創造出一種偽雙向注意力（Pseudo-Bidirectional Attention）的效果，可以被視為在 Decoder-only 架構上模擬雙向注意力的手段
  - `prompt-repetition-results-and-boundary`（來源：`prompt-repetition`）— Prompt Repetition 在總共 70 個「模型－任務」組合中取得 47 勝 0 敗；但強制模型開啟 "Think step by step"（CoT）後，效果變成「中性至微幅正面」（5 勝 1 敗 22 平）；blog 據此認為 Prompt Repetition 最適合那些「需要精準理解，但不需要複雜多步推理」的任務
  - `sag-sql-vector-llm-division-and-funnel`（來源：`sag`）— SAG 的核心不是發明更強的模型，而是重新分配檢索管線裡的職責：SQL 資料庫負責確定性關聯，向量資料庫負責語意模糊擴展，LLM 負責高價值的聯合判斷
  - `slack-distillation-and-bursting`（來源：`cerebras-rag`）— 如果原始資料形式差異很大，該問的不是「要不要摘要」，而是「有沒有一個固定 schema，能把這些異質資料收斂成一致格式」
  - `slack-vector-failure-orthogonal-signals`（來源：`cerebras-rag`）— Cerebras 沒有隨便疊加幾種常見訊號了事，而是先精確診斷每種失效的根因，再找一個訊號的數學性質剛好不受那個根因影響
  - `tool-calling-eval-design-traps`（來源：`bitter-lesson-tool-calling`）— 設計或審計 Agent 工具呼叫評測時，必須分清格式比對與真實解題、避開 echo-return 造成的假連鎖、用資源鎖定控制混淆變因，並將行為合規與結果正確拆成兩個指標
  - `vaat-results-gain-and-token-cost`（來源：`vision-as-a-tool`）— 四個多模態寫碼者加上視覺工具箱後，三個任務全部變好、3D 提升最大，純文字模型配上工具箱也能完成任務；代價是寫碼者的輸出 token 變成 2.0 到 6.4 倍
  - `verifier-three-knobs-g-k-c`（來源：`llm-as-a-verifier`）— 三個旋鈕各對付一個問題，也各有限制：G 對付解析度不足，效果明確，但成本論述自相矛盾；K 對付單次評估的隨機偏差，只降變異數、不降偏誤；C 對付評分標準本身不合理，只證明了三個比一個好
  - `cascade-complementary-errors`（來源：`jev-as-a-judge`）— 這個串接設計能成立的前提，是兩個判官錯在不同的題：如果第一階段錯的題，強判官大多答對，轉出去就能補回來；但兩邊都錯的題，怎麼轉都修不回來
  - `l0-l1-l2-regularization-and-metaphor`（來源：`rrsi`）— 正則化是在最佳化目標裡加一項複雜度懲罰；懲罰取 L0、L1、L2 範數，分別是限制非零參數的個數、把不重要的參數壓到剛好 0（Lasso）、讓所有參數一起縮小但很少變成 0（Ridge）。RRSI 借用這三個名字只是比喻，名詞不會帶來稀疏或收縮的性質

## 3. 尚未跨篇串聯的單篇聚落（候選補連 `related`）

| 代表卡 id | 卡數 | 來源文章 | 成員 |
|---|---|---|---|
| `shared-object-race-condition-mutable-state` | 5 | `fastapi-race-condition` | `shared-object-race-condition-mutable-state`, `async-vs-threading-io-bound-efficiency`, `local-variables-isolated-stack-and-coroutine`, `thread-safe-not-async-safe-deadlock`, `python-module-import-separate-instances` |
