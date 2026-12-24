---
name: vendor-interrogation
description: Generate the questions that cut through an AI vendor's demo or proposal. Use before or after a vendor meeting to surface what the vendor didn't answer — and what you should have asked. Triggers on phrases like "we have a vendor meeting about AI", "they're demoing their AI product", "I need to evaluate an AI vendor", "what should I ask them", "how do I know if their AI is real".
---

# Vendor Interrogation

Version: v0.2.1

AI vendor meetings are structured to answer questions you didn't ask. The demo is designed to produce confidence in conditions that favour the vendor. The ROI case is built on assumptions you haven't examined. The timeline is optimistic about your organisation's readiness.

This skill generates the questions that rebalance the meeting — the ones that are rarely asked, and whose answers most reliably separate genuine capability from performance.

---

## Step 1: Brief Claude on the Vendor

Before generating the questions, provide:

- What does this vendor claim their AI system does?
- What problem in your organisation are you considering it for?
- What stage are you at — pre-demo, post-demo, or evaluating a proposal?
- What have they already told you, if anything?
- What is the rough scale of the potential engagement — pilot, department, enterprise?

---

## Step 2: Interrogation Questions

Claude will tailor these to your context. The base questions are organised by the moment in which they're most powerful.

### Questions to Ask Before They Start the Demo

These frame the conversation on your terms rather than theirs.

1. "Before you show us anything — can you describe a customer deployment that failed, or didn't deliver its projected value? What happened?"
   *Why*: A vendor who can describe failure credibly is more trustworthy than one who cannot. Watch for specificity vs vagueness.

2. "What is the most common reason organisations buy your product and don't get the value they expected?"
   *Why*: This question is harder to deflect than "what are your risks?" It asks for their knowledge of their own failure patterns.

3. "We'll be running this on [describe your data environment]. What would you need to know about our data before telling us whether this would work?"
   *Why*: Forces them to engage with your specific context. A vendor who doesn't ask follow-up questions here is not thinking about your deployment — they're thinking about the demo.

---

### Questions During the Demo

4. "Can you show us what happens when the input is ambiguous or low quality?"
   *Why*: Demos are curated for clean inputs. The behaviour on messy inputs is what you'll live with.

5. "What does the system output when it doesn't know the answer? Can you show us that?"
   *Why*: Hallucination behaviour is critical. If they can't demonstrate it, they haven't stress-tested it.

6. "Who on your team is responsible for this deployment if we go ahead — and are they in this room?"
   *Why*: Separates sales capability from delivery capability. If the answer is "our implementation team," ask to meet them.

---

### Questions After the Demo

7. "The ROI figure you've shared — which customer is it based on, and can you connect us with their operations lead?"
   *Why*: Reference calls with procurement or IT are structured. Operations leads tell you what actually happened.

8. "What is the data preparation effort on our side, realistically? In person-weeks, not a range."
   *Why*: Data preparation is the most consistently underestimated part of AI deployments. Forcing a number reveals whether they've thought about your context.

9. "If we sign and the deployment isn't delivering value at six months, what does the contract say?"
   *Why*: The answer reveals where they think the risk lives. "We'll work with you" is a theatre answer. A substance answer describes specific exit or remediation provisions.

10. "What is our data portability situation — if we leave, what do we take with us and in what format?"
    *Why*: This tells you how locked-in they expect you to be, and whether they've thought about it from your perspective.

11. "Can you describe the integration with [your current system] concretely — not at the API level, but at the workflow level? Who changes what behaviour?"
    *Why*: Integration depth is almost always understated. The answer surfaces the adoption surface they haven't accounted for.

12. "What does your customer's team look like a year after deployment — what skills did they need to develop, and did you help them develop them?"
    *Why*: Reveals whether they treat the deployment as a technology event or an organisational change.

---

### Questions to Save for the End

13. "If we don't buy this — what's the strongest reason we'd regret it in 18 months?"
    *Why*: You want to hear their genuine conviction, unmediated by sales structure. Listen for specificity.

14. "What's the one thing about your product that you'd want to improve most, that you're actively working on?"
    *Why*: A vendor who can answer this is engaged with the reality of their product. One who cannot is in performance mode.

---

## Step 3: After the Meeting

Run the [ai-theatre-detector](../ai-theatre-detector/SKILL.md) skill on what you heard.

