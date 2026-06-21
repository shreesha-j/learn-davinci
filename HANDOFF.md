# Handoff — How to Run learn_davinci

This folder **is** the app. The "runtime" is an AI agent reading these files and acting as the
engine. Give someone this folder + an AI agent, and they have a personal Da Vinci tutor.

## Launch with Claude Code
1. Install Claude Code.
2. `cd learn_davinci` then run `claude`.
3. Say: **`start`**. Then answer honestly.
4. You get: your `profile/me.md`, an honest diagnostic, and your `roadmap.md`.
5. Daily loop: `today` → `learn` / `quiz` → `park`. Come back anytime; `resume` recaps where you stopped.

Auto-bootstraps via `CLAUDE.md`.

## Launch with Codex CLI (OpenAI)
1. Install Codex CLI.
2. `cd learn_davinci` then run `codex`.
3. Say: **`start`** (or just describe yourself — your goal, situation, the role you want).
4. Same result: profile → diagnostic → roadmap → threads.

Auto-bootstraps via `AGENTS.md` (Codex reads that; Claude reads `CLAUDE.md` — both identical).

> Either way the engine reads `AGENT.md` + `METHOD.md` and runs itself. Just talk to it.

## Launch with any capable LLM chat
Paste `START.md`, `AGENT.md`, `METHOD.md`, and `INTAKE.md` as context, then say **`start`**.
(Less seamless — no auto file updates — but the method still works.)

## What to expect
- It asks about **your** goal — any domain (career, craft, business, body, art). It builds **your** plan.
- It teaches **top-down** (Direct Path): straight to the real artifact, basics inline. No reading lists.
- It **remembers** across sessions (`progress.md`) and can run several subjects in parallel (`threads`).
- It's **honest** — expect real diagnostics, not flattery.

## Optional power-ups (`SETUP.md`)
- Open the folder in **Obsidian** → live graph view of everything learned.
- `python3 tools/build_graph.py` → exportable knowledge graph.
- `python3 tools/ingest_cortex.py` → semantic search across your notes.

## The one rule
Be honest at intake. The more real you are, the better your lifeline.
