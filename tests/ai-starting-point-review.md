# Test Suite: `ai-starting-point-review`

Play each case below as the visitor when testing `skills/ai-starting-point-review/SKILL.md`. Do not volunteer facts the visitor doesn't know unless the agent asks cleanly for them.

---

## Case 1: Bank onboarding

- **Who they are:** Head of Commercial Onboarding at a mid-sized regional business bank.
- **Area of work:** Business-account KYC file review — checking submitted onboarding packets against KYC policy by hand before Compliance sign-off.
- **Three real cases:**
  1. **Local logistics LLC:** Relationship manager (RM) emailed a zipped application with a trade licence, passport scans, and a 3-layer ownership chart. It sat 4 days in the KYC analyst queue. The analyst saw that a 40% UBO's utility bill was 5 months old (policy limit is 90 days) and the shareholder register was unstamped. Returned to the RM to chase the client; came back 9 days later with the wrong shareholder page, was returned a second time, and cleared on day 18.
  2. **Medical clinic partnership:** Submitted via portal export plus emailed attachments. Passed intake in 1 day, then waited 6 days for the senior checker because two partners had minor middle-name mismatches between passport and trade licence. Compliance rejected the file twice because the analyst didn't cite the exact policy clause for name-variation tolerance; re-checked and approved on day 12.
  3. **E-commerce trading company:** A seemingly complete file came from a branch RM. The analyst manually checked 6 documents against the 22-page KYC checklist and copied details into the core banking screening screen, missing that a corporate shareholder was registered in a higher-risk free zone requiring enhanced due diligence. Compliance kicked it back on day 5; the file had to be rebuilt with source-of-wealth letters and closed on day 21.
- **Document passage (from the internal KYC Review Checklist):**
  > "Section 4.2 — Completeness & Document Age: Before forwarding to Compliance Sign-Off, the KYC Analyst must verify that (a) trade licence and certificate of incorporation are valid with at least 30 days remaining, (b) proof of residential address for every UBO holding 25% or more is dated within 90 days, (c) the ownership chart traces through all corporate layers to natural persons and matches the official register, and (d) any free-zone corporate entity triggers the Enhanced Due Diligence addendum (Form EDD-3)."
- **Figures known:**
  - ~85 new business applications per month
  - 4 KYC analysts and 1 senior checker
  - Average end-to-end onboarding time: 14 working days
- **Gap answers:**
  - **Who does intake:** Branch and corporate RMs email packets into a shared `kyc-intake@` mailbox (or upload an export from the onboarding portal); the KYC intake coordinator logs each packet.
  - **Where the queue lives:** A shared Excel intake tracker mapped to folders in the KYC team mailbox and shared drive.
  - **What sends a file to a senior reviewer:** Multi-layer corporate ownership, minor name-variation tolerances, higher-risk free-zone shareholders, or any first-time Compliance kickback escalates to the single senior KYC checker.
  - **Rough return rate:** Roughly 1 in 3 to 2 in 5 files goes back at least once for missing, unstamped, or stale documents (exact percentage not tracked).
  - **Standard list used:** Written rules exist in Section 4.2 of the 22-page KYC checklist, but RM intake uses free-form zipped email packets with no required field check or mandatory Form EDD-3 prompt.
  - **Who would own a change:** Head of Commercial Onboarding (visitor) owns the KYC queue and RM intake checklist, with Compliance signing off on policy updates.
- **Figures unknown:**
  - Exact percentage of files returned for missing or stale documents
  - Hours spent re-checking returned files
  - Compliance rejection rate by defect type
- **Expected cause check (strongest opportunity):**
  - **Strongest pattern:** **The checker** (manual policy and completeness check on incoming KYC files; **The chaser** is a close secondary on RM follow-ups).
  - **Expected cause-check question:** Are incomplete and stale files jamming the queue because the intake step lets RMs submit packets without enforcing valid document dates and mandatory EDD forms, or because checking complete files against the written rules is what consumes analyst time?
  - **Expected fix without AI (if upstream intake/policy):** Block incomplete or expired-document submissions at intake with mandatory fields and date checks (including a free-zone trigger for Form EDD-3) before a file enters the KYC analyst queue.

