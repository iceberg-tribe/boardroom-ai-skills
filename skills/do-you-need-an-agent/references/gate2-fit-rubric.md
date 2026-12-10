# Gate 2: Technical & Commercial Fit Rubric

Load this file **only** after Gate 1 confirms Layer 4 (Bounded Agent) is justified. Score each criterion **Yes / Partial / No**.

## Technical Shape (Can an agent do this well?)
1. **Orchestration:** Does the work span multiple steps and systems, with reasoning needed between them?
2. **Judgment:** Does each case require interpreting context, ambiguity, or policy—rather than fixed rules?
3. **Steerability:** Is there a written SOP, policy, or template to steer the agent (or could one be written in days)?
4. **Verifiable output:** Is the output structured and checkable (e.g., report, filing, extraction, decision memo) with rationale?
5. **Definability:** In one sentence each, can you name the trigger, the inputs, and what "done" looks like?

## Commercial Shape (Should we build it?)
6. **Business value:** Is there a measurable outcome leadership cares about (cost, cycle time, capacity, revenue, risk)?
7. **Volume and frequency:** Are volume and frequency high enough to clear ROI once per-case inference and oversight costs are included?
8. **Error tolerance:** Can the workflow tolerate the agent's error mode, or are human review and controls clearly defined?
9. **Compensating controls:** Are controls layered (e.g., maker-checker, reconciliations, attestations) so one missed check does not ship an error?
10. **Durability:** Will this still be worth owning in 12 months, or will new model/platform capabilities make it unnecessary?

---

## 2×2 Fit Grid Placement
- **High Technical + High Commercial → Build Bounded Agent:** Lock guardrails and hand off to `build-buy-partner`.
- **High Technical + Low Commercial → Park / Wait:** Interesting demo, weak ROI or low durability.
- **Low Technical + High Commercial → Redesign Process First:** Write the SOP, add compensating controls, or split into simpler tools before building.
- **Low Technical + Low Commercial → Kill:** Do not fund.
