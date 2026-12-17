"""Insert shared/principles.md and shared/routing.md into every skill's SKILL.md just before its end marker."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PRINCIPLES_PATH = ROOT / "shared" / "principles.md"
ROUTING_PATH = ROOT / "shared" / "routing.md"
SKILLS_DIR = ROOT / "skills"
END_MARKER_RE = re.compile(r"(?:\r?\n)+(END OF SKILL [^\r\n]+)\s*$")
EXISTING_ROUTING_RE = re.compile(r"(?:\r?\n)+(?:---\r?\n+)?## Routing\r?\n.*$", re.DOTALL)
EXISTING_PRINCIPLES_RE = re.compile(r"(?:\r?\n)+(?:---\r?\n+)?## Shared principles\r?\n.*$", re.DOTALL)
VERSION_RE = re.compile(r"^Version:\s*(v\d+\.\d+\.\d+)\s*$", re.MULTILINE)


def render_shared_section(raw: str) -> str:
    """Shift heading levels down one level for embedding inside a SKILL.md."""
    lines: list[str] = []
    for line in raw.strip().splitlines():
        if re.match(r"^#{1,5}\s", line):
            lines.append("#" + line)
        else:
            cleaned = line.replace(
                " Any skill may include or follow this section as its `## Routing` section.",
                "",
            )
            lines.append(cleaned)
    return "\n".join(lines).strip()


def update_skill(skill_path: Path, principles_section: str, routing_section: str) -> bool:
    """Insert or refresh ## Shared principles, ## Routing, and synced end marker in one SKILL.md file."""
    original = skill_path.read_text(encoding="utf-8")
    newline = "\r\n" if "\r\n" in original else "\n"
    skill_name = skill_path.parent.name

    version_match = VERSION_RE.search(original)
    if not version_match:
        raise ValueError(f"{skill_path} is missing a top-level 'Version: vX.Y.Z' line")
    end_marker = f"END OF SKILL {skill_name} {version_match.group(1)}"

    body = END_MARKER_RE.sub("", original)
    body = EXISTING_ROUTING_RE.sub("", body)
    body = EXISTING_PRINCIPLES_RE.sub("", body).rstrip()
    rendered_principles = principles_section.replace("\n", newline)
    rendered_routing = routing_section.replace("\n", newline)

    updated = (
        f"{newline}{newline}".join(
            [
                body,
                f"---{newline}{newline}{rendered_principles}",
                f"---{newline}{newline}{rendered_routing}",
                end_marker,
            ]
        )
        + newline
    )
    if updated == original:
        return False

    skill_path.write_text(updated, encoding="utf-8")
    return True


def main() -> int:
    principles_section = render_shared_section(PRINCIPLES_PATH.read_text(encoding="utf-8"))
    routing_section = render_shared_section(ROUTING_PATH.read_text(encoding="utf-8"))
    skill_files = sorted(SKILLS_DIR.glob("*/SKILL.md"))
    changed = 0
    for skill_path in skill_files:
        if update_skill(skill_path, principles_section, routing_section):
            changed += 1
            print(f"updated {skill_path.relative_to(ROOT).as_posix()}")
    print(f"Processed {len(skill_files)} skills ({changed} updated).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
