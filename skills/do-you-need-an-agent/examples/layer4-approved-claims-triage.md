# Worked Example: Genuine High-Judgment Workflow Approved at Layer 4

**User Input:** "Commercial insurance claims triage for complex property losses (> $50k). Adjusters receive unstructured broker emails, photos, policy PDFs, and inspection reports. Depending on what they find, they check coverage endorsements, pull prior loss history, reconcile conflicting repair estimates, or escalate for fraud/legal review. ~400 cases/month; cycle time reduction is a board priority."

---

### Verdict
**Bounded Agent: Build**
Cases have many valid paths depending on mid-task findings across policies, endorsements, and conflicting evidence, and the volume/value clears commercial fit with layered controls.

### Simplest Viable Alternative (Forced Downgrade)
- **Design:** A single API call extracts claim details and summarizes the broker email, paired with a fixed script that pulls the primary policy PDF for the adjuster.
- **Where it breaks:** Breaks whenever an endorsement, sub-limit, or conflicting repair estimate requires pulling a secondary document, checking precedent, and revising the coverage hypothesis before drafting the triage memo.

### Fit Scorecard
- **Technical Fit:** High — strong orchestration, judgment, verifiable memo output, and definability. *(Partial on Steerability: confirm written triage SOP and escalation thresholds before build.)*
- **Commercial Fit:** High — measurable cycle-time value, sufficient volume (~400/mo), and high durability due to proprietary policy/claims history.
- **Grid Placement:** Build

### Risk & Ownership Check
- **Cost of error:** Incorrect coverage recommendation risks regulatory/bad-faith exposure; agent is strictly read-only and outputs a draft triage memo with citations—never a binding decision.
- **Exception owner:** Senior Claims Manager (owns mandatory maker-checker sign-off and fraud/legal escalations).

### Next Step
Lock non-negotiable guardrails (read-only tool access, max 6 reasoning loops, mandatory human-review flag on coverage denials or >$100k reserves, and maker-checker sign-off), then hand off to `build-buy-partner`.
