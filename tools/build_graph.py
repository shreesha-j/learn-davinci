#!/usr/bin/env python3
"""Tier 3 — Knowledge-graph export.

Scans topics/ and connections/ for [[wiki-links]] and emits:
  graph/graph.json              nodes + edges (for any graph tool / graphify)
  graph/knowledge-graph.mmd     a Mermaid diagram (paste into any Mermaid viewer)

Pure stdlib, AST-free text scan — cheap. Re-run anytime after learning.
Planned (referenced-but-unwritten) topics are marked and drawn dashed.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "graph"
LINK = re.compile(r"\[\[([^\]]+)\]\]")
TITLE = re.compile(r"^#\s+(.+)$", re.MULTILINE)


def slugify(ref: str) -> str:
    # links are [[slug]] or [[slug|display]]; keep the target, normalize
    target = ref.split("|", 1)[0].strip()
    return target.lower().replace(" ", "-")


def scan() -> tuple[dict[str, dict], list[tuple[str, str]]]:
    nodes: dict[str, dict] = {}
    edges: list[tuple[str, str]] = []

    for folder, kind in (("topics", "topic"), ("connections", "bridge")):
        for md in sorted((ROOT / folder).glob("*.md")):
            slug = md.stem.lower()
            text = md.read_text(encoding="utf-8")
            title_m = TITLE.search(text)
            nodes[slug] = {
                "id": slug,
                "title": title_m.group(1).strip() if title_m else slug,
                "kind": kind,
                "written": True,
            }
            for ref in LINK.findall(text):
                edges.append((slug, slugify(ref)))

    # add planned nodes (referenced but never written)
    for _, dst in edges:
        if dst not in nodes:
            nodes[dst] = {"id": dst, "title": dst, "kind": "planned", "written": False}

    return nodes, edges


def write_json(nodes, edges) -> None:
    data = {
        "nodes": list(nodes.values()),
        "edges": [{"from": a, "to": b} for a, b in edges],
        "stats": {
            "topics": sum(n["kind"] == "topic" for n in nodes.values()),
            "bridges": sum(n["kind"] == "bridge" for n in nodes.values()),
            "planned": sum(n["kind"] == "planned" for n in nodes.values()),
            "edges": len(edges),
        },
    }
    (OUT / "graph.json").write_text(json.dumps(data, indent=2), encoding="utf-8")


def write_mermaid(nodes, edges) -> None:
    lines = ["graph LR"]
    for n in nodes.values():
        label = n["title"].replace('"', "'")
        if n["written"]:
            lines.append(f'  {n["id"].replace("-", "_")}["{label}"]')
        else:
            lines.append(f'  {n["id"].replace("-", "_")}["{label}"]:::planned')
    for a, b in sorted(set(edges)):
        lines.append(f'  {a.replace("-", "_")} --> {b.replace("-", "_")}')
    lines.append("  classDef planned stroke-dasharray: 5 5,opacity:0.6;")
    (OUT / "knowledge-graph.mmd").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    OUT.mkdir(exist_ok=True)
    nodes, edges = scan()
    write_json(nodes, edges)
    write_mermaid(nodes, edges)
    w = sum(n["written"] for n in nodes.values())
    print(f"graph: {w} written nodes, {len(nodes) - w} planned, {len(edges)} edges")
    print(f"  -> {OUT / 'graph.json'}")
    print(f"  -> {OUT / 'knowledge-graph.mmd'}  (paste into a Mermaid viewer)")


if __name__ == "__main__":
    main()
