#!/usr/bin/env python3
"""Checks the website folder against the documents it repeats, and the prices in everything else that a firm reads.

    python3 tools/check_website.py

It changes nothing and needs nothing installed. It reports two things:

  Problems      wording, prices, links, files or settings that are not right
  Still to fill what a visitor would see as a placeholder

Run it after you change a price, a repeated sentence, the session terms or the
policy template, and again before you put the site online.
"""
import filecmp
import re
import shutil
import subprocess
import sys
import zipfile
from html import unescape
from html.parser import HTMLParser
from pathlib import Path

sys.dont_write_bytecode = True  # leave no __pycache__ folder behind
from make_terms_page import CONTRACT, read, with_terms
from make_word_copies import COPIES, NOTES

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
    "the refund and the consumer law": "This is in addition to your rights under the Australian Consumer Law.",
    "changing or cancelling a session": "You can move or cancel the session up to 24 hours before it starts, and a "
                                        "cancellation in that time is refunded in full. If you cancel later or do not "
                                        "attend, I will move the session once to a new time at no charge. I do not refund "
                                        "a change of mind after that point, because I will have prepared for your session "
                                        "and held the time.",
    "recording": "I record only if you ask for it and everyone on the call has said yes.",
    "clients agreeing first": "A client's records go into an AI tool, or in front of me, only after that client has agreed.",
    "what the regulator says": "The Tax Practitioners Board's guidance of 22 July 2026 says tax practitioners must get each "
                               "client's permission before they pass client information to a third party, which can include "
                               "entering it into an AI tool.",
    "where Claude keeps data": "Anthropic stores data from its Claude apps in the United States. It may process the data in "
                               "other countries too.",
    "no setting in Australia": "I found no setting that keeps it in Australia.",
    "what to take out of a record": "take out at least names, ABNs, ACNs, trading names, addresses, phone numbers, email "
                                    "addresses and account numbers, in the file name and the header rows too.",
    "a doubtful record": "If in doubt, treat it as that client's record.",
    "what the founder is not": "Not a registered tax agent or BAS agent",
    "tax and GST": "Your firm's registered agent decides every tax and GST rule and checks the work.",
    "independence": "is independent and is not affiliated with or endorsed by Anthropic.",
}

# Where the main page states each price. {0} and {1} are the amounts in that row of the price sheet.
PRICE_PLACES = {
    "Working session": ("90 minutes {0}", "Paid at booking Fee {0}"),
    "Audit plus first workflow": ("about 30 days later {0} fixed", "comes next, for a fixed {0}.", "Fixed fee {0}"),
    "Rollout": ("{0} to {1} fixed and quoted", "quoted after the audit {0} to {1}"),
    "Care plan": ("Monthly {0} to {1} a month", "Monthly fee {0} to {1}"),
    "Team workshop": ("{0} or {1} half day or full day", "Half day {0} Full day {1}"),
}

# Amounts that are not your prices. $110 is a public program's fee, in the conversation guide. Add others, such as a limit that
# a lawyer sets, like this: {"$110", "$10,000"}
OTHER_AMOUNTS = {"$110"}

# A firm reads what starts with ">" in these files, and hears the answers in the conversation guide. The rest are your own notes.
MESSAGES = ("sales/booking-setup.md", "sales/conversation-guide.md", "sales/outreach-messages.md", "sales/working-session-runsheet.md")

# The shared sentences that the session terms repeat too.
IN_THE_TERMS = ("the refund", "the refund and the consumer law", "changing or cancelling a session", "recording",
                "where Claude keeps data", "tax and GST")

# Every kind of information that stays out of a project. See rule 4 in CLAUDE.md.
OFF_LIMITS = ["Tax file numbers", "Identity documents and their numbers", "Tax returns, notices of assessment and other ATO records",
              "Full bank account and card numbers", "Payroll files with personal details", "Health information",
              "Passwords, one-time codes, and myID or ATO logins", "Anything about a suspicious matter report"]

