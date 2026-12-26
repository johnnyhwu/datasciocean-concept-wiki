# 回歸測試

修改任何程式檢查或驗證腳本後，必須執行程式層回歸測試；新增程式檢查時，要同時補上「故意做壞（必須擋下）」與「正確版本（必須放行，測誤殺）」。

## 1. 程式層（已自動化）

```bash
uv run python tests/test_stage1_programs.py
```

涵蓋 `.agents/skills/distill-article/scripts/` 的每支核心腳本：
- `validate_card.py`（結構、逐字比對、`--claim-count`、`figures` 雜湊與圖說、孤兒圖、跨卡同引文錨點一致性、`strengthening_words` HINT）
- `copy_figure.py`、`claim_fingerprints.py`、`add_related.py`、`build_clusters.py`
- `make_auditor_copy.py`、`verify_audit.py`
- `make_reader_copy.py`、`verify_reader.py`
- `verify_final_audit.py`（含 `--check-figures` 附圖核對驗證與嚴重度分級）
- `tests/fixtures/concepts/` 全部範例卡皆須無誤放行。

## 2. 審查者層（抽測建議）

定期用「真實卡＋故意注入錯誤的壞卡」抽測 Track A（`final-audit-prompt.md`）與 Track B（`reader-prompt.md`）：

| 測試情境 | 預期行為 |
|---|---|
| 注入事實錯誤、數字算錯、或把單一資料集放大成「全部」 | Track A 判為 `事實不符` / `數字對不上`（Blocker） |
| 隱藏在別節的實質反例或版本限制被故意拿掉 | Track A 判為 `限定條件掉了`（Blocker） |
| 把 blog 換算或評價誤標為 `官方宣稱` | Track A 判為 `錨點歸屬錯`（Blocker） |
| 附圖數字與主張矛盾，或漏寫 `figure_checks` 位置與讀值 | Track A + `verify_final_audit.py --check-figures` 擋下 |
| 流暢但忠實的改寫、精簡概括的 `qualifiers` | **必須放行（0 Blocker）**，測過度防禦誤殺 |
| 刪掉卡上關鍵自創詞定義，或刪掉核心機制 | Track B 判 `blocks_core: true` 或主軸無引用（Blocker） |
| 只用 `config/background-terms.md` 內的背景詞、結構完整的好卡 | **必須放行（0 Blocker）** |

> 審查者與撰寫者可能共享同模型的盲點，建議人定期冷讀抽查新產出的觀念卡作為外部校準。
