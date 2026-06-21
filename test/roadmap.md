# Roadmap — The Lifeline  *(Sreesha → Quant Developer)*

The **whole** path from where you are to the north-star, Leonardo-style: parallel threads, all
connected, compounding into one person. Not just what to read — what to **build**, how to
**prove** it, and how to **stay alive** (body + money + mind) while doing it.

> This is the worked example of what the engine produces on `start`. It is deliberately
> exhaustive — the "craziest complete" version. Time budget is a placeholder until intake locks
> it; everything else is real and ordered.

**North-star:** a signed **quant-developer** offer.
**"I made it" =** offer letter in hand (Track A / Python-infra acceptable to start).
**Budget:** `set at intake` · **Horizon:** `set at intake` · **Track:** A-first, B optional.

---

## The transformation arc — low-life → Da Vinci

```
APPRENTICE  →  JOURNEYMAN  →  PROFESSIONAL  →  MASTER
 (Phase 0)      (Phase 1)       (Phase 2)       (Phase 3+)
 learn base    ship proof      go to market    land + compound
```

You are not "switching jobs." You are **rebuilding the operating system of a person** —
mind, craft, body, money, network — until the offer is the *inevitable* output, not a hope.

---

## The 7 dimensions  *(every phase moves all seven — that's the Da Vinci part)*

| # | Dimension | For you, concretely |
|---|-----------|---------------------|
| 1 | 🧠 **Mind** | parallel threads: cs-fundamentals, quant domain, system-design, OS |
| 2 | 🛠 **Craft** | the build ladder: backtester → order book → low-latency component |
| 3 | 📜 **Proof** | GitHub, rewritten resume, applications, interview wins |
| 4 | 💪 **Body/Habits** | sleep, daily focus block, energy — fundamentals need a fresh brain |
| 5 | 🧭 **Mind-game** | kill imposter syndrome, anti-burnout, identity = "I am a quant dev" |
| 6 | 💰 **Resources** | stay employed → runway → salary target; tools & environment |
| 7 | 🤝 **Network** | QuantNet/r/quant/Wilmott → informational chats → referrals |

---

## PHASE 0 — Foundation  *(Apprentice · ≈ months 0–2)*

**Mission:** make the base undeniable. End state: cs-fundamentals ●●●○○, backtester half-built,
resume fixed, daily ritual locked.

### Week-by-week (assumes the ritual below)
- **Wk 1** — Big-O + arrays/hashmaps. 10 easy problems. Backtester **M1** (load OHLCV).
- **Wk 2** — Stacks/queues/deque + two pointers + sliding window. 12 problems. Read [[market-microstructure]] Core.
- **Wk 3** — Heaps/priority queues (build the order-book toy) + binary search. 12 problems. Backtester **M2** (event loop, no lookahead).
- **Wk 4** — Recursion + trees (DFS/BFS). 12 problems. Backtester **M3** (MA-crossover strategy).
- **Wk 5** — Hashing patterns + intro DP. 12 problems. Rewrite résumé draft (drop Elliott Wave framing).
- **Wk 6** — Graphs (BFS/DFS/shortest path). 12 problems. Read [[backtesting-basics]] fully; list the 4 biases.
- **Wk 7** — DP deeper + greedy. 12 problems. Backtester **M4** (costs/slippage from microstructure).
- **Wk 8** — Mixed review + first timed mock set. Mastery check → push weak topics; consolidate.

### Dimensions this phase
- 🧠 [[cs-fundamentals-for-quant]] → ●●●○○ · [[market-microstructure]] Core · [[backtesting-basics]] read.
- 🛠 Backtester **M1–M4** (see `projects.md`). ~60–80 algo problems logged.
- 📜 New résumé draft; GitHub cleaned; pin nothing yet (wait for the backtester).
- 💪 Daily 30–60 min focus block; fixed sleep window; no late-night grinding.
- 🧭 Reframe: "fresher-level" → "I close gaps fast." Track wins in a streak log.
- 💰 Stay employed. Zero financial risk. Buy: 1 algo course/book if helpful.
- 🤝 Join QuantNet, r/quant, Wilmott, NeetCode community. Lurk; learn the vocabulary.

**Definition of done:** can explain heaps/hashmaps/Big-O cold · backtester replays bars without
lookahead · résumé no longer says "Elliott Wave" · 14-day study streak alive.

---

## PHASE 1 — Proof  *(Journeyman · ≈ months 2–4)*

**Mission:** turn knowledge into public evidence. End state: a shipped backtester repo, a
quantified résumé, first applications out, near interview-ready.