# Wording the business never uses about itself, or that the writing style rules out.
NOT_ALLOWED = {
    "an em dash": "\u2014",
    "an en dash used as a dash": " \u2013 ",
    "an exclamation mark": "!",
    "a claim of status": r"re:(?i)\b(certified|official|officially|trusted by|approved by Anthropic|(Anthropic|Claude) partner)\b",
    "'in daily use'": "in daily use",
    "'I help' before the first client": r"re:\b(I|We) help\b",
    "wording that could deny a firm its consumer rights": r"re:(?i)\bno refunds?\b|\b(non-?|not )refundable\b",
    "a word from the American version": r"re:\b(?i:attorneys?|Social Security|HIPAA|QuickBooks|sales tax|CPA firms?)\b|\bIRS\b",
    "a word that promises too much about a client's record": r"re:(?i)\bde-?identified\b",
    "an American spelling": r"re:(?i)\b(?:organiz|specializ|summariz|recogniz|analyz|customiz|prioritiz)\w*|"
                            r"\b(?!(?:cap|down|mid|out|over|re)?siz|priz|seiz)\w+(?:iz|yz)(?:e[drs]?|ing|ations?)\b|"
                            r"\b(?:center|behavior|color|labor|toward|canceled|fulfill|enroll|judgment)\b",
    "a date that is not written like 29 December 2026": r"re:(?<!\d\s)\b(?:January|February|March|April|May|June|July|August|September|October|"
                                   r"November|December|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sept?|Oct|Nov|Dec)\.? \d{1,2}\b|"
                                   r"\b\d{1,2}/\d{1,2}/\d{2,4}\b",
}

SETTINGS_A_VISITOR_SEES = {
    "yourName": "your name",
    "background": "two sentences about your background",
    "pricesValidFrom": "the month your prices apply from",
    "gstLine": "a line saying whether GST is added",
    "email": "an email address, which a firm needs to ask a question or claim the refund",
}

# Needed once a firm can book, online or by email, because it agrees to the terms when it books.
SETTINGS_IN_THE_TERMS = {
    "abnName": "the name on your ABN record",
    "abn": "your ABN",
    "homeState": "the state or territory whose law applies",
    "sessionTermsFrom": "the day the session terms start, once a lawyer has read them",
}

# What some settings must look like. The rest are text, and follow the wording rules above.
A_WEB_ADDRESS = (r"(?i)(https?://)?[^\s@/:]+\.[^\s@/]+(/\S*)?(?<![.,;:])", "a web address")
A_DATE = (r"(\d{1,2} )?(January|February|March|April|May|June|July|August|September|October|November|December) \d{4}",
          'a date such as "1 February 2027" or "January 2027"')
SHAPES = {
    "bookingUrl": A_WEB_ADDRESS,
    "reviewCallUrl": A_WEB_ADDRESS,
    "youtubeUrl": A_WEB_ADDRESS,
    "email": (r"(mailto:)?[^\s@,;]+@[^\s@,;]+\.[^\s@,;]+(?<!\.)", "an email address"),
    "pricesValidFrom": A_DATE,
    "sessionTermsFrom": A_DATE,
    "seatPriceCheckedOn": A_DATE,
    "trainingFactCheckedOn": A_DATE,
    "abn": (r"(\d ?){10}\d", "the 11 digits of an ABN"),
    "takenAnthropicCourse": (r"(?i)true|false", "true or false"),
    "gstLine": (r"I am not registered for GST, so no GST is added\.|Prices include GST\.", "one of the two lines in the file"),
}


