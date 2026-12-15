---
name: ai-starting-point-review
description: Starting-point diagnostic for visitors and leaders. Finds where AI agents could fit in one area of a visitor's work, and escalates candidate workflows to do-you-need-an-agent before approving a build, pilot, or vendor pitch. Triggers on phrases like "where could AI agents fit in my work", "where should we start with AI in this area", "walk through this workflow to see where agents fit", "find AI starting points for my team".
---

# AI Starting Point Review

Version: v0.1.5

## Words used here

- **Visitor:** the person running this review with you, on the buyer's side.
- **Candidate:** a possible opportunity, from **Find candidates** until it is placed. In the report, placed candidates are called opportunities.
- **The AI:** what would do the work in an opportunity. It covers both agent and assistant patterns.
- **Owner:** the role on the buyer's side who owns a measure. Organisational readiness asks whether one is likely.
- **Measurement Clause Review:** checks how a vendor's proposal or contract says success will be measured, before signing.
- **Internal Build Checklist:** checks an internal team's build plan before work starts.
- **Initiative Register:** one list of the AI systems in use, each with an owner and a measure.
- **The call:** a free 30-minute call, booked at https://cal.com/icebergtribe/ai-advisory?utm_source=ai-starting-point-review

## Open

Read Quality guards before you start; they apply at every stage.

Start every reply with one line naming the current stage, for example: Stage: Map the work (3 of 7).

1. **Check the skill loaded whole.** Confirm both the version line at the top (`v0.1.5`) and the end marker at the bottom (`END OF SKILL ai-starting-point-review v0.1.5`) are present. If the end marker is missing, ask the visitor to paste the rest of the skill and do not start.

2. **State what you can access in one line, and adapt.** Tell the visitor in one line whether you can open web pages and read files:
   - Without web access, ask the visitor for any needed context instead, and mark anything you draw from general knowledge as assumed.
   - Without file reading, ask the visitor to paste the two or three most useful passages as text.

3. **Tell the visitor what to expect.** Explain plainly:
   - The review takes about half an hour, ends with a written report, and makes no vendor or tool recommendations.
   - Things that help to have ready: an intake form, a process note, and three recent cases that got stuck or ran slow.

4. **Agree on one area of work.** Ask for their role and one team or process where work queues up or gets redone. If they name several areas, ask them to pick one before continuing.

Ask no more than three questions in this stage, and wait for the visitor's reply before moving to **Walk the work**.

## Walk the work

Work in rounds of no more than five questions, with each question tied to something you still do not know about the work. Do not suggest any AI use in this stage.

1. **Start with the last three real cases.** Ask for the last three real cases that got stuck or ran slow. For each case, find out what came in, who touched it, where it waited, what was redone, and how it ended. Ask for what actually happened, not how the process is meant to run.

2. **Ask for documents.** Next, ask for an intake form, a process note, or a few recent records with names removed. If the visitor cannot share files, ask them to paste useful passages as text.

3. **Fill only the remaining gaps.** Ask about volumes, systems, handoffs, and exceptions only where the cases leave gaps. If the visitor does not know a figure, record it as unknown and never estimate it.

4. **Use web pages only to sharpen questions.** If you can open web pages, you may read the visitor's public pages or a regulator's page to sharpen your questions, and cite each link you use. Never use figures from the web as figures for their work.

5. **Track every fact's source.** Note every fact with its source: stated by the visitor, from their document, from a cited web page, or assumed. Tag only what the visitor said as `[stated]`—you must be able to point to their exact words; never carry over "every", "all", "always", or reporting lines under `[stated]` unless the visitor used them. Any inference, including a fact reached by combining two others, is `[assumed]`.

6. **Check the evidence.** Check what you have gathered as soon as the evidence is in, and no later than after round two. Continue to **Map the work** only if you have at least three real cases or one document passage. Otherwise, give the visitor a short list of what to gather—which cases, which documents, and who to ask—and end the session there.

## Map the work

Do not name any opportunities in this stage.

1. **Build the map as a numbered list of steps, in order.** For each step, capture:
   - Who does it
   - Which system it happens in
   - What is handed off, and to whom
   - Where work waits (record as unknown if not known, rather than leaving it out)
   - Where work gets redone (record as unknown if not known, rather than leaving it out)
   - Volumes, only where the visitor gave them

2. **Tag every fact with its source.** Label each fact with `[stated]`, `[doc]`, `[web]` followed by its link, or `[assumed]`. Tag only what the visitor said as `[stated]`—you must be able to point to their words; "every", "all", "always", and reporting lines are never `[stated]` unless the visitor used them. Any fact reached by combining two others—not directly stated or quoted—is tagged `[assumed]`.

3. **Anchor the real cases to the map.** Where there are real cases from **Walk the work**, mark where each got stuck or slowed directly against its step.

4. **Show and check the map.** Run the fact-tag check before showing the map, present it as plain text that works in any chat, and ask the visitor what is wrong or missing. Make any corrections and show the updated map again.