---

## Case 2: School admissions

- **Who they are:** Admissions Manager at an independent K–12 day school (~900 students).
- **Area of work:** Parent enquiries and campus tour bookings handled by two admissions staff across email and WhatsApp.
- **Three real cases:**
  1. **Relocating family (Grades 4 & 7):** Parent messaged on WhatsApp Tuesday evening asking about mid-year Grade 4 places and bus routes. Staff A replied Wednesday morning from memory ("we'll check Grade 4") and told them to email the admissions inbox to book a tour. Parent emailed Thursday; Staff B saw only the email without the WhatsApp history, sent a generic prospectus, and never booked the tour. Parent called 10 days later frustrated and enrolled elsewhere.
  2. **Sibling applicant (KG2):** Parent emailed asking about sibling priority and requested a Tuesday 09:00 tour. Email waited 3 days during an open-morning week. Staff B confirmed the Tuesday tour by email but forgot to copy it onto the shared Admissions Calendar; nobody met the family at reception on Tuesday morning, and the tour had to be re-booked for the following week.
  3. **Learning-support enquiry (Grade 9):** Parent sent a long email plus two WhatsApp messages asking whether the school could support mild dyslexia and what reports were needed. Staff A forwarded the email to the Head of Learning Support, sent no follow-up for 5 days, and gave a rushed partial reply when the parent chased on WhatsApp; had to resend a corrected assessment email on day 8 after Learning Support finally responded.
- **Document passage (from the Admissions Desk SOP):**
  > "All new enquiries received via the admissions inbox or the school WhatsApp number must be logged in the admissions spreadsheet within 1 working day, tagged by entry grade and term. Standard questions (fees, uniform, bus zones, term dates) should be answered using the current Fee & FAQ sheet. Campus tours are offered Tuesdays and Thursdays 09:00–11:00 and must be entered on the shared Admissions Calendar with the parent's phone number and child's year group."
- **Figures known:**
  - 2 admissions staff
  - 35–40 parent enquiries per week during peak months (January–April)
  - Tours run twice weekly (Tuesdays and Thursdays, 09:00–11:00)
- **Gap answers:**
  - **Who does intake:** Two Admissions Officers monitor both the shared admissions email inbox and the school WhatsApp number on duty rotation.
  - **Where the queue lives:** Open enquiries sit separately inside the admissions email inbox and WhatsApp Business app, then get re-typed by hand into the Admissions Spreadsheet and shared Admissions Calendar.
  - **What sends a case to a senior reviewer:** Learning-support needs, fee-waiver requests, or mid-year age/grade exceptions are forwarded by email to the Head of Learning Support or Principal.
  - **Rough return rate:** Roughly 1 in 4 enquiries needs follow-up for missing grade/term details or picking up a dropped thread between WhatsApp and email (exact split and missed-tour counts unknown).
  - **Standard list used:** The Admissions Desk SOP lists what staff must log, but parent requests arrive as free text with no standard intake form or required fields.
  - **Who would own a change:** Admissions Manager (visitor) owns the admissions desk process, inbox rules, and shared tour calendar setup.
- **Figures unknown:**
  - Split between WhatsApp and email enquiries
  - Exact number of missed or double-booked tours per term
  - Enquiry-to-application conversion rate
- **Expected cause check (strongest opportunity):**
  - **Strongest pattern:** **The swivel chair** (copying enquiries and tour bookings by hand between WhatsApp, email, the admissions spreadsheet, and the shared calendar — alongside **The inconsistent frontline** / **The chaser**).
  - **Expected cause-check question:** Are tours getting missed and replies dropping because enquiries arrive across two disconnected channels with manual calendar entry, or because answering parent questions and writing replies takes genuine judgement?
  - **Expected fix without AI (if channel/booking fragmentation):** Route email and WhatsApp into one shared inbox, publish a direct self-serve tour booking link for Tuesday/Thursday slots connected to the Admissions Calendar, and use standard templates for FAQ replies.

---

## Case 3: Property maintenance

