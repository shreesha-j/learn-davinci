# Progress — Parallel Learning State

Save-state per thread. Run several subjects at once; hop freely.
`resume <thread>` recaps where you stopped. `threads` = this dashboard. `switch` changes active.
`voice <name>` sets persona (tutor · recruiter · explainer · friend).
`calibrate` scores confidence × accuracy per thread.

## ▶ Active thread: _(none yet — run `start`)_

## Threads
_(none — onboarding seeds your first threads)_

Thread format when populated:
```
### <thread-name>
- cursor: <topic currently on>
- next: <what comes next on the path>
- persona: friend
- calibration_score: — (ideal: 1.0 · >1.0=overconfident · <1.0=underconfident)
- worked_example_tier: full | partial | problem-only | struggle-first
- enemy: <target if set, else none>
- ▶ Resume hook: <1-line where-we-stopped + next step>
- Last touched: <date>
```

## Cross-thread links
_(appears when threads share a concept)_

## Streak / decay heatmap
🔥 active · 🟢 warm (≤3d) · 🟡 cooling (≤7d) · 🔵 cold (>7d) · ⚪ never.

| Thread | Last touched | Heat | Day streak | Calibration |
|--------|--------------|------|------------|-------------|
| — | — | ⚪ | 0 | — |

## Session log  *(newest first)*
_(empty)_
