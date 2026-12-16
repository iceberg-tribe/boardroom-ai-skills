# AGENTS.md

How to work on this repo. For what the skills are and who they're for, see `README.md`.

## Layout

- One skill per folder: `skills/<name>/SKILL.md`. Multi-file skills may also include `references/` and `examples/` subdirectories inside `skills/<name>/` and load them progressively only when the active workflow calls for them.
- The folder name must equal the `name:` in the skill's frontmatter.
- Every `SKILL.md` starts with frontmatter holding `name` and `description`. The description says when to use the skill, including the phrases an executive would actually say.
- Links between skills are relative: `../<name>/SKILL.md`.
- `CONTEXT.md` is the shared vocabulary. Use its terms exactly as defined; add a term there before a skill depends on it.

## Advisory Stance (Global Guardrails)

- **Conflict-free judgment:** Never recommend specific software vendors, consulting firms, or AI platforms.
- **Simplicity first:** Treat autonomy as a cost, not a feature. Default to the simplest deterministic or statistical tool that solves the problem.
- **Executive clarity:** Write for buyers and leaders, not ML researchers. Challenge buzzwords with concrete operational questions.
- **Progressive disclosure:** Do not load reference files or rubrics until the active skill's workflow explicitly calls for them.

## Editing Skills

- **Fix with a principle, not a patch:** When a test fails, fix it with a principle or a stated reason, not a line about the failing case. A new hardcoded phrase or number needs a note on why it must be exact (a contract another skill, the site or the reader depends on).

## Skill Sequence & Routing

Route incoming buying-cycle requests to the right stage:

1. `skills/ai-strategy-brief/SKILL.md` — *Should we fund this problem?* (Use when prioritizing business outcomes, portfolio bets, or strategic value.)
2. `skills/do-you-need-an-agent/SKILL.md` — *What class of system actually solves it?* (Use before approving an AI agent pilot, RFP, or renewal—and before comparing vendors.)
3. `skills/build-buy-partner/SKILL.md` — *How should we source and contract it?* (Use only after the system class is locked.)

If a user jumps straight to vendor selection for an "AI agent" without validating whether an agent is needed, run `do-you-need-an-agent` first.

## Skill names are a public interface

The Iceberg Tribe advisory site pulls these skills at build time, pinned to a release tag, serves them at `/skills/<name>/SKILL.md`, and maps each name to a client stage.

- Renaming or removing a skill breaks that mapping. Do it only alongside a matching change to the site's stage map, and in a major release.
- When adding, renaming or removing a skill, update the skill table in `README.md` in the same change.

## Releases

- Before committing a release, run `uv run --no-project python scripts/build_release.py` to insert `shared/routing.md` into every `skills/*/SKILL.md` just before its end marker.
- Changes reach the site only through a tag on `main`: `vMAJOR.MINOR`.
- Minor: edits to a skill's content, new skills, README changes.
- Major: a skill renamed or removed, or the layout changed.

## What belongs here

Skills here are public (MIT) and generic: they help an executive think through an AI decision on their own. Iceberg Tribe's own methods and frameworks, including how the AI Starting Point Review reaches its results, stay out of this repo.
