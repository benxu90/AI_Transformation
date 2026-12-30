#!/usr/bin/env python3
"""Copies the session terms from the contract to the website.

    python3 tools/make_terms_page.py

contracts/working-session-terms.md is the master copy. This script writes its
clauses into website/session-terms/index.html, without the notes for the lawyer
and for you, so that a business reads the same words it agrees to. It changes only
the part of the page between the two TERMS comments.

Run it after you change the contract, then run: python3 tools/check_website.py
"""
import re
import sys
from html import escape
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
CONTRACT = REPO / "contracts" / "working-session-terms.md"
PAGE = REPO / "website" / "session-terms" / "index.html"
START = "<!-- TERMS START. tools/make_terms_page.py writes this part. Change the contract, not this. -->"
END = "<!-- TERMS END -->"

# What the contract leaves open, and the line in site-settings.js that fills it in.
SETTINGS = {
    "[Your full name]": "abnName",
    "[number]": "abn",
    "[email]": "email",
    "[GST line]": "gstLine",
    "[state or territory]": "homeState",
    "[Your firm]": "firmName",
}


def read(path):
    """The text of a file. A slip that you can mend gets a sentence, not a Python error."""
    try:
        return path.read_text(encoding="utf-8-sig")
    except FileNotFoundError:
        sys.exit(f"{path} is not there. Run this in a copy of the whole repository, with that file in its place. If you renamed "
                 "or removed it on purpose, change its name in the scripts in tools/ too, or take it out there.")
    except UnicodeDecodeError:
        sys.exit(f"{path} is not saved as UTF-8. Save it again with the encoding UTF-8 (in Notepad: File, Save as, "
                 "Encoding), then run this again.")


def paragraphs(contract):
    """The terms themselves: no heading, no notes for the lawyer, nothing below the line."""
    body = re.split(r"\n---\s*\n+## Notes for you", contract)[0]
    body = re.sub(r"\s*`\[LAWYER[^`]*\]`", "", body)
    body = body.replace("*[Optional]* ", "")
    body = re.sub(r"\[(\d+)\]", r"\1", body)  # a number the lawyer may change
    # The page can show a clause title in bold, and no other Markdown: a visitor would read the marks themselves.
    rest = re.sub(r"(?m)\A\s*# .*|^\*Draft.*|^\*\*\d+\. [^*]+\*\*", "", body)
    other = re.search(r"(?m)(?:^\s*(?:[-+] |#+ |\d+\. |---|[>|])|.{0,30}(?:[*`]|\]\(|~~|<[\w/!]|(?<!\w)_{1,3}[^\s_])).{0,40}", rest)
    if other:
        raise ValueError("the page cannot show bold words, italics, lists, tables, links, lines or headings inside a clause. "
                         f'Look at "{other.group().strip()}"')
    found = [" ".join(part.split()) for part in body.split("\n\n")]
    return [part for part in found if part and not part.startswith(("#", "*Draft"))]


def typeset(text):
    """Plain text to HTML, with curly quotation marks and a place for each setting."""
    text = re.sub(r'(^|[\s(\[])"', "\\1\u201c", text).replace('"', "\u201d").replace("'", "\u2019")
    text = escape(text, quote=False)
    for placeholder, name in SETTINGS.items():
        text = text.replace(placeholder, f'<span data-site="{name}">{placeholder}</span>')
    return text


def terms_html(contract):
    """One ruled row for the introduction and one for each clause."""
    rows = []
    for part in paragraphs(contract):
        clause = re.fullmatch(r"\*\*(\d+)\. ([^*]+?)\.?\*\*\.?(?: (.+))?", part)
        if clause:
            number, title, text = clause.groups()
            rows.append((number, title, [text] if text else []))
        elif rows:
            rows[-1][2].append(part)
        else:
            rows.append(("", "", [part]))
    lines = []
    for number, title, texts in rows:
        body = "".join(f'<p class="text">{typeset(text)}</p>' for text in texts)
        if number:
            lines += [f'    <section class="row clause" id="clause-{number}" aria-labelledby="clause-{number}-title">',
                      f'      <h2 class="row-side quiet" id="clause-{number}-title">{number}. {typeset(title)}</h2>',
                      f'      <div class="row-main">{body}</div>',
                      "    </section>"]
        else:
            lines += ['    <div class="row clause">', f'      <div class="row-main">{body}</div>', "    </div>"]
    return "\n".join(lines)


def with_terms(page, contract):
    """The page with the contract's present wording between the two comments."""
    before, start, rest = page.partition(START)
    _, end, after = rest.partition(END)
    if not start or not end:
        raise ValueError("the two TERMS comments are missing from the page")
    return f"{before}{START}\n{terms_html(contract)}\n    {END}{after}"


def main():
    page, contract = read(PAGE), read(CONTRACT)
    try:
        new = with_terms(page, contract)
    except ValueError as problem:
        sys.exit(f"Nothing was changed: {problem}")
    left = sorted(set(re.findall(r"\[[^\]]*\]", " ".join(paragraphs(contract)))) - set(SETTINGS))
    if left:
        print("Still open in the contract, and shown to visitors as it stands: " + ", ".join(left))
    if new == page:
        print("The page already has the contract's wording.")
    else:
        PAGE.write_text(new, encoding="utf-8")
        print(f"Wrote {PAGE.relative_to(REPO)}")


if __name__ == "__main__":
    main()
