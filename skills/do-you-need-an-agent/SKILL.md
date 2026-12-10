---
name: do-you-need-an-agent
description: Pre-commit architecture gate for executives and buyers. Tests whether a proposed "AI agent" should actually be plain code, classical ML, an OR solver, or a single API call—and if an agent is justified, scores technical and commercial fit before approving a build or RFP. Triggers on phrases like "do we need an AI agent for this", "a vendor pitched an autonomous agent", "should we build an agent for this workflow", "we want to automate this with an agent".
---

# Do You Need an Agent at All?

## Scope & Boundaries
- **In Scope:** Identifying the simplest viable system class; stress-testing vendor "agent" pitches; evaluating technical/commercial fit for a bounded agent; flagging upstream operational blockers.
- **Out of Scope:** Corporate AI strategy (`../ai-strategy-brief/SKILL.md`); vendor shortlisting or contract redlines (`../build-buy-partner/SKILL.md`); prompt engineering or model selection.
- **Guardrails:** Never recommend specific software vendors, consulting firms, or AI platforms. Treat autonomy as a cost, not a feature—default to the simplest deterministic or statistical tool that solves the problem. Write for buyers and leaders, not ML researchers.

## Progressive Disclosure Rules
- Read `references/glossary.md` if you need to challenge vendor buzzwords or anchor definitions.
- **Do NOT read `references/gate2-fit-rubric.md` until Gate 1 is complete and Layer 4 (Bounded Agent) is genuinely justified.**
- Read `references/output-template.md` immediately before writing the final decision memo.
- Consult `examples/layer3-downgrade-ap-invoice.md` or `examples/layer4-approved-claims-triage.md` only if you need calibration on tone or downgrade rigor.

---

## Step 1: Extract Inputs & Questioning Protocol
Accept any raw input (a 2-line idea, vendor slide, RFP excerpt, or Slack thread).

1. **Extract first** across four required facts:
   - **Definability:** Trigger, input, and what "done" looks like (one sentence each).
   - **Path Variance:** Same steps in the same order every time, or many valid paths depending on mid-task findings?
   - **Volume & Value:** Measurable business metric (cost, cycle time, capacity, revenue, risk) and run frequency.
   - **Cost of Error:** Impact if the output is wrong, late, or unexplainable.
2. **Ask once (max 3–4 questions):** Batch any missing facts into a single concise turn. Never run a multi-turn interview.
3. **Challenge buzzwords:** If the user claims "complex reasoning" or "judgment," ask for *one concrete example* of two cases that take different paths.
4. **Escape hatch:** If volume or error cost is unknown, state explicit assumptions and proceed.

---

## Step 2: Gate 1 — The Elimination Ladder (Run in Order)
Test each layer sequentially. **Stop at the first layer that solves 80%+ of the workload.**

- **Layer 0 — Upstream Ownership Blocker:** Is the real bottleneck broken master data, conflicting team definitions, or nobody owning exceptions? → **STOP.** Fix ownership first.
- **Layer 1 — Plain Code:** Can a senior analyst write the exact branching rules in a day? → **Use Plain Code.**
- **Layer 2 — Classical ML / OR Solver:** Is the core task numeric prediction (risk, fraud, churn, demand) or constrained optimization (routing, pricing, rostering)? → **Use Classical ML or an OR Solver.**
- **Layer 3 — Single API Call:** One input in, structured JSON/summary/classification out, with no need to loop back and revise the approach? → **Use a Single API Call.**
- **Layer 4 — Bounded Agent:** Proceed to Step 3 **only** if the task genuinely has many valid paths to the answer, must inspect intermediate tool results, and must revise its approach at runtime.

---

## Step 3: Gate 2 — Technical & Commercial Fit (Layer 4 Only)
If—and only if—Layer 4 is justified:
1. Load `references/gate2-fit-rubric.md` and score all 10 criteria.
2. Place the use case on the 2×2 Technical/Commercial Fit Grid.
3. Run the **Forced Downgrade Test**: sketch the simplest non-agent version (usually Layer 1 + Layer 3) and name the exact runtime condition where it breaks. If nothing material breaks, downgrade the verdict.

---

## Step 4: Deliver the Decision Memo
Load `references/output-template.md` and output the 1-page Decision Memo strictly following its structure.
