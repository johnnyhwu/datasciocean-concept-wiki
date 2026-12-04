"""產生 wiki/clusters.md：掃描觀念卡的 parent / related 圖譜，盤點跨文章聚落與高連線樞紐。
clusters.md 由程式產生，不手改。供根目錄主控代理與下游選題快速找出「已湊齊多篇論文」的成熟主題，
適合製作跨論文綜述 Blog（synthesis: true）或跨卡 YouTube／社群大片。

用法：
  uv run python .agents/skills/distill-article/scripts/build_clusters.py
  uv run python .agents/skills/distill-article/scripts/build_clusters.py --stdout
"""
from __future__ import annotations

import argparse
from collections import defaultdict, deque
from typing import Iterable

import wikilib as W


def _card_articles(card: W.Card) -> set[str]:
    return {
        s["article"]
        for s in (card.front.get("sources") or [])
        if isinstance(s, dict) and s.get("article")
    }


def _card_thesis(card: W.Card) -> str:
    for c in card.claims:
        if c.get("role") == "thesis":
            return str(c.get("text", "")).strip()
    return str(card.front.get("title", "")).strip()


def analyze_graph(cards: Iterable[W.Card]) -> dict:
    active = {c.front["id"]: c for c in cards if c.front.get("status", "active") == "active"}
    adj: dict[str, set[str]] = {cid: set() for cid in active}
    articles_of: dict[str, set[str]] = {cid: _card_articles(c) for cid, c in active.items()}

    for cid, card in active.items():
        neighbors = list(card.front.get("related") or [])
        parent = card.front.get("parent")
        if parent:
            neighbors.append(parent)
        for nb in neighbors:
            if nb in active and nb != cid:
                adj[cid].add(nb)
                adj[nb].add(cid)

    # 計算每張卡的跨文章鄰居數與連到的不同外部文章數
    hub_stats = []
    for cid, nbs in adj.items():
        own_arts = articles_of[cid]
        cross_nbs = [nb for nb in sorted(nbs) if not (articles_of[nb] <= own_arts)]
        cross_arts: set[str] = set()
        for nb in cross_nbs:
            cross_arts |= (articles_of[nb] - own_arts)
        hub_stats.append({
            "id": cid,
            "thesis": _card_thesis(active[cid]),
            "own_articles": sorted(own_arts),
            "degree": len(nbs),
            "cross_neighbors": cross_nbs,
            "cross_article_count": len(cross_arts),
            "cross_articles": sorted(cross_arts),
        })

    hub_stats.sort(
        key=lambda x: (-x["cross_article_count"], -len(x["cross_neighbors"]), -x["degree"], x["id"])
    )

    # 連通分量（Connected Components）
    visited: set[str] = set()
    components = []
    for cid in sorted(active):
        if cid in visited:
            continue
        comp_ids: list[str] = []
        q = deque([cid])
        visited.add(cid)
        while q:
            cur = q.popleft()
            comp_ids.append(cur)
            for nb in sorted(adj[cur]):
                if nb not in visited:
                    visited.add(nb)
                    q.append(nb)
        comp_articles: set[str] = set()
        for mid in comp_ids:
            comp_articles |= articles_of[mid]
        comp_ids.sort(key=lambda mid: (-len(adj[mid]), mid))
        components.append({
            "cards": comp_ids,
            "articles": sorted(comp_articles),
            "card_count": len(comp_ids),
            "article_count": len(comp_articles),
            "hub": comp_ids[0],
        })

    components.sort(key=lambda c: (-c["article_count"], -c["card_count"], c["hub"]))

    return {
        "active_count": len(active),
        "edge_count": sum(len(v) for v in adj.values()) // 2,
        "hubs": hub_stats,
        "cross_components": [c for c in components if c["article_count"] >= 2],
        "single_components": [c for c in components if c["article_count"] < 2],
        "active_cards": active,
    }


def render_markdown(data: dict) -> str:
    active = data["active_cards"]
    lines = [
        "# 觀念庫圖譜聚落與跨文章樞紐（程式產生，不手改）",
        "",
        f"有效觀念卡：**{data['active_count']}** 張｜圖譜連線：**{data['edge_count']}** 條｜"
        f"跨文章聚落：**{len(data['cross_components'])}** 個｜單篇聚落：**{len(data['single_components'])}** 個",
        "",
        "## 1. 高跨文章橋接樞紐（最適合當跨論文綜述 Blog／大片核心）",
        "",
        "依「連到的外部文章數」排序，顯示連通度最高的節點（至少連到 2 篇以上外部文章）：",
        "",
        "| 樞紐卡 id | 連到外部文章數 | 跨篇鄰居數 | 總度數 | 一句話論點 | 跨篇鄰居卡 |",
        "|---|---|---|---|---|---|",
    ]
    top_hubs = [h for h in data["hubs"] if h["cross_article_count"] >= 2][:20]
    if top_hubs:
        for h in top_hubs:
            nbs = ", ".join(h["cross_neighbors"][:6])
            if len(h["cross_neighbors"]) > 6:
                nbs += f" …（共 {len(h['cross_neighbors'])}）"
            lines.append(
                f"| `{h['id']}` | {h['cross_article_count']} | {len(h['cross_neighbors'])} | "
                f"{h['degree']} | {h['thesis']} | {nbs} |"
            )
    else:
        lines.append("| - | 0 | 0 | 0 | 目前尚無連到 2 篇以上外部文章的樞紐卡 | - |")

    lines += [
        "",
        "## 2. 跨文章連通聚落（Connected Components，涵蓋 ≥ 2 篇文章）",
        "",
    ]
    if data["cross_components"]:
        for idx, comp in enumerate(data["cross_components"], 1):
            lines.append(
                f"### 聚落 {idx}：以 `{comp['hub']}` 為中心"
                f"（{comp['card_count']} 張卡，橫跨 {comp['article_count']} 篇文章）"
            )
            lines.append("")
            lines.append(f"- **涵蓋文章**：{', '.join(f'`{a}`' for a in comp['articles'])}")
            lines.append("- **成員卡（依連線度排序）**：")
            for mid in comp["cards"]:
                arts = ", ".join(sorted(_card_articles(active[mid]))) or "-"
                lines.append(f"  - `{mid}`（來源：`{arts}`）— {_card_thesis(active[mid])}")
            lines.append("")
    else:
        lines.append("目前尚無跨文章連通聚落。\n")

    lines += [
        "## 3. 尚未跨篇串聯的單篇聚落（候選補連 `related`）",
        "",
        "| 代表卡 id | 卡數 | 來源文章 | 成員 |",
        "|---|---|---|---|",
    ]
    for comp in data["single_components"]:
        arts = ", ".join(comp["articles"]) or "-"
        members = ", ".join(f"`{m}`" for m in comp["cards"])
        lines.append(f"| `{comp['hub']}` | {comp['card_count']} | `{arts}` | {members} |")

    return "\n".join(lines) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description="Build wiki/clusters.md from concept graph.")
    ap.add_argument("--stdout", action="store_true", help="Print markdown to stdout instead of writing file.")
    args = ap.parse_args()

    data = analyze_graph(W.load_all_cards())
    md = render_markdown(data)
    if args.stdout:
        print(md)
        return
    out = W.ROOT / "wiki" / "clusters.md"
    out.write_text(md, encoding="utf-8")
    print(
        f"wrote wiki/clusters.md "
        f"({data['active_count']} active cards, {len(data['cross_components'])} cross-article clusters)"
    )


if __name__ == "__main__":
    main()
