# SOLID Principles — Applied to the Trading System

> No abstract OOP lecture. We take the trading system from [[system-design-direct]] and refactor it through each SOLID principle — seeing exactly what breaks when a principle is violated and how the fix changes the architecture. Every principle taught 💡 where it saves you.

**Slug:** `solid-principles` · **Cluster:** `system-design` · **Difficulty:** ◐◐◐○○ · **Mastery:** ○○○○○
**Assumes (absorbed, not gating):** [[system-design-direct]] (the system we'll refactor) — basics inline · **Threads:** `system-design`, `quant-dev`
**Asked:** 2026-07-04 · **Updated:** 2026-07-04

---

## The target

By the end you can take any component from the trading system and explain which SOLID principle governs its design — and spot which violations will rot a codebase over time. You'll see SOLID as a **cost-vs-flexibility tradeoff**, not a dogma.

---

> 💡 **basic — what is SOLID?** Five class-level design principles from Robert C. Martin (Uncle Bob). They guide you to build software that's easy to change without breaking what already works. In production, *change is the only constant* — new order types, new exchanges, new risk rules. SOLID is how you survive that.

---

## S — Single Responsibility Principle (SRP)

> *A class should have one, and only one, reason to change.*

### The violation

Imagine a single `OrderManager` class that does **everything**:
- validates orders
- matches them against the book
- writes them to the DB
- sends WebSocket updates

If the matching logic changes (e.g., pro-rata instead of FIFO), you touch the same class that also handles DB writes. If the DB schema changes, you touch the same class that handles matching. Two unrelated "reasons to change" in one place = risk of breaking matching when you fix a DB bug.

### The fix — split by responsibility

```
OrderValidator      — validates (schema, risk, margin)
MatchingEngine      — matches orders against the book
TradeRepository     — writes trades to the append-only log
MarketDataFanOut    — pushes book updates via WebSocket
```

Each class changes for exactly **one** reason. You swap matching algorithms without touching persistence. You change DB backends without touching matching.

### In the trading system

The HLD already separated `Order Service` from `Matching Engine` from `Time-Series DB` from `WebSocket Fan-out`. That *is* SRP at the service boundary. The same principle applies one level down: inside the `MatchingEngine`, the order book data structure, the matching algorithm, and the trade emission should be separate classes.

> 💡 **basic — SRP rule of thumb:** describe the class in one sentence. If you use "and" — *"validates orders **and** writes to DB"* — you're violating SRP.

---

## O — Open/Closed Principle (OCP)

> *Open for extension, closed for modification.*

### The violation

```python
class OrderProcessor:
    def process(self, order):
        if order.type == "limit":
            # limit logic
        elif order.type == "market":
            # market logic
        elif order.type == "stop":
            # stop logic   # ← new type = new elif = modify existing code
```

Every new order type requires **editing** this class. One wrong `elif` breaks all order types. If 10 teams each add an order type, you get merge conflicts on the same file.

### The fix — polymorphic dispatch

```python
class OrderType:
    def process(self, order, book): ...

class LimitOrder(OrderType):
    def process(self, order, book):
        book.add_limit_order(order)

class MarketOrder(OrderType):
    def process(self, order, book):
        book.execute_market_order(order)

class StopOrder(OrderType):
    def process(self, order, book):
        book.place_stop_order(order)
```

New order type? **Add a new class. Zero existing code changes.** The `OrderProcessor` is closed for modification, open for extension.

### In the trading system

The matching engine processes orders through a polymorphic handler. Each order type (market, limit, IOC, FOK, stop) is its own class implementing `match(book)`. You add a new order type by adding a class — `IcebergOrder` — without touching the engine loop.

> 💡 **basic — polymorphism:** "many shapes" — same interface (`process`), different behavior per type. The caller doesn't care *which* concrete class handles it, just that `process()` works.

---

## L — Liskov Substitution Principle (LSP)

> *Subtypes must be substitutable for their base type without breaking the system.*

### The violation

```python
class OrderType:
    def process(self, order, book): ...

class MarketOrder(OrderType):
    def process(self, order, book):
        book.execute_market_order(order)

class PostOnlyOrder(OrderType):   # subtype
    def process(self, order, book):
        if book.would_cross(order):      # would fill immediately
            return "CANCEL"              # ⚠️ returns string instead of None
            # Caller expects None on success — now gets "CANCEL"
```

The caller processes orders in a loop and checks for `None` to confirm success. `PostOnlyOrder` returns a string instead. That's an LSP violation — the subtype changed the contract (return type), breaking every caller.

### The fix

If a post-only order can be rejected, model it explicitly:

```python
class OrderResult:
    FILLED, RESTED, REJECTED

class PostOnlyOrder(OrderType):
    def process(self, order, book):
        if book.would_cross(order):
            return OrderResult.REJECTED
        return OrderResult.RESTED
```

Now all order types return the same type. Callers work the same way for every subtype.

### In the trading system

The event‑sourcing replay (`append‑only log → apply each event → rebuild book`) only works because every event implements `apply(book)` with the same signature and guarantees. If a "cancel" event returned a different type than a "trade" event, replay would crash. LSP guarantees the replay loop treats all events uniformly.

> 💡 **basic — LSP in practice:** if you check `isinstance()` to treat a subtype differently, you're probably violating LSP. The whole point of subtypes is you *don't* need to check.

---

## I — Interface Segregation Principle (ISP)

> *No client should be forced to depend on methods it does not use.*

### The violation

```python
class MarketDataFeed:
    def subscribe(self, symbol): ...
    def unsubscribe(self, symbol): ...
    def latest_trade(self, symbol): ...
    def top_of_book(self, symbol): ...
    def full_depth(self, symbol): ...    # ← expensive, heavy data
    def historical(self, symbol, start, end): ...   # ← huge query
```

A simple price dashboard that only shows `top_of_book` is forced to depend on `full_depth` and `historical`. If those change (new params, new DB), the dashboard must recompile/redeploy. It pays for complexity it doesn't use.

### The fix — split into narrow interfaces

```python
class SubscriptionManager:
    def subscribe(self, symbol): ...
    def unsubscribe(self, symbol): ...

class SnapshotProvider:
    def latest_trade(self, symbol): ...
    def top_of_book(self, symbol): ...

class DepthProvider:
    def full_depth(self, symbol): ...

class HistoricalProvider:
    def historical(self, symbol, start, end): ...
```

Now the dashboard depends only on `SnapshotProvider` — not on depth or history. Changes to historical queries never touch the dashboard.

### In the trading system

The WebSocket fan-out service offers different data tiers to different clients:
- **Retail dashboard** → only `SnapshotProvider` (top of book, trades)
- **Algo trader** → `SnapshotProvider` + `DepthProvider`
- **Settlement** → `HistoricalProvider`
- **Risk** → `SubscriptionManager` + `HistoricalProvider`

Each client sees only the interface it needs. A change to depth computation doesn't affect retail clients — *they never imported it.*

> 💡 **basic — ISP is about coupling, not lines of code.** Fat interfaces create hidden dependency chains. A change somewhere you don't care about forces you to re-deploy. ISP says: pay for what you eat, nothing more.

---

## D — Dependency Inversion Principle (DIP)

> *High-level modules should not depend on low-level modules. Both should depend on abstractions.*

### The violation

```python
class MatchingEngine:
    def __init__(self):
        self.order_book = PostgresOrderBook()  # ← concrete, direct dependency
```

You can't run the engine without Postgres running. You can't unit-test matching without a real database. If you switch to Redis or an in-memory B-tree, you rewrite `MatchingEngine`.

### The fix — depend on an abstraction

```python
class OrderBook:              # abstraction (interface)
    def add(self, order): ...
    def best_bid(self): ...
    def best_ask(self): ...

class PostgresOrderBook(OrderBook): ...
class InMemoryOrderBook(OrderBook): ...
class RedisOrderBook(OrderBook): ...

class MatchingEngine:
    def __init__(self, book: OrderBook):   # ← depends on abstraction
        self.order_book = book
```

Now you can:
- **Test** `MatchingEngine` with a fast `InMemoryOrderBook` (no database).
- **Swap** storage without touching the engine.
- **Run** in production with Redis, in dev with in-memory, in audit with Postgres.

### In the trading system

The `MatchingEngine` depends on the `OrderBook` interface, not on any concrete storage. The `MarketDataFanOut` depends on a `SubscriptionManager` interface, not on WebSocket library internals. Every major component in the HLD follows DIP — that's what lets you swap Kafka for Pulsar without rewriting the matching engine.

> 💡 **basic — Dependency Inversion ≠ Dependency Injection.** Injection (passing deps in the constructor) is *one technique* for achieving inversion. The principle is: *program to an interface, not an implementation.*

---

## Decisions & tradeoffs

- **SOLID has a cost.** More classes, more indirection, more files. A 10-line script does not need five interfaces. SOLID pays off when the system lives > 6 months or has > 1 developer.
- **SRP vs performance.** Splitting a hot path into 5 classes adds virtual dispatch overhead. In extremely low-latency code (HFT matching engine), you may inline everything into one tight loop — accepting SRP violation for speed. You must *choose* to break it, never by accident.
- **OCP + DIP together** create the "plug-in" architecture: new order types (OCP) injected via an interface (DIP). This is the most powerful SOLID combination for maintainability.
- **ISP matters more in a microservice architecture** because deployment boundaries amplify the cost of fat interfaces (every unneeded method = versioning debt on the wire).
- **LSP is the least-broken principle in practice** because most developers naturally honor base-type contracts — *until they return a different type from an overridden method,* which is the #1 real-world LSP violation.

---

## Now you can

- Take any component in the trading system and explain which SOLID principle(s) govern its boundaries.
- Spot an `elif` chain and know to apply OCP. Spot a class with two responsibilities and apply SRP. Spot a hardcoded dependency and apply DIP.
- Argue *when* SOLID is worth the cost vs when to violate it (hot paths, prototypes).
- Connect class-level design to system-level architecture: SOLID at the function/class level → same laws as microservice boundaries at the system level.

---

## Recall  *(Bloom, applied)*

1. *(Understand)* Your `OrderProcessor` has 5 `elif` branches for order types. Which principle tells you this is fragile, and how do you fix it?
   <details><summary>answer</summary>OCP — refactor to polymorphic dispatch: each order type is its own class implementing a shared `process()` interface. New types added without editing existing code.</details>

2. *(Apply)* A `TradeLogger` class both formats trade strings and writes them to a file. Which principle is violated? What's the concrete risk?
   <details><summary>answer</summary>SRP. If the file format changes (CSV → JSON), you touch formatting code. If the storage backend changes (file → S3), you touch formatting code. Two reasons to change coupled in one class → one change risks breaking the other.</details>

3. *(Analyze)* The matching engine depends directly on `PostgresOrderBook`. You want to unit-test it without a database. Which principle guides the fix, and what's the refactor?
   <details><summary>answer</summary>DIP. Extract an `OrderBook` interface, make `PostgresOrderBook` implement it, have `MatchingEngine` depend on the interface. Inject an `InMemoryOrderBook` in tests.</details>

4. *(Evaluate)* A junior dev says "SOLID is just bureaucracy — real systems don't need interfaces." When are they right? When are they dangerously wrong?
   <details><summary>answer</summary>Right: small scripts, prototypes, throwaway tools. Wrong: any system with a >6-month lifespan, multiple developers, or changing requirements — that's where change-cost without SOLID compounds exponentially.</details>

5. *(Apply)* A `PostOnlyOrder` subclass overrides `match()` and returns a string `"CANCELLED"` where the base returns `None`. Which principle? What breaks?
   <details><summary>answer</summary>LSP — the subtype changed the return contract. Callers check `if result is None:` and now silently skip cancelled orders instead of handling them. Fix: return `OrderResult` enum with `REJECTED` value.</details>

---

## Sfumato

- **SOLID is not a goal.** A perfectly SOLID system can still be wrong (wrong data model, wrong protocol, wrong scale). It makes *change* cheaper — it doesn't make the system correct.
- **SOLID trades run-time cost for maintainability cost.** Polymorphism adds indirection; dependency injection adds startup complexity. The debate in HFT/low-latency is whether SOLID belongs on the hot path at all. Consensus: extract a SOLID "slow path" (config, risk, reporting) and keep the fast path tight.
- **Interface explosion is real.** ISP followed blindly yields an interface per method. Good judgment: group by *client role* and *change frequency*, not by every possible use case.
- **SOLID with functional code** — SRP and OCP carry over naturally. DIP is trivially satisfied (functions accept dependencies as params). LSP class-subtype reasoning maps to function-contract (pre/post-conditions). ISP is less relevant (no classes to implement).

---

## Connections

- [[system-design-direct]] — *SOLID refactors the trading system we already designed. Every HLD component was applying SRP at the service layer; now you see the same rules at the class level.*
- [[sd-patterns-toolkit]] — *SOLID is why patterns like Strategy, Factory, and Adapter exist — they're recipes for following OCP/DIP.*
- [[cs-fundamentals-for-quant]] — *polymorphism (OCP) builds on the vtables/interface dispatch from CS fundamentals.*

## Sources

- Martin, R. C. *Agile Software Development, Principles, Patterns, and Practices.* Prentice Hall, 2002 — the original SOLID formulation.
- Martin, R. C. *Clean Architecture.* Prentice Hall, 2017 — SOLID as architectural principles, not just class design.
- [SOLID is OOP for Dummies (YouTube / Brian Will)](https://www.youtube.com/watch?v=I5J2oOI4LNg) — honest critique of when SOLID is over-applied.
- [The Liskov Substitution Principle (Martin)](https://drive.google.com/file/d/0BwhCYaYDn8EgNzAzZjA5ZmItNjU3NS00MzQ0LTg0YzItMDVkYmI1NDFmNmEx/view) — the original paper distilled.
- [SOLID Principles in Go / Rust / FP languages — what carries over, what doesn't](https://www.textualization.com/posts/solid-principles-in-functional-programming/)
