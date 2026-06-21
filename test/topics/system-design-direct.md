# System Design, Direct — HLD + LLD of a Real-Time Trading System

> No "read this then that." We design a real system end-to-end. Every system-design basic
> (load balancer, queue, sharding, CAP, cache, consistency) is taught 💡 **where it appears**.
> Learn the whole thing by dissecting one real body — Da Vinci style.

**Slug:** `system-design-direct` · **Cluster:** `system-design` · **Difficulty:** ◐◐◐◐◐ · **Mastery:** ○○○○○
**Assumes (absorbed, not gating):** none — basics are inline · **Threads:** `system-design`, `quant-dev`
**Asked:** 2026-06-21 · **Updated:** 2026-06-21

---

## The target

By the end you can **whiteboard a real-time trading system**: clients place orders, a matching
engine fills them by price-time priority, and market data streams back to thousands of users —
and you can defend every design choice. This single topic covers the generic SD toolkit
(scaling, queues, sharding, caching, consistency) *through* one concrete build. It doubles as
your `system-design` thread starter **and** deep quant-dev domain ([[market-microstructure]]).

---

## HLD — the whole system at a glance

```
                       ┌─────────────┐
 clients ──orders────► │ API Gateway │ ──► Order Service ──┐
 (web/mobile/algo)     │  + LB       │                     │ (validated orders)
                       └─────────────┘                     ▼
                                                    ┌──────────────┐
 market-data feeds ──► Feed Handlers ──► Message ──►│  Matching    │
 (exchanges)                              Bus       │  Engine      │──► Trades
                                        (pub/sub)   │ (per-symbol) │
                                                    └──────┬───────┘
                                                           │ trades + book updates
                              ┌────────────────────────────┼───────────────┐
                              ▼                             ▼               ▼
                        Time-Series DB              WebSocket Fan-out   Cache (hot book)
                        (append-only log)           ──► clients         (Redis)
```

Walk it top-down, picking up each basic in place:

> 💡 **basic — Load Balancer (LB):** spreads incoming requests across many servers so no one box
> melts and you can add servers to handle more load. The front door of any scaled system.

> 💡 **basic — Horizontal scaling:** handle more load by adding *more machines* (scale out), not a
> bigger machine (scale up). Stateless services scale out easily; stateful ones need sharding.

> 💡 **basic — Message bus / pub-sub (e.g. Kafka):** a pipe where producers publish events and many
> consumers subscribe. Decouples fast producers from slower consumers and absorbs bursts. *(You've
> shipped this — Kafka/RabbitMQ on your résumé maps straight here.)*

> 💡 **basic — Backpressure:** when a consumer can't keep up, the system must slow producers or buffer
> — not silently drop data. In trading, dropped market data = wrong decisions.

> 💡 **basic — Cache:** a small fast store (RAM/Redis) for hot data (e.g. top-of-book) so you don't
> hit the slow database on every read. Trades latency-for-staleness.

The Order Service validates and routes orders; the Matching Engine is the heart; market data
fans out over WebSockets; everything durable lands in an append-only log.

---

## LLD — the guts

### 1. The Matching Engine (the heart)
One **order book per symbol** (AAPL, BTC…). Each book = two sides:
- **Bids:** price levels sorted high→low. **Asks:** sorted low→high.
- Each price level = a **FIFO queue** of orders (time priority).

Incoming **market order** eats the best opposite levels until filled. Incoming **limit order**
rests in its level's queue. Match rule = **price-time priority**.

> 💡 **basic — the right data structure:** a sorted map / balanced tree (B-tree) of price levels →
> O(log N) to find/insert a level; a FIFO queue per level → O(1) front fills. *This is the same heap/
> sorted-structure from [[cs-fundamentals-for-quant]] and [[heap--order-book--scheduling]].* The book's
> structure sets the whole system's latency ceiling.

> 💡 **basic — determinism:** given the same input events in the same order, the engine must produce
> the same trades every time (for audit + replay). Achieved by processing one symbol on **one thread**.

### 2. Concurrency model
- **Shard by symbol:** each symbol's book runs single-threaded → no locks on the hot path; scale by
  spreading symbols across cores/machines.
> 💡 **basic — Sharding:** split data by a key (here: symbol) so each shard is independent and
> parallel. The standard way to scale stateful systems horizontally.
> 💡 **basic — Lock-free queue (HFT):** input orders arrive via a single-producer/single-consumer
> ring buffer using atomic compare-and-swap — no mutex, microsecond handoff. (Track-B / [[quant-dev-track-choice]].)

### 3. APIs
- **Orders:** REST/FIX `POST /orders` (place), `DELETE /orders/{id}` (cancel) — request/response.
- **Market data:** **WebSocket** subscription — server pushes book updates as they happen.
> 💡 **basic — WebSocket vs REST:** REST = client asks each time (pull); WebSocket = persistent
> connection, server pushes (real-time stream). Live prices need push.
- **Feed format:** send a **snapshot** then **deltas** (only what changed) + a **sequence number** so
  clients detect gaps and re-sync.
