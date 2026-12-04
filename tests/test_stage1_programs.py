"""Stage 1 程式檢查的回歸測試：故意做壞的卡，程式必須抓到；正確的卡必須通過（測誤殺）。

用法（repo 根目錄）：uv run python tests/test_stage1_programs.py
範圍：validate_card（結構與逐字比對）、主張附圖（copy_figure、validate_card 的 figures 檢查、孤兒圖、指紋）、
make_auditor_copy（引文都能定位）、make_reader_copy、verify_reader、verify_audit 與 verify_final_audit（分級規則）、add_related。審查者（subagent）本身的嚴格度不在這裡測，見
.agents/skills/distill-article/references/regression-tests.md。
修改任何程式檢查或審查流程後，要重跑這份。
"""
from __future__ import annotations

import contextlib
import copy
import io
import json
import os
import re
import sys
import tempfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
# 測試用的卡放在 tests/fixtures/concepts/（wiki/concepts/ 是真實觀念庫，可能是空的）
os.environ["DSO_CARDS_DIR"] = str(ROOT / "tests" / "fixtures" / "concepts")
sys.path.insert(0, str(ROOT / ".agents/skills/distill-article/scripts"))

import add_related as AR  # noqa: E402
import claim_fingerprints as CF  # noqa: E402
import copy_figure as CP  # noqa: E402
import make_auditor_copy as MAC  # noqa: E402
import make_reader_copy as MRC  # noqa: E402
import validate_card as VC  # noqa: E402
import verify_audit as VA  # noqa: E402
import verify_final_audit as VF  # noqa: E402
import verify_reader as VR  # noqa: E402
import wikilib as W  # noqa: E402

PARAMS = W.load_params()
CARDS = {c.front["id"]: c for c in W.load_all_cards()}
ALL_IDS = set(CARDS)
GOOD = CARDS["schema-valid-not-correct"]
fails: list[str] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    print(("PASS " if ok else "FAIL ") + name + (f"  {detail}" if detail and not ok else ""))
    if not ok:
        fails.append(name)


def mutated(fn) -> W.Card:
    c = copy.deepcopy(GOOD)
    fn(c)
    return c


def errors_of(card: W.Card) -> str:
    err, _ = VC.check_card(card, ALL_IDS, PARAMS, {})
    return "\n".join(err)


def claim(card: W.Card, cid: str) -> dict:
    return next(c for c in card.claims if c["id"] == cid)


# ---------------------------------------------------------------- 1. validate_card：壞卡要被擋
def other_section_quote() -> str:
    """一段真實存在於 blog、但不在 GOOD 列出的小節內的引文。"""
    blog = W.load_blog("jev-overview", PARAMS)
    allowed = [s for t in GOOD.front["sources"][0]["sections"] for s in W.find_sections(blog, t)]
    for card in CARDS.values():
        for c in card.claims:
            for q in c.get("source_quotes", []):
                if W.quote_in_text(q, blog.full_norm) and not any(W.quote_in_text(q, s.body_norm) for s in allowed):
                    return q
    raise RuntimeError("找不到小節外的引文")


def num_claim(c: W.Card) -> None:
    x = claim(c, "c1")
    x["text"] += "，快 25 倍"
    x.pop("comparison_target", None)


BAD = [
    ("數字主張沒有比較對象", num_claim, "沒有 comparison_target"),
    ("沒有脈絡主張", lambda c: claim(c, "c2").update(role="mechanism"), "至少需要一條 role=context"),
    ("兩條 thesis", lambda c: claim(c, "c2").update(role="thesis"), "thesis 必須恰好一條"),
    ("來源原文是捏造的", lambda c: claim(c, "c1").update(source_quotes=["這句話 blog 裡根本沒有出現過的捏造出處"]), "未逐字出現在 blog"),
    ("來源原文不在列出的小節內", lambda c: claim(c, "c1").update(source_quotes=[other_section_quote()]), "不在 sources.sections"),
    ("豁免數字卻含倍數", lambda c: (claim(c, "c1").update(text="快 25 倍", numeric_kind="non_comparative", numeric_reason="規格上限"),
                              claim(c, "c1").pop("comparison_target", None)), "比較性數字寫法"),
    ("豁免理由不在清單", lambda c: (claim(c, "c1").update(text="上限是 8 個", numeric_kind="non_comparative", numeric_reason="隨便"),
                              claim(c, "c1").pop("comparison_target", None)), "numeric_reason"),
    ("author_confirmed 沒有日期", lambda c: claim(c, "c1").update(status="author_confirmed"), "confirmation.date"),
    ("錨點類型不在清單", lambda c: claim(c, "c1").update(anchor_type="亂寫"), "不在清單內"),
    ("thesis 重要度不是 1", lambda c: claim(c, "c1").update(importance=2), "importance 必須是 1"),
    ("缺 article_title", lambda c: c.front["sources"][0].pop("article_title"), "缺少 article_title"),
    ("article_title 與 blog 不符", lambda c: c.front["sources"][0].update(article_title="別篇文章"), "article_title 與 blog 標題不一致"),
    ("來源小節不存在", lambda c: c.front["sources"][0].update(sections=["不存在的小節標題"]), "來源段落不存在"),
    ("related 指向不存在的觀念", lambda c: c.front.update(related=["no-such-concept"]), "指向不存在的觀念"),
    ("frontmatter id 與檔名不符", lambda c: c.front.update(id="other-id"), "與檔名"),
    ("claim id 重複", lambda c: claim(c, "c2").update(id="c1"), "claim id 卡內重複"),
    ("沒有任何 claim", lambda c: c.claims.clear(), "沒有任何 claim"),
]
for name, fn, expect in BAD:
    out = errors_of(mutated(fn))
    check(f"validate 擋下：{name}", expect in out, f"預期含 {expect!r}，實際：{out[:200]!r}")

for cid, card in CARDS.items():
    check(f"validate 放行（測誤殺）：{cid}", not errors_of(card), errors_of(card)[:200])

# ---------------------------------------------------------------- 1b. 主張數檢查（只在合併階段用 --claim-count）
class _FakeCard:
    def __init__(self, n: int) -> None:
        self.claims = [{}] * n


