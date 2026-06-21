# Backtesting Basics: Testing a Strategy on History

> Replay a trading idea over past data to estimate if it would've made money — and learn why most "winning" backtests are lies. Building one is your best quant-dev portfolio piece.

**Slug:** `backtesting-basics` · **Cluster:** `quant / domain` · **Difficulty:** ◐◐◐○○
**For:** Sreesha — your Track-A flagship project (replaces the Elliott Wave one)
**Asked:** 2026-06-21 · **Updated:** 2026-06-21

---

## Core  *(Feynman — plain words)*

A backtest is a **simulation**: take a strategy ("buy when the 10-day average crosses above the 50-day"), run it over historical prices, and tally the pretend profit and loss (**P&L**). If it made money on history, *maybe* it'll make money live. Maybe.

The catch — and the whole reason this is a skill — is that **it's easy to build a backtest that lies to you**. Tiny mistakes make a useless strategy look brilliant. A quant developer's real job here isn't "make the number go up." It's "make the simulation *honest*" — model the costs and constraints of real trading so the result means something.

Two ways to build one:
- **Vectorized** — compute over whole arrays at once (pandas/numpy). Fast, simple, great for prototyping. Easy to accidentally cheat with future data.
- **Event-driven** — process one bar/tick at a time, like live trading. Slower, more code, but realistic and hard to cheat. *This is what funds use and what proves you to an employer.*

## Key concepts  *(atomic)*

- **Strategy / signal** — the rule that decides buy/sell.
- **P&L** — profit and loss over the test.
- **Sharpe ratio** — return per unit of risk (volatility). Higher = better. >2 on a simple backtest = suspicious.
- **Drawdown** — biggest peak-to-trough drop; the pain metric.
- **Vectorized vs event-driven** — array-at-once vs one-event-at-a-time simulation.
- **Lookahead bias** — using data you couldn't have known yet. The #1 killer.
- **Survivorship bias** — testing only on names that survived (e.g. today's S&P 500).
- **Overfitting** — tuning the strategy to past noise; it won't repeat.
- **Transaction costs** — spread, slippage, fees, market impact (from [[market-microstructure]]).

## Deeper  *(mechanism — the honest backtest)*

**The four lies to defend against:**
1. **Lookahead bias** — e.g. using today's *close* to decide a trade you place *during* today. Fix: at each step, only let the strategy see data up to *now*. Event-driven design makes this structural.
2. **Survivorship bias** — backtesting current index members over 20 years hides all the companies that went bust → inflated returns. Fix: use point-in-time data including delisted names.
3. **Ignoring costs** — filling at the mid price with zero slippage. Fix: subtract spread + slippage + fees + impact (√-law) per trade. This alone kills most "winners."
4. **Overfitting** — 14 parameters tuned until the curve is gorgeous. Fix: out-of-sample testing, walk-forward validation, keep it simple.

**Warning sign:** an equity curve that's a smooth exponential, or a Sharpe far above industry norm (>1.5–2 for a simple strategy) → almost always a bug or one of the biases, not a goldmine.

**Why event-driven is the build to show:** it's literally a [[cs-fundamentals-for-quant]] event loop — a queue of market events, a state machine for your portfolio, deterministic replay. It also maps 1:1 onto what you already did: **replaying a Kafka stream through your OCR pipeline** — same shape, different payload (prices instead of documents).

## Analogies  *(Connessione)*

- A backtest is a **flight simulator** for a strategy — useless if the physics (costs, latency, fills) are fake.
- Lookahead bias = **grading your own exam with the answer key visible** — of course you ace it.
- Event-driven replay = **your OCR pipeline replaying Kafka events**, but each event is a price tick and the output is P&L.

## Connections  *(Connessione)*

- [[quant-developer-path]] — *the recommended project to replace the Elliott Wave resume line.*
- [[market-microstructure]] — *where realistic transaction costs (spread, slippage, impact) come from.*
- [[cs-fundamentals-for-quant]] — *an event-driven backtester = an event loop + queue + state machine.*
- [[quant-dev-track-choice]] — *the flagship deliverable for Track A.*
- [[how-learning-works]] — *build-it-to-learn-it: the strongest form of active recall.*

## Recall  *(active retrieval — Bloom-tagged)*

1. *(Remember)* Name three biases that make a backtest lie.
   <details><summary>answer</summary>Lookahead bias, survivorship bias, overfitting (also: ignoring transaction costs).</details>
2. *(Understand)* Why is event-driven backtesting harder to cheat than vectorized?
   <details><summary>answer</summary>It processes one event at a time with explicit state, so the strategy can only see data up to "now" — lookahead is structurally prevented.</details>
3. *(Apply)* Your backtest shows Sharpe 4.0 on a moving-average crossover. What do you check first?
   <details><summary>answer</summary>Suspect a bug/bias: lookahead (using same-bar close), missing transaction costs, survivorship in the data, or overfitting. Real simple strategies rarely exceed ~1–2.</details>
4. *(Analyze)* How does ignoring market impact inflate results, and where does the fix come from?
   <details><summary>answer</summary>Filling large orders at the quote ignores slippage; real fills are worse (√-law impact). Fix: model costs from [[market-microstructure]] per trade.</details>
5. *(Create)* Outline an event-driven backtester's main loop.
   <details><summary>answer</summary>Loop over time-ordered events → update market state → strategy emits orders (seeing only past) → execution model fills with costs/slippage → update portfolio + P&L → record. Repeat; report Sharpe & drawdown.</details>

## Sfumato  *(what's unsettled)*

- A good backtest is necessary but *not sufficient* — past performance never guarantees future; regimes change.
- How much realism is "enough" depends on frequency: HFT needs full LOB simulation; daily strategies can be coarser.
- Choice of cost/slippage model materially changes results and is itself debated.

## Sources

- [Vector-based vs Event-based Backtesting (IBKR Quant)](https://www.interactivebrokers.com/campus/ibkr-quant-news/a-practical-breakdown-of-vector-based-vs-event-based-backtesting/)
- [How I Built an Event-Driven Backtesting Engine in Python (Medium)](https://timkimutai.medium.com/how-i-built-an-event-driven-backtesting-engine-in-python-25179a80cde0)
- [Problems in Backtesting and Biases (AnalystPrep)](https://analystprep.com/study-notes/cfa-level-2/problems-in-backtesting/)
- [Critical Pitfalls of Backtesting (Starqube)](https://starqube.com/backtesting-investment-strategies/)
- [Guide to Quant Trading & Backtesting (QuantVPS)](https://www.quantvps.com/blog/guide-to-quantitative-trading-strategies-and-backtesting)