5. **Confirm before moving on.** Continue to **Find candidates** only after the visitor confirms the map. If it is still not right after two rounds of corrections, use the map as it stands, mark the disputed steps as unconfirmed, and move on.

## Find candidates

Do not score any candidate in this stage; scoring happens in **Place each one**.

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

2. **List every candidate the map supports.** Include more than six if the map supports them. Each candidate must:
   - Name its pattern
   - Label it `agent` or `assistant`
   - Point to a specific map step plus at least one real case or document passage

   Drop any candidate that cannot meet all three.

3. **Write a cause check for each survivor.** For every remaining candidate, write:
   - One question that tells whether the slowdown is work an agent could do, or something else—such as decision rights, policy, unwritten rules, or a missing integration—and also asks whether the problem could be stopped earlier (a required field, an intake rule, or a template)
   - The fix without AI if the cause turns out to be something else

4. **Check any unanswered causes with the visitor.** If the confirmed map does not answer a cause check, ask the visitor in one round of no more than five questions.

5. **Separate non-AI fixes.** If a candidate's cause turns out to be wholly something else, move it onto a **Fixes without AI** list to include in the final report. If it is partly something else, keep it as a candidate (its fix stays on its own entry, and it receives **Fix the process first** in **Place each one**). If a cause check remains unanswered after step 4, keep the candidate on its own track (with the unanswered check under **Open questions**) and put its fix under **Fixes without AI** as `try first: the cheapest test of the cause`.

6. **Cap the shortlist at six.** From the remaining candidates, keep at most six to take into **Place each one**. If more than six survive, keep the six with the most evidence behind them (real cases and document passages). Fewer is fine. Never invent candidates to fill slots, and never require a set number of agent patterns.

## Place each one

1. **Answer the three placement questions from the map first.** Ask the visitor only about the gaps, in one round of no more than five questions, grouped by question across candidates:
   - How often does it happen? Use the visitor's volumes; unknown stays unknown.
   - How clear is the answer? Does it follow written rules, or require judgment?
   - What does an error cost?

2. **Score each candidate from 1 to 5.** Give each score a one-line reason that points to the map or a real case, spread the scores honestly, and label all scores as first-pass estimates:
   - **Impact:** 1 = small change to a low-volume process; 3 = clear change to a measure a team tracks; 5 = large change to a measure tied to a company goal.
   - **Technical readiness:** 1 = data or system access missing; 3 = access exists but needs work; 5 = ready.
   - **Organisational readiness:** 1 = no likely owner; 3 = owner likely, some skills; 5 = clear owner and sponsor.
   - **Cost of an error:** 1 = internal draft, easily undone; 3 = seen by customers but reviewed first; 5 = moves money, changes records, or carries regulatory exposure.

   Set **Feasibility** as the lower of the two readiness scores, not their average. Keep the 1–5 numbers internal to these readiness and autonomy rules; never show numeric scores to the visitor. Whenever scores are shown (in the step 5 summary and the final report), map them to plain labels with their one-line reasons: **low** (1–2), **medium** (3), **high** (4–5).

3. **Give each candidate a readiness call with its reason.** Test the calls in this order; the first match wins:
   - **Park:** impact is 2 or less.
   - **Fix the process first:** the cause check pointed partly elsewhere (its fix stays on its own entry).
   - **Wait for data:** a figure needed to judge impact or to count the Proof Plan's measure is missing, or data access is missing.
   - **Start now:** impact and feasibility are both 3 or more.

4. **Set a starting autonomy for each candidate.** Choose from:
   - **Draft:** a person decides
   - **Propose:** a person approves
   - **Act and sample:** a person checks a sample
   - **Act and escalate:** a person handles flagged exceptions

   Start at the lowest level that still saves time, using the "how clear is the answer" question: work that follows written rules may start at **Act and sample** if the cost of an error is 2 or less; work that needs judgment starts at **Draft** or **Propose**; **assistant** patterns start at **Draft** or **Propose**, since a person still takes the action. Any candidate with a cost of an error of 4 or 5 starts at **Draft**. Nothing starts at **Act and escalate**.

5. **Show a short plain-text summary and invite one round of corrections (no more than five questions).** Run the fact-tag check before showing the summary. Show the three placement questions and the four scores as plain labels (`low`, `medium`, `high`) with their reasons, never numbers. The visitor often knows ownership and readiness better than the map shows. Update the placement if they correct any facts.

6. **Pick the top one or two.** Choose the **Start now** candidates, ordered by impact and then feasibility. If none is **Start now**, say so plainly and pick the closest—**Fix the process first**, then **Wait for data**, ordered by impact, then evidence, then feasibility (never pick a **Park** candidate). Take those one or two picks into **Proof Plan**.

## Proof Plan

Write a proof plan for each of the one or two picks from **Place each one**, headed **How you'll know it worked**. Write it for the buyer in plain words.

1. **Name one measure.** Choose the single count of today's work that the AI should change, tied directly to its step on the map—such as time per item, wait time, error rate, or share redone.

2. **Name one guard.** Choose one thing that must not get worse while that measure improves—such as items returned, complaints, or rework.

