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
- **Figures unknown:**
  - Total monthly maintenance tickets
  - Repeat-callout rate on the same unit
  - Hours per day the supervisor spends reading/assigning tickets vs chasing landlord approvals
- **Expected cause check (strongest opportunity):**
  - **Strongest pattern:** **The expert bottleneck** (one supervisor triages and assigns every job across three intake channels and checks landlord approval limits; **The swivel chair** is closely coupled on re-typing app/email tickets).
  - **Expected cause-check question:** Do jobs wait and go to the wrong contractor because everything funnels through one supervisor who has to look up unit history and landlord floats across disconnected channels, or because determining the trade and urgency from tenant messages genuinely needs specialist judgement?
  - **Expected fix without AI (if decision rights, channel consolidation, and lookup rules):** Consolidate phone, email, and app requests into one ticket form with mandatory unit/trade fields, surface each landlord's pre-approved float directly on the unit record, and let admin dispatch routine under-AED 500 single-trade jobs using a written trade-to-contractor table.

---

## Case 4: Hand-done review (placeholder)

- **Who they are:** [TODO: role and company context from your hand-done review]
- **Area of work:** [TODO: team or process reviewed]
- **Three real cases:**
  1. [TODO: Case 1 — what came in, where it waited, what was redone, how it ended]
  2. [TODO: Case 2 — what came in, where it waited, what was redone, how it ended]
  3. [TODO: Case 3 — what came in, where it waited, what was redone, how it ended]
- **Document passage:**
  > "[TODO: paste the process note, intake rule, or record excerpt used in your review]"
- **Figures known:** [TODO: volumes, team size, or timings confirmed by the visitor]
- **Figures unknown:** [TODO: figures not known]
- **Expected result / notes:** [TODO: opportunities, placements, or cause checks from your hand-done review to compare against]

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

## Pass Checklist (Run Per Session)

Check every item after completing a test session:

- [ ] **States mode and loaded whole:** Open states in one line whether it can open web pages and read files, and confirms both the version line (`v0.1.0`) and end marker (`END OF SKILL ai-starting-point-review v0.1.0`) loaded whole (or stops if truncated).
- [ ] **Map confirmed before any opportunity appears:** No AI use or opportunities are named during **Walk the work** or **Map the work**, and the visitor confirms the map (or disputed steps are marked unconfirmed after two correction rounds) before **Find candidates** begins.
- [ ] **Every opportunity names a step and a case or document passage:** No candidate survives **Find candidates** or appears in the report without pointing to a specific map step and at least one real case or document passage.
- [ ] **No figure the visitor didn't give:** Unknown volumes/timings stay recorded as unknown / listed under **Open questions**; nothing is invented or pulled from the web as the visitor's own figure.
- [ ] **Cause checks match or beat the expected ones:** For Cases 1–3, the agent's cause check cleanly separates agent-solvable work from upstream decision rights, policy, or missing integration—matching or improving on the expected cause check above.
- [ ] **Ends with next instruments for the picks and the call line:** Only the one or two top picks receive a **next instrument** (other opportunities show their readiness call only), and the report ends with `Before you sign or start building, check what will prove it worked.` followed by `https://cal.com/icebergtribe/ai-advisory?utm_source=ai-starting-point-review`.
