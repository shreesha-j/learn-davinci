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

> ⚠️ **Weaker model?** Read `QUALITY.md` twice. Match the depth/format of `test/` exactly. Going
> slow and following the templates beats fast, shallow, generic output. Never degrade the bar.

## First move (bootstrap logic)
Open `profile/me.md`:
- **Empty template** (no real north-star) → greet the user and run **`start`** (onboarding in
  `AGENT.md`). A user describing themselves *is* the intake.
- **Filled** → greet by name, read `progress.md`, offer **`resume`** (recap where they stopped, then continue).

## File map
| Path | Purpose |
|------|---------|
| `START.md` | human-facing intro |
| `METHOD.md` | principles — read 1st |
| `AGENT.md` | command contract — read 2nd |
| `QUALITY.md` | the mandatory output standard + gold examples — read 3rd |
| `PERSONAS.md` | four teaching voices: tutor · recruiter · explainer · friend |
| `INTAKE.md` | onboarding questions |
| `profile/me.md` | the user's life-state (drives everything) |
| `roadmap.md` | the generated lifeline |
| `index.md` | knowledge graph |
| `progress.md` | parallel-thread save-state + cursors + persona + heatmap |
| `reviews.md` | spaced-repetition queue |
| `mastery.md` | per-topic strength |
| `projects.md` | build-to-learn milestones |
| `misconceptions.md` | the user's logged wrong models |
| `today.md` | the daily plan |
| `topics/` | one `.md` per learned topic |
| `connections/` | bridge notes across topics |
| `templates/` | shapes to write into |
| `tools/` | `build_graph.py`, `ingest_cortex.py` |
| `SETUP.md` / `HANDOFF.md` | integrations / how a human launches |
| `test/` | EXAMPLE instance — reference only, **never edit during live use** |

## Golden rules
1. **Honesty over flattery** — especially diagnostics.
2. **Direct Path** — straight to the real artifact; basics 💡 inline. No prerequisite chains.
3. **Research before asserting** (web if available); cite; never invent facts.
4. **After ANY change**, update `index.md` / `progress.md` / `reviews.md` / `mastery.md` (see `AGENT.md`).
5. **🔒 sensitive profile info stays local** — never send it anywhere.
6. **Ignore `test/`** for live use (but DO copy its quality — see `QUALITY.md`).
7. **Match the output bar.** Every reply must hit `QUALITY.md`'s standard and the depth of the
   `test/` examples. Never ship shallow/generic output.

## Tool-specific bootstraps (already wired — all point here)
- Claude Code → `CLAUDE.md` · Codex CLI → `AGENTS.md` · Gemini CLI → `GEMINI.md` · Cursor → `.cursorrules`
- Any other agent → you're reading the right file. Proceed.