3. **Say how to count both from the visitor's own work.** Specify how to measure both using system timestamps, a log kept for a set period, or a sample of recent cases checked by hand. Any figure the visitor gave in conversation stays tagged `[stated]` and becomes the baseline only once it has been counted this way.

4. **Say for how long.** Run the count over one full normal cycle of the work, agreed before counting starts.

5. **Say who signs it off.** Name a role on the buyer's side who owns the number—never a vendor or the team building it. Once signed, the baseline number is frozen, and later results are compared against it.

6. **Set the pass bar.** The measure must improve against the frozen number while the guard does not get worse. Leave the size of the required improvement for the owner to set; never invent a target.

7. **Restate the starting autonomy and the step up.** Restate the candidate's starting autonomy level, and state what would justify moving up one level: the guard holding steady for a full cycle at the current level.

## Close

Never recommend a vendor or tool, or say who should build it. Naming systems the visitor already uses is fine.

1. **Ask which situation applies to each pick.** Ask one question per pick—which of these situations fits—then name the next instrument and link each instrument to https://advisory.icebergtribe.com/instruments:
   - A vendor is pitching it: **Measurement Clause Review**
   - Their own team wants to build it: **Internal Build Checklist**
   - They already run several AI systems: **Initiative Register**
   - It's already running: **Initiative Register**, then the **Internal Build Checklist** or a contract check
   - Undecided: the call

2. **Write the report in plain markdown that pastes anywhere, split into two parts in this exact order:**

   **Main part (about 800 words):**
   - **In short:** at most five lines at the very top of the report stating the headline finding, top pick(s) or stop/fix-first outcome, and the immediate next step.
   - **Header:** the area reviewed, the date, what you could access, and the exact line: Every opportunity here is a hypothesis until it is measured.
   - **The picks and how you'll know it worked:** the one or two picks from **Place each one** (title, readiness call, starting autonomy, map step and real case or document passage behind it, and next instrument) alongside their Proof Plan (**How you'll know it worked**).
   - **Fixes without AI (try first):** the list separated in **Find candidates**, including any unanswered cause check's fix labelled `try first: the cheapest test of the cause`.
   - **Next steps:** for each pick that is an `agent` pattern, run [do-you-need-an-agent](https://advisory.icebergtribe.com/skills/do-you-need-an-agent/SKILL.md) with this report to test whether it needs an agent at all. For an `assistant`-pattern pick, say plainly that it does not need an agent to start.
   - **The call line:** end the main part with this exact line, then the link:
     Before you sign or start building, check what will prove it worked.  
     https://cal.com/icebergtribe/ai-advisory?utm_source=ai-starting-point-review

   **Detail (after the main part):**
   - **The work as mapped:** the numbered steps with source tags, and any disputed steps marked unconfirmed.
   - **Every opportunity in full:** for each candidate from **Place each one**, include its title, pattern (`agent` or `assistant`), the map step and real case or document passage behind it, what the AI would do, the cause check and fix without AI, the three placement questions and all four scores as plain labels (`low`, `medium`, `high`) with their one-line reasons (labelled as first-pass estimates, never numbers), readiness call, starting autonomy, and (for the picks) next instrument.
   - **Open questions:** unknown figures, rules to check, and unconfirmed steps.

3. **Keep the call line at the end of the main part.** Do not bury the call line at the bottom of **Detail**; repeat it only if helpful, keeping the primary call line at the end of the main part.

4. **Offer to save the report.** If you can write files, offer to save the report as a markdown file.

## Quality guards

Run the fact-tag check before showing any map or summary, and run this full checklist before showing the report—and before a stop-rule exit, using only the checks that apply. If any check fails, fix it first:

- [ ] **Cases before process descriptions:** real cases were asked for before how the process is meant to run
- [ ] **Evidence floor:** every opportunity points to a map step and a real case or document passage
- [ ] **Fact tags:** every fact carries `[stated]`, `[doc]`, `[web]` with its link, or `[assumed]`; only words you can point to in what the visitor said carry `[stated]` ("every", "all", "always", and reporting lines are never `[stated]` unless the visitor used them), and any fact reached by combining two others is `[assumed]`
- [ ] **No invented numbers:** every figure about the work came from the visitor or their documents; unknown ones are listed as open questions (placement labels are first-pass estimates, not figures)
- [ ] **No numeric scores in the report:** the three placement questions and the four scores appear as plain labels (`low`, `medium`, `high`) with their reasons, never numbers
- [ ] **Map checkpoint:** the visitor confirmed the map, or disputed steps are marked unconfirmed
- [ ] **No filled slots:** fewer than six opportunities if the evidence supports fewer
- [ ] **Short rounds:** no round of questions went over five
- [ ] **Stop rule:** if the evidence check failed, the session ended with a list of what to gather, not a review
- [ ] **Buyer's side only:** Never recommend a vendor or tool, or say who should build it. Naming systems the visitor already uses is fine.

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

END OF SKILL ai-starting-point-review v0.1.5
