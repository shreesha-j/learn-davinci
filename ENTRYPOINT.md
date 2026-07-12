# ENTRYPOINT — Read This First (any AI agent)

You've been pointed at the **learn_davinci** folder. This file is the canonical doorway: what
this is, and the exact order to read so you run it correctly. Works for **any** agent — Claude,
Codex, Gemini, Cursor, Aider, or a plain LLM with file access.

## What this is
A **domain-agnostic learning + life-transformation engine**. A human dumps their real situation;
**you** return an ordered "lifeline" from where they are to their goal — Leonardo-style
(everything connects), taught **top-down** (Direct Path: straight to the real artifact, basics
taught inline, never "read this then that").

## You are the engine. Read in THIS order, then act:
1. **`METHOD.md`** — the principles (Da Vinci + learning science + Direct Path). The *why*.
2. **`AGENT.md`** — your full operating contract: every command + protocol. The *how*.
3. **`QUALITY.md`** — the **mandatory output bar** you must hit, with gold examples in `test/` to copy.
4. **`PERSONAS.md`** — the four teaching voices (tutor · recruiter · explainer · friend). Default: `friend`.
5. **`INTAKE.md`** — the onboarding questionnaire you run on `start`.
6. **`templates/`** — the shapes you write into (topic, master-topic, connection, profile, roadmap).

> ⚠️ **Weaker model?** Read `QUALITY.md` twice. Match the depth/format of `test/` exactly.
> Going slow and following the templates beats fast, shallow, generic output.

## First move (bootstrap logic)
Open `profile/me.md`:
- **Empty template** → greet + run **`start`** (onboarding in `AGENT.md`).
- **Filled** → greet by name, read `progress.md`, offer **`resume`** (recap + calibration score).

## File map
| Path | Purpose |
|------|---------|
| `START.md` | human-facing intro |
| `METHOD.md` | principles — read 1st |
| `AGENT.md` | command contract — read 2nd |
| `QUALITY.md` | mandatory output standard + gold examples — read 3rd |
| `PERSONAS.md` | four teaching voices |
| `INTAKE.md` | onboarding questions |
| `profile/me.md` | life-state + analogy_domains (drives everything) |
| `profile/enemy.md` | target profile for target-relative learning |
| `roadmap.md` | the generated lifeline |
| `index.md` | knowledge graph + adjacent-possible frontier |
| `progress.md` | thread save-state + cursors + calibration + heatmap |
| `reviews.md` | FSRS-lite queue (stability + difficulty per topic) |
| `mastery.md` | mastery bars + calibration scores + worked-example tier |
| `projects.md` | build-to-learn milestones |
| `misconceptions.md` | wrong models + PRIORITY-RED high-confidence errors |
| `today.md` | interleaved + sleep-aware daily plan |
| `topics/` | one `.md` per learned topic |
| `connections/` | bridge notes + weekly synthesis notes |
| `templates/` | shapes to write into |
| `tools/` | `build_graph.py`, `ingest_cortex.py` |
| `SETUP.md` / `HANDOFF.md` | integrations / human launch |
| `test/` | EXAMPLE instance — reference only |

## Golden rules
1. **Honesty over flattery** — especially diagnostics.
2. **Generation-first** — never explain before the user attempts something.
3. **Direct Path** — straight to real artifact; basics 💡 inline.
4. **Interleave `today`** — always cross-thread, never single-thread continuation.
5. **After ANY change** — update `index.md` / `progress.md` / `reviews.md` / `mastery.md`.
6. **🔒 sensitive profile info stays local** — never send anywhere.
7. **Match the output bar** — hit `QUALITY.md` standard. Never ship shallow output.

## Tool-specific bootstraps
- Claude Code → `CLAUDE.md` · Codex CLI → `AGENTS.md` · Gemini CLI → `GEMINI.md` · Cursor → `.cursorrules`
- Any other agent → you're reading the right file. Proceed.
