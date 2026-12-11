# Boardroom AI Skills

There is a gap between what executives are being told about AI and what they can actually verify.

Vendors demo capability that doesn't survive contact with operations. Consultants publish adoption frameworks that describe a different organisation than the one you run. Boards ask questions nobody has clean answers to. And somewhere in the middle, senior executives are expected to have a position — on timelines, on investment, on risk — that they were never equipped to form.

This repo is for that gap.

These are skills for [Claude](https://claude.ai) — small, precise prompts that help you think through the decisions AI is forcing on you. They are not productivity tools. They are **epistemic tools**: designed for a moment when the hardest part of your job is knowing what to believe, who to trust, and what questions you're not being asked.

---

## The Problem These Skills Exist For

The result is a specific kind of confusion that is hard to name out loud:

- You've seen enough AI demos to be skeptical, but not enough deployed AI
  to know what skepticism is warranted
- Your board wants an AI strategy, but nobody in the room has defined what
  that means operationally  
- Your teams are divided — some are genuinely ahead, some are performing
  readiness — and you can't tell which is which
- Vendors are presenting solutions to problems you haven't confirmed you have
- You're being asked to make commitments on a timeline that doesn't match
  your organisation's actual capacity to absorb change

These skills are for the executive who is frustrated by that confusion. They won't tell you to adopt AI faster. Some of them will tell you why you're moving too fast. All of them will tell you what is actually in front of you.

That is what most AI advice for executives is not designed to do.

---

## How to Use These Skills

Each skill lives in its own folder as `skills/<skill-name>/SKILL.md`. To use one:

1. Open [Claude](https://claude.ai), or the AI assistant you already use
2. Copy the contents of the skill's `SKILL.md` file
3. Paste it at the start of a new conversation
4. Follow the prompts

If you use Claude Code, you can instead copy a skill's folder into `~/.claude/skills/` so it loads on its own when the situation comes up (multi-file skills like `do-you-need-an-agent` include `references/` and `examples/` loaded progressively as needed).

No setup required. No data leaves your conversation. You don't need a technical background — you need the problem the skill is designed for.

### Buying-Cycle Sequence

1. [**ai-strategy-brief**](skills/ai-strategy-brief/SKILL.md) — *Should we fund this problem?*
2. [**do-you-need-an-agent**](skills/do-you-need-an-agent/SKILL.md) — *What class of system actually solves it?* (Run before approving an agent pilot, RFP, or comparing vendors.)
3. [**build-buy-partner**](skills/build-buy-partner/SKILL.md) — *How should we source and contract it?* (Run only after the system class is locked.)

---

## Skills

### Pressure — Where Executives Actually Live

Before strategy, there is the moment of pressure: the board question you weren't ready for, the vendor demo that felt impressive but unverifiable, the internal divide you can't quite name. These skills are for that moment.

| Skill | What it does |
|---|---|
| [**name-the-pressure**](skills/name-the-pressure/SKILL.md) | Surface the exact form your AI adoption pressure is taking — board mandate, competitive signal, internal fracture, vendor migration, talent pressure — before you're required to respond publicly. Each type requires a different response. Most executives are responding to all of them at once without naming them separately. |
| [**ai-theatre-detector**](skills/ai-theatre-detector/SKILL.md) | After a vendor pitch, internal proposal, or board presentation: run a structured diagnostic across six dimensions to distinguish genuine AI capability from performance. Produces a calibrated verdict and the one question to ask before any further engagement. |
| [**vendor-interrogation**](skills/vendor-interrogation/SKILL.md) | Generate the questions that cut through the demo. Most AI vendor meetings are structured to answer questions you didn't ask. This skill generates the ones you should have asked — organised by the moment in the meeting when they land hardest. |

---

### Strategy — The Decision Layer

| Skill | What it does |
|---|---|
| [**board-narrative**](skills/board-narrative/SKILL.md) | Turn your current AI posture into a coherent narrative for a board or investor audience. Structured around four distinct narrative postures — Deliberate Progression, Informed Caution, Active Reorientation, Foundation Building — so you're not inventing the frame from scratch. |
| [**ai-strategy-brief**](skills/ai-strategy-brief/SKILL.md) | Produce a one-page internal brief using a three-column structure: what you're doing, what you've decided not to do, and what you're deferring and why. The discipline of completing all three columns is the strategy. |
| [**ai-starting-point-review**](skills/ai-starting-point-review/SKILL.md) | Starting-point diagnostic: walks through one area of a visitor's work from real cases to map the workflow, find where AI agents could fit, separate non-AI fixes, score readiness and autonomy, write a buyer-owned Proof Plan, and escalate agent candidates to `do-you-need-an-agent`. |
| [**do-you-need-an-agent**](skills/do-you-need-an-agent/SKILL.md) | Pre-commit architecture gate: tests whether a proposed "AI agent" should actually be plain code, classical ML, an OR solver, or a single API call—and if an agent is justified, scores technical and commercial fit before approving a build or RFP. |
| [**build-buy-partner**](skills/build-buy-partner/SKILL.md) | Structured framework for deciding whether to build AI capability internally, buy it from a vendor, or access it through a partnership — calibrated to the specific dynamics of AI: rapid depreciation, vendor lock-in risk, talent scarcity, and the difference between commodity and strategic capability. |

---

### Organisation — The People Layer

| Skill | What it does |
|---|---|
| [**ai-readiness-read**](skills/ai-readiness-read/SKILL.md) | Four-dimension assessment that surfaces your organisation's actual AI readiness — separate from its stated readiness. Identifies genuine capability pockets, maps the priority gaps, and produces the one thing that, if fixed, would most improve your position in the next 6 months. |
| [**change-resistance-map**](skills/change-resistance-map/SKILL.md) | Map the resistance landscape before an AI initiative is announced. Five resistance types — threat, trust, workload, governance, coordination — each with specific signals and specific responses. Most AI initiatives fail here, not in the technology. |

---

### Communication — The Room Layer

| Skill | What it does |
|---|---|
| [**powertalk-ai**](skills/powertalk-ai/SKILL.md) | Five specific moves that shift AI conversation from posture to substance: the honest anchor, the specific claim, the named uncertainty, the calibrated disagreement, and the honest "I don't know." For any high-stakes room where generic AI confidence is the norm and calibrated clarity is the differentiator. |
| [**stakeholder-translation**](skills/stakeholder-translation/SKILL.md) | Translate the same AI position into the specific register of each audience — board, investors, regulators, clients, employees, media — without changing the underlying substance or creating contradictions across versions. |

---

## Who Built This

I'm Dhruv Arora. I run [Iceberg Tribe Advisory](https://advisory.icebergtribe.com), which sits on the buyer's side of AI decisions: before a contract is signed, while a system is built or piloted, and when it comes up for renewal. Before that, I spent years leading large digital transformations and teams of 50+ in regulated financial services.

I built these skills because the executives I talk to are being handed the wrong tools for the problem they have. The problem is not AI literacy. It is **epistemic navigation** — knowing what to believe, in a domain where the incentives of almost every person in the room are misaligned with telling you the truth simply.

If you want to think through what you're navigating — not a pitch, not a proposal, just a conversation — book a free 30-minute call.

→ [Book a call](https://cal.com/icebergtribe/ai-advisory)

---

## Contributing

If you've used these skills and found them useful — or found them wrong — I want to hear from you. The skills improve with contact with the actual problem.

Open an issue or reach out directly.

---

*[MIT License](LICENSE). Use freely. Attribution appreciated but not required.*
