#!/usr/bin/env python3
"""Checks the website folder against the documents it repeats.

    python3 tools/check_website.py

It changes nothing and needs nothing installed. It reports two things:

  Problems      wording, prices, links or files that do not match the sources
  Still to fill the settings a visitor would see as a placeholder

Run it after you change a price, a repeated sentence or the policy template, and
again before you publish the site.
"""
import filecmp
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SITE = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else REPO / "website"
PRICE_SHEET = REPO / "launch_kit" / "2-price-sheet.md"
FREE_FILES = REPO / "content" / "free-files"

# Sentences that must read the same in every document. See CLAUDE.md.
SAME_EVERYWHERE = {
    "what the audit is": "our recurring work reviewed and measured, one workflow built around your own "
                         "procedure and run by your team on live work, a one-page AI policy and a written roadmap",
    "how long the audit takes": "hree weeks, plus a follow-up measurement about 30 days later",
    "the refund": "If the workflow has not run on at least one example by the end of the session, tell me within "
                  "seven days and I will refund the $200.",
    "independence": "is independent and is not affiliated with or endorsed by Anthropic.",
}

# Every kind of data that stays out of a project. See rule 4 in CLAUDE.md.
OFF_LIMITS = ["tax-return information", "Social Security numbers", "government identifiers", "bank account",
              "payroll records with personal identifiers", "health information", "passwords"]

# Wording the business never uses about itself, or that the writing style rules out.
NOT_ALLOWED = {
    "an em dash": "\u2014",
    "an en dash used as a dash": " \u2013 ",
    "an exclamation mark": "!",
    "a claim of status": r"re:(?i)\b(certified|official|officially|trusted by|Anthropic partner)\b",
    "'in daily use'": "in daily use",
    "'I help' before the first client": r"re:\bI help\b",
}

SETTINGS_A_VISITOR_SEES = {
    "yourName": "your name",
    "background": "two sentences about your background",
    "pricesValidFrom": "the month your prices apply from",
}


class Page(HTMLParser):
    """Collects the visible text, the ids and the addresses in one page."""

    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.path, self.parts, self.ids, self.links, self.loads, self.skip = path, [], set(), [], [], 0
        self.feed(path.read_text(encoding="utf-8"))
        self.text = re.sub(r"\s+", " ", "".join(self.parts)).strip()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ("script", "style"):
            self.skip += 1
        elif tag not in ("a", "b", "strong", "em", "i", "span", "abbr", "sup", "code", "time"):
            self.parts.append(" ")
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "a" and attrs.get("href"):
            self.links.append(attrs["href"])
        elif tag != "a" and (attrs.get("src") or attrs.get("href")):
            self.loads.append(attrs.get("src") or attrs["href"])

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def dollars(text):
    return set(re.findall(r"\$\d{1,3}(?:,\d{3})+|\$\d+", text))


def outside(address):
    return re.match(r"(?i)(https?:)?//", address)


def check_links(page, pages, problems):
    for address in page.links + page.loads:
        if outside(address) or address.startswith(("mailto:", "data:")):
            continue
        name, _, anchor = address.partition("#")
        target = (page.path.parent / name).resolve() if name else page.path
        where = page.path.relative_to(SITE)
        if not target.is_file():
            problems.append(f"{where}: the link {address} leads nowhere")
        elif anchor and target in pages and anchor not in pages[target].ids:
            problems.append(f"{where}: the link {address} points at a part of the page that does not exist")


def main():
    home_path = SITE / "index.html"
    if not home_path.is_file():
        sys.exit(f"No page found at {home_path}")
    pages = {path.resolve(): Page(path.resolve()) for path in sorted(SITE.rglob("*.html"))}
    home, problems, missing = pages[home_path.resolve()], [], []

    for name, sentence in SAME_EVERYWHERE.items():
        if sentence not in home.text:
            problems.append(f"index.html: the sentence for {name} is missing or worded differently")
    for item in OFF_LIMITS:
        if item.lower() not in home.text.lower():
            problems.append(f"index.html: the off-limits list does not mention {item}")

    sheet = dollars(PRICE_SHEET.read_text(encoding="utf-8").split("\n---\n")[0])
    for price in sorted(dollars(home.text) - sheet):
        problems.append(f"index.html: the price {price} is not on the price sheet")
    for price in sorted(sheet - dollars(home.text)):
        problems.append(f"index.html: the price {price} is on the price sheet but not on the page")

    for page in pages.values():
        where = page.path.relative_to(SITE)
        for name, pattern in NOT_ALLOWED.items():
            found = re.search(pattern[3:], page.text) if pattern.startswith("re:") else None
            at = found.start() if found else (-1 if pattern.startswith("re:") else page.text.find(pattern))
            if at >= 0:
                problems.append(f"{where}: {name}, in \"...{page.text[max(0, at - 40):at + 40]}...\"")
        for address in page.loads:
            if outside(address):
                problems.append(f"{where}: it loads {address} from another website")
        check_links(page, pages, problems)

    for copy in sorted((SITE / "files").glob("*")):
        source = FREE_FILES / copy.name
        if source.is_file() and not filecmp.cmp(source, copy, shallow=False):
            problems.append(f"files/{copy.name}: older than the one in content/free-files/. Copy that one here.")

    settings_path = SITE / "site-settings.js"
    if settings_path.is_file():
        settings = dict(re.findall(r'^\s*(\w+):\s*"((?:[^"\\]|\\.)*)"', settings_path.read_text(encoding="utf-8"), re.M))
        filled = lambda key: settings.get(key, "").strip() and not re.search(r"[\[\]]", settings[key])
        missing = [f"{what} ({key})" for key, what in SETTINGS_A_VISITOR_SEES.items() if not filled(key)]
        if not filled("email") and not filled("bookingUrl"):
            missing.append("an email address or a booking link (email, bookingUrl)")

    print(f"Checked {len(pages)} page(s) in {SITE}")
    print(f"\nProblems: {len(problems) or 'none'}")
    for problem in problems:
        print(f"  - {problem}")
    if settings_path.is_file():
        print(f"\nStill to fill in site-settings.js: {len(missing) or 'nothing'}")
        for item in missing:
            print(f"  - {item}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
