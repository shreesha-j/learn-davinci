# Reviews — Spaced Repetition Queue

FSRS-lite: per-topic stability + difficulty, not a fixed ladder.
`quiz` / `review` pulls overdue items. Confidence rating mandatory before each answer.

## How intervals work
- `stability` = how many days memory lasts (starts: 1)
- `difficulty` = how hard to re-learn (0.1–1.0, starts: 0.3)
- Next interval ≈ stability × retention factor
- After **Again**: stability→1d, difficulty+0.1. After **Hard**: stability×1.2. **Good**: ×2.0. **Easy**: ×3.0, difficulty-0.05.
- **PRIORITY-RED** (confidence≥70 + wrong): resurface next day AND day 3, regardless of stability.

## Queue

| Topic | Thread | Last reviewed | Stability | Difficulty | Due | Tag | Priority |
|-------|--------|---------------|-----------|------------|-----|-----|----------|
| _(empty — populated as you learn)_ | | | | | | | |

Tag: `D`=declarative (🌤 afternoon) · `P`=procedural (🌙 evening)
Priority: normal · `RED` (high-confidence wrong — resurface aggressively)
