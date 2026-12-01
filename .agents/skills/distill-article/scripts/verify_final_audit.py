"""驗證「統合對證與全文審查（Track A）」輸出並彙整（引用與附圖核對由程式驗證）。

統合對證與全文審查：整篇 blog 只讀一次，1 個審查者同時審這篇文章提煉出的所有卡與附圖，
抓出事實不符、數字對不上、斷章取義、實質限定條件掉了、錨點歸屬錯、附圖矛盾、跨卡矛盾、blog 內部矛盾。

用法：uv run python .agents/skills/distill-article/scripts/verify_final_audit.py <final.json> <card.md> [<card.md> ...] [--check-figures]
分級：
  擋下（blocker）：type 為「事實不符」「數字對不上」「斷章取義」「限定條件掉了」，或「錨點歸屬錯」且該主張標「官方宣稱」；
      加 --check-figures 時，每筆非 pending 主張的附圖都須有 figure_checks 判「一致」且填寫 location 與 read。
  撰寫者裁決（escalate）：跨卡矛盾、blog 內部矛盾（照 SKILL.md「誰做決定」處理，寫進完成報告）。
  只記錄（minor）：卡漏掉重點、其他錨點邊界、pending 主張的問題、審查者引用錯誤。
結束碼：0 通過、1 有 blocker、2 沒有 blocker 但有要撰寫者裁決的項目。
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import wikilib as W

BLOCKER_TYPES = {"事實不符", "數字對不上", "斷章取義", "限定條件掉了"}
ALL_TYPES = BLOCKER_TYPES | {"錨點歸屬錯", "卡漏掉重點", "其他"}
FIGURE_VERDICTS = {"一致", "矛盾", "不相關", "看不清"}


def main(final_path: str, card_paths: list[str], check_figures: bool = False) -> int:
    params = W.load_params()
    cards = {W.parse_card(Path(p)).front["id"]: W.parse_card(Path(p)) for p in card_paths}
    slugs = sorted({s["article"] for c in cards.values() for s in c.front.get("sources", [])})
    _blogs = [W.load_blog(s, params) for s in slugs]
    norms = [b.full_norm for b in _blogs] + [c for b in _blogs for c in b.captions_norm]  # 圖說也算 blog 原文（審查者可能引用）
    data = json.loads(Path(final_path).read_text(encoding="utf-8"))

    def in_blog(q: str) -> bool:
        return bool(q) and any(W.quote_in_text(q, n) for n in norms)

    claim = lambda cid, kid: next((x for x in cards[cid].claims if x["id"] == kid), None) if cid in cards else None
    blockers, escalate, notes = [], [], []

    for f in data.get("findings", []):
        t, cid = f.get("type"), f.get("card_id")
        tag = f"[{cid}:{','.join(f.get('claim_ids', []))}] {t}"
        if t not in ALL_TYPES:
            notes.append(f"{tag}：類別不在固定清單")
            continue
        bq = f.get("blog_quote", "")
        if t != "卡漏掉重點" and not in_blog(bq):
            notes.append(f"{tag}：審查者引用未逐字出現在 blog（審查者的錯，需人眼確認）：{bq[:30]!r}")
            continue
        targets = [claim(cid, k) for k in f.get("claim_ids", [])]
        if targets and all(x is not None and x.get("status") == "pending_author_confirmation" for x in targets):
            notes.append(f"{tag}（pending，不擋）：{f.get('note','')[:80]}")
            continue
        if t in BLOCKER_TYPES or (t == "錨點歸屬錯" and any(x and x.get("anchor_type") == "官方宣稱" for x in targets)):
            blockers.append(f"{tag}｜{f.get('note','')[:100]}｜blog：{bq[:40]!r}")
        else:
            notes.append(f"{tag}：{f.get('note','')[:100]}")

    if check_figures:
        raw_checks = data.get("figure_checks") or []
        by_claim: dict[tuple[str, str], dict[str, dict]] = {}
        for x in raw_checks:
            key = (str(x.get("card_id", "")).strip(), str(x.get("claim_id", "")).strip())
            by_claim.setdefault(key, {})[str(x.get("file", "")).strip()] = x
        for cid, card in cards.items():
            for c in card.claims:
                figs = c.get("figures") or []
                if not figs:
                    continue
                kid = c["id"]
                is_pending = c.get("status") == "pending_author_confirmation"
                checks = by_claim.get((cid, kid), {})
                for fig in figs:
                    fpath = fig["file"]
                    matched_key = next((k for k in checks if k and (k == fpath or k.endswith("/" + fpath))), None)
                    x = checks.get(matched_key) if matched_key is not None else None
                    msg = None
                    if x is None:
                        msg = f"沒有核對附圖 {fpath}"
                    elif x.get("verdict") not in FIGURE_VERDICTS:
                        msg = f"附圖判定值非法：{x.get('verdict')!r}（{fpath}）"
                    elif x["verdict"] != "一致":
                        msg = f"附圖{x['verdict']}（{fpath}）｜{x.get('note','')[:80]}"
                    elif not (str(x.get("location", "")).strip() and str(x.get("read", "")).strip()):
                        msg = f"附圖判定一致但沒有寫出圖上位置與讀到的內容（{fpath}）"
                    if msg:
                        if is_pending:
                            notes.append(f"[{cid}:{kid}] （pending，不擋）{msg}")
                        else:
                            blockers.append(f"[{cid}:{kid}] {msg}")

    for x in data.get("cross_card_conflicts", []):
        escalate.append(f"跨卡矛盾 {x.get('items')}：{x.get('note','')[:120]}")
    for x in data.get("blog_internal_contradictions", []):
        bad = [q for q in x.get("quotes", []) if not in_blog(q)]
        flag = "（含未逐字的引用，需人工確認）" if bad else ""
        escalate.append(f"blog 內部矛盾{flag}：{x.get('description','')[:120]} 相關 {x.get('related')}")
    for r in data.get("recalculations", []):
        notes.append(f"重算 {r.get('expression')} = {r.get('result')}")

    print(f"== 全文審查 {slugs}: {'退回' if blockers else ('撰寫者裁決' if escalate else '通過')}"
          f"（blocker {len(blockers)}，裁決 {len(escalate)}，備註 {len(notes)}）")
    for b in blockers:
        print("  BLOCKER", b)
    for e in escalate:
        print("  裁決", e)
    for n in notes:
        print("  備註", n)
    return 1 if blockers else (2 if escalate else 0)


if __name__ == "__main__":
    args = sys.argv[1:]
    chk_figs = "--check-figures" in args
    args = [a for a in args if a != "--check-figures"]
    sys.exit(main(args[0], args[1:], check_figures=chk_figs))
