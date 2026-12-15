"""Insert shared/routing.md into every skill's SKILL.md before its end marker."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ROUTING_PATH = ROOT / "shared" / "routing.md"
SKILLS_DIR = ROOT / "skills"
END_MARKER_RE = re.compile(r"(?:\r?\n)+(END OF SKILL [^\r\n]+)\s*$")
EXISTING_ROUTING_RE = re.compile(r"(?:\r?\n)+(?:---\r?\n+)?## Routing\r?\n.*$", re.DOTALL)


def render_routing_section(raw: str) -> str:
    """Promote heading levels for embedding as ## Routing inside a SKILL.md."""
    lines: list[str] = []
    for line in raw.strip().splitlines():
        if line == "# Routing":
            lines.append("## Routing")
        elif line.startswith("## "):
            lines.append("#" + line)
        else:
            cleaned = line.replace(
                " Any skill may include or follow this section as its `## Routing` section.",
                "",
            )
            lines.append(cleaned)
    return "\n".join(lines).strip()


def update_skill(skill_path: Path, routing_section: str) -> bool:
    """Insert or refresh the ## Routing section in one SKILL.md file."""
    original = skill_path.read_text(encoding="utf-8")
    newline = "\r\n" if "\r\n" in original else "\n"

    end_marker: str | None = None
    body = original
    marker_match = END_MARKER_RE.search(body)
    if marker_match:
        end_marker = marker_match.group(1)
        body = body[: marker_match.start()]

    body = EXISTING_ROUTING_RE.sub("", body).rstrip()
    rendered = routing_section.replace("\n", newline)

    parts = [body, f"---{newline}{newline}{rendered}"]
    if end_marker is not None:
        parts.append(end_marker)

    updated = f"{newline}{newline}".join(parts) + newline
    if updated == original:
        return False

    skill_path.write_text(updated, encoding="utf-8")
    return True


def main() -> int:
    routing_section = render_routing_section(ROUTING_PATH.read_text(encoding="utf-8"))
    skill_files = sorted(SKILLS_DIR.glob("*/SKILL.md"))
    changed = 0
    for skill_path in skill_files:
        if update_skill(skill_path, routing_section):
            changed += 1
            print(f"updated {skill_path.relative_to(ROOT).as_posix()}")
    print(f"Processed {len(skill_files)} skills ({changed} updated).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
