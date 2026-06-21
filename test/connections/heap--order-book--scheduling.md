# Heap ↔ Order Book ↔ OS Scheduling  *(Tier 1: auto cross-thread bridge)*

> One data structure, three threads. Learn the heap once; understand a market and an OS at the same time.

**Type:** shared-mechanism
**Links:** [[cs-fundamentals-for-quant]] · [[market-microstructure]] · *operating-systems (planned)*
**Threads bridged:** `quant-dev` ↔ `operating-systems`

## The link

A **heap / priority queue** keeps the "most important" item instantly accessible and lets you
insert/remove in O(log n). The same structure shows up everywhere "best-first" matters:

- **CS fundamentals** — the canonical priority-queue: push, pop-min/max, peek in O(1).
- **Market microstructure** — an **order book** is a price-priority queue: best bid/ask on top, fills pull from the top. → [[market-microstructure]]
- **OS scheduling** — a **run queue** picks the highest-priority ready thread next; many schedulers use a heap/priority structure.

Learn the heap, and three different "best-first" systems click at once.

## Where it breaks

- Order books also need **time priority** within a price level → a FIFO queue per level, not a pure heap. Real LOBs are a sorted map of queues.
- OS schedulers add fairness, aging, and preemption — a plain heap doesn't capture those.
- The analogy is about the *core access pattern* (best-first), not the full implementation.

## What it unlocks

Once "best-first = heap" is wired in, you stop memorizing three separate things. You see the
*pattern* and recognize it in any new domain — the Connessione payoff. This is exactly why
parallel learning compounds: a single concept pays rent in multiple threads.
