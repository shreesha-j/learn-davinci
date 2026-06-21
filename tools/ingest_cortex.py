#!/usr/bin/env python3
"""Tier 3 — Cortex ingest.

Bundles every topic into graph/cortex_ingest.jsonl (one record per topic) so your
learn_davinci notes become semantically searchable from cortex / its MCP.

If a `cortex` CLI is on PATH, optionally loads each note via `cortex add <path>`.
Otherwise it just writes the bundle and prints the command to run yourself.

Pure stdlib. Safe to re-run — it's idempotent on the bundle.
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "graph"
TITLE = re.compile(r"^#\s+(.+)$", re.MULTILINE)


def records() -> list[dict]:
    out = []
    for md in sorted((ROOT / "topics").glob("*.md")):
        text = md.read_text(encoding="utf-8")
        title_m = TITLE.search(text)
        out.append(
            {
                "id": md.stem,
                "title": title_m.group(1).strip() if title_m else md.stem,
                "source": "learn_davinci",
                "path": str(md),
                "text": text,
            }
        )
    return out


def main() -> None:
    OUT.mkdir(exist_ok=True)
    recs = records()
    bundle = OUT / "cortex_ingest.jsonl"
    with bundle.open("w", encoding="utf-8") as f:
        for r in recs:
            f.write(json.dumps(r) + "\n")
    print(f"bundled {len(recs)} topics -> {bundle}")

    do_load = "--load" in sys.argv
    cortex = shutil.which("cortex")
    if do_load and cortex:
        for r in recs:
            try:
                subprocess.run([cortex, "add", r["path"]], check=True)
                print(f"  cortex add {r['id']} ok")
            except subprocess.CalledProcessError as e:
                print(f"  cortex add {r['id']} FAILED: {e}")
    elif do_load:
        print("`cortex` not found on PATH — bundle written, load it manually.")
    else:
        print("re-run with --load to push into cortex (if `cortex` CLI is installed),")
        print("or point cortex / its MCP at the bundle above.")


if __name__ == "__main__":
    main()
