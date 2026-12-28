#!/usr/bin/env python3
"""Checks the website folder against the documents it repeats.

    python3 tools/check_website.py

It changes nothing and needs nothing installed. It reports two things:

  Problems      wording, prices, links or files that do not match the sources
  Still to fill what a visitor would see as a placeholder

Run it after you change a price, a repeated sentence or the policy template, and
again before you publish the site.
"""
import filecmp
import re
import sys
import zipfile
from html import unescape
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
                  "seven days and I will refund the $",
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


def first_slip(text):
    """The first line of the settings file that is not `name: "value",`, or 0. One slip makes a browser skip the file."""
    lines = [(number, line.strip()) for number, line in enumerate(text.splitlines(), 1)]
    lines = [(number, line) for number, line in lines if line and not line.startswith("//")]
    for place, (number, line) in enumerate(lines, 1):
        if place in (1, len(lines)):
            fine = line == ("window.SITE_SETTINGS = {" if place == 1 else "};")
        else:
            entry = re.fullmatch(r'\w+:\s*(?:"(?:[^"\\]|\\.)*"|true|false)\s*(,?)\s*(?://.*)?', line)
            fine = entry and (entry[1] or place == len(lines) - 1)
        if not fine:
            return number
    return 0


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

    price_sheet = PRICE_SHEET.read_text(encoding="utf-8").split("\n---\n")[0]
    listed, _, payment = price_sheet.partition("\n## Payment")  # Payment only repeats prices from the table above it
    sheet = dollars(listed)
    for price in sorted(dollars(home.text) - sheet):
        problems.append(f"index.html: the price {price} is not on the price sheet")
    for price in sorted(sheet - dollars(home.text)):
        problems.append(f"index.html: the price {price} is on the price sheet but not on the page")
    for price in sorted(dollars(payment) - sheet):
        problems.append(f"launch_kit/2-price-sheet.md: {price} under Payment is not one of the prices above it")

    # A half-day workshop can cost the same as the audit, so the two lists above can miss an old audit price.
    row = re.search(r"\*\*Audit plus first workflow\*\*.*", price_sheet)
    for audit in dollars(row.group()) if row else ():
        for words in (f"about 30 days later {audit} fixed", f"comes next, for a fixed {audit}.", f"Fixed fee {audit}"):
            if words not in home.text:
                problems.append(f'index.html: the audit costs {audit} on the price sheet, but the page does not say "{words}"')

    # The price sheet is the master copy of the promise to take the session fee off the audit price.
    promise = re.search(r"If you go on to the audit[^.]* \$[\d,]+ comes off its price[^.]*\.", " ".join(price_sheet.split()))
    if promise and promise.group() not in home.text:
        problems.append(f'index.html: the price sheet says "{promise.group()}", but the page does not')
    for where, text in (("index.html", home.text), ("launch_kit/2-price-sheet.md", price_sheet)):
        if not promise and re.search(r"comes off|credited toward|off the first half|less the \$", text):
            problems.append(f'{where}: it takes the session fee off the audit price, but the price sheet does not have the '
                            'sentence "If you go on to the audit, the $[amount] comes off its price."')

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

    settings, missing = {}, []
    filled = lambda key: settings.get(key, "").strip() and not re.search(r"[\[\]]", settings[key])
    settings_path = SITE / "site-settings.js"
    if settings_path.is_file():
        text = settings_path.read_text(encoding="utf-8-sig")
        if first_slip(text):
            problems.append(f"site-settings.js, line {first_slip(text)}: not written the way the site needs, and one slip can "
                            "make a browser skip the whole file. Put each value on one line, between straight double "
                            "quotation marks, with a comma after it.")
        settings = dict(re.findall(r'^\s*(\w+):\s*"((?:[^"\\]|\\.)*)"', text, re.M))
        missing = [f"{what} ({key})" for key, what in SETTINGS_A_VISITOR_SEES.items() if not filled(key)]
        if not filled("email") and not filled("bookingUrl"):
            missing.append("an email address or a booking link (email, bookingUrl)")

    # final.sh takes the name at the bottom of the policy template from the settings.
    policy = SITE / "files" / "ai-acceptable-use-policy-template.docx"
    if policy.is_file():
        with zipfile.ZipFile(policy) as word:
            footers = [word.read(part).decode("utf-8") for part in word.namelist() if part.startswith("word/footer")]
        footer = unescape(re.sub(r"<[^>]+>", "", " ".join(footers)))
        name = next((settings[key].strip() for key in ("firmName", "yourName") if filled(key)), "")
        rebuild = "bash content/free-files/build/final.sh"
        if "[Your firm]" in footer:
            missing.append(f"your name in the policy template. Once it is in the settings, run: {rebuild}")
        elif name and name not in footer:
            problems.append(f'files/{policy.name}: the name at the bottom is not "{name}". Run: {rebuild}')

    print(f"Checked {len(pages)} page(s) in {SITE}")
    print(f"\nProblems: {len(problems) or 'none'}")
    for problem in problems:
        print(f"  - {problem}")
    if settings_path.is_file():
        print(f"\nStill to fill in: {len(missing) or 'nothing'}")
        for item in missing:
            print(f"  - {item}")
        print(f"\nThe facts about Claude were last read on {settings.get('seatPriceCheckedOn')} (seat price) and "
              f"{settings.get('trainingFactCheckedOn')} (data training). Read both again before you publish.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
