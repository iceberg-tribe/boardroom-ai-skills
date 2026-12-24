---
name: ai-strategy-brief
description: Produce a one-page internal brief that captures an executive's actual AI position — what they're doing, what they've decided not to do, and what they're deferring and why. Use when an executive needs to crystallise their AI thinking into a document that can align their leadership team, inform budget decisions, or serve as a reference point for future decisions. Triggers on phrases like "I need to write an AI strategy", "we need an internal AI position paper", "how do I get my team aligned on AI", "I need to document our AI direction", "what should our AI strategy actually say".
---

# AI Strategy Brief

Version: v0.2.1

An AI strategy brief is not a roadmap. It is not a vision document. It is not a list of initiatives.

It is a one-page record of three things: what you are doing, what you have decided not to do, and what you are deferring — and the reasoning behind each. The discipline of writing it is the strategy. If you cannot fill in all three columns with specific entries, you do not yet have a strategy — you have a posture.

The brief is an internal document. Its audience is your direct leadership team. Its function is alignment: after reading it, your team should be able to make AI decisions in your absence that you would have made yourself.

---

## Step 1: The Three-Column Inventory

Before any drafting, complete this inventory. Be specific. If an entry is vague, push it to "deferring" until you have enough clarity to place it.

### Column 1: Doing

AI initiatives, deployments, or investments that are active — with budget, ownership, and a definition of what success looks like.

For each entry, capture:

- What it is (one sentence, operational not aspirational)
- Who owns it (a name, not a function)
- What success looks like at 6 and 12 months
- The primary risk if it doesn't work

*Test*: Could a new member of your leadership team read this and make a meaningful resourcing decision based on it? If not, it's not specific enough.

### Column 2: Not Doing

AI capabilities, initiatives, or approaches that you have evaluated and explicitly decided against — for now.

This column is the most important and most often omitted. Every "not doing" entry is a decision you've made and a future question you've answered in advance. It frees your team from relitigating closed questions every time a vendor calls or a trend piece circulates.

For each entry, capture:

- What it is
- Why you decided against it (specific reasoning, not generic caution)
- What would change the decision

*Test*: Is this a genuine decision, or just something you haven't got around to? If the answer is the latter, it belongs in Column 3.

### Column 3: Deferring

AI capabilities or decisions that are not ruled out but are not active — because you lack the data, the conditions, or the organisational readiness to commit.

For each entry, capture:

- What it is
- What is blocking a decision (specific, not "it's complex")
- What signal or condition would move it to Column 1 or Column 2
- The expected timing for the next review

*Test*: Every item in this column should have a trigger — something that would move it. If it has no trigger, it is either a decision you haven't made (Column 2 with more work) or a genuine deferral you can date.

---

## Step 2: The Rationale Layer

Once the inventory is complete, add one paragraph of rationale that ties the three columns together into a coherent position.

This paragraph answers: *Why is this the right AI stance for our organisation at this moment?*

It should reference:

- The specific characteristics of your organisation that shape your AI position (data maturity, talent availability, regulatory context, competitive environment, capital constraints)
- The core bet you're making — what you believe about how AI will or won't create value in your sector over the next 2-3 years
- The primary risk you are managing against

If you cannot write this paragraph in 100 words or fewer, the strategy is not yet coherent. The paragraph is not a summary of the columns — it is the reasoning that makes the columns make sense together.

---

## Step 3: The Decision Framework

Add a short decision framework: three to five questions that a member of your leadership team should ask before committing to any new AI initiative.

These questions are not bureaucratic gates. They are heuristics that reflect your actual reasoning — the questions you would ask if you were in the room.

Examples (adapt to your actual reasoning):

- Does this initiative require data we already have, or data we would need to create?
- Is there a named owner outside the technology function who will be accountable for outcomes?
- What is the adoption surface — how many people need to change their behaviour, and have we planned for that?
- Does this create vendor dependency in a capability we consider strategic?
- What is the exit path if this doesn't work at six months?

The right questions are the ones that would have caught your past mistakes, and that reflect the specific failure modes you've seen in your industry.

---

## Step 4: Format and Distribution

**Format**: One page. Deliberately. If it runs to two pages, the thinking is not yet clear enough. Cut until it fits.

**Sections**:

1. Our AI Position (the rationale paragraph — 100 words max)
2. Active Investments (Column 1 — each entry 2-3 lines)
3. Explicit Decisions Against (Column 2 — each entry 2-3 lines)
4. Deferred Decisions (Column 3 — each entry 2-3 lines)
5. Our Decision Framework (the questions — bullets)

**Distribution**: Direct leadership team only, in the first instance. This document will surface disagreements. It is better to surface them with your direct team before the document circulates more widely.

**Cadence**: Revisit quarterly. The brief is not a planning document — it does not need to survive a full year. It needs to be accurate for the next 90 days.

---

## Step 5: Draft

Claude will draft the brief from your inventory and rationale.

Provide:

- Your completed three-column inventory (can be rough — Claude will sharpen it)
- The rationale paragraph, or the raw reasoning behind your current position
- Any specific constraints: organisational sensitivities, language your team responds to, past decisions you need to acknowledge

The draft will be written to be read by your leadership team, not by a board. The register is direct and operational.

---

## Principles

**The brief is the forcing function.** Most AI strategy conversations are circular because nothing is written down. Writing the brief forces precision. The moment you try to write "not doing" entries and find them empty, you know you have not made the decisions you thought you had.

**"Not doing" is strategy.** The executive who can say "we evaluated X and decided against it for these reasons" is demonstrating more strategic clarity than the executive who says "we're exploring X." Explicit decisions against preserve optionality in a way that drift does not.

**Alignment is the output.** The brief is not for external audiences. It exists so that your direct team can make decisions in your absence that you would have made yourself. If the brief is too vague for that, it has not done its job.

**The strategy follows the brief, not the other way around.** Many executives try to write a strategy and then summarise it into a brief. The better approach is the reverse: write the brief first, to force clarity, and let the more detailed strategy follow from the clarity the brief produces.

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

END OF SKILL ai-strategy-brief v0.2.1
