# CS Fundamentals for Quant: The Gate You Must Pass

> This is the single thing standing between you and a quant-dev offer. Both tracks require it. It's also exactly the gap you named — so this is where the real work starts.

**Slug:** `cs-fundamentals-for-quant` · **Cluster:** `quant / fundamentals` · **Difficulty:** ◐◐◐◐○
**For:** Sreesha — closing the "fresher-level coding" gap
**Asked:** 2026-06-21 · **Updated:** 2026-06-21

---

## Core  *(Feynman — plain words)*

Quant-dev interviews are, at heart, **Google/Meta-style algorithm interviews with a finance flavor** — plus a few math/probability puzzles. They test whether you can pick the right **data structure**, write a correct **algorithm**, and reason about its **speed and memory (Big-O)** under pressure. This is *learnable* — it's a skill, not a talent. You grind ~150–200 problems and your "fresher-level coding" self-assessment stops being true.

The good news: you already write working software daily. What you're missing isn't *programming* — it's the **fundamentals layer underneath** it: knowing *why* a hashmap is O(1), *when* a heap beats sorting, *how* recursion and memory actually behave. That layer is finite and you can close it.

## Key concepts  *(atomic — your study checklist)*

**Complexity:**
- **Big-O** — how runtime/space grows with input size. The language all of this is spoken in.

**Data structures (know cost of each operation cold):**
- **Array / dynamic array** — O(1) index, O(n) insert-middle.
- **Hash map / set** — O(1) average lookup/insert. The workhorse.
- **Stack / queue / deque** — LIFO / FIFO; sliding-window problems.
- **Heap / priority queue** — O(log n) push/pop, O(1) peek-min. *Directly = order-book / top-K.*
- **Linked list** — pointer manipulation; reversal, cycle detection.
- **Tree / BST** — O(log n) balanced ops; traversals (DFS/BFS).
- **Graph** — BFS, DFS, shortest path; adjacency list vs matrix.

**Algorithms / patterns:**
- Sorting & binary search · Two pointers · Sliding window · Recursion & backtracking · Dynamic programming · Greedy · Hashing.

**Systems-adjacent (more for Track B, useful for A):**
- Memory layout, stack vs heap, references/pointers, basic concurrency (threads, locks, races).

**Sprinkled in:**
- Probability / expectation brain-teasers (lighter for dev than for trader/researcher).

## Deeper  *(how to actually grind it — the plan)*

This is where [[how-learning-works]] pays off. Don't passively watch tutorials.

1. **Learn the structure, then immediately use it.** Read heap → solve 5 heap problems same day (active recall, not re-reading).
2. **Spaced repetition on patterns.** Each pattern (sliding window, two pointers, DP) enters `reviews.md`. Re-derive it on schedule, don't just reread the solution.
3. **Explain it back (Feynman).** After each problem: in 2 lines, *why* this structure, *what's* the Big-O. If you can't, you didn't get it.
4. **Volume target:** ~150–200 problems over ~2–4 months. Quality of review > raw count.
5. **Use your language:** grind in **Python** first (you're fluent → focus on the *idea*, not syntax). Add **C++** later only if you go Track B.
6. **Track-flavored finish:** once patterns are solid, do a few finance-shaped problems (order-book with a heap, moving average with a deque, top-K trades).

**The mindset shift:** your strength is ideas; here the "idea" is *choosing the right tool*. Every problem = "which data structure makes this cheap?" That's an idea game — which suits you.

## Analogies  *(Connessione)*

- A **heap (priority queue)** is literally a simplified **order book** — best price = min/max on top. Learning heaps = learning the core of [[market-microstructure]].
- A **deque** sliding window = computing a **moving average** over a price stream — the hello-world of [[backtesting-basics]].
- Big-O is **latency reasoning in disguise** — the same instinct behind your FlexiBench 10s→1.5s win, made formal.

## Connections  *(Connessione)*

- [[quant-developer-path]] — *this is the #1 gap that topic identified.*
- [[quant-dev-track-choice]] — *the shared gate for both tracks.*
- [[how-learning-works]] — *the exact method to grind this efficiently (recall + spacing).*
- [[backtesting-basics]] — *where you apply these structures to real finance* (planned).
- [[cpp-for-python-devs]] — *redo the hot-path structures in C++ if Track B* (planned).

## Recall  *(active retrieval — Bloom-tagged)*

1. *(Remember)* What's the average lookup cost of a hash map? Of a balanced BST?
   <details><summary>answer</summary>Hash map: O(1) average. Balanced BST: O(log n).</details>
2. *(Understand)* Why is a heap the natural structure for an order book or top-K?
   <details><summary>answer</summary>It keeps the min/max accessible in O(1) and inserts/removes in O(log n) — exactly "best price on top, update cheaply."</details>
3. *(Apply)* You must compute a moving average over a live price stream. Which structure and why?
   <details><summary>answer</summary>A deque (sliding window): O(1) push/pop at both ends; maintain a running sum to get O(1) average per tick.</details>
4. *(Analyze)* You're fluent in Python but "fresher-level." What's the real gap, precisely?
   <details><summary>answer</summary>Not programming syntax — it's the fundamentals layer: complexity analysis and knowing each structure's operation costs / when to use it.</details>
5. *(Create)* Design your week-1 study block using active recall + spaced repetition.
   <details><summary>answer</summary>e.g. Mon: arrays/hashmaps + 5 problems; Tue: two pointers + 5; Wed: stacks/queues + 5; Thu: heaps + 5 (incl. an order-book toy); Fri: re-derive Mon–Thu patterns from memory (recall); add each pattern to reviews.md.</details>

## Sfumato  *(what's unsettled)*

- 150–200 is a rule of thumb, not a magic number — *retention quality* matters more than count.
- How much probability/math comes up varies a lot by firm and by whether the role leans dev vs research.
- Timeline (2–4 months) assumes consistent daily practice; real pace depends on your hours.

## Sources

- [Quant Coding Interview Questions (Quantt)](https://www.quantt.co.uk/resources/quant-coding-interview-questions)
- [Quantitative Developer Interview Guide (Mako)](https://www.mako.com/blog/quantitative-developer-interview-guide)
- [Quant Developer Interview Prep (Medium / Darrian Wang)](https://medium.com/@mrpengwang/quant-developer-interview-preparation-guide-70bd2a156b7b)
- [Self-Study Plan for Becoming a Quant Developer (QuantStart)](https://www.quantstart.com/articles/Self-Study-Plan-for-Becoming-a-Quantitative-Developer/)
