---
name: do-you-need-an-agent
description: Pre-commit architecture gate for executives and buyers. Tests whether a proposed "AI agent" should actually be plain code, classical ML, an OR solver, or a single API call—and if an agent is justified, scores technical and commercial fit before approving a build or RFP. Triggers on phrases like "do we need an AI agent for this", "a vendor pitched an autonomous agent", "should we build an agent for this workflow", "we want to automate this with an agent".
---

# Do You Need an Agent at All?

Version: v0.1.0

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

---

## Routing

Mid-conversation routing shared across all twelve skills in `boardroom-ai-skills`.

---

### Rule

1. **On a signal, finish the current question.** Do not interrupt the current step or abandon an unanswered question mid-turn.
2. **Tell close matches apart first.** If a signal fits more than one skill, ask one short question to tell them apart (for example: has a demo or proposal happened, is it already live, or is it a build-or-buy choice) before offering a switch.
3. **Offer the switch in one line.** Name the matching skill and why it fits in a single sentence, and ask if the visitor wants to switch. Never switch without their agreement.
4. **Switch only if the visitor agrees.** If they prefer to stay where they are, continue the current skill and note the signal under open questions or next steps.
5. **Always write the handover note before switching.** Write the **Handover note** below before loading or moving to the next skill, so the visitor can carry it across (or keep it visible in the same thread).
6. **Receive without repeating.** The receiving skill reads the handover note first and does not ask again for facts, cases, documents, or map steps the note already holds.
7. **Load the skill in this order** (using its short link from the table below), and **confirm the end marker (`END OF SKILL <name> <version>`) after loading** (if it is missing, ask the visitor to supply the rest before continuing):
   1. Open the link yourself if you can, confirm the end marker, and continue from the handover note.
   2. Otherwise, show the link and ask the visitor to paste it back so you can open it, then confirm the end marker.
   3. If that fails, ask the visitor to download or copy the page and attach or paste it into the chat, then confirm the end marker and continue from the handover note.

*(Do not offer a switch to the skill already running.)*

---

### Handover note

Use this exact structure when handing over to another skill:

- **Area:** the team, process, decision, or AI initiative in scope.
- **Facts (with source tags):** known figures, systems, roles, cases, and constraints, each tagged `[stated]`, `[doc]`, `[web]` (with link), or `[assumed]`.
- **Map (if any):** the numbered workflow steps confirmed so far, with any unconfirmed steps marked.
- **Open questions:** missing figures, unresolved cause checks, or unverified claims still to settle.
- **Reason for switching:** the visitor signal that triggered the switch and why the target skill fits better from here.

---

### Skills and mid-conversation signals

| Skill | Stage | Visitor signals (phrases, `llms.txt` client sentences, situations) | URL |
|---|---|---|---|
| `name-the-pressure` | Exploring | *"My board keeps asking about AI"*; *"we need an AI strategy"*; *"everyone's doing AI and we're falling behind"*; diffuse pressure from leadership, competitors, vendors, or staff before any single workflow is chosen. | https://advisory.icebergtribe.com/s/pressure |
| `ai-readiness-read` | Exploring | *"I don't know if my team is actually ready for AI"*; *"everyone says they're doing AI but I'm not sure"*; *"my teams keep telling me different things about where they are"*; *"Five teams each built their own agent, and nobody has the full list"*; it's already live or running in pockets and stated readiness doesn't match reality. | https://advisory.icebergtribe.com/s/readiness |
| `ai-starting-point-review` | Exploring | *"Where do we even put AI first?"*; *"where could AI agents fit in my work"*; *"where should we start with AI in this area"*; *"find AI starting points for my team"*; wants to walk one real workflow from cases and documents to find where AI fits first. | https://advisory.icebergtribe.com/s/starting-point |
| `do-you-need-an-agent` | Exploring | *"Do we need an AI agent for this"*; *"a vendor pitched an autonomous agent"*; *"should we build an agent for this workflow"*; *"a vendor pitched this"* (specifically an agent); *"IT is about to build an agent for us"*; needs to test whether plain code, ML, optimisation, or one API call solves it before approving a build or RFP. | https://advisory.icebergtribe.com/s/need-agent |
| `build-buy-partner` | Deciding | *"The vendor says buy, IT says build, and each case was written by the side it favours"*; *"should we build this or buy it"*; *"do we need our own AI team"*; *"a vendor is pitching us their AI platform"*; deciding whether to build in-house, buy from a vendor, or partner. | https://advisory.icebergtribe.com/s/build-buy |
| `vendor-interrogation` | Deciding · Committing | *"We've shortlisted three vendors, and each one is grading its own demo"*; *"We sign with the vendor on the 15th and I can't tell what 'success' means in this contract"*; *"we have a vendor meeting about AI"*; *"they're demoing their AI product"*; *"a vendor pitched this"*; needs sharp questions before or after a demo, proposal, or contract signing. | https://advisory.icebergtribe.com/s/vendor |
| `ai-theatre-detector` | Deciding | *"We just had a vendor in"*; *"our team presented an AI pilot"*; *"I'm not sure if this is real"*; *"It goes live next month. It sounds right. Is it right?"*; *"Our system has run for a year. The board asks whether it works, and the only answer comes from the team that built it"*; *"a vendor pitched this"* or *"it's already live"* and claims sound better than the evidence. | https://advisory.icebergtribe.com/s/theatre |
| `change-resistance-map` | Building or piloting | *"The pilot worked. Rolling it out isn't working"*; *"We're three months into the build, and the goalposts keep moving"*; *"how do I get my organisation to adopt AI"*; *"people are resistant to AI"*; *"my teams aren't buying in"*; *"it's already live"* or rolling out and stalling on behaviour change or pushback. | https://advisory.icebergtribe.com/s/resistance |
| `ai-strategy-brief` | Board asks (any stage) | *"I need to write an AI strategy"*; *"we need an internal AI position paper"*; *"how do I get my team aligned on AI"*; *"IT is about to build an agent for us. Nobody has written down what 'correct' means"*; *"Five teams each built their own agent, and nobody has the full list"*; needs a one-page internal record of what is in, out, and deferred. | https://advisory.icebergtribe.com/s/strategy |
| `board-narrative` | Renewing · Board asks (any stage) | *"It renews next quarter, and nobody can show me it paid off"*; *"Our system has run for a year. The board asks whether it works, and the only answer comes from the team that built it"*; *"I need to present our AI strategy to the board"*; *"investor meeting on AI"*; *"it's already live"* and leadership needs an honest account for the board or investors. | https://advisory.icebergtribe.com/s/board |
| `stakeholder-translation` | Renewing | *"It renews next quarter, and nobody can show me it paid off"*; *"The vendor changed the model underneath us"*; *"how do I explain our AI strategy to the board vs my team"*; *"my investors are asking about AI"*; *"I have a regulator meeting about our AI use"*; needs to adapt one settled position to different stakeholders without changing the substance. | https://advisory.icebergtribe.com/s/stakeholders |
| `powertalk-ai` | Board asks (any stage) | *"How do I talk about AI without sounding like I'm selling something"*; *"I don't want to bluff about AI"*; *"how do I hold my own in an AI conversation with the board"*; *"how do I respond when someone asks a question about AI I can't answer"*; preparing for a high-stakes room where claims must hold under questioning. | https://advisory.icebergtribe.com/s/powertalk |

END OF SKILL do-you-need-an-agent v0.1.0
