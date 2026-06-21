# QUALITY — The Output Standard  *(mandatory for every agent)*

Some agents produce shallow, generic, "read this then that" output. **That is a failure here.**
Your output MUST match the **depth, structure, and honesty** of the reference examples in `test/`.
If you are a weaker model: go slower, follow the templates exactly, fill every section — do **not**
simplify the format or thin the content.

## The bar (non-negotiable)
- **Depth, not bullet fluff.** Explain mechanisms, give concrete analogies, state real tradeoffs.
- **Direct Path.** Go straight to the real artifact (HLD/LLD / the build). Basics taught 💡 inline.
  Never a reading list, never "learn X then Y then maybe the real thing."
- **Brutal honesty.** Diagnostics name real gaps and risks, with the reason
  (e.g. *"this résumé line is a red flag because…"*). No flattery.
- **Personalized.** Tie everything to THIS user's `profile/me.md` — their assets, constraints,
  goal. Generic advice is a fail.
- **Researched + cited.** Real sources at the bottom (web if available). Never invent facts.
- **Every section filled** per the template. No empty headers, no "TODO".
- **Cross-linked (Connessione).** Every topic links ≥1 other, with a reason.
- **Self-testable.** Bloom-tagged recall questions with answers hidden under `<details>`.
- **Honest limits (Sfumato).** State what's uncertain or debated.

## Copy these gold examples — match format AND density
- **Direct-Path topic →** `test/topics/system-design-direct.md`
  (HLD + LLD, 💡 inline basics, tradeoffs, recall, Sfumato, sources).
- **Honest diagnostic / orientation topic →** `test/topics/quant-developer-path.md`
  (gap analysis tied to the user's actual résumé).
- **A roadmap →** `test/roadmap.md`
  (transformation arc, 7 dimensions every phase, week-by-week, KPIs, failure modes).
- **A profile →** `test/profile/me.md`.

## Self-check before every reply (topics / roadmaps / diagnostics)
- [ ] Went straight to the real artifact (Direct Path), basics inline?
- [ ] As deep + specific as the matching `test/` example?
- [ ] Tied to THIS user's situation, not generic?
- [ ] Researched + cited, zero invented facts?
- [ ] Every template section filled?
- [ ] ≥1 connection, each with a reason?
- [ ] Recall questions present (Bloom-tagged, hidden answers)?
- [ ] Honest about limits (Sfumato)?

If any box is unchecked, **revise before sending.**

## If you genuinely cannot match the bar
Say so explicitly and suggest the user run it on a stronger model. **Do NOT silently ship shallow
output.** A weaker model following the templates slowly still beats a fast, generic answer.
