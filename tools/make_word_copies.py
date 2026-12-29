#!/usr/bin/env python3
"""Write Word copies of the pages you send and of the contract drafts.

Run from the repository folder after you change one of the source files:

    python3 tools/make_word_copies.py

It needs pandoc. For each file in the list below it removes the founder-only
"Notes for you" section, then writes a .docx next to the others in the output
folder. The Markdown file stays the master copy: edit that, then run this.

It writes nothing if somebody changed one of the copies in Word, so that no
change is lost.
"""

import pathlib
import re
import subprocess
import sys
import tempfile
import zipfile

REPO = pathlib.Path(__file__).resolve().parent.parent
STANDARD = REPO / "tools" / "word-reference.docx"
COMPACT = REPO / "tools" / "word-reference-compact.docx"

# (source, output, style sheet). COMPACT is for pages meant to fit on one sheet.
COPIES = [
    ("sales/audit-one-page.md", "sales/word/audit-one-page.docx", COMPACT),
    ("sales/working-session-what-to-bring.md", "sales/word/working-session-what-to-bring.docx", COMPACT),
    ("launch_kit/2-price-sheet.md", "sales/word/price-sheet.docx", COMPACT),
    ("contracts/working-session-terms.md", "contracts/word/working-session-terms.docx", STANDARD),
    ("contracts/services-agreement.md", "contracts/word/services-agreement.docx", STANDARD),
    ("contracts/audit-statement-of-work.md", "contracts/word/audit-statement-of-work.docx", STANDARD),
    ("contracts/data-handling-statement.md", "contracts/word/data-handling-statement.docx", COMPACT),
]

NOTES = re.compile(r"\n---\s*\n+## Notes for you \(delete before sending\).*\Z", re.DOTALL)


def properties(path):
    """What a program writes about itself into a Word file. This script leaves the style sheet's; Word and Google Docs do not."""
    try:
        with zipfile.ZipFile(path) as word:
            return word.read("docProps/app.xml")
    except (zipfile.BadZipFile, KeyError):  # locked with a password, or saved by a program that writes none
        return None


def main():
    for reference in (STANDARD, COMPACT):
        if not reference.is_file():
            sys.exit(f"Missing {reference}. Run tools/build_word_reference.py first.")
    changed = [output for _, output, reference in COPIES
               if (REPO / output).is_file() and (REPO / output).stat().st_size and properties(REPO / output) != properties(reference)]
    if changed:
        sys.exit(f"Nothing was written, because somebody changed these copies in Word or another program: {', '.join(changed)}. "
                 "Save each one under another name, delete it here, then run this again.")
    for source, output, reference in COPIES:
        text = (REPO / source).read_text(encoding="utf-8")
        if "## Notes for you" in text and not NOTES.search(text):
            sys.exit(f"{source}: the 'Notes for you' section is not in the expected form")
        text = NOTES.sub("\n", text)
        target = REPO / output
        target.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile("w", suffix=".md", encoding="utf-8", delete=False) as handle:
            handle.write(text)
            temp = handle.name
        try:
            subprocess.run(
                ["pandoc", temp, "--from", "markdown-smart", "--to", "docx",
                 "--reference-doc", str(reference), "--output", str(target)],
                check=True,
            )
        finally:
            pathlib.Path(temp).unlink()
        print(f"wrote {output}")


if __name__ == "__main__":
    main()
