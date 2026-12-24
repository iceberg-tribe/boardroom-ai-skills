---
name: change-resistance-map
description: Map the resistance landscape before an AI initiative is announced or deployed. Use when an executive is planning an AI change programme and needs to understand where resistance will come from, what form it will take, and how to sequence the rollout to avoid the most predictable failure modes. Triggers on phrases like "how do I get my organisation to adopt AI", "people are resistant to AI", "my teams aren't buying in", "how do I manage the change", "I'm worried about pushback on our AI programme", "our AI pilot worked but we can't scale it".
---

# Change Resistance Map

Version: v0.2.1

Most AI initiatives that fail operationally do not fail because the technology doesn't work. They fail because the people who would need to change their behaviour to make the technology work do not change their behaviour — or change it in ways that weren't anticipated.

Resistance to AI change is not a culture problem to be managed. It is an information problem to be understood. Resistance carries signal: about what people believe is at stake, what they don't trust, what they've seen fail before, and what they stand to lose. A resistance map is an attempt to read that signal before the initiative launches, rather than after it stalls.

---

## Step 1: Define the Change

Before mapping resistance, be precise about what the change actually requires of people.

Answer:

- What specific behaviours need to change, in which roles?
- Who decides to change them — the individual, their manager, or the function head?
- What does a person need to give up to adopt the new way of working? (Time, autonomy, status, established expertise, relationships with others who depend on the old workflow)
- Who benefits from the change, and who bears the cost of the transition?

Most change programmes are described in terms of benefits. Resistance maps are built in terms of costs — specifically, whose costs, and how visible those costs are to the people bearing them.

---

## Step 2: Identify the Stakeholder Landscape

For the initiative you're mapping, identify the relevant stakeholders by role and relationship to the change.

**Adopters**: People who must change their own behaviour for the initiative to work. Sub-categories:

- *Direct adopters*: People whose daily work changes
- *Workflow-adjacent adopters*: People whose work changes because someone else's work changes
- *Supervisory adopters*: Managers who must coach, monitor, or evaluate the new workflow

**Gatekeepers**: People who can block or slow adoption without being directly in the workflow — IT, legal, compliance, procurement, HR.

**Observers**: People who are watching but not directly affected — peers in other functions, senior leaders outside the initiative scope, board members with an interest.

**Champions**: People who are genuinely motivated to make this work — often because the old way was causing them pain they couldn't previously articulate.

For each group, identify: what they know about the initiative, what they believe about AI generally, and what their relationship is with the function leading the change.

---

## Step 3: Map the Resistance Types

Resistance to AI initiatives takes predictable forms. For each stakeholder group, identify which form is most likely.

### Type 1: Threat Resistance

*Source*: People who believe the initiative threatens their job, their status, or their professional identity.

*How it presents*: Compliance without engagement. Raised in meetings as concern for "quality" or "risk." Sometimes expressed as advocacy for a slower pace. Occasionally expressed directly as job security concern — more often not.

*What it's actually about*: A belief that AI capability replaces rather than augments their expertise. Often strongest in roles where expertise is the primary source of professional identity: lawyers, analysts, specialists, senior contributors who have built their standing on knowing things.

*What doesn't work*: Generic reassurance ("AI will free you up for higher-value work"). It's not believed, and it's often not true in the short term.

*What does work*: Involving threatened experts in defining what "good output" looks like — making them the quality authority over AI output rather than the person being replaced by it. Specificity about what the role becomes, not just what it stops being.

### Type 2: Trust Resistance

*Source*: People who don't believe the AI system will work reliably enough to stake their reputation on.

*How it presents*: Extensive testing requests. Requests for human override capability. Concerns raised about specific failure modes. "We tried something like this before."

*What it's actually about*: A reasonable prior, often formed from watching previous technology initiatives fail to deliver on promises. Trust resistance is not irrational — it is frequently the most accurate read in the room.

*What doesn't work*: Vendor testimonials and benchmark figures. These are the same instruments that convinced leadership, and trust-resistant stakeholders have already discounted them.

*What does work*: Evidence from your own environment. A small, visible pilot where they can see the failure modes and the recovery process. Transparent acknowledgement of what the system gets wrong, not just what it gets right.

### Type 3: Workload Resistance

*Source*: People who accept the initiative in principle but are already at capacity and cannot absorb the transition cost.

