# Setup & Integrations  *(Tier 3)*

Plain markdown — works with zero installs. These unlock extra power when you want it.

## Obsidian vault mode (live graph view)

1. Install [Obsidian](https://obsidian.md) (free).
2. **Open folder as vault** → select `learn_davinci/`.
3. `[[links]]` become clickable; **Graph View** renders the whole brain.
4. The **Backlinks** panel shows every topic that references the current one.

No config — the wiki is already Obsidian-native.

## Knowledge-graph export

```bash
python3 tools/build_graph.py
```

Writes `graph/graph.json` (nodes + edges) and `graph/knowledge-graph.mmd` (Mermaid).
Paste the `.mmd` into any Mermaid viewer (e.g. mermaid.live) for an instant diagram.
Planned/unwritten topics render dashed.

## Cortex ingest (semantic search across everything learned)

```bash
python3 tools/ingest_cortex.py          # bundle only
python3 tools/ingest_cortex.py --load   # also push into cortex if CLI is on PATH
```

Bundles topics to `graph/cortex_ingest.jsonl`. With `--load` it runs `cortex add`
per note so you can semantic-search your notes from cortex or its MCP.

## When to re-run

Both tools are cheap text scans. Re-run after a study session to refresh the graph and
keep cortex in sync. (`graphify update .` keeps the *code* graph current — separate thing.)