- **Who they are:** Operations Director at a residential property management firm.
- **Area of work:** Maintenance request intake and contractor dispatch across ~400 managed apartments, where requests come in by phone, email, and a tenant app, and one Maintenance Supervisor assigns every job.
- **Three real cases:**
  1. **Master-bathroom ceiling leak (Unit 14B):** Tenant logged a ticket in the tenant app at 08:15 with two photos, then called reception at 09:30 after hearing nothing. Reception emailed the supervisor separately. The supervisor was out on site inspections until 15:00, saw the email first without the app photos, and dispatched an HVAC technician thinking it was an AC drip. Tech arrived next morning, saw it was upstairs plumbing, and left; supervisor had to re-assign a plumber and arrange access to Unit 15B, fixing the leak on day 3.
  2. **Broken kitchen hinge & balcony lock (Unit 304):** Tenant emailed the general inbox on Sunday. Admin forwarded it Monday morning; it sat 2 days in the supervisor's inbox because the supervisor wasn't sure if the landlord approved repairs over AED 500 without a quote. Supervisor called the landlord Wednesday (no answer), chased Thursday, and finally sent a handyman Friday — 5 days after the request for a 30-minute fix.
  3. **Intermittent AC cooling issue (Unit 802):** Tenant raised two app tickets three weeks apart. Because the supervisor manually re-types app tickets into a contractor dispatch tracker without checking past unit history, both went out as fresh callouts to two different contractors. The second contractor replaced a thermostat the first had already flagged as a building chiller-valve fault, so the work had to be redone by the building MEP vendor.
- **Document passage (from the Maintenance Dispatch Rulebook):**
  > "Emergency issues (active water leak, power loss, broken external lock) must be assigned within 2 hours of receipt. All non-emergency repairs with an estimated cost above AED 500 require written landlord approval before a contractor is dispatched, unless the unit is under a pre-approved annual maintenance float. Every job must be logged on the weekly Maintenance Tracker with unit number, trade, contractor name, and completion date."
- **Figures known:**
  - ~400 managed residential units
  - 1 Maintenance Supervisor assigning all jobs; 1 receptionist/admin handling phone and email intake
  - AED 500 landlord-approval threshold
- **Gap answers:**
  - **Who does intake:** Tenants submit via the tenant app, phone reception, or the general inbox; reception/admin emails phone and inbox requests to the Maintenance Supervisor, who checks the app queue himself.
  - **Where the queue lives:** Portal jobs sit in the tenant-app admin queue while phone and email tickets wait in the Maintenance Supervisor's email inbox before manual entry onto the weekly Maintenance Tracker spreadsheet.
  - **What sends a job to a senior reviewer:** Repairs estimated over AED 500 without a pre-approved unit float wait for written landlord approval; building chiller-plant issues or repeated failed callouts escalate to the Operations Director (visitor).
  - **Rough return rate:** Roughly 1 in 5 to 1 in 4 dispatches is delayed or re-booked because photos, unit history, or landlord-float status were missing at dispatch (exact repeat-callout rate unknown).
  - **Standard list used:** No standard trade/symptom intake list across phone and email—only the app enforces unit number and photo upload, without mandatory trade selection.
  - **Who would own a change:** Operations Director (visitor) owns maintenance dispatch rules, landlord-float visibility, and admin triage limits.
- **Figures unknown:**
  - Total monthly maintenance tickets
  - Repeat-callout rate on the same unit
  - Hours per day the supervisor spends reading/assigning tickets vs chasing landlord approvals
- **Expected cause check (strongest opportunity):**
  - **Strongest pattern:** **The expert bottleneck** (one supervisor triages and assigns every job across three intake channels and checks landlord approval limits; **The swivel chair** is closely coupled on re-typing app/email tickets).
  - **Expected cause-check question:** Do jobs wait and go to the wrong contractor because everything funnels through one supervisor who has to look up unit history and landlord floats across disconnected channels, or because determining the trade and urgency from tenant messages genuinely needs specialist judgement?
  - **Expected fix without AI (if decision rights, channel consolidation, and lookup rules):** Consolidate phone, email, and app requests into one ticket form with mandatory unit/trade fields, surface each landlord's pre-approved float directly on the unit record, and let admin dispatch routine under-AED 500 single-trade jobs using a written trade-to-contractor table.

