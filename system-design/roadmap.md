# System Design — Thread Roadmap

**Thread:** `system-design` · **North-star connection:** design production-grade trading systems
**Style:** Direct Path — HLD/LLD first, basics 💡 inline. No prerequisite chains.

## The arc

```
FIRST BUILD  →  GENERALIZE  →  DEPTH  →  INTERVIEW-READY
  1 system        patterns       2 more        whiteboard
  (trading)      extracted       designs       any system
```

## Topics

| # | Topic | Status | Notes |
|---|-------|--------|-------|
| 1 | **system-design-direct** | ✅ written | HLD+LLD of a real-time trading system. Basics inline. |
| 2 | **solid-principles** | ✅ written | The 5 class-level design rules, taught through the trading system. SRP → OCP → LSP → ISP → DIP, each with a concrete violation + fix from [[system-design-direct]]. |
| 3 | **sd-patterns-toolkit** | 📝 planned | The reusable parts: LB, cache, shard, queue, CAP, consistent hashing, CDN, rate limiter, bloom filter. Generalize from #1. |
| 4 | **design-url-shortener** | 📝 planned | Second full Direct-Path design (different domain). Practice the interview format. |
| 5 | **design-chat-system** | 📝 planned | Real-time + persistent + multi-device. WebSockets + DB sharding. |
| 6 | **design-distributed-database** | 📝 planned | Storage: replication, partitioning, consensus (Raft/Paxos). Bridges to OS/distributed-systems. |
| 7 | **design-rate-limiter** | 📝 planned | Algorithm deep-dive (token bucket, sliding window, GCRA) + distributed variant. |
| 8 | **mock-interview-prep** | 📝 planned | Timed whiteboarding, tackling ambiguity, why-this-over-that articulation. |

## Milestones

- [x] **M1:** First system designed (trading system HLD+LLD)
- [x] **M2:** SOLID principles covered — can apply each to any component
- [ ] **M3:** Toolkit extracted — can name + compare all core patterns
- [ ] **M4:** Two more systems designed from scratch (different domains)
- [ ] **M5:** Can whiteboard any Grokking/SD-interview problem in 30 min
- [ ] **M6:** Mock interview pass (timed, with tradeoff reasoning)

## Bridges to other threads

- `quant-dev` — *trading system design = quant infra. Every SD lesson applies.*
- `operating-systems` — *threading, memory, kernel-bypass, scheduling = low-latency SD depth.*
- `cs-fundamentals-for-quant` — *data structures (heaps, queues, trees) = the guts of every component.*
