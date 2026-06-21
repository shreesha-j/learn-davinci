# Progress — Parallel Learning State

Save-state for every learning **thread**. You can run several at once (quant-dev now,
system-design later, OS after) and hop freely. I update this every session: move the
cursor, log what happened, rewrite the resume hook.

**Run `resume <thread>`** → I print a recap of where you stopped, then continue from there.
**Run `threads`** → this dashboard. **`switch <thread>`** → change the active thread.

---

## ▶ Active thread: `quant-dev`

---

## Threads

### 🟢 quant-dev  *(main goal)* — last touched 2026-06-21
- **Cursor:** `cs-fundamentals-for-quant` → **QUIZ in progress** (awaiting your answers Q1–Q5).
- **Path:** [[quant-developer-path]] → [[quant-dev-track-choice]] → [[cs-fundamentals-for-quant]] 🔥 → [[backtesting-basics]] 🛠 → [[market-microstructure]] → cpp-for-python-devs *(planned)*
- **Progress:** 6/7 topics written · track undecided (A-first leaning) · 0 problems solved yet.
- **▶ Resume hook:** answer the 5 cs-fundamentals quiz Qs → I grade + reschedule → then heaps deep-dive + first 5 LeetCode-style problems.

### 🟢 system-design — last touched 2026-06-21
- **Cursor:** [[system-design-direct]] written (Direct Path: HLD+LLD of a trading system, basics inline). Not yet quizzed.
- **Style:** Direct Path — straight to HLD/LLD, basics 💡 inline. No prerequisite chains.
- **Why it connects:** bridges into `quant-dev` (this *is* the infra a quant dev builds) + uses [[cs-fundamentals-for-quant]], [[market-microstructure]].
- **▶ Resume hook:** `quiz system-design-direct` → then a second Direct topic (e.g. "design a chat app" or "design a feed") to generalize the toolkit.

### ⚪ operating-systems — not started
- **Cursor:** —
- **Why it connects:** OS internals (memory, threads, cache, scheduling, syscalls) = the spine of low-latency Track B and deepen [[cs-fundamentals-for-quant]].
- **▶ Resume hook:** `switch operating-systems` then `learn os for low latency`.

---

## Cross-thread links  *(Connessione across tracks)*

A topic can serve several threads. When threads touch, I note it here so parallel
learning compounds instead of fragmenting.

- [[cs-fundamentals-for-quant]] ↔ operating-systems — memory/concurrency overlap.
- [[market-microstructure]] ↔ system-design — order book = a real-time system-design problem.

---

## Streak / decay heatmap  *(Tier 3)*

How warm each thread is. Cold threads risk forgetting — `gaps` nudges these first.
🔥 active (today) · 🟢 warm (≤3d) · 🟡 cooling (≤7d) · 🔵 cold (>7d) · ⚪ never started.

| Thread | Last touched | Heat | Day streak |
|--------|--------------|------|------------|
| quant-dev | 2026-06-21 | 🔥 | 1 |
| system-design | 2026-06-21 | 🟢 | 1 |
| operating-systems | — | ⚪ | 0 |

## Session log  *(newest first)*

- **2026-06-21** · `system-design` · Adopted **Direct Path** (top-down, basics inline — no prerequisite chains). Wrote [[system-design-direct]]: HLD+LLD of a real-time trading system, every basic 💡 inline. Bridges into quant-dev.
- **2026-06-21** · `quant-dev` · Built quant-developer-path, quant-dev-track-choice, cs-fundamentals-for-quant, market-microstructure, backtesting-basics. Posed cs-fundamentals quiz. **Stopped:** awaiting quiz answers.
