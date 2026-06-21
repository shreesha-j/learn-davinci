# How Learning Works

> Memory is rebuilt, not replayed — so the act of struggling to recall is what makes it stick.

**Slug:** `how-learning-works` · **Cluster:** `meta / learning-science` · **Difficulty:** ◐◐○○○
**Asked:** 2026-06-21 · **Updated:** 2026-06-21

---

## Core  *(Feynman — plain words)*

Your brain doesn't store memories like files on a disk. Every time you remember something,
you *rebuild* it. The harder that rebuild is (without being impossible), the stronger the
memory gets afterward. So passive re-reading feels productive but does almost nothing —
the effort of pulling knowledge *out* of your head is what wires it in.

Two moves do most of the work:
- **Active recall** — test yourself instead of reviewing.
- **Spaced repetition** — do those tests just before you'd forget, with growing gaps.

And before memorizing anything, make sure you actually *understand* it — explain it in
simple words (Feynman). You can't usefully remember what you never grasped.

## Key concepts  *(atomic)*

- **Active recall** — retrieving info from memory (vs. re-reading it).
- **Spaced repetition** — reviewing at increasing intervals timed to the forgetting curve.
- **Forgetting curve** — memory decays over time unless refreshed; each refresh flattens it.
- **Desirable difficulty** — effortful (but achievable) retrieval strengthens memory more.
- **Feynman Technique** — explain simply to expose gaps before you try to memorize.
- **Bloom's taxonomy** — 6 depth levels: Remember → Understand → Apply → Analyze → Evaluate → Create.

## Deeper  *(mechanism)*

**Why retrieval beats review.** Each retrieval reconsolidates the memory trace and adds
retrieval routes — more cues that can later trigger it. Re-reading adds familiarity
(*"I've seen this"*) which fools you into feeling you know it. That illusion is the #1
study trap.

**Scheduling the reviews.** Old algorithm **SM-2** (Anki) uses one "ease factor" multiplier;
fail and the interval resets to 1 day. Newer **FSRS** models three variables —
**Difficulty, Stability, Retrievability** — and predicts the moment your recall probability
hits a target (e.g. 90%), scheduling the review there. Result: ~20–30% fewer reviews for the
same retention. learn_davinci uses a fixed FSRS-*lite* ladder (1→3→7→16→35→90 days) — good
enough without per-user data.

**Climbing Bloom.** Memorizing facts (Remember) is the floor. Real understanding shows up at
Apply/Analyze/Create — using the idea in a new situation. Good questions deliberately climb
that ladder, which is also where Socratic questioning lives.

## Analogies  *(Sensazione — make it vivid)*

- Memory is like a **trail through grass**: walk it (recall) and it stays clear; ignore it and
  it grows over (forgetting). Re-reading is *looking* at the trail — only walking keeps it.
- Spaced repetition is **watering a plant right as it starts to wilt** — too soon wastes effort,
  too late and it's dead.

## Connections  *(Connessione — mandatory)*

- [[memory-and-the-brain]] — *the biological substrate this all runs on* (future topic).
- [[feynman-technique]] — *the "understand before memorize" front-end* (future topic).
- This file is the **root node**: most learning-method topics will branch from here.

## Recall  *(active retrieval — Bloom-tagged)*

1. *(Remember)* What two techniques do most of the work in durable learning?
   <details><summary>answer</summary>Active recall + spaced repetition.</details>
2. *(Understand)* Why does re-reading feel effective but fail?
   <details><summary>answer</summary>It builds familiarity ("I've seen this") — an illusion of mastery — without the retrieval effort that actually strengthens memory.</details>
3. *(Apply)* You learn 20 terms today. Sketch a review schedule.
   <details><summary>answer</summary>Test (not re-read) them today, then ~day 1, 3, 7, 16, 35; reset any you fail back to day 1.</details>
4. *(Analyze)* Why does FSRS need fewer reviews than SM-2?
   <details><summary>answer</summary>It models difficulty/stability/retrievability and schedules each card at its own optimal moment, instead of one global ease multiplier — less over- and under-reviewing.</details>
5. *(Create)* Design a recall question that hits Bloom's "Evaluate" level for any topic.
   <details><summary>answer</summary>e.g. "Which of two explanations is stronger and why?" — requires judging against criteria, not recall.</details>

## Sfumato  *(what's unsettled)*

- Optimal target retention isn't universal — 90% is a common default, but the best trade-off
  between review load and retention depends on the goal and stakes.
- Forgetting-curve shape varies by person, material, and emotional salience; the ladder is an
  approximation, not a law.

## Sources

- [Top Proven Learning Strategies (xmind)](https://xmind.com/blog/best-study-techniques)
- [Active Recall, Spaced Repetition & More (Athenify)](https://athenify.io/study-techniques)
- [Feynman vs Active Recall (Mindomax)](https://www.mindomax.com/feynman-technique-vs-active-recall)
- [FSRS Algorithm (RemNote)](https://help.remnote.com/en/articles/9124137-the-fsrs-spaced-repetition-algorithm)
- [FSRS vs SM-2 (DeepWiki)](https://deepwiki.com/open-spaced-repetition/fsrs-optimizer/7.3-comparison-with-sm-2)
- [Bloom's Taxonomy + Socratic Method (LinkedIn)](https://www.linkedin.com/pulse/art-asking-questions-blooms-taxonomy-socratic-methods-preethi-vickram)
