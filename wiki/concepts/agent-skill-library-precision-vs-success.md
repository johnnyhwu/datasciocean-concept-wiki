---
id: agent-skill-library-precision-vs-success
title: Skill 庫從 5 個長到 100 個，選準率掉了近 9 倍，任務成功率卻幾乎沒動
type_hint: 發現
context_type: evidence_from_single_source
sources:
- article: demystifying-agent-skills
  article_title: Agent Skill 真的有用嗎？8,135 筆執行紀錄拆解 SKILL.md 為什麼有效、何時失效
  url: https://datasciocean.com/paper-intro/demystifying-agent-skills/
  sections:
  - Agent Skill 是什麼？和直接給執行紀錄差在哪
  - Skill 庫越來越大，agent 還找得到嗎
  - 「崩盤」有一部分是算出來的
  - 找得到怕「太像」，用起來怕「太多」
  - 帶回去用：SKILL.md 怎麼寫
  - 讀這篇論文要留意的限制
  - 結論
  first_appearance: true
parent: null
related:
  - agent-skill-procedural-anchor
  - agent-skill-fixes-slips-not-judgment
  - agent-skill-gain-vs-raw-uncertain
  - agent-skill-distill-from-successes
  - retrieval-recall-not-answer-quality
  - tree-routing-bounded-by-node-descriptions
status: active
---

## 主張