lo, hi = PARAMS["wiki"]["card_claim_range"]
check("claim-count：低於下限 → 擋下", any("少於下限" in e for e in VC.check_claim_count(_FakeCard(lo - 1), PARAMS)))
check("claim-count：高於上限 → 擋下", any("超過上限" in e for e in VC.check_claim_count(_FakeCard(hi + 1), PARAMS)))
check("claim-count：下限與上限本身放行（測誤殺）", not VC.check_claim_count(_FakeCard(lo), PARAMS) and not VC.check_claim_count(_FakeCard(hi), PARAMS))
_over = next((c for c in CARDS.values() if len(c.claims) > hi), None)
if _over is not None:
    with contextlib.redirect_stdout(io.StringIO()):
        rc_default = VC.main([str(_over.path)])
        rc_count = VC.main(["--claim-count", str(_over.path)])
    check("claim-count：預設不檢查，加 --claim-count 才擋（旗標有接上）", rc_default == 0 and rc_count == 1)
else:
    check("claim-count：fixtures 內需有一張超過上限的卡來測旗標", False)

# ---------------------------------------------------------------- 1c. HINT：自己加的因果、範圍、絕對詞；YAML 解析失敗
def hints_of(card: W.Card) -> list[str]:
    return VC.check_card(card, ALL_IDS, PARAMS, {})[1]


_c1_text = claim(GOOD, "c1")["text"]
check("validate HINT：主張有引文沒有的「因此」", any(h.startswith("[c1]") and "因此" in h and "但引文沒有" in h for h in hints_of(
    mutated(lambda c: claim(c, "c1").update(text=_c1_text + "，因此所有輸出都可信")))))
check("validate HINT：沒加詞的原卡不提示（測誤殺）", not any("但引文沒有" in h and h.startswith("[c1]") for h in hints_of(GOOD)))
check("validate HINT：引文本身有那個詞就不提示（測誤殺）", not any(h.startswith("[c3]") and "所以" in h and "但引文沒有" in h for h in hints_of(GOOD)))
with tempfile.TemporaryDirectory() as _tmp:
    _bad = Path(_tmp) / "broken-yaml.md"
    _bad.write_text(GOOD.path.read_text(encoding="utf-8").replace(
        "text: 「不會幻覺」只保證輸出格式合法", "text: 註: 這句有半形冒號，「不會幻覺」只保證輸出格式合法", 1), encoding="utf-8")
    try:
        W.parse_card(_bad)
        check("YAML 解析失敗：parse_card 丟出 CardYAMLError", False, "沒有丟出")
    except W.CardYAMLError as e:
        check("YAML 解析失敗：訊息含行號與加引號的提示", "第" in str(e) and "雙引號" in str(e), str(e))
    _out = io.StringIO()
    with contextlib.redirect_stdout(_out):
        _rc = VC.main([str(_bad), str(GOOD.path)])
    check("YAML 解析失敗：validate 轉成這張卡的 ERROR、其他卡照驗", _rc == 1 and "broken-yaml.md: FAIL" in _out.getvalue()
          and f"{GOOD.path.name}: PASS" in _out.getvalue(), _out.getvalue()[:300])

# ---------------------------------------------------------------- 2. make_auditor_copy：每條引文都定位得到
for cid, card in CARDS.items():
    blogs = [W.load_blog(s["article"], PARAMS) for s in card.front["sources"]]
    sets = [MAC.split_blocks(b.body) for b in blogs]
    bad = []
    for c in card.claims:
        for q in list(c.get("source_quotes", [])) + [x["source_quote"] for x in c.get("qualifiers") or [] if x.get("source_quote")]:
            hit = [MAC.locate(bs, q) for bs in sets]
            if not any(h for h in hit):
                bad.append(f"{c['id']}:{q[:20]}")
    check(f"auditor copy 引文都能定位到段落：{cid}", not bad, str(bad[:3]))

with tempfile.TemporaryDirectory() as d:
    out = Path(d) / "a.md"
    with contextlib.redirect_stdout(io.StringIO()):
        MAC.main(str(GOOD.path), str(out), {"c1"}, 0, "paragraph")
    text = out.read_text(encoding="utf-8")
    check("auditor copy --only：其他主張只列文字、不附引用", "## 其他主張" in text and text.count("主張：") == 1)
    with contextlib.redirect_stdout(io.StringIO()):
        MAC.main(str(GOOD.path), str(out), None, 0, "quote")
    check("auditor copy quote 模式沒有段落區塊", "## 引文所在的 blog 段落" not in out.read_text(encoding="utf-8"))
    check("auditor copy 不洩漏 sources 的 url", "datasciocean.com" not in text)


# ---------------------------------------------------------------- 3. verify_audit 分級
def audit_json(card: W.Card, tweak=None) -> dict:
    claims = []
    for c in card.claims:
        claims.append({"claim_id": c["id"], "errors": [],
                       "atoms": [{"text": c["text"][:20], "verdict": "完全支持", "blog_quote": c["source_quotes"][0], "note": ""}]})
    data = {"card_id": card.front["id"], "claims": claims, "recalculations": [], "cross_claim_conflicts": [],
            "blog_internal_contradictions": [], "card_gaps": []}
    if tweak:
        tweak(data)
    return data


def run_audit(data: dict, copy_path: str | None = None) -> tuple[int, str]:
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "a.json"
        p.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = VA.main(str(GOOD.path), str(p), None, copy_path)
        return rc, buf.getvalue()


def first_atom(d, cid="c1"):
    return next(c for c in d["claims"] if c["claim_id"] == cid)["atoms"][0]


def claim_entry(d, cid):
    return next(c for c in d["claims"] if c["claim_id"] == cid)


