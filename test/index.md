# Knowledge Map

The living graph of everything learned and how it connects.
Run `map` anytime to refresh this. · New? → `START.md` · The plan → `roadmap.md` · You → `profile/me.md`

## Stats

- **Topics:** 7 · **Bridges:** 1 · **Threads:** 3 (2 started)
- **Due for review:** 7 (see `reviews.md`) · **Mastery:** all untested (see `mastery.md`)
- **Goal:** full-stack → **quant developer** (Sreesha) · **Track:** undecided (A-first leaning)

## Clusters

### meta / learning-science
- [[how-learning-works]] — *root node; the method behind this whole system.*

### quant / career
- [[quant-developer-path]] — *what the role is + your personalized path and gap analysis.* ⭐ start here
- [[quant-dev-track-choice]] — *Python-infra (A) vs C++-HFT (B); A-first recommended.*

### quant / fundamentals
- [[cs-fundamentals-for-quant]] — *the #1 grind; the interview gate for both tracks.* 🔥 active

### quant / domain
- [[market-microstructure]] — *how trades happen: order book, spread, slippage, impact.*
- [[backtesting-basics]] — *honest strategy simulation; your Track-A flagship project.* 🛠 build this

### system-design
- [[system-design-direct]] — *Direct Path showcase: HLD+LLD of a real-time trading system, basics inline.* 🆕 bridges system-design ↔ quant-dev

### bridges  *(cross-thread)*
- [[heap--order-book--scheduling]] — *one heap = order book + OS scheduling; links quant-dev ↔ operating-systems.*

## Connection graph

```
how-learning-works (root)
    ↔ quant-developer-path
    ↔ cs-fundamentals-for-quant
    ↔ backtesting-basics            (build-to-learn = strongest recall)

quant-developer-path (goal hub)
    → quant-dev-track-choice ──► cs-fundamentals-for-quant   (shared gate)
    → backtesting-basics            (Track-A flagship, replaces Elliott Wave)
    → market-microstructure         (the domain)
    → cpp-for-python-devs           (planned) — Track-B spine, defer

cs-fundamentals-for-quant
    → market-microstructure         (order book = heaps + queues)
    → backtesting-basics            (event loop + state machine)

market-microstructure ↔ backtesting-basics   (costs/slippage feed the sim)
```

## Suggested next  *(run `gap` for fresh picks)*

1. **Build:** start the event-driven backtester (see `backtesting-basics` → Deeper). Best portfolio piece + replaces Elliott Wave.
2. **`learn cpp for python devs`** — only if leaning Track B.
3. **`connect order-book heap`** — bridge note: market-microstructure ↔ cs-fundamentals (heap = order book).
4. Keep grinding `cs-fundamentals` via `quiz` / `review`.

## Legend

- `→` directed (A informs B) · `↔` mutual/analogous · `(planned)` not written yet
- ⭐ entry · 🔥 active grind · 🛠 build · Topics: `topics/<slug>.md` · Bridges: `connections/<a>--<b>.md`
