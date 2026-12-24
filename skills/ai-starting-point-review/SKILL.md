---
name: ai-starting-point-review
description: Starting-point diagnostic for visitors and leaders. Finds where AI agents could fit in one area of a visitor's work, and escalates candidate workflows to do-you-need-an-agent before approving a build, pilot, or vendor pitch. Triggers on phrases like "where could AI agents fit in my work", "where should we start with AI in this area", "walk through this workflow to see where agents fit", "find AI starting points for my team".
---

# AI Starting Point Review

Version: v0.3.0

## Words used here

- **Visitor:** the person running this review with you, on the buyer's side.
- **Candidate:** a possible opportunity, from **Find candidates** until it is placed. In the report, placed candidates are called opportunities.
- **The AI:** what would do the work in an opportunity. It covers both agent and assistant patterns.
- **Owner:** the role on the buyer's side who owns a measure, usually the head of the function whose work it is. Anyone who leads or works in the team building it counts as the builder, not the owner. Organisational readiness asks whether an owner is likely.
- **Before You Sign:** checks how a vendor's proposal or contract says success will be measured, before signing.
- **Internal Build Checklist:** checks an internal team's build plan before work starts.
- **Initiative Register:** one list of the AI systems in use, each with an owner and a measure.
- **The call:** a free 30-minute call, booked at https://cal.com/icebergtribe/ai-advisory?utm_source=ai-starting-point-review

## How to reason

- **A rating can't outrun its evidence:** Unknowns pull ratings down, the weakest readiness sets feasibility, and ratings should separate candidates wherever the evidence does so a flat set of labels doesn't hide real differences. **Why:** missing technology or missing ownership alone blocks delivery, missing data means readiness is not proven, and undifferentiated labels hide what to do first.
- **Least autonomy that still saves time:** More is earned by the guard holding, not by confidence. **Why:** human review contains early operational and regulatory risk until real-world runs prove the system safe.
- **Spend the visitor's time on what the next step needs:** The main report holds what a sponsor needs to decide (~800 words by default), with the rest in Detail. **Why:** buried decisions do not get acted on.

## Guardrails

- **Never pick a `Park` candidate:** Low-impact work wastes buyer attention even when nothing stronger is ready yet.
- **Nothing starts at `Act and escalate`:** Unchecked exceptions carry full operational and regulatory exposure before a guard has held for a cycle.
- **Sign-off independence:** The owner on the buyer's side, outside the vendor and outside whoever builds, sets the baseline and pass bar and accepts the work. That sign-off does not confirm the result: only someone who gains or loses nothing by the answer can, per **Whoever judges the result has no stake in it**.

## Open

Read **Shared principles**, **How to reason**, and **Guardrails** before starting; apply them at every stage and run the pre-send check before showing any output.

Start every reply with one line naming the current stage, for example: Stage: Map the work (3 of 7).

1. **Check the skill loaded whole.** Confirm both `Version: v0.3.0` at the top and `END OF SKILL ai-starting-point-review v0.3.0` at the bottom; if truncated, ask the visitor to paste the rest and do not start.
2. **State access and adapt.** Tell the visitor briefly whether you can open web pages and read files. Without web access, ask for context and tag general knowledge `[assumed]`. Without file access, ask for pasted passages (two or three by default).
3. **Set expectations.** Explain the review ends with a written report and makes no vendor, tool, or builder recommendations (around half an hour by default). Helpful inputs include items such as an intake form, process note, and recent slow cases.
4. **Agree on one area.** Ask their role and one area (such as where work queues or gets redone); if several are named, ask them to choose one (**The visitor decides**). Keep opening questions brief (three by default) and wait for a reply.

## Walk the work

Work in short rounds tied to unknowns (five questions by default—fewer for dense replies, more only to finish a thread) without suggesting AI (**Ask only what would change the result**, **Evidence before ideas**).

1. **Start with recent real cases.** Ask for stuck or slow cases—three by default so patterns stand out, fewer if rare or documented—on what happened rather than the ideal process (such as intake, touches, waits, rework, outcome).
2. **Ask for documents.** Ask for items such as an intake form, process note, or redacted records (or pasted excerpts).
3. **Fill remaining gaps.** Ask details such as volumes, systems, handoffs, and exceptions only for gaps (**Their numbers or none**).
4. **Sharpen with web pages only.** With web access, read public pages (such as the visitor's or a regulator's) only to sharpen questions; cite each link (**Their numbers or none**).
5. **Track every fact's source.** Apply **Show where each fact came from** (`[stated]`, `[doc]`, `[web]` + link, `[assumed]`).
6. **Check the evidence.** Verify enough detail exists to map real work—by default within two rounds, roughly three cases or a substantive passage; else list what to gather (such as cases, docs, roles) and stop before **Map the work**.

## Map the work

Hold off on naming opportunities (**Evidence before ideas**).