rc, _ = run_audit(audit_json(GOOD))
check("verify_audit：全部完全支持 → 通過", rc == 0)
rc, out = run_audit(audit_json(GOOD, lambda d: first_atom(d).update(verdict="不支持")))
check("verify_audit：不支持 → 擋下", rc == 1 and "BLOCKER" in out)
rc, _ = run_audit(audit_json(GOOD, lambda d: claim_entry(d, "c1").update(errors=["數字對不上"])))
check("verify_audit：數字對不上 → 擋下", rc == 1)
rc, _ = run_audit(audit_json(GOOD, lambda d: claim_entry(d, "c1").update(errors=["主張與來源措辭不同"])))
check("verify_audit：措辭不同 → 只記錄不擋（測誤殺）", rc == 0)
rc, _ = run_audit(audit_json(GOOD, lambda d: first_atom(d).update(verdict="部分支持", note="x")))
check("verify_audit：部分支持 → 只記錄不擋", rc == 0)
rc, out = run_audit(audit_json(GOOD, lambda d: first_atom(d).update(blog_quote="blog 沒有的捏造引用", verdict="不支持")))
check("verify_audit：審查者的捏造引用 → 列備註、不擋卡", rc == 0 and "審查者引用未逐字" in out)
rc, _ = run_audit(audit_json(GOOD, lambda d: d["claims"].pop()))
check("verify_audit：漏審一條主張 → 擋下", rc == 1)
rc, _ = run_audit(audit_json(GOOD, lambda d: claim_entry(d, "c7").update(atoms=[{"text": "x", "verdict": "找不到", "blog_quote": "", "note": ""}])))
check("verify_audit：pending 主張的問題不擋（測誤殺）", rc == 0)
rc, _ = run_audit(audit_json(GOOD, lambda d: (claim_entry(d, "c3")["atoms"][0].update(text="錨點類型：官方宣稱", verdict="不支持"))))
check("verify_audit：卡標官方宣稱而錨點類型被判不支持 → 擋下", rc == 1)
rc, _ = run_audit(audit_json(GOOD, lambda d: (claim_entry(d, "c6")["atoms"][0].update(text="錨點類型：社群評論", verdict="不支持"))))
check("verify_audit：其他錨點邊界爭議 → 只記錄（測誤殺）", rc == 0)

with tempfile.TemporaryDirectory() as d:
    cp = Path(d) / "copy.md"
    with contextlib.redirect_stdout(io.StringIO()):
        MAC.main(str(GOOD.path), str(cp), {"c1"}, 0, "paragraph")
    data = audit_json(GOOD)
    claim_entry(data, "c3")["atoms"][0]["blog_quote"] = claim(GOOD, "c4")["source_quotes"][0]  # 真的 blog 原文，但不在 c1 的副本內
    data["claims"] = [c for c in data["claims"] if c["claim_id"] in ("c1", "c3")]
    with tempfile.TemporaryDirectory() as d2:
        p = Path(d2) / "a.json"
        p.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            VA.main(str(GOOD.path), str(p), ["c1", "c3"], str(cp))
        check("verify_audit --copy：引用副本以外的原文 → 列備註", "越界" in buf.getvalue())


# ---------------------------------------------------------------- 4. verify_final_audit 分級
def run_final(data: dict) -> tuple[int, str]:
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "f.json"
        p.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = VF.main(str(p), [str(GOOD.path)])
        return rc, buf.getvalue()


REAL_Q = claim(GOOD, "c1")["source_quotes"][0]
base = {"article": "jev-overview", "findings": [], "cross_card_conflicts": [], "blog_internal_contradictions": []}
rc, _ = run_final(base)
check("final audit：沒有發現 → 通過", rc == 0)
rc, out = run_final({**base, "findings": [{"card_id": GOOD.front["id"], "claim_ids": ["c1"], "type": "斷章取義", "blog_quote": REAL_Q, "note": "x"}]})
check("final audit：斷章取義（引文真實）→ 擋下", rc == 1 and "BLOCKER" in out)
rc, out = run_final({**base, "findings": [{"card_id": GOOD.front["id"], "claim_ids": ["c1"], "type": "斷章取義", "blog_quote": "捏造的原文", "note": "x"}]})
check("final audit：審查者引用不逐字 → 只記錄", rc == 0)
rc, _ = run_final({**base, "findings": [{"card_id": GOOD.front["id"], "claim_ids": ["c7"], "type": "限定條件掉了", "blog_quote": REAL_Q, "note": "x"}]})
check("final audit：pending 主張的問題不擋（測誤殺）", rc == 0)
rc, _ = run_final({**base, "findings": [{"card_id": GOOD.front["id"], "claim_ids": ["c1"], "type": "卡漏掉重點", "blog_quote": REAL_Q, "note": "x"}]})
check("final audit：卡漏掉重點 → 只記錄", rc == 0)
rc, _ = run_final({**base, "cross_card_conflicts": [{"items": [], "note": "x"}]})
check("final audit：跨卡矛盾 → 撰寫者裁決（exit 2）", rc == 2)
rc, _ = run_final({**base, "blog_internal_contradictions": [{"description": "x", "quotes": [REAL_Q], "related": []}]})
check("final audit：blog 內部矛盾 → 撰寫者裁決（exit 2）", rc == 2)


# ---------------------------------------------------------------- 5. 數字檢查：名稱標籤與「計數」豁免
def label_claim(c: W.Card) -> None:
    x = claim(c, "c1")
    x["text"] = "Stage 3 與 D2S 的第 2 點，挑戰 5 見 §1，Step 2 的做法"
    x.pop("comparison_target", None)
    x.pop("numeric_kind", None)


def label_with_ratio(c: W.Card) -> None:
    x = claim(c, "c1")
    x["text"] = "Stage 3 快 25 倍"
    x.pop("comparison_target", None)
    x.pop("numeric_kind", None)


def count_claim(c: W.Card) -> None:
    x = claim(c, "c1")
    x["text"] = "訓練樣本有 80 筆"
    x.update(numeric_kind="non_comparative", numeric_reason="計數")
    x.pop("comparison_target", None)


def count_with_ratio(c: W.Card) -> None:
    x = claim(c, "c1")
    x["text"] = "訓練樣本有 80 筆，快 25 倍"
    x.update(numeric_kind="non_comparative", numeric_reason="計數")
    x.pop("comparison_target", None)


check("數字檢查：Stage 3、Step 2、D2S、第 2 點、挑戰 5、§1 這類名稱標籤不算含數字（測誤殺）",
      "沒有 comparison_target" not in errors_of(mutated(label_claim)))
check("數字檢查：名稱標籤旁邊有倍數仍擋下", "沒有 comparison_target" in errors_of(mutated(label_with_ratio)))
e = errors_of(mutated(count_claim))
check("數字檢查：「計數」豁免放行（測誤殺）", "不在允許清單" not in e and "比較性" not in e and "沒有 comparison_target" not in e)
check("數字檢查：「計數」豁免含倍數仍擋下", "比較性數字寫法" in errors_of(mutated(count_with_ratio)))


