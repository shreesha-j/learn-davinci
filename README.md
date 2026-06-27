# learn_davinci

> **New here (human)? Open `START.md` and say `start`.** It's a transformation engine — it takes
> your real situation and returns the ordered lifeline from where you are to your north-star.
>
> **AI agent? Read `ENTRYPOINT.md` first** — it's the canonical map + read-order for any agent,
> plus `QUALITY.md` (the mandatory output bar). Claude→`CLAUDE.md` · Codex→`AGENTS.md` ·
> Gemini→`GEMINI.md` · Cursor→`.cursorrules`.

A personal learning wiki where an AI is your researcher + tutor. You ask; it writes deep,
correct, **interconnected** notes — Leonardo da Vinci style, where every new idea links to
what you already know. Learning compounds instead of scattering.

> Plain markdown. No app, no lock-in. Works great opened in Obsidian (graph view + `[[links]]`).

## Quick start

Just talk to the agent:

```
learn quantum entanglement
deepen
quiz me
connect quantum entanglement and encryption
map
voice recruiter
```

Or ask any plain question — it becomes a topic.

## What makes it good

- **Connessione** — every topic links to others; bridge notes join whole domains.
- **Feynman Core** — each topic starts in plain words a 12-year-old gets.
- **Active recall** — built-in self-test questions (answers hidden under fold).
- **Spaced repetition** — `reviews.md` resurfaces topics before you forget (FSRS-lite ladder).
- **Bloom's ladder** — questions climb Remember → … → Create, not just memorization.
- **Sfumato** — every topic admits what's uncertain. No bluffing.
- **Researched** — agent web-searches and cites sources; doesn't invent.
- **A living map** — `index.md` is your growing knowledge graph.
- **Parallel threads** — learn several subjects at once (`progress.md`); hop between them and `resume` picks up exactly where you stopped, with a recap.
- **Mastery tracking** — `mastery.md` bars each topic from quiz performance; prereq locks stop you advancing on shaky ground.
- **Build-to-learn** — `projects.md` ties each thread to a flagship build (quant = a backtester) with shipped milestones.
- **Targets your gaps** — `misconceptions.md` logs *your* wrong models and re-tests them harder until cleared.
- **Daily plan** — `today` composes due reviews + your cursor + one new item into a 30-min block.
- **Four personas** — `voice <name>` switches how the engine teaches. Same depth, different human:
  - **friend** *(default)* — Da Vinci mode: explains your topic through a totally foreign domain first, then connects back. The "I never thought of it that way" feeling.
  - **tutor** — Socratic: asks what you know before explaining, catches misconceptions, leaves you a micro-task.
  - **recruiter** — Industry lens: resume signals, interview unlocks, red flags, market reality.
  - **explainer** — Maximum clarity: one model, plain English, then precision. No jargon until grounded.
- **Integrations** — Obsidian graph view, `tools/build_graph.py` (Mermaid/JSON export), `tools/ingest_cortex.py` (semantic search). See `SETUP.md`.
- **Interview sim** — once a thread nears mastery, `interview` runs a mock panel from your own notes.

## Layout

```
learn_davinci/
  ENTRYPOINT.md    canonical doorway for ANY AI agent (read-order + file map)
  QUALITY.md       the mandatory output standard (match the test/ examples)
  PERSONAS.md      four teaching voices: friend · tutor · recruiter · explainer
  CLAUDE.md / AGENTS.md / GEMINI.md / .cursorrules   per-tool auto-bootstraps
  START.md         new-here entry point for humans (say `start`)
  README.md        you are here
  METHOD.md        learning science + Da Vinci principles (the "why")
  AGENT.md         how the AI behaves + command list (the "how")
  INTAKE.md        the universal intake questionnaire (any goal)
  SETUP.md         Obsidian + tool/integration setup
  profile/me.md    your honest life-state (drives the plan)
  roadmap.md       the lifeline: phases × 7 dimensions to the north-star
  index.md         the knowledge map / graph
  progress.md      parallel-thread save-state + cursors + decay heatmap
  reviews.md       spaced-repetition queue
  mastery.md       per-topic mastery bars
  projects.md      build-to-learn flagships + milestones
  misconceptions.md   your wrong models, re-tested until cleared
  today.md         generated daily plan
  topics/          one .md per topic (empty until you learn)
  connections/     bridge notes linking 2+ topics
  templates/       topic.md, master-topic.md, connection.md, profile.md, roadmap.md
  tools/           build_graph.py, ingest_cortex.py
  interviews/      mock-interview transcripts
  test/            EXAMPLE instance (a finished quant-dev run) — reference only
```

> Fresh copy: the state files (`profile/me.md`, `index.md`, `progress.md`, …) start empty.
> Say **`start`** and the engine fills them for *your* goal. See `test/` for a full example.

## Commands

`learn <topic>` · `deepen` · `quiz`/`review` · `connect <A> <B>` · `map` · `gap`/`gaps` · `eli5`
`threads` · `switch <thread>` · `resume [thread]` · `park [note]`
`today` · `interview <thread>` · `voice <tutor|recruiter|explainer|friend>`

See `AGENT.md` for what each does. See `PERSONAS.md` for the four-voice example.

## The one rule

**No isolated islands.** Every topic connects to at least one other. That cross-linking
*is* the point — it's how Leonardo turned dissection into hydraulics into art.

---

Start now: name a topic, or ask anything.
