#!/usr/bin/env python3
"""Package each starter skill as a ZIP file that can be uploaded in the Claude app.

Run from the repository folder:

    python3 practice_lab/make_skill_zips.py

It reads every folder in .claude/skills/ and writes one ZIP per skill to
practice_lab/skill-zips/. Each ZIP holds the skill folder at its root, with
SKILL.md inside it, which is the layout Anthropic's help pages asked for when
they were read on December 27, 2026.

Run it again after you change a SKILL.md, so that the ZIP files stay in step.
It needs Python 3 and nothing else.
"""

import pathlib
import re
import sys
import zipfile

REPO = pathlib.Path(__file__).resolve().parent.parent
SKILLS = REPO / ".claude" / "skills"
OUT = REPO / "practice_lab" / "skill-zips"

# Keys the Claude app accepted at the top of SKILL.md when the format was checked.
ALLOWED_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
# A fixed date, so that the same SKILL.md always gives the same ZIP file.
FIXED_DATE = (2026, 12, 27, 0, 0, 0)


def read_frontmatter(text, where):
    """Return the key and value pairs between the two --- lines at the top."""
    lines = text.split("\n")
    if lines[0].strip() != "---":
        sys.exit(f"{where}: the first line must be ---")
    try:
        end = lines[1:].index("---") + 1
    except ValueError:
        sys.exit(f"{where}: no closing --- line")
    pairs = {}
    for line in lines[1:end]:
        if not line.strip() or line.startswith((" ", "\t")):
            continue
        key, _, value = line.partition(":")
        pairs[key.strip()] = value.strip()
    return pairs


def check(folder, text):
    where = f"{folder.name}/SKILL.md"
    pairs = read_frontmatter(text, where)
    unknown = set(pairs) - ALLOWED_KEYS
    if unknown:
        sys.exit(f"{where}: keys the upload may reject: {sorted(unknown)}")
    name = pairs.get("name", "").strip("\"'")
    description = pairs.get("description", "").strip("\"'")
    if name != folder.name:
        sys.exit(f"{where}: name '{name}' must match the folder name '{folder.name}'")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        sys.exit(f"{where}: name must be lowercase letters, digits and hyphens, 64 characters at most")
    if "claude" in name or "anthropic" in name:
        sys.exit(f"{where}: name must not contain 'claude' or 'anthropic'")
    if not description or len(description) > 1024:
        sys.exit(f"{where}: description must be 1 to 1,024 characters (found {len(description)})")
    if "<" in description or ">" in description:
        sys.exit(f"{where}: description must not contain angle brackets")


def main():
    folders = sorted(p for p in SKILLS.iterdir() if (p / "SKILL.md").is_file())
    if not folders:
        sys.exit(f"No skills found in {SKILLS}")
    OUT.mkdir(parents=True, exist_ok=True)
    for folder in folders:
        text = (folder / "SKILL.md").read_text(encoding="utf-8")
        check(folder, text)
        target = OUT / f"{folder.name}.zip"
        with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
            for path in sorted(folder.rglob("*")):
                if path.is_file() and not path.name.startswith("."):
                    info = zipfile.ZipInfo(f"{folder.name}/{path.relative_to(folder).as_posix()}", FIXED_DATE)
                    info.compress_type = zipfile.ZIP_DEFLATED
                    info.external_attr = 0o644 << 16
                    archive.writestr(info, path.read_bytes())
        print(f"wrote {target.relative_to(REPO)}")


if __name__ == "__main__":
    main()