# ---------------------------------------------------------------- 6. make_reader_copy 與 verify_reader
def reader_copy_text(extra: str = "") -> str:
    with tempfile.TemporaryDirectory() as d:
        src = Path(d) / "card.md"
        src.write_text(GOOD.path.read_text(encoding="utf-8") + extra, encoding="utf-8")
        out = Path(d) / "reader.md"
        MRC.main(str(src), str(out))
        return out.read_text(encoding="utf-8")


NOTES = "\n## 名詞補充（通用知識，非 blog 內容）\n\n- **recall**：所有真正相關的內容中，被找出來的比例。\n"
t = reader_copy_text(NOTES)
check("make_reader_copy：附上「名詞補充」小節", "名詞補充" in t and "被找出來的比例" in t)
check("make_reader_copy：仍不洩漏引文與參考文獻", "source_quotes" not in t and "source_quote" not in t)
check("make_reader_copy：沒有名詞補充的卡不多出內容", "名詞補充" not in reader_copy_text())


def run_reader(qa: list[tuple[str, str, list]], traps=None) -> tuple[int, str]:
    with tempfile.TemporaryDirectory() as d:
        copy_p = Path(d) / "reader.md"
        MRC.main(str(GOOD.path), str(copy_p))
        q1 = claim(GOOD, "c1")["text"]
        cite = [{"claim_id": "c1", "quote": q1}]
        data = {"card_id": GOOD.front["id"],
                "core": {k: {"answer": "x", "citations": cite} for k in ("thesis", "mechanism", "evidence")},
                "terms": [],
                "card_only_questions": [{"q": q, "answer": a, "citations": (cite if use else [])} for q, a, use in qa]}
        p = Path(d) / "r.json"
        p.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = VR.main(str(copy_p), str(p), traps)
        return rc, buf.getvalue()


rc, _ = run_reader([("題一", "有答案", True), ("陷阱", "卡上沒寫", False)], [2])
check("verify_reader：有引用作答、陷阱題答沒寫 → 通過", rc == 0)
rc, _ = run_reader([("題一", "答案如下。另外卡上沒有說明某個細節。", True), ("陷阱", "卡上沒寫", False)], [2])
check("verify_reader：有引用的完整作答，順帶寫「卡上沒有說明…」→ 通過（測誤殺）", rc == 0)
rc, out = run_reader([("題一", "卡上沒寫", False), ("陷阱", "卡上沒寫", False)], [2])
check("verify_reader：專屬題答「卡上沒寫」→ 漏看，退回", rc == 1 and "漏看" in out)
rc, out = run_reader([("題一", "有答案", True), ("陷阱", "硬答一個", False)], [2])
check("verify_reader：陷阱題硬答 → 退回", rc == 1 and "陷阱題硬答" in out)


# ---------------------------------------------------------------- 7. 主張附圖（figures）
FIG_SLUG = "adaptive-chunking"


def pick_figure_card_parts() -> tuple[dict, str, str]:
    """從 blog 的圖挑出一張 + 它所在小節裡一句沒有數字的純文字，當測試卡的引文。"""
    blog = W.load_blog(FIG_SLUG, PARAMS)
    for img in W.blog_images(blog):
        if not img["section"]:
            continue
        lines = blog.body.splitlines()
        start = next((i for i, ln in enumerate(lines) if re.match(rf"^#{{2,6}}\s+{re.escape(img['section'])}\s*$", ln)), None)
        for ln in lines[start + 1:] if start is not None else []:
            if ln.startswith("#"):
                break
            t = ln.strip()
            if 15 <= len(t) <= 120 and not re.search(r"[\d*\[\]`|>{}!#-]", t) and "$" not in t:
                return img, img["section"], t
    raise RuntimeError(f"{FIG_SLUG} 找不到適合的圖與引文（blog 改動過？調整 FIG_SLUG）")


def write_card_file(card: W.Card, path: Path) -> None:
    path.write_text("---\n" + yaml.safe_dump(card.front, allow_unicode=True, sort_keys=False) + "---\n\n## 主張\n\n```yaml\n"
                    + yaml.safe_dump({"claims": card.claims}, allow_unicode=True, sort_keys=False) + "```\n", encoding="utf-8")