*How it presents*: "We support this, but the timing isn't right." Extended timelines for pilot participation. High-quality engagement followed by implementation slowdown.

*What it's actually about*: The transition genuinely costs time — learning the system, adjusting workflows, fixing mistakes the AI makes, managing parallel processes. For people already at capacity, this cost is real and the promised efficiency gain is future-tense.

*What doesn't work*: Framing the initiative as "not much extra work." People in this category have been through enough transitions to know the optimistic timeline is wrong.

*What does work*: Temporary capacity relief during the transition period. Clear milestones where the old way is formally decommissioned — which removes the parallel-process burden. Honest acknowledgement that the first 60 days will be harder before they get easier.

### Type 4: Governance Resistance

*Source*: Functions whose role is to manage risk — legal, compliance, IT security, data governance — who are being asked to approve a capability they don't have a framework for.

*How it presents*: Extended review periods. Requests for documentation that doesn't exist yet. Escalation to leadership. A general posture of "not until we understand this better."

*What it's actually about*: A genuine gap between the risk frameworks these functions operate within and the risk profile of AI systems. This is not obstructionism — it is people doing their jobs in a domain that has moved faster than the frameworks.

*What doesn't work*: Pressure and escalation. It entrenches the resistance and, if the initiative later produces a risk event, it will have been the fault of the people who pushed.

*What does work*: Bringing governance functions in early — not to approve, but to help define the guardrails. People who help design the framework own it. People who are handed a framework to approve are in an adversarial position by default.

### Type 5: Coordination Resistance

*Source*: People whose workflow is upstream or downstream of the change, who weren't consulted and whose process assumptions are now wrong.

*How it presents*: Discovered late, usually after launch. Expressed as "nobody told us this was changing." Often creates the most damaging delays because it surfaces at the point of integration.

*What it's actually about*: An incomplete stakeholder map in the design phase. Coordination resistance is almost always a planning failure, not a people failure.

*What does work*: Explicit cross-functional process mapping before design is finalised. A "who else is affected" question asked at every stage gate.

---

## Step 4: Identify the Sequence Risk

Based on the resistance map, identify the sequencing risks — the order-of-operations failures that would most reliably cause the initiative to stall.

Common sequencing failures:

- **Announcing before the governance path is clear**: Announcement creates momentum; governance delay creates visible stalling; credibility of the initiative degrades.
- **Piloting with enthusiasts, scaling to skeptics**: The pilot succeeds because the people in it wanted it to. The scale-up fails because the next cohort has none of the same motivation.
- **Solving the technology before the workflow**: The AI system is ready before anyone has redesigned the workflow it's supposed to fit into. Integration takes longer than the build.
- **Skipping the middle layer**: Senior leadership sponsors the initiative; frontline workers are asked to adopt it; middle managers — who actually control how work gets done — were never engaged.

---

## Step 5: Produce the Map

Produce a structured resistance map:

**The change summary** (one paragraph): What is actually changing, for whom, and what it costs them in transition.

**The resistance landscape** (by stakeholder group): Which type of resistance is likely, what form it will take, and the specific individuals or roles where it will concentrate.

**The sequence risk**: The two or three ordering failures that would most reliably stall this initiative.

**The engagement sequence**: Who needs to be brought in before announcement, who needs a specific communication, who needs governance involvement, who needs to be made a quality authority rather than an adopter.

**The early warning signals**: How will you know resistance is materialising before it becomes a stall? What are the first visible signs — in meeting dynamics, in pilot participation rates, in escalation patterns — that the map is being confirmed?

---

## Principles

**Resistance carries signal.** Before trying to overcome it, try to understand it. The most resistant people in an initiative are often the ones with the most accurate read of the risks.

**The middle layer is the initiative.** Senior sponsorship and frontline adoption are necessary but not sufficient. The managers in between — who set priorities, model behaviour, and make daily resourcing decisions — are where most initiatives live or die. Map them specifically.

**Trust is earned in the pilot, not the presentation.** No amount of communication will build the trust that a well-run, transparent pilot builds. Design the pilot to generate trust, not just to demonstrate capability.

**Resistance that isn't mapped doesn't disappear.** It surfaces later, at higher cost, in a form that's harder to address. The purpose of the map is not to eliminate resistance — it is to encounter it on your schedule rather than the initiative's.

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

END OF SKILL change-resistance-map v0.2.1
