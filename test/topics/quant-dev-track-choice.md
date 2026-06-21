# Quant-Dev Track Choice: Python-Infra vs C++-HFT

> Same title, two different jobs. Picking your track decides your whole curriculum — so see both clearly before committing. You don't have to choose today; you have to choose *eventually*.

**Slug:** `quant-dev-track-choice` · **Cluster:** `quant / career` · **Difficulty:** ◐◐○○○
**For:** Sreesha — full-stack → quant dev
**Asked:** 2026-06-21 · **Updated:** 2026-06-21

---

## Core  *(Feynman — plain words)*

"Quant developer" splits into two real career tracks:

- **Track A — Python infra / research engineering.** You build the *non-latency-critical* machinery: data pipelines, backtesting frameworks, research tooling, dashboards, databases. Latency budget is milliseconds-to-seconds. Python rules here.
- **Track B — C++ low-latency / HFT.** You build the *hot path*: feed handlers, order books, execution engines measured in microseconds/nanoseconds. C++ rules here, and the engineering bar is brutal.

Both are "quant developer." They pay differently, hire differently, and need different study. The honest read for you: **start aimed at A, keep B as a stretch you grow into** — because A reuses what you already have, and the CS fundamentals you grind for A are exactly what B demands too. Nothing is wasted.

## Key concepts  *(atomic)*

- **Hot path vs cold path** — hot = every-microsecond-counts code near the exchange; cold = everything else (research, reporting, batch).
- **Latency budget** — how slow you're allowed to be. A: ms–s. B: µs–ns.
- **Time-to-hire** — how fast you can realistically land the role. A: shorter for you. B: longer.
- **Skill transfer** — how much of your current resume counts. A: high. B: low (mostly new).

## Deeper  *(the side-by-side)*

| Dimension | **Track A — Python infra** | **Track B — C++ HFT** |
|---|---|---|
| Core language | Python (numpy, pandas, asyncio) | C++ (RAII, move semantics, lock-free, SIMD) |
| Latency target | ms – seconds | µs – ns |
| What you build | pipelines, backtesters, tooling, data eng | feed handlers, order books, execution |
| Reuses your resume | **High** (Kafka, APIs, pipelines, Pydantic) | Low (mostly new fundamentals + C++) |
| CS-fundamentals bar | High | Very high |
| Math/stats bar | Low–moderate | Low–moderate |
| Time-to-hire (you) | ~Shorter | ~Longer |
| Pay ceiling | High | Highest |
| Best portfolio piece | a backtester / data pipeline | a low-latency order book in C++ |

**Why A first is the smart sequence:** your FlexiBench latency win, Kafka/RabbitMQ, parallel pipelines, and typed-data (Pydantic) experience map onto Track A *today*. You can be interview-credible for A in months. Meanwhile the **DS&A grind A requires is identical to B's gate** — so if you later want B, you only add C++ and systems depth on top of an already-built base. Sequencing A→B compounds; jumping straight to B throws away your resume.

**When to pick B from the start:** only if you specifically want HFT, enjoy low-level/systems work, and are willing to spend a long stretch on C++ + fundamentals before being hireable.

## Analogies  *(Connessione)*

- Track A vs B is like **backend API engineer vs kernel/driver engineer** — both "developers," wildly different daily work and bar. You're already the former; B is the latter.
- Choosing A then B = **paving the road before racing on it.** The DS&A road serves both vehicles.

## Connections  *(Connessione)*

- [[quant-developer-path]] — *parent; this resolves the "two on-ramps" it raised.*
- [[cs-fundamentals-for-quant]] — *the shared gate; start it regardless of track.*
- [[backtesting-basics]] — *the Track-A flagship project* (planned).
- [[cpp-for-python-devs]] — *the Track-B spine; defer until A is moving* (planned).
- [[how-learning-works]] — *the study method for either grind.*

## Recall  *(active retrieval — Bloom-tagged)*

1. *(Remember)* What's the latency budget difference between Track A and Track B?
   <details><summary>answer</summary>A: milliseconds–seconds. B: microseconds–nanoseconds.</details>
2. *(Understand)* Why does Track A reuse your resume more than Track B?
   <details><summary>answer</summary>A is pipelines/tooling/data-eng — exactly your Kafka, API, parallelization, Pydantic work. B is mostly new C++/systems fundamentals.</details>
3. *(Analyze)* Why is grinding for A *not* wasted even if you later switch to B?
   <details><summary>answer</summary>The DS&A/CS-fundamentals gate is shared by both; B just adds C++ + systems depth on top of that same base.</details>
4. *(Evaluate)* Given your profile, defend A-first over B-first.
   <details><summary>answer</summary>Faster hireable, reuses resume, builds the shared fundamentals; keeps B open without throwing away current skills. B-first discards your edge for a longer road.</details>

## Sfumato  *(what's unsettled)*

- The line between A and B blurs at some funds (you may touch both). Titles vary by firm.
- "Time-to-hire" depends on market and your grind speed — months is optimistic, not promised.
- If you discover you *love* low-level work, flipping to B early can be right despite the cost. Track preference is partly about taste, not just strategy.

## Sources

- [Quantitative Developer Interview Guide (Mako)](https://www.mako.com/blog/quantitative-developer-interview-guide)
- [Quant Developer Interview Prep (Medium / Darrian Wang)](https://medium.com/@mrpengwang/quant-developer-interview-preparation-guide-70bd2a156b7b)
- [Self-Study Plan for Becoming a Quant Developer (QuantStart)](https://www.quantstart.com/articles/Self-Study-Plan-for-Becoming-a-Quantitative-Developer/)
- [Building Low Latency Applications with C++ (Packt, GitHub)](https://github.com/PacktPublishing/Building-Low-Latency-Applications-with-CPP)