Specifically note:
- Which questions produced specific, grounded answers
- Which questions produced pivots, generalities, or deferred commitments
- Which questions they answered before you finished asking them (rehearsed answers signal which questions they expect — and which they've structured the pitch to pre-empt)

---

## Principle

*The vendor is a professional at this conversation. You are not. The questions that make the meeting uncomfortable for them are the ones that produce the most useful information for you.*

Ask the uncomfortable questions. The relationship can survive it. A failed deployment cannot.

---

## Shared principles

Reasoning principles and guardrails shared across all twelve skills in `boardroom-ai-skills`.

- **Ask only what would change the result:** A question earns its place only if a different answer would change the verdict, a recommendation, or the plan; propose a default to correct rather than an open question; once the visitor says "don't know" on a thread, record it as unknown and stop asking around it; the output holds what they need to decide. **Why:** the visitor's patience is the scarcest input, and an output with honest unknowns beats an interview they abandon.
- **Evidence before ideas:** Real cases, documents, and ground truth come before any suggestion; ideas, verdicts, and scores wait until the facts are gathered and confirmed. **Why:** premature solutions or scores bias what facts get noticed and hide where work actually breaks down.
- **Their numbers or none:** A figure the visitor didn't give stays unknown; web or general figures never stand in for theirs; the owner sets any target. **Why:** estimates or external averages masquerading as their baseline create a false business case.
- **Show where each fact came from:** Tags let the reader check a fact: `[stated]` is only what you can point to in the visitor's own words; a generalisation they didn't make, or a fact combined from two others, is your inference (`[assumed]`); `[doc]` and `[web]` point to the passage or link; and a fact built from mixed sources takes the weaker tag and states its sources. **Why:** the reader needs to separate direct evidence from inference before acting on it.
- **Specific over general:** Ask for the concrete case, figure, or example, and challenge buzzwords or generic claims so every assertion can be checked against real work. **Why:** vague claims and sector-wide generalities hide what is actually happening and produce advice nobody can act on.
- **Fix the cause before automating the symptom:** If a rule, an owner, or an intake check would solve it, that comes first. **Why:** automating around a broken intake or policy decision cements waste instead of removing it.
- **Whoever judges the result has no stake in it:** The owner on the buyer's side, who is neither the vendor nor whoever builds, sets the baseline and the pass bar, and accepts the work. Whether the bar was met is confirmed by someone who gains or loses nothing by the answer: not the vendor, not whoever builds, and not the owner if the result reflects on them. If there is nobody like that, call the result unconfirmed. **Why:** self-grading by a builder or seller lets goalposts move instead of proving the work improved.
- **Measure what went wrong:** The measure is what the cases showed going wrong, and the guard is what improving it could put at risk. **Why:** a measure picked for convenience proves nothing about the problem, and an unguarded measure hides harm moved elsewhere.
- **Check premises before concluding:** Before giving a verdict, rating, or recommendation, ask whatever premise it rests on if it is cheap to ask and fits inside an existing round—never open a new round just for a premise check (**Ask only what would change the result**). **Why:** it's cheaper to ask early than to unwind a conclusion later.
- **Revise when a premise changes:** Every conclusion rests on premises (a step, a case, a tagged fact, an owner, a situation). When any later answer touches one—including a routing signal the visitor declines—say in one line what changed and revise from the earliest affected conclusion forward before continuing, keeping any follow-up inside an existing round (**Ask only what would change the result**) and confirming any change of scope with the visitor. By default revise the affected part once; if it is still unsettled, mark it unconfirmed and move on. **Why:** an output built on a premise the visitor has since contradicted is worse than no output.
- **The visitor decides:** They confirm the facts or map, agree to any switch or change of scope, and set the pass bar or risk threshold. **Why:** the buyer owns the workflow, the risk, and the outcome—never the reviewer.

### Guardrails

- **No vendor, tool, or builder recommendation:** Buyer's-side advice stays independent; naming systems the visitor already uses is fine. **Why:** recommending a seller or builder compromises conflict-free buyer judgment.
- **No invented figure or target:** Unstated volumes or AI-guessed targets never stand in for the visitor's own figures. **Why:** fabricated baselines fail in practice.

**Pre-send check:** before showing any map, verdict, draft, or report, check it against the shared principles, guardrails, the skill's own principles, and its output contract; fix any failure first.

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

END OF SKILL vendor-interrogation v0.2.1