- 🧠 cs-fundamentals → ●●●●○ · backtesting + microstructure solid · **start the operating-systems thread** (memory, threads, cache, scheduling — ties to [[heap--order-book--scheduling]]).
- 🛠 Backtester **M5–M7**: P&L/Sharpe/drawdown report → tests (lookahead guard + deterministic replay) → honest GitHub write-up that *states its limits*.
- 📜 Pin the repo · quantify every résumé bullet (latency, scale, throughput) · LinkedIn says "Quant Developer in progress" · begin **targeted** applications (quality over volume).
- 💪 Maintain ritual; add 1 `interview quant-dev` mock/week once near mastery.
- 🧭 First rejections will come — pre-decide they're data, not verdicts. Log lessons, not feelings.
- 💰 Set a salary floor · **decide Track A vs B** (this gates whether you invest in C++).
- 🤝 3 informational chats with working quant devs (script in Network section). Post your backtester for feedback.

**Definition of done:** backtester live on GitHub with tests + README · résumé fully quantified ·
≥5 quality applications sent · 1 clean mock interview passed.

---

## PHASE 2 — Apply  *(Professional · ≈ months 4–7)*

**Mission:** go to market and iterate until it converts.

- 🧠 **Track A:** Python data-engineering depth (pandas/numpy perf, SQL, pipelines, parallelism). **Track B:** cpp-for-python-devs + port the backtester hot loop to C++ (RAII, move semantics, lock-free intro).
- 🛠 **Second project:** an **order book** (Python or C++) — the heap-in-anger build. Optional: a market-data feed handler (uses your Kafka/parallelization instinct).
- 📜 Apply broadly; keep an **applications log** (company, date, stage, outcome, lesson). Iterate résumé per rejection patterns.
- 💪 Interview cadence up; schedule real recovery — protect sleep before onsites.
- 🧭 Identity has shifted: you *are* the person who builds trading systems. Act from it in interviews.
- 💰 Negotiation prep (comp bands, BATNA). Decide if a short focused gap is worth it.
- 🤝 Ask Phase-1 contacts for **referrals** (referral > cold apply). Build a small reputation: write 1–2 posts on what you built.

**Definition of done:** 2 portfolio projects · steady interview pipeline · ≥1 onsite reached.

---

## PHASE 3 — Land  *(Master-entry · ≈ months 7+)*

- Close interviews → negotiate (never accept the first number) → **sign**.
- Onboard hard; in 6 months target the *next* north-star (Track B from inside, or a quant-trading-adjacent skill).
- The Da Vinci loop never ends — mastery is a direction, not a finish line.

---

## The daily & weekly ritual  *(the engine of all of it)*

**Daily (~30–90 min, set by budget):**
1. `today` — get the block.
2. `review` — clear due spaced-rep items first (10 min).
3. Advance one thread cursor (learn or solve) (15–40 min).
4. Build reps on the active project (when in a build phase).
5. `park` — log where you stopped + one line in your Da Vinci notebook.

**Weekly:**
- 1 timed mock problem set · update `mastery.md` · `gaps` to pick next week's focus ·
  ship 1 project milestone · 1 network action (post, comment, or outreach).

**Da Vinci notebook habit (Curiosità):** keep a running notes file of questions, analogies, and
"why does X work like Y" sparks. Cross-domain links are where breakthroughs hide.

---

## Resource shelf  *(curated, not exhaustive)*
- **DS&A:** NeetCode (free roadmap), *Grokking Algorithms*, LeetCode (patterns over volume), *CLRS* (reference only).
- **Quant domain:** QuantStart articles, *Algorithmic Trading* (Chan), QuantNet forums.
- **C++ (Track B):** *A Tour of C++* (Stroustrup), the Packt low-latency C++ repo, CppCon talks.
- **Systems:** *Designing Data-Intensive Applications* (DDIA), OSTEP (free OS book).
- **Method:** this repo — `METHOD.md` is your study OS.

---

## KPIs / metrics  *(measure, don't vibe)*
- Algo problems solved (target ~150–200 by Phase 2) · mastery bars trending up ·
  study-day streak · project milestones shipped · applications sent · interviews reached ·
  weekly review-completion %.

---

## Failure modes & contingencies  *(pre-decided)*
- **Burnout** → cut hours 50% for a week, never to zero; protect sleep first.
- **Stalled on C++** → fall back to Track A; C++ is optional, not the gate.
- **No interview callbacks** → the résumé/positioning is the bug, not you → rework proof + get referrals.
- **Life event eats your time** → `park` everything; `resume` restores exact state with a recap. The system holds your place; you don't lose the path.
- **Motivation crash** → re-read `profile/me.md` north-star + the streak log; do the 10-min minimum, not zero.

---

## Risks / Sfumato  *(honesty over hype)*
- Timeline depends on **real weekly hours** + market conditions. A model, not a promise.
- Breaking in without elite-CS pedigree is hard → **portfolio + fundamentals** carry you, not credentials.
- Burnout is the silent killer — the Body/Mind-game dimensions are why this won't quietly collapse in month 3.
- Track A vs B is partly *taste*; if you discover you love low-level work, flipping to B early can be right.