> 💡 **basic — idempotency + sequence numbers:** every event is numbered; reprocessing the same number
> is a no-op. Lets clients recover exactly after a disconnect without double-counting.

### 4. Data model
`Order{id, symbol, side, price, qty, ts}` · `Trade{buyId, sellId, price, qty, ts}` · `Level{price, queue<Order>}`.

### 5. Persistence & recovery
- Write every order/trade to an **append-only log** first (event sourcing); the in-memory book is a
  *projection* of that log. Crash? Replay the log → exact state back.
> 💡 **basic — event sourcing:** store the stream of events, not just final state. Gives audit,
> replay, and recovery for free — and it's exactly your backtester's replay shape ([[backtesting-basics]]).
- Hot reads (top-of-book) served from cache; history from a **time-series DB**.

### 6. Consistency
- **Orders need strong consistency** — you can't lose or double a fill (money).
- **Market data tolerates eventual consistency** — a 5ms-stale quote to a dashboard is fine.
> 💡 **basic — CAP theorem:** under a network partition you choose Consistency *or* Availability, not
> both. → Order path picks consistency; the data-distribution path picks availability/speed.

---

## Decisions & tradeoffs  *(the real lesson)*

- **Single-thread-per-symbol vs locks** → single-thread: simpler, deterministic, faster on the hot
  path; scale via sharding instead of threads-per-book.
- **Kafka vs direct calls** → bus decouples + absorbs bursts + gives replay; costs some latency, so
  HFT hot paths bypass it and use shared memory / lock-free queues.
- **SQL vs time-series/log** → append-only log fits ordered events, audit, and recovery far better
  than mutable rows.
- **Strong vs eventual consistency** → split by path: orders strong, market data eventual. Don't pay
  for consistency where you don't need it.
- **Microservices vs monolith** → split *along* these boundaries (order, match, feed, fan-out); keep
  the matching engine itself a tight monolith for latency.

---

## Now you can
- Whiteboard this system and **name + justify every component** (LB, bus, shard, cache, CAP, WS).
- Explain why the order-book data structure caps the whole system's performance.
- Generalize the same toolkit to "design Twitter / Uber / a chat app" — the parts repeat.
- Connect SD directly to your quant goal: this *is* the infra a quant dev builds.

---

## Recall  *(Bloom, applied)*

1. *(Apply)* A symbol's book gets 10× traffic. How do you scale without locks?
   <details><summary>answer</summary>Shard by symbol; each book stays single-threaded/deterministic; spread shards across cores/machines.</details>
2. *(Analyze)* Why strong consistency for orders but eventual for market data?
   <details><summary>answer</summary>Orders move money (can't lose/double a fill); a few ms of stale quotes is harmless. CAP → pick per path.</details>
3. *(Analyze)* Why is the order-book data structure "the real latency bottleneck"?
   <details><summary>answer</summary>Every match touches it; its op costs (find/insert level, fill front) set the ceiling everything downstream inherits.</details>
4. *(Create)* Design the client re-sync after a dropped WebSocket connection.
   <details><summary>answer</summary>Client requests a fresh snapshot + last sequence number, then applies deltas from there; idempotent seq numbers make replays safe.</details>
5. *(Understand)* What does the message bus buy you, and what does it cost?
   <details><summary>answer</summary>Decoupling, burst absorption, replay; costs latency → HFT hot paths bypass it for shared-memory/lock-free.</details>

## Sfumato
- "Best" design depends on scale + frequency: a retail platform ≠ an HFT venue (FPGA, kernel bypass).
- Pro-rata vs FIFO matching, multicast vs WS distribution, etc. are real forks with no single right answer.
- This is the *interview/architecture* level; production adds risk checks, compliance, failover, clocks.

## Connections
- [[market-microstructure]] — *the order book + price-time priority designed here in software.*
- [[cs-fundamentals-for-quant]] — *the data structures that decide the engine's speed.*
- [[heap--order-book--scheduling]] — *same best-first structure, third context.*
- [[backtesting-basics]] — *event sourcing / replay = the same shape as your backtester.*
- [[quant-developer-path]] — *this is literally the system a quant dev builds; bridges your two threads.*

## Sources
- [Designing a Stock Exchange: Order Matching Engine (dev.to)](https://dev.to/matt_frank_usa/designing-a-stock-exchange-order-matching-engine-759)
- [Matching Engine Architecture: the order book is the latency bottleneck (Electronic Trading Hub)](https://electronictradinghub.com/matching-engine-architecture-why-your-order-book-data-structure-is-the-real-latency-bottleneck/)
- [Building a Scalable, Low-Latency Real-Time Trading System (Medium / Himanshu Jain)](https://medium.com/@himanshu2915j/building-a-scalable-low-latency-real-time-trading-system-detailed-walkthrough-7f7ea0be885c)
- [Real-Time Market Data Feed Handler + Order Matching Engine (GitHub, C++)](https://github.com/omerhalid/Real-Time-Market-Data-Feed-Handler-and-Order-Matching-Engine)