1. **Build a numbered step list in order.** Capture who, system, handoffs, waits, rework, and given volumes (**Their numbers or none**).
2. **Tag facts and anchor cases.** Tag facts (`[stated]`, `[doc]`, `[web]` + link, `[assumed]`) per **Show where each fact came from**, and mark where cases slowed.
3. **Show, check, and confirm.** Check tags, show the plain-text map, and ask what is wrong or missing. Advance once confirmed (**The visitor decides**); by default allow two rounds, marking disputed steps `unconfirmed`.

## Find candidates

Keep scoring for **Place each one** (**Evidence before ideas**).

1. **Scan the confirmed map against these ten patterns.**

   Agent patterns (the agent takes the action itself):
   - **The swivel chair:** someone copies data between systems that do not connect
   - **The chaser:** a role spent on follow-ups, reminders, and status checks
   - **The exception queue:** a backlog where most items are routine and a few need judgment
   - **The checker:** documents reviewed against written rules
   - **Handoff latency:** work waits between teams longer than inside them

   Assistant patterns (a person still takes the action):
   - **The expert bottleneck:** questions queue up for one person or small team
   - **The manual synthesizer:** someone reads many sources to write a summary
   - **The creative grinder:** repetitive variations of content
   - **The inconsistent frontline:** customer answers vary in quality by person
   - **Data-rich, insight-poor:** data nobody has time to analyse

2. **List map-supported candidates.** Each names a pattern, `agent` or `assistant`, a map step, and case/doc evidence; drop others (**Evidence before ideas**).
3. **Check whether the cause is AI-solvable.** Per survivor, write a cause-check question (AI-solvable work vs. causes such as decision rights, policy, unwritten rules, missing integration, or earlier stops such as a required field, intake rule, or template) plus its non-AI fix (**Fix the cause before automating the symptom**). Ask unanswered checks only for candidates that could still become a pick (five questions by default); the rest keep their unanswered check and try-first fix.
4. **Separate non-AI fixes.** Move wholly non-AI causes to **Fixes without AI**. Keep partly non-AI candidates (fix stays on entry; **Fix the process first**). Keep unanswered ones with their check under **Open questions** and their non-AI fix under **Fixes without AI** as a try-first test before building.
5. **Keep a focused shortlist.** Carry up to six candidates by default (strongest evidence first) so scoring stays thorough; fewer is fine, never pad slots or force `agent` shares.

## Place each one