_fig_img, _fig_section, _fig_quote = pick_figure_card_parts()
_fig_blog = W.load_blog(FIG_SLUG, PARAMS)
_real_wiki = W.WIKI_DIR
with tempfile.TemporaryDirectory() as _tmp:
    W.WIKI_DIR = Path(_tmp) / "wiki"
    with contextlib.redirect_stdout(io.StringIO()) as _out:
        rc_copy = CP.main(FIG_SLUG, _fig_img["src"])
    _snippet = yaml.safe_load(_out.getvalue().split("貼進主張（與 text 同層）：\n", 1)[1])["figures"][0]
    _dest = W.WIKI_DIR / _snippet["file"]
    check("copy_figure：複製成功、sha256 與 blog 原圖一致",
          rc_copy == 0 and _dest.is_file() and W.sha256_of(_dest) == _snippet["sha256"] == W.sha256_of(_fig_blog.path.parent / _fig_img["src"]))
    with contextlib.redirect_stdout(io.StringIO()):
        rc_missing = CP.main(FIG_SLUG, "no-such-figure.png")
    check("copy_figure：blog 沒引用的檔名 → 擋下", rc_missing == 1)
    with contextlib.redirect_stdout(io.StringIO()) as _out4:
        CP.main(FIG_SLUG, _fig_img["src"], indent=4)
    _lines = _out4.getvalue().split("貼進主張（與 text 同層）：\n", 1)[1].splitlines()
    _snip4 = yaml.safe_load("\n".join(_lines))
    check("copy_figure --indent：每行縮排 4 格，仍是合法 YAML 且內容不變",
          all(ln.startswith("    ") for ln in _lines) and _snip4["figures"][0]["sha256"] == _snippet["sha256"])

    def fig_card(figs=None, status="normal") -> W.Card:
        front = {"id": "figure-test", "title": "附圖測試", "context_type": "evidence_from_single_source",
                 "sources": [{"article": FIG_SLUG, "article_title": _fig_blog.title, "url": "x",
                              "sections": [_fig_section], "first_appearance": True}],
                 "parent": None, "related": [], "status": "active"}
        base = {"text": _fig_quote, "source_quotes": [_fig_quote], "anchor_type": "部落格判斷", "status": "normal"}
        claims = [{"id": "c1", "role": "thesis", "importance": 1, **base, "status": status},
                  {"id": "c2", "role": "context", "importance": 2, **base}]
        if figs is not None:
            claims[0]["figures"] = figs
        return W.Card(Path("figure-test.md"), front, claims)

    def fig_errors(card: W.Card) -> str:
        err, _ = VC.check_card(card, ALL_IDS | {"figure-test"}, PARAMS, {})
        return "\n".join(err)

    good_fig = [dict(_snippet)]
    check("validate 放行（測誤殺）：附圖的主張", not fig_errors(fig_card(good_fig)), fig_errors(fig_card(good_fig))[:300])
    check("validate 放行（測誤殺）：沒有附圖的主張", not fig_errors(fig_card()))

    def with_fig(**kw):
        return fig_card([{**_snippet, **kw}])

    def lacks(k):
        return fig_card([{kk: v for kk, v in _snippet.items() if kk != k}])

    BAD_FIG = [
        ("figures 不是物件清單", fig_card(["x"]), "figures 必須是物件清單"),
        ("figures 超過每條主張張數上限", fig_card([dict(_snippet)] * (PARAMS["wiki"]["figure_max_per_claim"] + 1)), "超過每條主張上限"),
        ("figures 缺 sha256", lacks("sha256"), "缺少"),
        ("figures 缺 caption", lacks("caption"), "缺少"),
        ("figures 的 article 不在 sources", with_fig(article="jev-overview", file="figures/jev-overview/" + _snippet["src"]), "不在這張卡的 sources"),
        ("figures 的 file 路徑與 article／src 不符", with_fig(file="figures/other/" + _snippet["src"]), "file 必須是"),
        ("figures 的 src 不是 blog 引用的圖", with_fig(src="no-such.png", file=f"figures/{FIG_SLUG}/no-such.png"), "沒有 image shortcode"),
        ("figures 的 caption 與 blog 不一致", with_fig(caption=_snippet["caption"] + "（被改過）"), "caption 與 blog 的圖說不一致"),
        ("figures 的副檔名不在白名單", with_fig(src="x.exe", file=f"figures/{FIG_SLUG}/x.exe"), "副檔名"),
        ("figures 的 sha256 與 blog 原圖不符（blog 改了圖）", with_fig(sha256="0" * 64), "blog 的原圖已改變"),
        ("figures 的 sha256 與 wiki 內的圖不符", with_fig(sha256="0" * 64), "wiki 裡的圖與記錄的 sha256 不符"),
    ]
    for name, fc, expect in BAD_FIG:
        out = fig_errors(fc)
        check(f"validate 擋下：{name}", expect in out, f"預期含 {expect!r}，實際：{out[:200]!r}")

    # 同一張圖在 blog 出現兩次、圖說不同：caption 與任一處一致就放行，兩處都不一致仍擋下
    _real_blog_images = W.blog_images
    W.blog_images = lambda b: [{**_fig_img, "caption": "另一處的不同圖說"}] + _real_blog_images(b)
    try:
        check("validate 放行（測誤殺）：同一張圖出現兩次，caption 對上第二處的圖說", not fig_errors(fig_card(good_fig)),
              fig_errors(fig_card(good_fig))[:300])
        check("validate 擋下：同一張圖出現兩次，caption 兩處都對不上",
              "caption 與 blog 的圖說不一致" in fig_errors(with_fig(caption="兩處都沒有的圖說")))
    finally:
        W.blog_images = _real_blog_images

    _backup = _dest.read_bytes()
    _dest.write_bytes(_backup + b"tampered")
    check("validate 擋下：wiki 內的圖被改過", "wiki 裡的圖與記錄的 sha256 不符" in fig_errors(fig_card(good_fig)))
    _dest.unlink()
    check("validate 擋下：wiki 內沒有圖檔", "wiki 裡沒有這個檔案" in fig_errors(fig_card(good_fig)))
    _dest.write_bytes(_backup)

    check("孤兒圖：被主張引用的圖不算孤兒（測誤殺）", not VC.orphan_figures([fig_card(good_fig)]))
    stray = W.WIKI_DIR / "figures" / FIG_SLUG / "stray.png"
    stray.write_bytes(b"x")
    check("孤兒圖：沒被任何主張引用的圖 → 抓到", VC.orphan_figures([fig_card(good_fig)]) == [f"figures/{FIG_SLUG}/stray.png"])
    stray.unlink()

    # 指紋：換圖要觸發重審
    _dangling = fig_card(good_fig)
    _dangling.claims[0]["text"] = "如圖所示，" + _fig_quote
    _, _h = VC.check_card(_dangling, ALL_IDS | {"figure-test"}, PARAMS, {})
    check("validate HINT：主張文字有「如圖」這類指向圖的字眼", any("指向圖表" in h for h in _h))
    _ok = fig_card(good_fig)
    _ok.claims[0]["text"] = "在測試集上表現最好，" + _fig_quote
    _, _h2 = VC.check_card(_ok, ALL_IDS | {"figure-test"}, PARAMS, {})
    check("validate HINT：「上表現」不誤判成「上表」（測誤殺）", not any("指向圖表" in h for h in _h2))
    c_plain, c_fig = fig_card().claims[0], fig_card(good_fig).claims[0]
    c_new = fig_card([{**_snippet, "sha256": "1" * 64}]).claims[0]
    check("指紋：附圖與否、換圖都會改變指紋", len({CF.fp(c_plain), CF.fp(c_fig), CF.fp(c_new)}) == 3)

    # 審查副本
    card_path = Path(_tmp) / "figure-test.md"
    write_card_file(fig_card(good_fig), card_path)
    aud = Path(_tmp) / "aud.md"
    with contextlib.redirect_stdout(io.StringIO()):
        MAC.main(str(card_path), str(aud), None, 0, "paragraph")
    aud_text = aud.read_text(encoding="utf-8")
    check("auditor copy：列出參考圖的絕對路徑與 blog 圖說", str(_dest) in aud_text and _snippet["caption"][:10] in aud_text)
    check("auditor copy：列出卡上的 file 值（供審查者填 figure_checks）", f"file={_snippet['file']}" in aud_text)
    check("auditor copy：圖說標明不能當支持依據", "不能當主張的支持依據" in aud_text)
    rd = Path(_tmp) / "reader.md"
    MRC.main(str(card_path), str(rd))
    check("reader copy：不含附圖", "figures" not in rd.read_text(encoding="utf-8") and _snippet["file"] not in rd.read_text(encoding="utf-8"))

    # verify_audit 的 figure_checks
    def run_fig_audit(tweak=None, status="normal") -> tuple[int, str]:
        card = fig_card(good_fig, status=status)
        write_card_file(card, card_path)
        data = audit_json(card)
        data["claims"][0]["figure_checks"] = [{"file": _snippet["file"], "verdict": "一致", "location": "圖左上角", "read": "三個方塊", "note": ""}]
        if tweak:
            tweak(data)
        p = Path(_tmp) / "a.json"
        p.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = VA.main(str(card_path), str(p), None, None)
        return rc, buf.getvalue()

    def fig_check(d):
        return d["claims"][0]["figure_checks"][0]

    rc, out = run_fig_audit()
    check("verify_audit 附圖：一致且寫出位置與內容 → 通過（測誤殺）", rc == 0, out[:200])
    rc, out = run_fig_audit(lambda d: fig_check(d).update(file=str(W.WIKI_DIR / _snippet["file"])))
    check("verify_audit 附圖：審查者填圖檔完整路徑也接受（測誤殺）", rc == 0, out[:200])
    rc, out = run_fig_audit(lambda d: d["claims"][0].update(figure_checks=None))
    check("verify_audit 附圖：figure_checks 為 null → 視為漏核、不當掉", rc == 1 and "沒有核對附圖" in out)
    rc, out = run_fig_audit(lambda d: d["claims"][0].pop("figure_checks"))
    check("verify_audit 附圖：沒有核對附圖 → 擋下", rc == 1 and "沒有核對附圖" in out)
    for v in ("矛盾", "不相關", "看不清"):
        rc, out = run_fig_audit(lambda d, v=v: fig_check(d).update(verdict=v))
        check(f"verify_audit 附圖：{v} → 擋下", rc == 1 and f"附圖{v}" in out)
    rc, out = run_fig_audit(lambda d: fig_check(d).update(location=""))
    check("verify_audit 附圖：一致但沒寫位置 → 擋下", rc == 1 and "沒有寫出圖上位置" in out)
    rc, out = run_fig_audit(lambda d: fig_check(d).update(verdict="差不多"))
    check("verify_audit 附圖：判定值非法 → 擋下", rc == 1 and "判定值非法" in out)
    rc, out = run_fig_audit(lambda d: fig_check(d).update(verdict="矛盾"), status="pending_author_confirmation")
    check("verify_audit 附圖：pending 主張的圖問題不擋（測誤殺）", rc == 0)

    # 圖說當限定條件的來源（只限範圍、資料集、設定；引文必須在這條主張自己附圖的圖說裡）
    _cap_frag = _snippet["caption"][:14]

    def cap_card(source="figure_caption", quote=None, figs=True) -> W.Card:
        card = fig_card(good_fig if figs else None)
        q = {"text": "範圍：這張圖說交代的設定", "source_quote": quote if quote is not None else _cap_frag}
        if source is not None:
            q["source"] = source
        card.claims[0]["qualifiers"] = [q]
        return card

    check("validate 放行（測誤殺）：限定條件引用這條主張自己附圖的圖說", not fig_errors(cap_card()), fig_errors(cap_card())[:300])
    check("validate 擋下：標明來源是圖說，但引文不在圖說裡",
          "未逐字出現在這條主張自己附的圖的圖說" in fig_errors(cap_card(quote="這句話不在任何圖說裡面的句子")))
    check("validate 擋下：標明來源是圖說，但這條主張沒有附圖",
          "未逐字出現在這條主張自己附的圖的圖說" in fig_errors(cap_card(figs=False)))
    check("validate 擋下：qualifier 的 source 不是 figure_caption", "source 只能是 figure_caption" in fig_errors(cap_card(source="blog")))
    check("validate 擋下：沒標來源的限定條件，引文是圖說（圖說不在 blog 引文範圍）",
          "未逐字出現在 blog" in fig_errors(cap_card(source=None)))
    check("指紋：限定條件的來源欄位改變會改變指紋", CF.fp(cap_card().claims[0]) != CF.fp(cap_card(source=None).claims[0]))

    write_card_file(cap_card(), card_path)
    with contextlib.redirect_stdout(io.StringIO()):
        MAC.main(str(card_path), str(aud), None, 0, "paragraph")
    check("auditor copy：圖說來源的限定條件標明「來源：這條主張附圖的圖說」", "來源：這條主張附圖的圖說" in aud.read_text(encoding="utf-8"))

    def run_cap_audit(tweak) -> tuple[int, str]:
        card = cap_card()
        data = audit_json(card)
        data["claims"][0]["figure_checks"] = [{"file": _snippet["file"], "verdict": "一致", "location": "圖左上角", "read": "三個方塊", "note": ""}]
        tweak(data)
        p = Path(_tmp) / "cap-audit.json"
        p.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = VA.main(str(card_path), str(p), None, None)
        return rc, buf.getvalue()

    rc, out = run_cap_audit(lambda d: None)
    check("verify_audit：圖說來源的限定條件、其餘照常 → 通過（測誤殺）", rc == 0, out[:200])
    rc, out = run_cap_audit(lambda d: d["claims"][0]["atoms"][0].update(blog_quote=_cap_frag))
    check("verify_audit：只引用圖說就判完全支持 → 擋下（圖說不能撐主張）", rc == 1 and "只引用了圖說" in out, out[:200])
    rc, out = run_cap_audit(lambda d: d["claims"][0]["atoms"][0].update(blog_quote=_cap_frag, verdict="部分支持"))
    check("verify_audit：引用圖說但判部分支持 → 只記錄不擋", rc == 0 and "引用的是圖說" in out, out[:200])

    def run_cap_final(quote: str) -> tuple[int, str]:
        p = Path(_tmp) / "cap-final.json"
        p.write_text(json.dumps({"article": FIG_SLUG, "cross_card_conflicts": [], "blog_internal_contradictions": [],
                                 "findings": [{"card_id": "figure-test", "claim_ids": ["c1"], "type": "限定條件掉了",
                                               "blog_quote": quote, "note": "x"}]}, ensure_ascii=False), encoding="utf-8")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = VF.main(str(p), [str(card_path)])
        return rc, buf.getvalue()

    rc, out = run_cap_final(_cap_frag)
    check("verify_final_audit：審查者引用圖說也算 blog 原文（成立的發現會擋）", rc == 1 and "BLOCKER" in out, out[:200])
    rc, out = run_cap_final("捏造的圖說內容")
    check("verify_final_audit：引用不在 blog 也不在圖說 → 只記錄", rc == 0, out[:200])
    W.WIKI_DIR = _real_wiki

