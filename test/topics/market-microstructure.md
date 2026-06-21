# Market Microstructure: How Trades Actually Happen

> The plumbing of a market — how buy and sell orders meet, what the "price" really is, and why moving size costs you. This is the domain a quant dev builds *for*.

**Slug:** `market-microstructure` · **Cluster:** `quant / domain` · **Difficulty:** ◐◐◐○○
**For:** Sreesha — the finance domain behind the systems you'll build
**Asked:** 2026-06-21 · **Updated:** 2026-06-21

---

## Core  *(Feynman — plain words)*

A modern exchange is just a giant, very fast **matching engine** running an **order book**.

The order book is two sorted lists:
- **Bids** — people wanting to *buy*, sorted highest-price first.
- **Asks (offers)** — people wanting to *sell*, sorted lowest-price first.

The top of each = **best bid** and **best ask**. The gap between them = the **spread**. There is no single "price" — there's a best bid and a best ask, and the "price" you see is usually the last trade or the mid.

Two order types do almost everything:
- **Limit order** — "buy at most $100." *Passive* — it rests in the book and waits.
- **Market order** — "buy now, whatever it costs." *Aggressive* — it crosses the spread and eats the best resting orders immediately.

When a market buy comes in, the engine matches it against the lowest asks, in order, until filled. Matching follows **price-time priority**: best price first; ties broken by *who got there first*. That "first in line at a price" rule is why latency = money.

## Key concepts  *(atomic)*

- **Limit order book (LOB)** — the two sorted lists of resting orders.
- **Best bid / best ask / mid** — top of each side; mid = average of the two.
- **Spread** — best ask − best bid. Narrow = liquid; wide = illiquid/risky.
- **Liquidity** — how much you can trade without moving the price.
- **Market order** — immediate, takes liquidity, pays the spread.
- **Limit order** — passive, provides liquidity, may not fill.
- **Price-time priority** — match rule: best price wins; same price → earliest order wins.
- **Matching engine** — the exchange program that pairs orders.
- **Fill / partial fill** — your order fully or partly executed.
- **Slippage** — difference between expected price and actual fill price.
- **Market impact** — your own order pushing the price against you (worse as size grows).
- **Maker vs taker** — maker posts limit orders (adds liquidity), taker hits them (removes it).

## Deeper  *(mechanism)*

**Why a big market order costs more than the quote.** The best ask only has *so much* size. A large buy eats the best ask, then the next level up, then the next — each worse. Your average fill is worse than the top quote. That gap is **slippage**, and the price you pushed up is **market impact**. A common model: impact ∝ **√(order size / liquidity)** — the *square-root law*. This is why "the strategy works on paper" often dies live: paper assumed you filled at the quote.

**Price-time priority → the latency arms race.** At a given price, orders fill in arrival order. Being 1 microsecond earlier can mean you fill and the other guy doesn't. This single rule is *why* Track-B HFT exists ([[quant-dev-track-choice]]).

**The order book is a data-structure problem.** Each price level is a queue (time priority); levels are kept sorted (price priority). Best bid/ask = the top → a **heap / sorted map**. Building a fast order book *is* a [[cs-fundamentals-for-quant]] exercise in disguise.

## Analogies  *(Connessione)*

- The order book is a **double-sided auction queue**: buyers' max bids and sellers' min asks lined up, trades happen where they cross.
- **Spread = the toll** for wanting it *now*. Market order pays the toll; limit order avoids it but waits in line.
- Market impact is like **buying every concert ticket in a section** — first row cheap, then prices climb as you exhaust supply.

## Connections  *(Connessione)*

- [[quant-developer-path]] — *the domain knowledge a quant dev builds systems around.*
- [[cs-fundamentals-for-quant]] — *an order book = heaps + sorted maps + queues; the LOB is a fundamentals project.*
- [[backtesting-basics]] — *realistic backtests must model spread, slippage, and impact from here.*
- [[quant-dev-track-choice]] — *price-time priority is the reason Track B (µs latency) exists.*

## Recall  *(active retrieval — Bloom-tagged)*

1. *(Remember)* What are the two sides of an order book and how is each sorted?
   <details><summary>answer</summary>Bids (buyers), sorted highest price first; asks/offers (sellers), sorted lowest price first.</details>
2. *(Understand)* Difference between a market order and a limit order?
   <details><summary>answer</summary>Market = execute now at best available price (takes liquidity, pays spread). Limit = rest at a set price until matched (provides liquidity, may not fill).</details>
3. *(Apply)* You send a large market buy. Why is your average fill worse than the best ask?
   <details><summary>answer</summary>The best ask has limited size; you eat successively higher levels → slippage + market impact (roughly √size).</details>
4. *(Analyze)* Why does price-time priority create a latency race?
   <details><summary>answer</summary>At the same price, earliest order fills first; being microseconds faster means you get the fill and others don't.</details>
5. *(Create)* Which data structures would you use to implement an order book, and why?
   <details><summary>answer</summary>A sorted map / two heaps for price levels (price priority) + a FIFO queue per level (time priority); best bid/ask = top in O(1), updates O(log n).</details>

## Sfumato  *(what's unsettled)*

- Market-impact models (linear, square-root, etc.) are approximations; real impact depends on regime, venue, and order type.
- Microstructure varies by asset class and venue (equities vs futures vs crypto vs FX differ a lot).
- Hidden/iceberg orders and dark pools mean the visible book isn't the whole picture.

## Sources

- [Market Microstructure & Order Flow (Equiti)](https://www.equiti.com/sc-en/education/market-analysis/order-flow-and-market-microstructure/)
- [Market Microstructure lecture (Skiena, Stony Brook)](https://www3.cs.stonybrook.edu/~skiena/691/lectures/lecture24.pdf)
- [Limit Order Book Dynamics: Spread & Slippage (arXiv 2511.20606)](https://arxiv.org/abs/2511.20606)
- [Bid-Ask Spread explained (Analytics Vidhya)](https://medium.com/analytics-vidhya/finance-theory-market-micro-structure-bid-ask-spread-f3bf4d153f8d)