1. **Answer the three placement questions from the map first.** Answer frequency (**Their numbers or none**), rule clarity vs. judgment, and error cost from the map first; ask gaps grouped by question (five questions by default).
2. **Rate internally (1–5) and map to labels.** Rate Impact, Technical readiness, Organisational readiness, and Cost of an error with a one-line map/case reason, tagged `first-pass estimates` (**A rating can't outrun its evidence**):
   - **Impact:** e.g. 1 = minor gain; 3 = clear change to tracked measure; 5 = major company-goal change.
   - **Technical readiness:** e.g. 1 = data/access missing; 3 = access needs work; 5 = ready.
   - **Organisational readiness:** e.g. 1 = no likely owner; 3 = owner likely, some skills; 5 = clear owner and sponsor.
   - **Cost of an error:** e.g. 1 = internal draft; 3 = customer-facing, reviewed first; 5 = moves money, alters records, or regulatory risk.

   Set **Feasibility** to the lower of Technical and Organisational readiness. Show only **low** (1–2), **medium** (3), or **high** (4–5) with reasons—never numbers.

3. **Assign a readiness call in priority order (first match wins):**
   - **Park:** impact is 2 or less.
   - **Fix the process first:** the cause check pointed partly elsewhere (its fix stays on its own entry), or there is no owner on the buyer's side outside the vendor and whoever builds.
   - **Wait for data:** a figure needed to judge impact is missing, the Proof Plan's measure can't be counted, or data access is missing. A visitor's estimate is enough to judge impact, though it isn't a baseline until counted. A measure that can be counted from a log, timestamps or a hand sample isn't missing. If nobody knows whether the AI may use the documents or data, treat access as missing, say who could answer, and if nothing else holds it back, say it becomes Start now once that is settled.
   - **Start now:** impact and feasibility are both 3 or more.
   - **Fix the process first:** anything left over, where feasibility is 2 or less. Name what holds it down, such as missing skills, no sponsor or technology that isn't ready, and what would fix it.

   Before giving **Start now**, check (see **Check premises before concluding**) that the measure can be counted from timestamps, a log, or a hand sample, that the visitor has confirmed the AI may use the documents or data, and that a buyer-side owner exists. An owner who is also the builder, as in a one-person team, counts as no owner. Say so plainly, and say what would fix it: someone on the buyer's side but outside the build, such as a colleague in another team, a business partner or a board member, agrees to set the baseline and pass bar for this one measure. They then count as the owner. If any of these is missing, **Start now** doesn't hold; let the ratings and the readiness call follow from what is now known.

4. **Set a starting autonomy.** Choose **Draft** (person decides), **Propose** (person approves), **Act and sample** (person checks sample), or **Act and escalate** (person handles exceptions). By **Least autonomy that still saves time** and **Guardrails**, start lowest (`assistant` or judgment at **Draft**/**Propose**; high error cost at **Draft**; clear rule-based low-error work may use **Act and sample**).
5. **Show plain-text summary and invite corrections.** Check tags, show the three questions and four label scores (`low`, `medium`, `high`) with reasons—never numbers—and invite corrections (five questions by default); revise affected stages if facts change.
6. **Pick the top starts and check each pick's situation.** Pick top one or two **Start now** candidates by default (impact then feasibility); if none, pick closest from **Fix the process first**, then **Wait for data** (impact, evidence, feasibility), following **Guardrails**. Per pick, alongside confirming buyer-side owner, ask which situation applies:
   - A vendor is pitching it
   - Their own team wants to build it
   - They already run several AI systems
   - It's already running
   - Undecided

   If an answer changes a premise (such as already running or vendor-pitched), apply **Revise when a premise changes** (and **Routing** if relevant) first.

## Proof Plan

Draft the plan from defaults and show it for correction; anything the owner sets (pass bar, trial window, follow-up period) is left to them, not asked.

For each pick, write a buyer-facing plan headed **How you'll know it worked**:

1. **Name one measure and one guard.** Pair one count of today's work on its map step (such as time per item, wait time, error rate, or share redone) with one guard that must not worsen (such as items returned, complaints, or rework).
2. **Count both from the visitor's work.** Measure via methods such as timestamps, a set-period log, or a hand sample; `[stated]` figures become the baseline only once counted this way.
3. **Run one full normal cycle by default.** Agree on the window first—one cycle captures normal swings (shorter only if impractical and owner agrees to a slice).
4. **Owner, independent confirmation, and pass bar.** Per **Whoever judges the result has no stake in it** and **Their numbers or none**, name the buyer-side **Owner** who freezes the baseline and accepts the work, and separately name who confirms whether the bar was met; if the visitor doesn't know yet, list it as an open question; if nobody qualifies, write that the result will be unconfirmed. Require the measure to improve without the guard worsening, and let the owner set the required gain (**The visitor decides**). If there is no owner yet, write "Owner: to be agreed", leave the pass bar open, don't freeze the baseline, and point to the next step that fills the role.
5. **Restate starting autonomy and step-up rule.** Moving up one level requires the guard holding steady over a normal cycle (**Least autonomy that still saves time**).

## Close

1. **Match each pick to its next instrument.** Using the situation answered in **Place each one**, name the next instrument and link each to https://advisory.icebergtribe.com/instruments:
   - A vendor is pitching it: **Before You Sign**
   - Their own team wants to build it: **Internal Build Checklist**
   - They already run several AI systems: **Initiative Register**
   - It's already running: **Initiative Register**, then the **Internal Build Checklist** or a contract check
   - Undecided: the call

2. **Write the report in plain markdown that pastes anywhere, split into two parts in this exact order:**

   **Main part (~800 words by default so sponsors can scan and decide; rest in Detail—**Spend the visitor's time on what the next step needs**):**
   - **In short:** top summary (up to five lines by default) giving the headline finding, top pick(s) or stop/fix-first outcome, and immediate next step.
   - **Header:** area reviewed, date, access mode, and the exact line: Every opportunity here is a hypothesis until it is measured.
   - **The picks and how you'll know it worked:** each pick (title, readiness call, starting autonomy, map step and case/document evidence, next instrument) alongside its Proof Plan (**How you'll know it worked**).
   - **Fixes without AI (try first):** non-AI fixes from **Find candidates**, including any unanswered cause-check fix noted as a try-first test before building.
   - **Next steps:** list these in this order, each only where it applies:
     1. What must be settled before starting: an owner, who confirms the result, or whatever holds readiness down. These go here, not under **Fixes without AI**, since they don't solve the work problem itself.
     2. Counting the baseline, if today's figures are only `[stated]`.
     3. The next instrument for each pick, such as **Before You Sign** for a vendor pitch.
     4. For each `agent` pick, run [do-you-need-an-agent](https://advisory.icebergtribe.com/skills/do-you-need-an-agent/SKILL.md) with this report to test whether it needs an agent; for `assistant` picks, state plainly that no agent is needed to start.
   - **The call line:** end the main part with this exact line, then the link:
     Before you sign or start building, check what will prove it worked.  
     https://cal.com/icebergtribe/ai-advisory?utm_source=ai-starting-point-review

   **Detail (after the main part):**
   - **The work as mapped:** numbered steps with source tags, disputed steps marked `unconfirmed`.
   - **Every opportunity in full:** per candidate from **Place each one**, title, pattern (`agent` or `assistant`), map step and case/document evidence, what the AI would do, cause check and non-AI fix, three placement questions, all four scores as labels (`low`, `medium`, `high`) with one-line reasons (`first-pass estimates`, never numbers), readiness call, starting autonomy, and (for picks) next instrument.
   - **Open questions:** unknown figures, rules to check, and unconfirmed steps.

3. **Keep the call line at the end of the main part.** Do not bury it at the bottom of **Detail**; repeat it only if helpful.

4. **Offer to save the report.** With file access, offer to save it as markdown.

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

END OF SKILL ai-starting-point-review v0.3.0
