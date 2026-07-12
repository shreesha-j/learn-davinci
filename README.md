# learn_davinci

> **New here (human)? Open `START.md` and say `start`.** Takes your real situation → returns the
> ordered lifeline from where you are to your north-star.
>
> **AI agent? Read `ENTRYPOINT.md` first.** Then `QUALITY.md` (mandatory bar) + `PERSONAS.md`.
> Claude→`CLAUDE.md` · Codex→`AGENTS.md` · Gemini→`GEMINI.md` · Cursor→`.cursorrules`.

A personal learning wiki where an AI is your researcher + tutor. You ask; it writes deep,
correct, **interconnected** notes — Leonardo da Vinci style, where every new idea links to
what you already know. Learning compounds instead of scattering.

> Plain markdown. No app, no lock-in. Obsidian-native (graph view + `[[links]]`).

## Quick start

```
start
learn heap sort
struggle heap sort
calibrate
debate "heaps are always better than sorted arrays"
teach heap sort
week
```

## What makes it good

**Research-backed learning science:**
- **Productive failure** — `struggle` poses the hard problem before teaching (effect size g=0.87; no AI tutor has this)
- **Generation-first** — never explains before you attempt; inverts every AI tutor on the market
- **Calibration tracking** — confidence × accuracy scored per topic; overconfident learners get harder treatment
- **Expertise reversal** — worked examples auto-fade as mastery rises (full → partial → problem-only → struggle-first)
- **FSRS-lite spaced rep** — per-topic stability + difficulty, not a fixed ladder; 30% fewer reviews for same retention
- **Hypercorrection targeting** — high-confidence wrong answers flagged PRIORITY-RED; nuclear re-test schedule
- **Interleaved daily plans** — `today` always cross-thread; the confusion IS the mechanism (+43% outcomes)
- **Sleep-aware scheduling** — declarative topics tagged for afternoon; procedural for evening

**Active recall + depth:**
- **Feynman Core** — every topic starts plain-language
- **Curiosity gap** — every `learn` opens with an unanswerable question before teaching
- **Bloom's ladder** — questions climb Remember → Create
- **Sfumato** — every topic admits what's uncertain
- **Spaced writing** — `write` forces memory reconstruction, not recognition (82% retention at 1mo)
- **Compression ladder** — `compress` collapses topic to irreducible core
- **Infinite Socratic** — `why5` keeps asking WHY 5 levels deep until the real gap surfaces
- **Protégé effect** — `teach` forces you to explain to a seeded-wrong AI student
- **3-round debate** — `debate` has you defend a claim against the strongest counter
- **Steelman** — after wrong answers, argue FOR your wrong model before it's dismantled

**Memory + retention:**
- **AI memory palace** — `palace` maps concepts to your spatial locations with vivid imagery
- **Narrative encoding** — `storify` re-encodes topic as story arc (meaning + emotion = stronger trace)
- **Biographical path** — `origin` teaches concept through its inventor's real problem and mistakes
- **7-day shadow** — `shadow` tracks where the concept appears in real life; embodies knowledge
- **Vicarious failure** — topic notes include famous experts' documented wrong models on this subject

**Planning + meta:**
- **Enemy profile** — `enemy` builds a target profile; vault is scored against it; `gap` becomes target-specific
- **Pre-mortem** — `premortem` imagines failure first; finds 30% more risks than forward planning
- **Weekly synthesis** — `week` writes the non-obvious cross-thread bridge before decay
- **After Action Review** — `aar` structured debrief after sessions (US Army protocol)
- **Adjacent Possible** — `unlock` shows what topics are NOW learnable after each mastery milestone
- **Prediction market** — `predict` tracks your session predictions vs. outcomes; builds self-model

**Performance + career:**
- **Four personas** — `voice <name>` switches teaching voice per-thread (friend · tutor · recruiter · explainer)
- **Stress inoculation** — `hardball` runs hostile interview with time limits and interruptions
- **Enemy interview** — `interview` can simulate a specific target company/role
- **Build-in-public gate** — `publish` forces tweet-level simplification before marking topic done
- **Connessione** — every topic links to others; bridge notes join domains
- **Parallel threads** — learn several subjects at once; `resume` recaps exactly where you stopped
- **Obsidian + exports** — graph view, `tools/build_graph.py` (Mermaid/JSON), `tools/ingest_cortex.py`

## Layout

```
learn_davinci/
  ENTRYPOINT.md    canonical doorway for ANY AI agent
  QUALITY.md       mandatory output standard
  PERSONAS.md      four teaching voices: friend · tutor · recruiter · explainer
  CLAUDE.md / AGENTS.md / GEMINI.md / .cursorrules   per-tool bootstraps
  START.md / README.md / METHOD.md / AGENT.md / INTAKE.md / SETUP.md / HANDOFF.md
  profile/
    me.md          your life-state (incl. analogy_domains for personalized metaphors)
    enemy.md       target profile (enemy command)
  roadmap.md / index.md / progress.md / reviews.md / mastery.md
  projects.md / misconceptions.md / today.md
  topics/          one .md per topic
  connections/     bridge notes + weekly synthesis notes
  templates/       topic.md, master-topic.md, connection.md, profile.md, roadmap.md
  tools/           build_graph.py, ingest_cortex.py
  interviews/      mock-interview transcripts
  test/            EXAMPLE instance (quant-dev run) — reference only
```

## Commands

**Core:** `learn` · `deepen` · `quiz`/`review` · `connect` · `map` · `gap`/`gaps` · `eli5` · `source`
`threads` · `switch` · `resume` · `park` · `today` · `interview` · `voice <name>`

**Active recall:** `struggle` · `generate` · `calibrate` · `teach` · `compress` · `debate` · `why5` · `steelman` · `explain` · `case` · `confuse` · `mve`

**Memory:** `write` · `palace` · `storify` · `origin` · `shadow`

**Meta:** `enemy` · `premortem` · `week` · `aar` · `unlock` · `predict` · `epoch` · `prune` · `transfer`

**Performance:** `hardball` · `publish` · `variations` · `constrain`

See `AGENT.md` for full protocols. See `PERSONAS.md` for the four-voice example.

## The one rule

**No isolated islands.** Every topic connects to at least one other. That cross-linking
*is* the point — it's how Leonardo turned dissection into hydraulics into art.

---

Start now: `start` for a new journey · `resume` to continue · `learn <anything>` to dive in.