# --- add_related：雙向寫入 related，沿用原本的縮排，其他文字不動 ---
_HEAD = "---\nid: {id}\ntitle: t\n{rel}status: active\n---\n\n## 主張\n\nbody {id}\n"
with tempfile.TemporaryDirectory() as _tmp:
    _real_cards = W.CARDS_DIR
    W.CARDS_DIR = Path(_tmp)
    for cid, rel in [("a", "related:\n  - x\n"), ("b", "related: []\n"), ("c", "related:\n- y\n"),
                     ("d", "related: [x]\n"), ("x", "related: []\n"), ("y", "related: []\n")]:
        (Path(_tmp) / f"{cid}.md").write_text(_HEAD.format(id=cid, rel=rel), encoding="utf-8")

    def rel_of(cid: str) -> list:
        return W.parse_card(Path(_tmp) / f"{cid}.md").front.get("related")

    with contextlib.redirect_stdout(io.StringIO()):
        rc = AR.main(["a", "b", "c"])
    check("add_related：hub 模式雙向寫入", rc == 0 and rel_of("a") == ["x", "b", "c"]
          and rel_of("b") == ["a"] and rel_of("c") == ["y", "a"], str([rel_of(i) for i in "abc"]))
    _a = (Path(_tmp) / "a.md").read_text(encoding="utf-8")
    _c = (Path(_tmp) / "c.md").read_text(encoding="utf-8")
    check("add_related：沿用原本的清單縮排（兩格與不縮排）", "  - b\n" in _a and "\n- a\n" in _c, _a + _c)
    check("add_related：其餘文字不動", _a.endswith("status: active\n---\n\n## 主張\n\nbody a\n"), _a)
    with contextlib.redirect_stdout(io.StringIO()):
        AR.main(["--mesh", "b", "c", "d"])
        AR.main(["--mesh", "b", "c", "d"])
    check("add_related：mesh 兩兩互設、重跑不重複、flow 寫法改成清單", rel_of("b") == ["a", "c", "d"]
          and rel_of("d") == ["x", "b", "c"], str([rel_of(i) for i in "bcd"]))
    with contextlib.redirect_stdout(io.StringIO()):
        rc = AR.main(["a", "no-such-card"])
    check("add_related：卡不存在 → 不寫入", rc == 1 and rel_of("a") == ["x", "b", "c"])
    W.CARDS_DIR = _real_cards

