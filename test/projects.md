# Build-to-Learn Projects  *(Tier 2)*

Each thread has a flagship **build**. Building beats reading — it's the strongest form of
active recall ([[how-learning-works]]). Mastery credit for applied topics only counts when
a milestone actually ships.

---

## quant-dev → Event-Driven Backtester  🛠  *(replaces the Elliott Wave resume line)*

Python first. Each milestone = a real, demoable step + a GitHub commit.

- [ ] **M1** — load historical OHLCV (CSV / yfinance) into a clean dataframe.
- [ ] **M2** — event loop replaying bars one at a time, strategy sees only the past (no lookahead). → [[backtesting-basics]]
- [ ] **M3** — simple strategy (MA crossover) emits buy/sell orders.
- [ ] **M4** — execution model with costs: spread, slippage, fees, √-law impact. → [[market-microstructure]]
- [ ] **M5** — portfolio + P&L + Sharpe + max drawdown report.
- [ ] **M6** — tests: lookahead guard + deterministic replay. → [[cs-fundamentals-for-quant]]
- [ ] **M7** — honest write-up + GitHub README (state the limits — Sfumato).

**Stretch:** optimize hot loop (NumPy/Numba), benchmark; port core to C++ (Track B).
**Why it matters:** this single repo is your strongest quant-dev portfolio signal.

---

## system-design → *(flagship TBD when thread starts)*
## operating-systems → *(flagship TBD when thread starts)*