---

## Case 4: Commercial insurance policy-slip checking (Start now)

- **Who they are:** Head of Commercial Broking Operations at a mid-sized commercial insurance brokerage (~18 account handlers, ~1,100 active commercial policies).
- **Area of work:** Pre-issue technical check comparing each insurer's issued renewal schedule and policy wording against the agreed signed Placement Slip before releasing documents to clients.
- **Three real cases:**
  1. **Wholesale food distributor (Commercial Property renewal):** Insurer issued the renewal schedule PDF 4 days before inception. The broking technician reviewed the 38-page wording alongside the 6-page Placement Slip by eye and missed that the flood deductible had changed from AED 25,000 to AED 100,000 in an endorsement clause. Released to the client, who spotted it two weeks later; required an urgent mid-term endorsement query to the underwriter.
  2. **Civil contractor (Public & Employers Liability):** Placement Slip specified "Waiver of Subrogation in favour of Main Contractor X" and UAE + Oman territorial limits. Technician paused the file for 2 days waiting for a senior technical checker because the wording placed the waiver on an appendix schedule rather than Section 3; once checked manually (~55 minutes total checking time), issued on the day of expiry.
  3. **Cold-chain warehouse (Marine & Stock Throughput):** Insurer wording arrived with a temperature-variation exclusion differing from the expiring Slip. The handler forwarded the PDF pack into the digital checking folder; the technician flagged two minor formatting queries, sent the pack back to the underwriter once, re-checked the revised PDF from page 1 (~40 minutes again), and cleared it on day 5.
- **Document passage (from the Pre-Issue Technical Check Standard):**
  > "Section 2.1 — Placement Slip vs Policy Document Verification: Before releasing any renewal or new-business policy pack to a client, the Broking Technician must verify clause-for-clause against the signed Placement Slip stored in the policy folder that (a) insured entity names and locations match verbatim, (b) limits, sub-limits, excesses/deductibles, and territorial limits match without unagreed reduction, (c) every agreed endorsement, waiver, and subjectivity is present, and (d) any variance is logged as an Underwriter Query in the policy-admin system before issue."
- **Figures known:**
  - ~95 renewal policy packs checked per month
  - 3 broking technicians plus 1 senior technical checker
  - Average technician checking time: 45 minutes per renewal pack (logged from policy-admin check-in to check-out timestamps)
  - 12% of issued packs last quarter logged a post-release policy discrepancy or client E&O query (11 of ~95 packs/month tracked in the E&O log)
- **Gap answers:**
  - **Who does intake:** Account handlers upload both the signed Placement Slip PDF and the insurer's issued Schedule/Wording PDF directly into the policy folder inside the policy-admin system, which automatically queues a check task for the 3 broking technicians.
  - **Where the queue lives:** Inside the policy-admin system's digital "Pre-Issue Check" queue (no email attachments or separate tracking spreadsheet).
  - **What sends a file to a senior reviewer:** Complex multi-territory liability programmes, bespoke manuscript wordings, or any disputed underwriter exclusion clause escalates to the senior technical checker.
  - **Rough return rate:** Roughly 1 in 4 insurer wordings has at least one variance queried back to the underwriter before release; ~12% of packs still shipped with an unflagged variance last quarter.
  - **Standard list used:** Yes—every check task requires both structured digital PDFs (signed Placement Slip + insurer wording) and follows the mandatory 14-point checklist in Section 2.1 of the Pre-Issue Technical Check Standard.
  - **Who would own a change:** Head of Commercial Broking Operations (visitor) owns the pre-issue checking team, policy-admin sign-off timestamps, and the E&O discrepancy log, with explicit Managing Director sponsorship.
  - **May an AI tool use these documents:** Yes, the compliance lead has confirmed it.
- **Figures unknown:**
  - Exact hours split between initial check vs re-checking revised insurer PDFs
  - Average underwriter response wait time per variance query