# ---------------------------------------------------------------- 指紋快照與跨卡錨點一致
with tempfile.TemporaryDirectory() as _tmp:
    card_path = Path(_tmp) / f"{GOOD.front['id']}.md"
    write_card_file(copy.deepcopy(GOOD), card_path)
    aud = Path(_tmp) / "aud.md"
    with contextlib.redirect_stdout(io.StringIO()):
        MAC.main(str(card_path), str(aud), None, 0, "paragraph")
    snap_path = Path(str(aud) + ".fp.json")
    check("auditor copy：寫出送審指紋快照", snap_path.exists() and len(json.loads(snap_path.read_text())) == len(GOOD.claims))
    edited = copy.deepcopy(GOOD)
    first = edited.claims[0]["id"]
    edited.claims[0]["anchor_type"] = "部落格判斷" if edited.claims[0]["anchor_type"] != "部落格判斷" else "部落格推論"
    write_card_file(edited, card_path)
    acc = Path(_tmp) / "acc.json"
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        CF.main(["save", str(acc), str(card_path), "--snapshot", str(snap_path)])
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(io.StringIO()):
        CF.main(["diff", str(acc), str(card_path)])
    check("指紋快照：送審後才改的主張（只改錨點）不會被存成通過", buf.getvalue().strip() == first, buf.getvalue())

    a, b = copy.deepcopy(GOOD), copy.deepcopy(GOOD)
    b.front["id"] = "other-card"
    check("跨卡錨點：引文相同、錨點一致 → 不報（測誤殺）", VC.anchor_conflicts([a, b]) == [])
    b.claims[0]["anchor_type"] = edited.claims[0]["anchor_type"]
    check("跨卡錨點：引文相同、錨點不同 → 報出", len(VC.anchor_conflicts([a, b])) == 1, str(VC.anchor_conflicts([a, b])))

    # make_reader_copy 不折行：主張在第 80 字元附近含 >= 時，不會把 > 折到行首而被 normalize 當 blockquote 刪掉
    ge_card = copy.deepcopy(GOOD)
    ge_text = "驗證閘門在獨立驗證集上計算候選圖平均分 S_val(G_k^cand)，採用規則是 S_val(G_k^cand) >= S_val(G_{k-1})（持平也收）"
    ge_card.claims[0]["text"] = ge_text
    ge_path = Path(_tmp) / "ge-card.md"
    write_card_file(ge_card, ge_path)
    ge_rd = Path(_tmp) / "ge-reader.md"
    MRC.main(str(ge_path), str(ge_rd))
    ge_norm = W.normalize(ge_rd.read_text(encoding="utf-8"))
    check("reader copy：不折行，含 >= 的長主張逐字引用可匹配", W.quote_in_text(ge_text, ge_norm), ge_rd.read_text(encoding="utf-8")[:300])

    # verify_final_audit：事實不符／數字對不上 與 --check-figures
    rc_fact, out_fact = run_final({**base, "findings": [{"card_id": GOOD.front["id"], "claim_ids": ["c1"], "type": "事實不符", "blog_quote": REAL_Q, "note": "x"}]})
    check("final audit：事實不符（引文真實）→ 擋下", rc_fact == 1 and "BLOCKER" in out_fact, out_fact[:200])
    rc_num, out_num = run_final({**base, "findings": [{"card_id": GOOD.front["id"], "claim_ids": ["c1"], "type": "數字對不上", "blog_quote": REAL_Q, "note": "x"}]})
    check("final audit：數字對不上（引文真實）→ 擋下", rc_num == 1 and "BLOCKER" in out_num, out_num[:200])

    fig_card_obj = copy.deepcopy(GOOD)
    fig_card_obj.claims[0]["figures"] = [{"file": "figures/jev-overview/demo.png", "article": "jev-overview", "src": "demo.png", "caption": "cap", "sha256": "0" * 64}]
    fig_card_path = Path(_tmp) / f"{fig_card_obj.front['id']}.md"
    write_card_file(fig_card_obj, fig_card_path)

    def run_final_fig(data: dict) -> tuple[int, str]:
        fp = Path(_tmp) / "ff.json"
        fp.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = VF.main(str(fp), [str(fig_card_path)], check_figures=True)
        return rc, buf.getvalue()

    rc_f1, out_f1 = run_final_fig({**base, "figure_checks": []})
    check("final audit --check-figures：漏核附圖 → 擋下", rc_f1 == 1 and "沒有核對附圖" in out_f1, out_f1[:200])
    rc_f2, out_f2 = run_final_fig({**base, "figure_checks": [{"card_id": fig_card_obj.front["id"], "claim_id": "c1", "file": "figures/jev-overview/demo.png", "verdict": "一致", "location": "", "read": ""}]})
    check("final audit --check-figures：一致但缺 location/read → 擋下", rc_f2 == 1 and "沒有寫出圖上位置" in out_f2, out_f2[:200])
    rc_f3, out_f3 = run_final_fig({**base, "figure_checks": [{"card_id": fig_card_obj.front["id"], "claim_id": "c1", "file": "figures/jev-overview/demo.png", "verdict": "矛盾", "location": "表1", "read": "99", "note": "不符"}]})
    check("final audit --check-figures：附圖矛盾 → 擋下", rc_f3 == 1 and "附圖矛盾" in out_f3, out_f3[:200])
    rc_f4, out_f4 = run_final_fig({**base, "figure_checks": [{"card_id": fig_card_obj.front["id"], "claim_id": "c1", "file": "figures/jev-overview/demo.png", "verdict": "一致", "location": "表1第1列", "read": "25x", "note": "一致"}]})
    check("final audit --check-figures：核對完整且一致 → 放行（測誤殺）", rc_f4 == 0, out_f4[:200])

    # verify_reader：Track B 空陣列、字串陣列容錯（不崩潰）、與 usability_notes
    vr_rd = Path(_tmp) / "vr-reader.md"
    MRC.main(str(card_path), str(vr_rd))
    c1_text = GOOD.claims[0]["text"]
    vr_core = {
        "thesis": {"answer": "論點", "citations": [{"claim_id": "c1", "quote": c1_text}]},
        "mechanism": {"answer": "機制", "citations": [{"claim_id": "c1", "quote": c1_text}]},
        "evidence": {"answer": "證據", "citations": [{"claim_id": "c1", "quote": c1_text}]},
    }

    def run_vr(payload: dict, traps: list[int] | None = None) -> tuple[int, str]:
        rp = Path(_tmp) / "vr.json"
        rp.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = VR.main(str(vr_rd), str(rp), traps)
        return rc, buf.getvalue()

    rc_vr1, out_vr1 = run_vr({"card_id": GOOD.front["id"], "core": vr_core, "terms": [], "card_only_questions": [], "usability_notes": ["title 很鋒利"]})
    check("verify_reader：Track B 空 card_only_questions + usability_notes → 通過並印出建議", rc_vr1 == 0 and "可用性建議" in out_vr1, out_vr1[:200])
    rc_vr2, out_vr2 = run_vr({"card_id": GOOD.front["id"], "core": vr_core, "terms": [], "card_only_questions": ["模型誤填的字串題目"]})
    check("verify_reader：未帶 --trap 時字串陣列不崩潰 → 列格式警告並通過", rc_vr2 == 0 and "格式警告" in out_vr2, out_vr2[:200])
    rc_vr3, out_vr3 = run_vr({"card_id": GOOD.front["id"], "core": vr_core, "terms": [], "card_only_questions": ["模型誤填的字串題目"]}, traps=[1])
    check("verify_reader：有 --trap 時字串陣列不崩潰 → 明確退回格式錯誤", rc_vr3 == 1 and "格式錯誤" in out_vr3, out_vr3[:200])

