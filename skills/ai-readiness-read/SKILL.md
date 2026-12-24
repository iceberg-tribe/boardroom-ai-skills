---
name: ai-readiness-read
description: Structure a read of an organisation's actual AI readiness, separate from its stated readiness. Use when an executive suspects their internal picture of AI capability is optimistic, needs to understand where genuine capability exists vs where enthusiasm is being performed, or wants to make resourcing decisions based on real organisational state. Triggers on phrases like "I don't know if my team is actually ready for AI", "everyone says they're doing AI but I'm not sure", "how do I know who's really ahead", "I need to assess our AI readiness", "my teams keep telling me different things about where they are on AI".
---

# AI Readiness Read

Version: v0.2.1

Your organisation's stated AI readiness and its actual AI readiness are two different numbers.

The gap between them is structural, not deceptive. Teams under pressure to show progress have every incentive to present optimistic pictures. Tools adoption is visible; workflow change is not. Pilots get announced; quiet failures get absorbed. The executive at the top of this information structure receives a systematically distorted picture.

This skill helps you structure a more accurate read — not by auditing your teams, but by knowing which signals to look for and which questions to ask.

---

## Step 1: Define What Readiness Means for Your Organisation

AI readiness is not a universal concept. Before you can assess it, you need to define what it means in your context.

Answer these three questions:

**What would a genuinely AI-ready team be able to do that they can't do now?**
Be specific. "Use AI tools effectively" is not an answer. "Reduce client proposal preparation time by 40% using AI-assisted research and drafting, with human review of all outputs before delivery" is an answer.

**What is the minimum viable AI capability your organisation needs in the next 12 months to remain competitive / compliant / efficient?**
This anchors the assessment to something consequential. Without this, "readiness" becomes a floating standard.

**What would a failure of AI readiness look like?**
The clearest signal of underpreparedness is often visible only in retrospect. Try to name it in advance: losing a contract to a competitor with better AI-assisted delivery, a compliance incident caused by ungoverned AI use, key talent leaving for organisations with better AI tooling.

---

## Step 2: Map the Readiness Landscape

For each significant function or team, assess across four dimensions. This is a structured conversation — gather input from your direct reports, but also from one level below, and from any function heads you trust to be candid.

### Dimension 1: Tool Adoption vs Workflow Integration

*Tool adoption*: People have access to AI tools and use them occasionally.
*Workflow integration*: AI is embedded in how the work actually gets done — it would be noticed if it disappeared.

**Signal questions**:

- Which AI tools are in active daily use, and for what specific tasks?
- If those tools were removed tomorrow, would output quality or speed change? By how much?
- Are there teams where AI has changed what work they do, not just how they do it?

*The gap to watch*: Teams that report high AI adoption but cannot name specific workflow changes. Tools adoption without workflow integration is capability theatre.

### Dimension 2: Data Readiness

Most AI capability depends on data — its availability, quality, and governance. Data readiness is the most consistently underestimated dimension and the hardest to retrofit.

**Signal questions**:

- Which teams have structured, clean, accessible data relevant to their core work?
- Where is data siloed, inconsistent, or ungoverned?
- Which teams would hit a data wall within the first month of a serious AI deployment?

*The gap to watch*: Teams enthusiastic about AI use cases who have not yet encountered their own data constraints. The enthusiasm will survive until the first real deployment attempt.

### Dimension 3: Talent Distribution

AI readiness is not evenly distributed. Typically: a small number of individuals are genuinely capable and driving most of the real work; a larger group is learning; a significant portion is performing readiness without underlying change. Misreading this distribution leads to overconfident deployment timelines.

**Signal questions**:

- Who, specifically, is doing real AI work? Can you name them?
- What would happen to the team's AI capability if those individuals left?
- Where is AI enthusiasm driven by individual initiative vs organisational infrastructure?
- Which managers understand AI well enough to coach their teams, vs which are relying entirely on their team to figure it out?

*The gap to watch*: AI capability concentrated in 1-2 individuals in a function, presented as team-level readiness.

### Dimension 4: Governance and Risk Awareness

Ungoverned AI use is a risk that often only becomes visible at the point of a failure. This dimension assesses whether your organisation's AI use is within a risk framework or outside one.

**Signal questions**:

- Do your teams know which AI tools are approved and which are not?
- Is there a policy on what data can be input into external AI systems?
- Has anyone in your organisation produced an AI output that was used in a client-facing or regulated context without human review?
- Do your teams know what to do when an AI output is wrong in a consequential way?

*The gap to watch*: Teams who are moving quickly on AI adoption without having thought about failure modes. Speed here is not a readiness signal — it may be a risk signal.

---

## Step 3: Identify the Genuine Capability Pockets

Based on the landscape, identify the functions or teams where genuine AI readiness exists — where adoption is real, workflow integration is visible, data is workable, and risk awareness is present.

These are your internal centres of gravity. They are worth:

- Investing in further, so they become more capable and more replicable
- Documenting, so you understand what made them ready (was it leadership? data advantage? team composition? external pressure?)
- Using as internal references, so other teams can learn from actual deployment experience rather than vendor demos

---

## Step 4: Identify the Priority Gaps

Of the gaps identified, which matter most — given your minimum viable AI capability definition from Step 1?

Not all gaps require immediate attention. Some functions may be appropriately slow. The assessment should produce a prioritised view: where does the gap between stated readiness and actual readiness create the most consequential risk?

Common high-priority gap patterns:

- **The governance gap**: Rapid, ungoverned AI adoption in a regulated function
- **The key-person gap**: AI capability that lives in one person and will leave with them
- **The data gap that's blocking the highest-value use case**: Where the most anticipated AI deployment is stalled by data infrastructure nobody has fixed
- **The leadership gap**: A function where the manager cannot evaluate AI output quality, creating unreviewed AI in client or operational workflows

---

## Step 5: Produce the Read

Produce a structured summary for your own use:

**The honest assessment** (2-3 sentences): What is the real state of AI readiness in your organisation, stated plainly?

**The genuine capability pockets**: Named teams or functions, with what they're actually doing.

**The priority gaps**: The two or three gaps with the highest consequence, with a specific owner who should be addressing each.

**The one thing that, if fixed, would most improve your organisation's AI position in the next 6 months**: One specific thing — a data infrastructure investment, a governance policy, a key hire, a pilot in a specific function. Focus the constraint.

---

## Principles

**Stated readiness is a lagging indicator.** By the time a team reports readiness to you, the picture has already been curated. The leading indicators are in the specifics: names, workflows, data, failure modes.

**Concentration is fragile.** AI capability concentrated in individuals — however talented — is not organisational readiness. It is personal readiness that happens to be in your organisation temporarily.

**The information structure is biased upward.** Every level of your organisation has an incentive to report progress on AI. This is not dishonesty — it is the normal operation of performance cultures under uncertainty. Build in sources that are not subject to that bias: direct conversations with individual contributors, observation of actual workflows, the questions teams are asking rather than the answers they're giving.

**Readiness is always relative to a specific use case.** "Are we ready for AI?" is not a useful question. "Are we ready to deploy AI-assisted contract review in our legal function in Q3?" is. The specificity of the use case determines what readiness means and whether you have it.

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

END OF SKILL ai-readiness-read v0.2.1
