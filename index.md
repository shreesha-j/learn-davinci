# Knowledge Map

Living graph of everything learned. Run `map` anytime.

## Stats
- **Topics:** 3 · **Bridges:** 0 · **Threads:** 2 (system-design, quant-dev)
- **Goal:** quant developer

## Clusters

### quant-dev  🔥active
| Topic | File | Status |
|-------|------|--------|
| quant-developer-path | `quant-dev/topics/quant-developer-path.md` | ✅ written |
| cs-fundamentals-for-quant | `quant-dev/topics/cs-fundamentals-for-quant.md` | ✅ written |
| market-microstructure | `quant-dev/topics/` | 📝 planned |
| backtesting-basics | `quant-dev/topics/` | 📝 planned |

### system-design  🆕new
| Topic | File | Status |
|-------|------|--------|
| system-design-direct | `system-design/topics/system-design-direct.md` | ✅ written |
| solid-principles | `system-design/topics/solid-principles.md` | ✅ written |
| sd-patterns-toolkit | — | 📝 planned |
| design-url-shortener | — | 📝 planned |
| design-chat-system | — | 📝 planned |

### Edges
- `quant-developer-path` → `cs-fundamentals-for-quant` (the #1 gate)
- `cs-fundamentals-for-quant` → `market-microstructure` (heaps → order book)
- `cs-fundamentals-for-quant` → `backtesting-basics` (correctness + testing)
- `market-microstructure` ↔ `backtesting-basics` (costs/slippage)
- `system-design-direct` → `market-microstructure` (trading system = SD artifact)
- `system-design-direct` → `cs-fundamentals-for-quant` (data structures = engine guts)
- `system-design-direct` → `quant-developer-path` (SD bridges both threads)
- `solid-principles` → `system-design-direct` (SOLID refactors its components; SRP at class level ≅ SRP at service boundaries)
- `solid-principles` → `sd-patterns-toolkit` (SOLID is why design patterns exist — Strategy/Factory/Adapter solve OCP/DIP)
- `solid-principles` → `cs-fundamentals-for-quant` (polymorphism = vtables from CS fundamentals)

## Legend
- `→` directed (A informs B) · `↔` mutual/analogous · `(planned)` not written yet
