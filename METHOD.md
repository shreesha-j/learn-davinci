# The Method

Why learn_davinci is built the way it is. This is the engine behind every topic file.
Two pillars: **Leonardo's thinking principles** + **evidence-based learning science**.

---

## Pillar 1 — Leonardo's 7 principles (Gelb)

| Principle | Meaning | How learn_davinci uses it |
|-----------|---------|---------------------------|
| **Curiosità** | Insatiable curiosity, endless questions | Every topic ends in open questions that pull you forward |
| **Dimostrazione** | Test by experience, learn from mistakes | Active-recall quizzes + "explain it back" before moving on |
| **Sensazione** | Sharpen the senses, make it vivid | Concrete examples, imagery, analogies over abstractions |
| **Sfumato** | Embrace ambiguity & the unknown | A dedicated "Sfumato" section: what's unsettled, paradoxes |
| **Arte/Scienza** | Balance logic + imagination | Each topic carries both rigor (mechanism) and metaphor |
| **Corporalità** | Whole-being engagement | Notes are short, atomic, low-friction so you actually use them |
| **Connessione** | Everything connects | The core feature — `[[links]]` + bridge notes across domains |

**Connessione is the heart.** Leonardo compared arteries to rivers, machines to muscles.
Real understanding = mapping a new thing onto things you already know.

---

## Pillar 2 — Learning science (what actually sticks)

1. **Feynman Technique** — explain simply, in plain words. If you can't, you don't get it yet.
   → Every topic's *Core* is written for a smart 12-year-old.

2. **Active Recall** — retrieve, don't re-read. Testing yourself beats highlighting.
   → Every topic has a *Recall* block with question→hidden answer.

3. **Spaced Repetition** — review just before you'd forget; intervals grow.
   → `reviews.md` is the queue. Simple FSRS-lite ladder: 1d → 3d → 7d → 16d → 35d.
   Pass = next interval. Fail = back to 1d.

4. **Bloom's ladder** — questions climb 6 levels of depth.
   → Remember → Understand → Apply → Analyze → Evaluate → Create.
   Recall questions are tagged with their level so you push past memorization.

5. **Atomic notes (Zettelkasten)** — one idea per note, in your own words, densely linked.
   → Topics stay focused. Big subjects split into several linked atomic topics.

6. **Interleaving + analogy** — mixing domains and mapping across them deepens transfer.
   → Bridge notes in `connections/` exist only to join 2+ topics.

---

## Pillar 3 — The Direct Path (top-down; basics in context)

Generic AI roadmaps fail because they're **bottom-up**: "read this, then that, then maybe the
real thing in 6 months." You drown in prerequisites and quit. We invert it.

**Go straight to the hard, high-leverage artifact. Absorb the basics inside it, just-in-time.**

Leonardo didn't memorize every bone before dissecting — he opened the whole body and learned
each part *where it sat, doing its job*. Same here:
- **System design?** → straight to a real **HLD + LLD**. Load balancer, sharding, CAP get
  explained the moment they appear, in context — not as ten separate pre-topics.
- **Quant?** → build the **backtester**. Complexity, heaps, event loops get learned *because the
  build needs them*, right there.

Rules of the Direct Path:
1. **Target first.** Open with the real artifact, not its foundations.
2. **Just-in-time basics.** Each underlying concept is a 💡 inline callout, defined where it's
   used. By the end every basic is covered — without one "go read X first."
3. **No blocking prerequisites.** Prereqs are *absorbed*, not gates. Split a basic into its own
   topic only if it's big and reused across many targets.
4. **Density over hand-holding.** Smart and fast — one strong topic replaces a chain of weak ones.
5. **Decisions & tradeoffs ARE the lesson** — "why this, not that" is where understanding lives.

## The learning loop

```
ASK  →  I research + write the topic (Feynman Core, atomic, linked)
  ↓
RECALL  →  you answer the quiz; I grade + fill gaps   (Dimostrazione)
  ↓
CONNECT →  I link it to what you already know          (Connessione)
  ↓
SPACE   →  it enters reviews.md; resurfaces on schedule (Spaced Repetition)
  ↓
DEEPEN  →  follow-up questions climb Bloom's ladder     (Curiosità)
```

Repeat. The graph in `index.md` grows. Learning compounds.
