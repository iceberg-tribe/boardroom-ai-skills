---
name: board-narrative
description: Turn an executive's current AI posture into a coherent narrative for a board or investor audience. Use when an executive needs to present their organisation's AI position to a board, investors, or senior stakeholders — and wants to communicate honestly without overclaiming or underclaiming. Triggers on phrases like "I need to present our AI strategy to the board", "the board keeps asking about AI and I don't know what to say", "how do I explain where we are on AI", "I need to frame our AI position", "investor meeting on AI".
---

# Board Narrative

Version: v0.2.1

A board narrative on AI is not a strategy presentation. It is an account of where you are, how you got here, and what you're watching for — told with enough honesty to be credible and enough structure to be useful.

Most AI board narratives fail in one of two ways: they overclaim (presenting ambition as progress) or they underclaim (hedging so thoroughly that the board loses confidence in executive judgment). This skill helps you find the register between them.

---

## Step 1: Establish Ground Truth

Before any narrative, you need an honest internal read. Answer these questions for yourself — not for the board.

**What is actually happening?**

- What AI tools or systems are live in your organisation right now?
- What pilots are underway, and what have they produced?
- What have you stopped or de-prioritised, and why?

**What have you decided?**

- What have you explicitly decided to do on AI — and when?
- What have you explicitly decided not to do — at least for now?
- What are you deferring, and what would change the deferral?

**What don't you know?**

- What are the two or three things that would most change your AI position if you understood them better?
- Where are you operating on assumption rather than evidence?

Be precise here. Vague answers produce vague narratives. A board that asks a hard follow-up question and gets a vague answer loses more confidence than a board that hears "we don't have clear evidence on that yet."

---

## Step 2: Identify Your Narrative Posture

Based on your ground truth, identify which narrative posture fits your actual situation. Choose one — the narrative fails if it tries to be more than one.

### Posture A: Deliberate Progression

*For executives who are moving methodically, have completed early learning phases, and are now making staged bets.*

The story: We have learned what we needed to learn. We know what we're building toward and why. Here is our sequence and our rationale.

Works when: You have genuine completed pilots, a clear next phase, and a rationale you can defend.
Fails when: The "progression" is actually lateral movement dressed as forward progress.

### Posture B: Informed Caution

*For executives who have evaluated the landscape seriously and made a considered case for not moving faster.*

The story: We have looked hard at this. Here is what we found. Here is why our current pace is a decision, not a default. Here is what would change it.

Works when: You can show the work — that caution is the output of analysis, not the absence of it.
Fails when: Caution is actually avoidance, and the board can sense it.

### Posture C: Active Reorientation

*For executives who have concluded that their previous AI position was wrong and are actively changing course.*

The story: What we tried didn't produce what we expected. Here is what we learned. Here is what we're doing differently and why it's more likely to work.

Works when: You can describe what you learned from the failure with specificity.
Fails when: The reorientation is framed as someone else's fault, or the new direction is as vague as the old one.

### Posture D: Foundation Building

*For executives whose AI adoption is blocked by underlying data, talent, or technology debt — and who are addressing that debt first.*

The story: Sustainable AI adoption requires foundations we don't yet have. We are building them. Here is the connection between what we're doing now and what it enables.

Works when: The foundation work is real and the connection to AI capability is credible.
Fails when: Foundation building is a deferral dressed as a strategy.

---

## Step 3: Structure the Narrative

A board AI narrative has five components. Keep each one short.

### 1. The Situation (2-3 sentences)

Where is your industry and your organisation in the AI moment? Anchor to something specific — a market signal, a competitive development, a regulatory change — that your board will recognise. Do not open with hype and do not open with defensiveness.

### 2. What We've Done (3-5 sentences)

What you've actually done — deployments, pilots, decisions, learning investments. Specific over general. "We piloted X in Y function, which produced Z outcome" is better than "we've been exploring AI across multiple functions." If you've made decisions to stop or de-prioritise, say so. That signals judgment.

### 3. What We've Learned (2-4 sentences)

The most credible part of any AI narrative is what you've learned — because it signals that you're engaging with reality rather than performing readiness. Name one or two specific things that surprised you or changed your view.

### 4. What We're Doing Next (3-5 sentences)

Your near-term direction. Tied to a rationale. With rough timing. Not a roadmap — a direction with enough specificity that the board can hold you accountable to it.

### 5. What We're Watching (2-3 sentences)

The two or three signals that would change your position — that would cause you to accelerate, slow down, or change direction. This is the most sophisticated part of the narrative, and the most credible: it shows that your current position is not fixed dogma but a calibrated stance under uncertainty.

---

## Step 4: Pressure-Test the Narrative

Before presenting, stress-test against the three most common board AI questions.

**"Are we moving fast enough?"**
Your narrative should give you a grounded answer — not a reassurance. If you're moving deliberately, explain why the pace is a decision. If you're behind where you want to be, say so and explain what's slowing you down.

**"What are our competitors doing?"**
You should know, specifically. If you don't, say you're monitoring it and describe how. A board that knows you haven't looked is not reassured by confident-sounding assertions.

**"What's the risk of getting this wrong?"**
Name the actual risks — not generic AI risks, but the specific risks in your sector and your organisation. Overinvestment in the wrong capability. Underinvestment that creates talent attrition. Regulatory exposure. Vendor lock-in. The board that hears specific risks trusts the executive more than the board that hears "we're managing risk appropriately."

---

## Step 5: Draft the Narrative

Claude will now draft the narrative based on your ground truth and chosen posture.

Provide:

- Your answers from Step 1
- Your chosen posture from Step 2
- Any specific constraints: time available, board composition, what they've asked about before, any political sensitivities

The draft will be written to be spoken, not read. If you need a written version for a board pack, say so — the register shifts.

---

## Principles

**Credibility is the primary asset.** An AI narrative that overclaims and is later contradicted by events costs more than a cautious narrative that proves accurate. Board trust is built on calibration, not optimism.

**Specificity is the signal.** Boards have heard many AI presentations. The ones that stay with them are specific: a specific outcome, a specific learning, a specific signal they're watching. Generalities register as the absence of engagement.

**Uncertainty is not weakness.** "We don't yet know" is a credible answer if it's followed by "and here's how we're finding out." It is a weak answer if it's the end of the sentence.

**The narrative is not the strategy.** The board narrative communicates your position. The strategy is the work behind it. If the strategy is thin, the narrative will not hold under questioning. Build the strategy first; the narrative follows.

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

END OF SKILL board-narrative v0.2.1
