---
name: name-the-pressure
description: Help an executive surface the exact form their AI adoption pressure is taking, before they are required to respond to it publicly. Use when an executive is feeling pressure to "do something on AI" but hasn't named what kind of pressure it is, where it's coming from, or what it actually requires of them. Triggers on phrases like "my board keeps asking about AI", "we need an AI strategy", "I don't know where to start", "everyone's doing AI", "I'm worried we're falling behind".
---

# Name the Pressure

Version: v0.2.1

Before you can decide what to do about AI adoption pressure, you need to know what kind of pressure you're actually facing. Most executives are responding to several distinct pressures simultaneously — as if they were one thing. They are not. Each has a different source, a different urgency, and a different appropriate response.

This skill helps you name each pressure precisely, so you can respond to the right thing.

---

## Step 1: Inventory the Pressure

Ask the executive to describe, without filtering, what they're hearing about AI — from whom, in what contexts, and with what stated or implied urgency.

Prompts to draw this out:
- What has your board said or asked about AI in the last two board cycles?
- What are you hearing from your direct reports about AI?
- What are competitors, peers, or industry bodies saying that you're aware of?
- What have your existing technology vendors told you about their AI direction?
- What are your high-performers saying — are any of them making noise about wanting AI tools?

Capture the inventory without categorising yet. The full picture first.

---

## Step 2: Categorise Each Pressure

For each item in the inventory, identify which type of pressure it represents. A single situation may contain multiple types.

### Type 1: Board Mandate
*What it sounds like*: "We need an AI strategy." "Are we doing enough?" "What's our position on generative AI?"
*What it actually requires*: A coherent narrative, not necessarily a new initiative. Boards asking about AI usually want evidence of thoughtful engagement, not proof of deployment.
*The risk of misreading it*: Executives who interpret board interest as a deployment mandate initiate projects before they have a rationale. This creates Pilot Trap risk.

### Type 2: Competitive Signal
*What it sounds like*: "[Competitor] just announced an AI partnership." "The industry is moving." "We'll be left behind."
*What it actually requires*: Signal analysis, not response. Most competitive AI announcements are themselves AI theatre — press releases ahead of operational reality. The question is whether the signal reflects genuine capability or performed readiness.
*The risk of misreading it*: Reactive deployment to match a competitor's announcement that doesn't reflect their actual operations.

### Type 3: Internal Fracture
*What it sounds like*: "Our tech team wants to build AI tools." "Some teams are already using ChatGPT." "There's a divide between those who think we should move fast and those who think we should be careful."
*What it actually requires*: Governance clarity. The pressure here is not about AI adoption; it is about internal alignment on who decides what, within what guardrails.
*The risk of misreading it*: Treating a governance problem as a strategy problem — publishing an AI strategy when what you need is a decision framework.

### Type 4: Vendor Migration
*What it sounds like*: "Our [ERP / CRM / analytics vendor] is pivoting everything to AI." "They're deprecating the old interface." "We're being pushed to their AI-first product."
*What it actually requires*: Vendor assessment, not AI strategy. This is a procurement and dependency risk question, not a capability question.
*The risk of misreading it*: Framing a vendor migration decision as an AI strategy decision — and over-investing strategically in what is actually a contract negotiation.

### Type 5: Talent Signal
*What it sounds like*: "Our best people are asking about AI tools." "We're losing candidates to companies that have better AI capabilities." "People are frustrated that we're not moving faster."
*What it actually requires*: A specific, credible answer to "what are we doing and when will it matter to you?" Talent pressure is about agency and relevance, not strategy.
*The risk of misreading it*: Publishing a strategy that doesn't translate into tool access for the people asking.

### Type 6: Regulatory or Compliance Pressure
*What it sounds like*: "We need to be ready for the EU AI Act." "Our regulator has asked about our AI governance." "Clients are asking about our AI risk controls."
*What it actually requires*: Governance and documentation, not capability development. This is a legal and compliance framing question.
*The risk of misreading it*: Conflating compliance readiness with AI strategy — over-investing in governance for AI you don't have, or under-investing in governance for AI you do.

---

## Step 3: Map the Pressure Landscape

Once each pressure is categorised, produce a map:

**High urgency / High stakes**: Which pressures have a near-term consequence if not addressed?
**High urgency / Lower stakes**: Which pressures feel urgent but are actually manageable with a clear response?
**Lower urgency / High stakes**: Which pressures are slow-building but will matter significantly in 12-24 months?
**Background noise**: Which pressures are real but don't require action — they require monitoring?

---

## Step 4: Identify the Real Ask

For each high-urgency pressure, surface the actual ask — what would a satisfactory response look like?

Often the real ask is smaller than it appears:
- A board mandate often requires a *narrative*, not a *strategy*
- A competitive signal often requires *analysis*, not *response*
- A talent signal often requires *one visible tool*, not an *AI programme*

The discipline here is resisting the pressure to respond at the wrong level. Treating every AI pressure as a strategy problem leads to over-investment in strategy and under-investment in the specific things that would actually satisfy the actual ask.

---

## Output

Produce a one-page pressure map:

1. **Inventory**: What you're hearing, from whom
2. **Categorisation**: Type for each item
3. **Priority map**: Urgency / stakes grid
4. **Real asks**: What each high-priority pressure actually requires
5. **Recommended sequence**: Which to address first, in what order, with what type of response

---

## Principle

*Most AI adoption pressure is not pressure to deploy AI. It is pressure to demonstrate that you understand the moment. Those are different problems with different solutions.*

Name the pressure precisely. Then respond to the thing you named.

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

END OF SKILL name-the-pressure v0.2.1