```yaml
claims:
- id: c1
  role: thesis
  text: 別只盯著檢索準確率：skill 庫放大後，實際使用的 precision 掉了近 9 倍，成功率幾乎不動，要先問你的指標量的是「選得準」還是「做得成」
  source_quotes:
  - '**別只盯著檢索準確率。** precision 掉了近 9 倍，成功率幾乎不動。先問你的指標量的是「選得準」還是「做得成」。'
  anchor_type: 部落格判斷
  comparison_target: skill 庫只有 5 個時的 precision 與任務成功率
  qualifiers:
  - text: 這組實驗只在 SkillsBench 上做
    source_quote: 論文在 SkillsBench 上做了三組**互相獨立**的實驗
  importance: 1
  status: normal
- id: c2
  role: context
  text: 論文測的是 skill（寫成 SKILL.md、供 agent 需要時翻閱的做事方法）從 5 個增加到 100 個時，agent 還找不找得到：每個任務的候選庫裡有 1 個正解，其餘是干擾項
  source_quotes:
  - 當 skill 從 5 個長到 100 個，直覺會擔心 agent 挑錯。論文在 SkillsBench 上做了三組**互相獨立**的實驗，每個任務的候選庫裡有 1 個正解，其餘是干擾項
  - Agent Skill 是把可重用的做事方法寫成一份文件（通常是 `SKILL.md`），放在 agent 的執行環境裡，需要時才翻開來用。
  anchor_type: 設計參數
  numeric_kind: non_comparative
  numeric_reason: 計數
  qualifiers:
  - text: 檢索實驗的 Codex 換成了 GPT-5.4，不能和論文其他實驗的數字直接相比
    source_quote: 檢索實驗的 Codex 換成了 GPT-5.4，不能和前面的數字直接相比。
  importance: 2
  status: normal
- id: c3
  role: context
  text: 三組實驗的 precision 意思不同：embedding 檢索看第一名是不是正解；agent 挑選看它說要用的裡面有幾成是正解；真實執行把整個庫放進環境，看它碰過的 skill 裡有幾成是正解
  source_quotes:
  - '| Embedding 檢索 | 算任務描述與 skill 描述的語意相似度，取第一名 | 第一名就是正解的比例 |'
  - '| Agent 挑選 | 給 agent 看清單，請它說要用哪些，不執行任務 | 它挑的裡面有幾成是正解 |'
  - '| 真實執行 | 整個庫放進環境，邊做邊用，事後解析紀錄 | 它碰過的 skill 裡有幾成是正解 |'
  anchor_type: 設計參數
  numeric_kind: non_comparative
  numeric_reason: 計數
  importance: 2
  status: normal
- id: c4
  role: evidence
  text: 真實執行時的 precision 從 29.6% 掉到 3.3%，任務成功率卻是 36.4% 變 39.3%，幾乎沒動
  source_quotes:
  - 真實執行時的 precision 從 29.6% 掉到 3.3%，任務成功率卻是 36.4% 變 39.3%，幾乎沒動。
  anchor_type: 實驗結果
  comparison_target: skill 庫只有 5 個時（precision 29.6%、成功率 36.4%）
  figures:
  - file: figures/demystifying-agent-skills/fig3-retrieval-vs-success.png
    article: demystifying-agent-skills
    src: fig3-retrieval-vs-success.png
    caption: 圖 6｜左：三組實驗的 precision；右：真實執行時的 precision（實線）與任務成功率（虛線）。（來源：原始論文 Figure 3）
    sha256: d3b012aaaed1d89f857e17b0f54f4e4a240c3683099eaa0a399dcc06bfb1717e
  importance: 2
  status: normal
- id: c5
  role: mechanism
  text: 關鍵是 recall（正解被碰到的機會）撐住了：庫有 100 個 skill 時，正解仍有 54.3% 到 73.6% 的機會被碰到，只是旁邊多了一堆不相關的
  source_quotes:
  - 關鍵是 **recall 撐住了**。庫有 100 個 skill 時，正解仍有 54.3% 到 73.6% 的機會被碰到，只是旁邊多了一堆不相關的。
  anchor_type: 實驗結果
  comparison_target: 庫有 100 個 skill 時，正解被碰到的比例範圍
  importance: 2
  status: normal
- id: c6
  role: mechanism
  text: 論文的說法是，精準叫到標準答案的 skill，對成功既不充分、也不必要：叫對了可能還是做錯，叫了相近的 skill 有時也幫得上忙
  source_quotes:
  - 論文的說法是，精準叫到標準答案的 skill，對成功來說既不充分、也不必要：叫對了可能還是做錯，叫了相近的 skill 有時也幫得上忙。
  anchor_type: 原作者解讀
  importance: 3
  status: normal
- id: c7
  role: evidence
  text: Gemini CLI 的 precision 幾乎跟庫的大小成反比，從 18.6% 一路降到 0.7%，而 recall 一直在 66% 左右
  source_quotes:
  - Gemini CLI 的 precision 幾乎跟庫的大小成反比：18.6%、7.1%、3.6%、1.4%、0.7%，而 recall 一直在 66% 左右。
  anchor_type: 部落格考證
  comparison_target: skill 庫只有 5 個時的 precision（18.6%）
  importance: 4
  status: normal
- id: c8
  role: mechanism
  text: precision 下滑比較像分母變大，不能直接讀成「agent 越來越不會選」：如果 agent 在大約三分之二的執行裡把整個庫都掃過一遍，算出來就會是這個樣子
  source_quotes:
  - 如果 agent 在大約三分之二的執行裡把**整個庫都掃過一遍**，算出來就會是這個樣子
  - 這裡的 precision 下滑比較像分母變大，不能直接讀成「agent 越來越不會選」。
  anchor_type: 部落格推論
  qualifiers:
  - text: 這是 blog 從 Gemini CLI 的數字做的推論，論文沒有分析它實際怎麼翻
    source_quote: 這是本文從數字做的推論，論文沒有分析它實際怎麼翻。
  importance: 3
  status: normal
- id: c9
  role: evidence
  text: 離線找 skill，怕的是長得像：干擾項和正解相似時，embedding 命中率從 70.5% 掉到 53.4%；干擾項差很多時，只從 96.6% 掉到 93.2%
  source_quotes:
  - 干擾項和正解相似時，embedding 的命中率從 70.5% 掉到 53.4%；干擾項差很多時，只從 96.6% 掉到 93.2%。
  anchor_type: 實驗結果
  comparison_target: 各自在 skill 庫最小時的命中率；相似對不相似的干擾項
  importance: 2
  status: normal
- id: c10
  role: evidence
  text: 真實執行怕的是數量：不管干擾項像不像，兩種 agent 平均下來，庫有 100 個 skill 時，實際使用的 precision 全都掉到 5% 以下
  source_quotes:
  - '**真實執行，怕的是數量。** 不管干擾項像不像，兩種 agent 平均下來，實際使用的 precision 到 \(k = 100\) 全都掉到 5% 以下。'
  anchor_type: 實驗結果
  comparison_target: 較小的 skill 庫
  importance: 3
  status: normal
- id: c11
  role: evaluation
  text: 清理 skill 庫的優先順序是：先合併或區分描述太相近的 skill，再考慮總數；寫描述時要能和鄰居區分
  source_quotes:
  - 先合併或區分**描述太相近**的 skill，再考慮總數。
  - '**描述要能和鄰居區分。**'
  anchor_type: 部落格判斷
  importance: 2
  status: normal
- id: c12
  role: qualifier
  text: 總數變多的代價，這組實驗沒有在成功率上看到，但也沒有報告多翻的那些 skill 花了多少 token
  source_quotes:
  - 至於總數變多的代價，這組實驗沒有在成功率上看到，但也沒有報告多翻的那些 skill 花了多少 token。
  anchor_type: 部落格判斷
  importance: 3
  status: normal
```
