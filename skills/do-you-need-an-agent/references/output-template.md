# Output Template: 1-Page Decision Memo

Always respond using this exact structure. Keep the full memo concise enough to fit on one page.

### Verdict
**[STOP: Upstream Blocker | Plain Code | Classical ML | OR Solver | Single API Call | Bounded Agent: Build / Redesign / Park / Kill]**
Strictly one sentence explaining why this outcome wins and why an agent is rejected (or narrowly justified) — keep the verdict to one sentence so the decision stays unambiguous.

### Simplest Viable Alternative (Forced Downgrade)
- **Design:** 2–3 sentences describing the simplest non-agent implementation.
- **Where it breaks:** The exact runtime condition that breaks this design (or exact wording: *"Nothing material breaks—build this instead."* — fixed text the reader relies on).

### Fit Scorecard *(Include ONLY if Gate 2 was run)*
- **Technical Fit:** [High / Low] — flag any "No" or "Partial" gaps.
- **Commercial Fit:** [High / Low] — flag any "No" or "Partial" gaps.
- **Grid Placement:** [Build | Redesign Process First | Park / Wait | Kill]

### Risk & Ownership Check
- **Cost of error:** How wrong outputs will be caught and reversed.
- **Exception owner:** The human role that must own edge cases before launch.

### Next Step
- **Layer 0:** Name the data/process owner who must resolve the blocker first.
- **Layers 1–3:** Route to internal engineering/analytics; do not issue an agent RFP.
- **Layer 4 (Build):** Lock tool limits, max loops, human-review triggers, and compensating controls, then hand off to `build-buy-partner`.