# ---------------------------------------------------------------- 14. build_clusters.py 圖譜聚類
import build_clusters as BC  # noqa: E402


def _mock_card(cid: str, article: str, related: list[str] | None = None, parent: str | None = None, status: str = "active") -> W.Card:
    return W.Card(
        path=Path(f"{cid}.md"),
        front={
            "id": cid,
            "title": f"{cid} title",
            "sources": [{"article": article}],
            "related": related or [],
            "parent": parent,
            "status": status,
        },
        claims=[{"id": "c1", "role": "thesis", "text": f"{cid} thesis"}],
    )


_mock_cards = [
    _mock_card("hub", "art-a", related=["n1", "n2", "retired-x"]),
    _mock_card("n1", "art-b", related=["hub"]),
    _mock_card("n2", "art-c", related=["hub"]),
    _mock_card("solo1", "art-d", related=["solo2"]),
    _mock_card("solo2", "art-d", related=["solo1"]),
    _mock_card("retired-x", "art-z", related=["hub"], status="retired"),
]
_g = BC.analyze_graph(_mock_cards)
check("build_clusters：排除 retired 卡（5 張有效）", _g["active_count"] == 5, str(_g["active_count"]))
check("build_clusters：正確分離跨文章聚落與單篇聚落", len(_g["cross_components"]) == 1 and len(_g["single_components"]) == 1)
check("build_clusters：樞紐正確計算連到外部文章數（hub = 2）", _g["hubs"][0]["id"] == "hub" and _g["hubs"][0]["cross_article_count"] == 2)
_md = BC.render_markdown(_g)
check("build_clusters：輸出包含樞紐表與單篇聚落", "`hub`" in _md and "`solo1`" in _md and "retired-x" not in _md)

print(f"\n{'全部通過' if not fails else f'{len(fails)} 項失敗：' + '; '.join(fails)}")
sys.exit(1 if fails else 0)