class Page(HTMLParser):
    """Collects the visible text, the ids, the addresses and the language of one page."""

    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.path, self.parts, self.ids, self.links, self.loads, self.skip, self.lang = path, [], set(), [], [], 0, ""
        self.source = read(path)
        self.feed(self.source)
        self.text = re.sub(r"\s+", " ", "".join(self.parts)).strip()
        self.plain = self.text.replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"')
        # What stands between quotation marks: the whole scorecard, and the descriptions for search engines and link previews
        rest = re.sub(r' (?:class|style)="[^"]*"', "", self.source)
        self.quoted = " | ".join(text for text in re.findall(r'"([^"\n]*)"', rest) if " " in text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "html":
            self.lang = attrs.get("lang", "")
        if tag in ("script", "style"):
            self.skip += 1
        elif tag not in ("a", "b", "strong", "em", "i", "span", "abbr", "sup", "code", "time"):
            self.parts.append(" ")
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "a" and attrs.get("href"):
            self.links.append(attrs["href"])
        elif tag != "a" and attrs.get("rel") not in ("canonical", "me") and (attrs.get("src") or attrs.get("href")):
            self.loads.append(attrs.get("src") or attrs["href"])

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def dollars(text):
    """Every amount, except insurance cover such as "$1 million". "US$25" and "$25" are two different amounts."""
    return set(re.findall(r"(?:US)?\$(?:\d{1,3}(?:,\d{3})+|\d+)(?![\d,.]*\smillion)", text))


def outside(address):
    return re.match(r"(?i)(https?:)?//", address)


def check_links(page, pages, problems):
    for address in page.links + page.loads:
        if outside(address) or address.startswith(("mailto:", "tel:", "sms:", "data:")):
            continue
        name, _, anchor = address.partition("#")
        name = name.partition("?")[0]  # "?v=2" after a name still asks for the same file
        target = (page.path.parent / name).resolve() if name else page.path
        where = page.path.relative_to(SITE)
        if not target.is_file():
            problems.append(f"{where}: the link {address} leads nowhere")
        elif anchor not in ("", "top") and target in pages and anchor not in pages[target].ids:
            problems.append(f"{where}: the link {address} points at a part of the page that does not exist")


def check_styles(problems):
    """Fonts and pictures that a style names must be in this folder: the site loads nothing from other websites."""
    for path in sorted([*SITE.rglob("*.css"), *SITE.rglob("*.html")]):
        for address in re.findall(r"""url\(\s*["']?([^"')]+)""", read(path)):
            where = path.relative_to(SITE)
            if outside(address):
                problems.append(f"{where}: its styles load {address} from another website")
            elif not address.startswith(("data:", "#")) and not (path.parent / address).is_file():
                problems.append(f"{where}: its styles name {address}, which is not there")


def check_scripts(page, problems):
    """One missing comma stops a whole page. Only Node can tell, so a computer without it skips this."""
    node = shutil.which("node")
    for script in re.findall(r"<script>(.*?)</script>", page.source, re.S) if node else []:
        test = subprocess.run([node, "--check", "-"], input=script, capture_output=True, text=True, encoding="utf-8")
        if test.returncode:
            number, near = re.search(r":(\d+)\n(.*)", test.stderr).groups()
            line = page.source[:page.source.index(script)].count("\n") + int(number)
            problems.append(f"{page.path.relative_to(SITE)}: a slip in its script stops the page. Look at line {line} and the "
                            f"lines just above it: {near.strip()[:90] or 'the script ends too early'}")


def is_abn(text):
    """Every ABN passes this sum, so a mistyped one almost never does."""
    digits = [int(digit) for digit in text if digit.isdigit()]
    weights = (10, 1, 3, 5, 7, 9, 11, 13, 15, 17, 19)
    return len(digits) == 11 and (sum(d * w for d, w in zip(digits, weights)) - 10) % 89 == 0


def check_firm_pages(prices, gst_line, problems):
    """The prices and the GST line in the pages, contracts and messages for firms, and in the Word copies."""
    amounts = lambda text: dollars(text.replace("$[", "$"))  # the statement of work writes $[3,900]
    typed = lambda text: set(re.findall(SHAPES["gstLine"][0], " ".join(text.split())))
    texts = {source: NOTES.sub("", read(REPO / source)) for source, _, _ in COPIES}
    for source, copy, _ in COPIES:
        rebuild = "Run: python3 tools/make_word_copies.py"
        if not zipfile.is_zipfile(REPO / copy):
            problems.append(f"{copy} is not there, or it is not a Word file. {rebuild}")
            continue
        with zipfile.ZipFile(REPO / copy) as word:
            text = re.sub(r"</w:p>|<w:(?:br|tab)\b[^>]*>", "\n", word.read("word/document.xml").decode("utf-8"))
        text = unescape(re.sub(r"<[^>]+>", "", text))
        if amounts(text) != amounts(texts[source]) or typed(text) != typed(texts[source]):
            problems.append(f"{copy}: its prices or its GST line are not the ones in {source}. {rebuild}")
    for name in (*MESSAGES, "CLAUDE.md"):
        text = read(REPO / name)
        said = re.findall(r'(?m)^(?:>|\*\*").*(?:\n.+)*', text)  # a message, or a question with its answer
        # The refund and the credit hold the session's fee. They also stand in CLAUDE.md.
        texts[name] = "\n".join(said + re.findall(r"(?:refund the|on to the audit, the) \$[\d,]*\d", text))
    for name, text in texts.items():
        other = (". If it is not one of your prices, such as a limit that a lawyer set, add it to OTHER_AMOUNTS near the top of "
                 "tools/check_website.py" if name.startswith(("contracts/", "sales/conversation-guide")) else "")
        for price in sorted(amounts(text) - prices):
            problems.append(f"{name}: the price {price} is not in the table on the price sheet{other}")
        for line in sorted(typed(text) - {gst_line}) if gst_line else ():
            problems.append(f'{name}: it says "{line}", but gstLine in site-settings.js says "{gst_line}"')


def check_settings(settings, filled, sheet, problems):
    """The founder types these by hand, so look for the slips that a visitor would see."""
    for key, value in settings.items():
        value = " ".join(value.split())  # a browser shows several spaces as one, too
        shape, what = SHAPES.get(key, ("", ""))
        if not filled(key):
            if value:
                problems.append(f"site-settings.js: {key} has a square bracket in it, so the site leaves it out")
            continue
        if shape and not re.fullmatch(shape, value):
            problems.append(f'site-settings.js: {key} is "{value}", which is not {what}')
        elif shape and re.search(r"(?i)\bexample\.(com|net|org)\b", value):
            problems.append(f'site-settings.js: {key} is still a stand-in, "{value}". Put the real one in, or leave it empty.')
        elif key == "abn" and not is_abn(value):
            problems.append(f'site-settings.js: {value} is not a number that an ABN can have. Check it against your ABN record.')
        for name, pattern in NOT_ALLOWED.items():
            found = not shape and re.search(pattern[3:] if pattern.startswith("re:") else re.escape(pattern), value)
            if found and not (name == "an American spelling" and key.endswith("Name")):  # a person or a firm can be called that
                problems.append(f'site-settings.js: {name}, "{found.group()}", in {key}')
    # A round price with GST on top can be divided by 11: $300 becomes $330. So can $5,500, the price planned for the audit,
    # before GST is added, so it counts as a price without GST. "US$" prices are Anthropic's own.
    prices = sorted(int(price[1:].replace(",", "")) for price in sheet if price.startswith("$"))
    left = ", ".join(f"${price:,}" for price in prices if price % 11 or price == 5500)
    line = settings.get("gstLine", "").strip()
    if line == "Prices include GST." and left:
        problems.append(f"site-settings.js: gstLine says that prices include GST, but the price sheet still has {left}. Change every "
                        "price there to its total with GST, which is 10% more: $100 becomes $110. A price that already includes "
                        "GST can stay, such as a total that you rounded yourself.")
    elif line.startswith("I am not registered") and prices and not left:
        problems.append("site-settings.js: gstLine says that no GST is added, but every price on the price sheet looks like a total "
                        'with GST. If you are registered, change gstLine to "Prices include GST."')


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
        if sentence not in home.plain:
            problems.append(f"index.html: the sentence for {name} is missing or worded differently")
    for item in OFF_LIMITS:
        if f"<li>{item}".lower() not in home.source.lower():
            problems.append(f"index.html: the off-limits list does not mention {item}")

    price_sheet = read(PRICE_SHEET).split("\n---\n")[0]
    sheet = dollars(price_sheet.partition("\n## Payment")[0])  # Payment only repeats prices from the table above it
    prices = sheet.union(OTHER_AMOUNTS)
    for price in sorted(dollars(home.text) - prices):
        problems.append(f"index.html: the price {price} is not on the price sheet")
    for price in sorted(sheet - dollars(home.text)):
        problems.append(f"index.html: the price {price} is on the price sheet but not on the page")

    # A half-day workshop can cost the same as the audit, so the two lists above can miss an old price. Look at each place.
    for offer, places in PRICE_PLACES.items():
        row = re.search(rf"\*\*{offer}\*\*.*", price_sheet)
        amounts = re.findall(r"\$[\d,]*\d", row.group()) if row else []
        for place in places:
            words = place.format(*amounts) if place.count("{") == len(amounts) else ""
            if words not in home.plain:
                problems.append(f'index.html: {offer} costs {" and ".join(amounts)} on the price sheet, but the page does not say "{words}". '
                                'If you changed those words on purpose, change PRICE_PLACES near the top of tools/check_website.py')

    # The price sheet is the master copy of the promise to take the session fee off the audit price.
    promise = re.search(r"If you go on to the audit[^.]* \$[\d,]+ comes off its price[^.]*\.", " ".join(price_sheet.split()))
    if promise and promise.group() not in home.text:
        problems.append(f'index.html: the price sheet says "{promise.group()}", but the page does not')
    for where, text in (("index.html", home.text), ("launch_kit/2-price-sheet.md", price_sheet)):
        if not promise and re.search(r"comes off|credited towards?|off the first half|less the \$", text):
            problems.append(f'{where}: it takes the session fee off the audit price, but the price sheet does not have the '
                            'sentence "If you go on to the audit, the $[amount] comes off its price."')

    # The session terms on the site are the contract's own words.
    terms = pages.get((SITE / "session-terms" / "index.html").resolve())
    if terms and CONTRACT.is_file():
        rebuild = "Run: python3 tools/make_terms_page.py"
        try:
            if with_terms(terms.source, read(CONTRACT)) != terms.source:
                problems.append(f"session-terms/index.html: the terms are not the words in contracts/{CONTRACT.name}. {rebuild}")
        except ValueError as slip:
            problems.append(f"session-terms/index.html: {slip}, so the terms cannot be compared with the contract")
    # The main page repeats these, so a lawyer's change to one of them must reach both pages.
    for name in IN_THE_TERMS if terms else ():
        if SAME_EVERYWHERE.get(name, "") not in terms.plain:
            problems.append(f"session-terms/index.html: the sentence for {name} is not the one on the main page. If the contract "
                            "changed, change the main page to match, and the sentence near the top of tools/check_website.py")

    for page in pages.values():
        where = page.path.relative_to(SITE)
        if page.lang != "en-AU":
            problems.append(f'{where}: the language of the page is "{page.lang}" and should be "en-AU"')
        if page is not home:
            if SAME_EVERYWHERE["independence"] not in page.plain:
                problems.append(f"{where}: the sentence for independence is missing or worded differently")
            copied = (f". If it stands in a clause, change contracts/{CONTRACT.name}, then run: python3 tools/make_terms_page.py"
                      if page is terms else "")
            for price in sorted(dollars(page.text) - prices):
                problems.append(f"{where}: the price {price} is not on the price sheet{copied}")
        filled_in = re.findall(r'data-(?:site|firm-name)[^>]*>(\[[^<]*\])<', page.source)
        for gap in sorted(set(re.findall(r"\[[^\]]+\]", page.text)) - set(filled_in)):
            problems.append(f"{where}: a visitor reads {gap}, and no setting fills it in")
        for name, pattern in NOT_ALLOWED.items():
            for text in (page.text, page.quoted):
                found = re.search(pattern[3:] if pattern.startswith("re:") else re.escape(pattern), text)
                if found:
                    problems.append(f"{where}: {name}, in \"...{text[max(0, found.start() - 40):found.start() + 40]}...\"")
        for address in page.loads:
            if outside(address):
                problems.append(f"{where}: it loads {address} from another website")
        check_links(page, pages, problems)
        check_scripts(page, problems)
    check_styles(problems)

    for copy in sorted((SITE / "files").glob("*")):
        source = FREE_FILES / copy.name
        if source.is_file() and not filecmp.cmp(source, copy, shallow=False):
            problems.append(f"files/{copy.name}: older than the one in content/free-files/. Copy that one here.")

    settings, missing, slip = {}, [], 0
    filled = lambda key: settings.get(key, "").strip() and not re.search(r"[\[\]]", settings[key])
    settings_path = SITE / "site-settings.js"
    if settings_path.is_file():
        try:
            text = settings_path.read_text(encoding="utf-8-sig")
        except UnicodeDecodeError:
            sys.exit("site-settings.js is not saved as UTF-8, so a browser can show wrong letters. Save it again with the "
                     "encoding UTF-8 (in Notepad: File, Save as, Encoding), then run this again.")
        slip = first_slip(text)
        if slip:
            problems.append(f"site-settings.js, line {slip}: not written the way the site needs, and one slip can "
                            "make a browser skip the whole file. Put each value on one line, between straight double "
                            "quotation marks, with a comma after it.")
        settings = dict(re.findall(r'^\s*(\w+):\s*"((?:[^"\\]|\\.)*)"', text, re.M))
        for key in settings:
            if not any(re.search(rf'SITE\.{key}\b|"{key}"', page.source) for page in pages.values()):
                problems.append(f"site-settings.js: no page uses a setting called {key}. Is it misspelt?")
        table = dollars(" ".join(re.findall(r"(?m)^\|.*", price_sheet)))  # your own prices, without Anthropic's seat prices
        check_settings(settings, filled, table, problems)
        draft = CONTRACT.is_file() and re.search(r"(?m)^\*Draft|\[LAWYER", read(CONTRACT).split("## Notes for you")[0])
        if filled("sessionTermsFrom") and draft:
            problems.append(f"site-settings.js: sessionTermsFrom hides the word Draft on the terms page, but contracts/{CONTRACT.name} still "
                            "has its Draft line or a [LAWYER] note")
        missing = [f"{what} ({key})" for key, what in SETTINGS_A_VISITOR_SEES.items() if not filled(key)]
        if not filled("email") and not filled("bookingUrl"):
            missing.append("a booking link, unless firms book by email (bookingUrl)")
        else:
            missing += [f"{what} ({key})" for key, what in SETTINGS_IN_THE_TERMS.items() if not filled(key)]

    check_firm_pages(prices, settings["gstLine"].strip() if filled("gstLine") else "", problems)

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
        elif name and name.replace("'", "\u2019") not in footer.replace("'", "\u2019"):  # the build prints curly ones
            problems.append(f'files/{policy.name}: the name at the bottom is not "{name}". Run: {rebuild}')

    print(f"Checked {len(pages)} page(s) in {SITE}")
    print(f"\nProblems: {len(problems) or 'none'}")
    for problem in problems:
        print(f"  - {problem}")
    if settings_path.is_file():
        print(f"\nStill to fill in: {'not known until site-settings.js is repaired' if slip else len(missing) or 'nothing'}")
        for item in [] if slip else missing:
            print(f"  - {item}")
        print(f"\nThe facts about Claude were last read on {settings.get('seatPriceCheckedOn')} (seat price) and "
              f"{settings.get('trainingFactCheckedOn')} (data training, data storage, and the Xero and MYOB connections). Read them all again before you put the site online.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