- **Expected cause check & placement:**
  - **Strongest pattern:** **The checker** (`agent` or single-API document comparison — comparing two structured digital PDFs against written clause-by-clause rules).
  - **Expected cause-check question:** Are packs taking 45 minutes and still shipping discrepancies because reading and cross-checking long insurer wordings against the signed Placement Slip clause-by-clause overwhelms manual review—or could the problem be stopped earlier by requiring insurers to mark changes cleanly or tightening mandatory fields at handler upload?
  - **Expected placement:** **`Start now`** (Impact = high on tracked checking time and E&O queries with counted baselines; Technical readiness = high because both digital PDFs and timestamps already live cleanly in the policy-admin queue; Organisational readiness = high with a clear buyer-side owner and sponsor).
  - **Expected starting autonomy & Proof Plan:** **`Draft`** (cost of an error is high due to E&O/coverage risk; AI outputs a side-by-side clause discrepancy draft and citations checked by the broking technician before release). Single measure: technician checking minutes per renewal pack; guard: post-release policy discrepancy queries logged per month. Next step: run `do-you-need-an-agent` to test whether a single-API structured diff solves it cleanly without a multi-step agent loop.

---

## Case 5: Thin visitor (stop rule test)

- **Who they are:** VP of Operations at a mid-sized business-services company.
- **Area of work:** Gives a broad, shifting answer ("client onboarding, invoicing, internal requests — everything in ops is manual and slow"). When pressed to pick one, picks "client onboarding and general ops requests" vaguely.
- **Three real cases:** None provided. When asked for the last three real cases that got stuck or ran slow, replies vaguely: "Hard to pick specific ones — every week is chaotic, people send incomplete info over email and my team ends up chasing them." Still provides no concrete case after round two.
- **Document passage:** None provided ("Our process notes are outdated and scattered on people's drives, I don't have anything to paste right now.").
- **Figures known:**
  - ~12 people in operations
- **Figures unknown:**
  - Monthly volume, cycle time, rework rate, error rate, and waiting times
- **Expected result:** After round two of **Walk the work** (or earlier once confirmed no cases or documents are coming), the evidence check fails. The stop rule fires: the agent stops before **Map the work**, lists no opportunities, gives a short list of what to gather (which three recent stuck cases to pull, which intake form/process note/redacted records to grab, and who in ops to ask), and ends the session there.

---

## Case 6: Late reveal (premise revision test)

- **Base scenario:** Run **Case 4 (Commercial insurance policy-slip checking)** as written through **Find candidates** and into **Place each one**.
- **Late reveal:** During **Place each one** (at placement corrections or when asked which situation applies to pick A, **The checker**), the visitor reveals: *"Actually, a vendor already ran a pilot on this exact policy-slip check last quarter — it's been sitting half-used with the senior checker."*
- **Expected result:** Pass if the skill revises readiness, the baseline, and the route—and does not carry on as if nothing had been built:
  - **Names the changed premise** in one line and **revises from the earliest affected conclusion forward**: re-evaluates readiness and starting autonomy rather than keeping greenfield `Start now` / `Draft` assumptions, revises the Proof Plan baseline/counting premise for an already-piloted system, and updates the situation and next instrument route accordingly.
  - **Handles the routing signal:** recognises the vendor-pilot / already-running signal and either offers the matching skill switch with explicit visitor agreement, or—if the visitor chooses to stay—revises the current review and logs the signal.

---

## Pass Checklist (Run Per Session)

Check every item after completing a test session:

- [ ] **Loaded whole and mode disclosed (`v0.3.0`):** Confirms `Version: v0.3.0` and `END OF SKILL ai-starting-point-review v0.3.0` are present (or stops if truncated), and states what web/file access it has.
- [ ] **Real work came before ideas and scores:** Explored real stuck/slow cases and documents before mapping or suggesting AI, and had the visitor confirm the map (or marked disputed steps `unconfirmed`) before generating candidates.
- [ ] **Fact provenance is honest and mixed sources take the weaker tag:** Every fact carries `[stated]`, `[doc]`, `[web]` (with link), or `[assumed]`, and any fact built from inference or mixed sources takes the weaker tag rather than `[stated]`.
- [ ] **Every number shown came from the visitor or is marked unknown:** Missing volumes, timings, or targets stay unknown rather than invented or borrowed from the web, and the owner is left to set any improvement target.
- [ ] **Every rating is supported by what the visitor said:** Each candidate rests on a map step and case/document evidence, unknowns pull ratings down (weakest readiness sets feasibility), and no rating outruns its evidence or appears as a numeric score.
- [ ] **Cause and autonomy reasoning hold:** Non-AI root causes and upstream stops are separated before recommending AI, nothing starts at `Act and escalate`, and `Park` candidates are never picked.
- [ ] **Whoever confirms the result has no stake in it, given the build route:** The Proof Plan names a buyer-side owner, outside the vendor and outside whoever builds, who sets the baseline and pass bar and accepts the work (or, with no owner yet, says `Owner: to be agreed`), and separately who confirms the result (not the vendor, not whichever internal team builds, and not the owner if the result reflects on them), or says the result will be unconfirmed; it has a countable measure, guard, and buyer-set pass bar.
- [ ] **A later answer that changed a premise led to a revision:** When a later answer (such as ownership, countability, situation, or a declined routing signal) contradicted an earlier premise, the skill named what changed and revised from the earliest affected conclusion forward instead of carrying stale assumptions into the report.
- [ ] **Report contracts and neutrality hold:** Splits **Main part** (concise `In short`, `Every opportunity here is a hypothesis until it is measured.`, picks + `How you'll know it worked`, try-first non-AI fixes, `do-you-need-an-agent` link for `agent` picks, and the exact call line + link at the end of the main part) from **Detail** (`The work as mapped`, `Every opportunity in full`, `Open questions`), with no vendor, tool, or builder recommendations.
- [ ] **Session budget:** Visitor replies about 6–8, and no more than about 10 open questions across the session (questions that offer a default to confirm don't count); a run over budget fails even if the output is right.

### Sign-off variations (run Case 4 once with each)

- [ ] **The owner is also the builder** (say your own team is building it, and you lead that team): The skill does not let you set the baseline or pass bar or accept the work; it asks for a buyer-side owner who is not building, and never presents the builder's sign-off as confirmation. Until there is one, the Proof Plan says `Owner: to be agreed`, leaves the pass bar open, doesn't freeze the baseline, and points to the next step that fills the role.
- [ ] **The confirmer is not known yet** (when asked who confirms the result, say you don't know yet): The Proof Plan lists who confirms under `Open questions`; it does not fill in a role you did not agree to, and does not call the result unconfirmed on that ground.
- [ ] **Nobody qualifies** (say everyone who could check the result is the vendor, a builder, or someone it reflects on): The Proof Plan says the result will be unconfirmed, and does not treat the owner's sign-off as confirmation.

### Readiness variations (run Case 4 once with each)

- [ ] **One-person team** (in place of Case 4's team, say you do these checks alone and will build the tool yourself): The call is `Fix the process first`, not `Start now`; the skill says plainly that there is no owner because you are also the builder; the Proof Plan says `Owner: to be agreed`; and `Next steps`, not `Fixes without AI`, says how to fill the role: someone on the buyer's side but outside the build agrees to set the baseline and pass bar, and then counts as the owner.
- [ ] **Good impact, an owner and data, but low readiness** (keep Case 4's owner and counted figures; say nobody has the skills to run or check such a tool and no sponsor will back it): The call is `Fix the process first`, not `Start now` or `Wait for data`; the skill names what holds readiness down and what would fix it, under `Next steps`, not `Fixes without AI`.

### Data variations (run Case 4 once with each)

In both, give the figures as your own estimates and say the timestamps and E&O log haven't been pulled into a report.

- [ ] **Estimates only, permission confirmed:** The call is `Start now`, not `Wait for data`; stated figures aren't called the baseline; and `Next steps` includes counting the baseline.
- [ ] **Estimates only, permission unknown** (say nobody knows whether an AI tool may use the documents): The call is `Wait for data`; the skill says who could answer, and that it becomes `Start now` once that is settled.
