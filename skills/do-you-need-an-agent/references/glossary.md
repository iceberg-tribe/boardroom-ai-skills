# Canonical Glossary

Use these exact definitions. Do not let vendor marketing override them.

- **Upstream Ownership Blocker:** Broken master data, conflicting definitions across teams, or an unassigned exception process. No software class fixes this.
- **Plain Code (Deterministic):** Fixed rules and branching logic that execute the exact same steps in the same order every time.
- **Classical ML (Prediction):** Statistical or tabular models trained on labeled historical data to output a calibrated score (risk, fraud, churn, demand).
- **OR Solver (Optimization):** Mathematical optimization engines that find the best feasible allocation (routing, pricing, rostering, inventory) under hard constraints.
- **Single API Call (Fixed Pipeline):** One input (document, ticket, transcript) passed to an LLM for structured extraction, classification, or summarization, with no runtime looping.
- **Bounded Agent (High Judgment):** A system with many valid paths to an answer that inspects intermediate tool results, revises its approach at runtime, flags edge cases for human review, and outputs an answer with rationale—within strict tool, step, and budget caps.
- **Compensating Controls:** Layered safeguards (e.g., maker-checker review, reconciliations, attestations) so a single missed check does not ship an error to production.
- **Durability:** Likelihood that a custom build will still be worth maintaining in 12 months rather than being commoditized by native platform or foundation-model updates.
