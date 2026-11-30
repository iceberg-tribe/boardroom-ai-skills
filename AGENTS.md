# AGENTS.md

How to work on this repo. For what the skills are and who they're for, see `README.md`.

## Layout

- One skill per folder: `skills/<name>/SKILL.md`.
- The folder name must equal the `name:` in the skill's frontmatter.
- Every `SKILL.md` starts with frontmatter holding `name` and `description`. The description says when to use the skill, including the phrases an executive would actually say.
- Links between skills are relative: `../<name>/SKILL.md`.
- `CONTEXT.md` is the shared vocabulary. Use its terms exactly as defined; add a term there before a skill depends on it.

## Skill names are a public interface

The Iceberg Tribe advisory site pulls these skills at build time, pinned to a release tag, serves them at `/skills/<name>.md`, and maps each name to a client stage.

- Renaming or removing a skill breaks that mapping. Do it only alongside a matching change to the site's stage map, and in a major release.
- When adding, renaming or removing a skill, update the skill table in `README.md` in the same change.

## Releases

- Changes reach the site only through a tag on `main`: `vMAJOR.MINOR`.
- Minor: edits to a skill's content, new skills, README changes.
- Major: a skill renamed or removed, or the layout changed.

## What belongs here

Skills here are public (MIT) and generic: they help an executive think through an AI decision on their own. Iceberg Tribe's own methods and frameworks, including how the AI Starting Point Review reaches its results, stay out of this repo.
