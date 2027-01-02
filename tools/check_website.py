#!/usr/bin/env python3
"""Checks the website folder against the documents it repeats, and the prices in everything else that a business reads.

    python3 tools/check_website.py

It changes nothing and needs nothing installed. It reports three things:

  Problems      wording, prices, links, files or settings that are not right
  Still to fill what a visitor would see as a placeholder
  Waiting       what the site holds back until a lawyer has read it

Run it after you change a price, a repeated sentence, the session terms or the
policy template. tools/make_upload.py runs it before it makes the copy that goes
online, and stops if there is a problem or something is still to fill in.
"""
import csv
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
sys.stdout.reconfigure(errors="backslashreplace")  # Windows cannot always print every letter
from make_terms_page import CONTRACT, read, with_terms
from make_word_copies import COPIES, NOTES

REPO = Path(__file__).resolve().parent.parent
FOR_UPLOAD = "--online" in sys.argv  # then something still to fill in counts as a problem, too
FOLDERS = [word for word in sys.argv[1:] if not word.startswith("--")]
SITE = Path(FOLDERS[0]).resolve() if FOLDERS else REPO / "website"
HOME, DETAILS = "index.html", "details/index.html"  # the two pages that sell: the short one, and the one with everything in it
PRICE_SHEET = REPO / "launch_kit" / "2-price-sheet.md"
FREE_FILES = REPO / "content" / "free-files"
SAMPLE_DATA = REPO / "practice_lab" / "sample-data"

# Sentences that must read the same in every document. See CLAUDE.md. The details page has all of them.
SAME_EVERYWHERE = {
    "what the practice does": "I'm starting a practice that sets up marketing and sales workflows inside Australian businesses of "
                              "5 to 50 people.",
    "not an agency": "I do not run your marketing or your sales for you. I set up the workflows, and your own people run them.",
    "what the audit is": "our recurring marketing and sales work reviewed and measured, one workflow built around your own "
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
    "a person approving": "Nothing I set up sends, posts, spends, changes a price or deletes without a person at your business "
                          "approving.",
    "the blocks": "Before the first live run we block the tools that send, post, spend, share or delete. Claude writes the draft, and "
                  "one of your people sends it.",
    "the business deciding first": "Your customers' details go into an AI tool, or in front of me, only after your business has checked "
                                   "its privacy policy and decided in writing which details may go in.",
    "work before that decision": "Until then we work on sample data, or on records that nobody could link to a person.",
    "where Claude keeps data": "Anthropic stores data from its Claude apps in the United States. It may process the data in "
                               "other countries too.",
    "no setting in Australia": "I found no setting that keeps it in Australia.",
    "what to take out of a record": "take out at least names, business names, addresses, phone numbers, email addresses, social media "
                                    "names, and quote, order and invoice numbers, in the file name and the header rows too.",
    "a doubtful record": "If in doubt, treat it as that customer's record.",
    "no legal advice": "I am not a lawyer. Your business decides who it may write to and what it may claim, and asks its own adviser when "
                       "it is not sure.",
    "Anthropic's plugin": "Anthropic's Small Business plugin already does versions of these jobs, and Anthropic says it is available on "
                          "every paid Claude plan. Try it first. What I add is a job that follows your own rules, is tested on "
                          "your own past cases and is run by your own people.",
    "no promised results": "I have no results to show yet, and I do not promise more sales. We count before and after, on your own work.",
    "independence": "is independent and is not affiliated with or endorsed by Anthropic.",
}

# The main page is short, so it repeats only these.
ON_THE_MAIN_PAGE = ("what the practice does", "not an agency", "what the audit is", "how long the audit takes", "the refund",
                    "the refund and the consumer law", "a person approving", "independence")

# Where each page states each price. {0} and {1} are the amounts in that row of the price sheet.
PRICE_PLACES = {
    HOME: {
        "Working session": ("Start here {0} credited",),
        "Audit plus first workflow": ("{0} fixed",),
        "Rollout": ("{0} to {1}",),
        "Care plan": ("{0} to {1} a month",),
        "Team workshop": ("{0} half day {1} full day",),
    },
    DETAILS: {
        "Working session": ("90 minutes {0} paid at booking", "session terms and pay the {0}."),
        "Audit plus first workflow": ("about 30 days later {0} fixed", "comes next, for a fixed {0}."),
        "Rollout": ("4 to 6 weeks {0} to {1} fixed and quoted",),
        "Care plan": ("notice {0} to {1} a month",),
        "Team workshop": ("{0} or {1} half day or full day",),
    },
}

# What the main page counts in the practice files, which belong to an invented sign maker. {} is the number of rows, and "open"
# counts only the rows with that status.
SAMPLE_COUNTS = {
    "{} messages from 4 places": ("new-enquiries",),
    "{} open quotes": ("quotes: open",),
    "{} finished jobs": ("finished-jobs",),
    "{} comments": ("customer-comments",),
    "{} rows in 3 lists": ("enquiry-log", "quotes", "posts-and-emails"),
    "{} rows in 8 lists": ("new-enquiries", "price-guide", "quotes", "finished-jobs", "customer-comments", "contacts", "enquiry-log",
                           "posts-and-emails"),
}

# What the main page says came out of the test, and the words in the answer key that say the same.
ANSWER_KEY = REPO / "practice_lab" / "answer-key.md"
SAMPLE_RESULTS = {
    "6 replies and 3 call notes": "6 written replies, 3 call notes",
    "7 follow-ups": "7 emails for 8 quotes",
    "3 posts": "**Three posts,** one for each story",
    "3 things to act on": "The three things to act on",
}

# Amounts that are not your prices. $110 is a public program's fee, in the conversation guide. Add others, such as a limit that
# a lawyer sets, like this: {"$110", "$10,000"}
OTHER_AMOUNTS = {"$110"}

# A business reads what starts with ">" in these files, and hears the answers in the conversation guide. The rest are your own notes.
MESSAGES = ("sales/booking-setup.md", "sales/conversation-guide.md", "sales/outreach-messages.md", "sales/working-session-runsheet.md")

# The shared sentences that the session terms repeat too.
IN_THE_TERMS = ("the refund", "the refund and the consumer law", "changing or cancelling a session", "recording",
                "where Claude keeps data")

# Every kind of information that stays out of a project, in the same words on both pages. See rule 4 in CLAUDE.md.
OFF_LIMITS = (
    "Passwords, door codes and one-time codes",
    "Card and bank account numbers",
    "Identity documents and tax file numbers",
    "Health and other sensitive information",
    "Details about children",
    "Staff and payroll records",
    "Bought or scraped contact lists",
    "Anything told to you in confidence",
)

# Wording the business never uses about itself, or that the writing style rules out.
NOT_ALLOWED = {
    "an em dash": "\u2014",
    "an en dash used as a dash": " \u2013 ",
    "an exclamation mark": "!",
    "a claim of status": r"re:(?i)\b(certified|official|officially|trusted by|approved by Anthropic|(Anthropic|Claude) partner)\b",
    "'in daily use'": "in daily use",
    "'I help' before the first client": r"re:\b(I|We) help\b",
    "wording that could deny a business its consumer rights": r"re:(?i)\bno refunds?\b|\b(non-?|not )refundable\b",
    "a word from the earlier focus on accounting firms": r"re:(?i)\b(?:bookkeep\w*|month[- ]end|reconcil\w*|engagement letters?)\b|"
                                                         r"(?<!\[)\byour firm\b(?!\])|(?<!law )\bfirms\b",
    "a word that the writing rules leave out": r"re:(?i)\b(?:SMBs?|SMEs?|sales leads?|lead generation|funnels?|AI-powered|supercharg\w*|"
                                               r"growth)\b|automate your marketing",
    "a word from the American version": r"re:\b(?i:attorneys?|Social Security|HIPAA|QuickBooks|sales tax|CPA firms?)\b|\bIRS\b",
    "a word that promises too much about a customer's record": r"re:(?i)\bde-?identified\b",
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
    "email": "an email address, which a visitor needs to ask a question or claim the refund",
    "seatPriceCheckedOn": "the day you last read the seat price",
    "trainingFactCheckedOn": "the day you last read the facts about data training and storage",
}

# Needed from the day the session terms start, because a business agrees to them when it books.
SETTINGS_IN_THE_TERMS = {
    "abnName": "the name on your ABN record",
    "abn": "your ABN",
    "homeState": "the state or territory whose law applies",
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
    "policyTemplateReviewed": (r"(?i)true|false", "true or false"),
    "gstLine": (r"I am not registered for GST, so no GST is added\.|Prices include GST\.", "one of the two lines in the file"),
}


NEVER_CLOSED = ("br", "hr", "img", "input", "link", "meta", "source", "wbr")


class Page(HTMLParser):
    """Collects the visible text, the prices, the ids, the addresses and the language of one page."""

    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.path, self.parts, self.ids, self.links, self.loads, self.skip, self.lang = path, [], set(), [], [], 0, ""
        self.source = read(path)
        self.sample, self.own = 0, []  # a part marked data-sample shows the invented business, so an amount in it is not a price
        self.feed(self.source)
        self.text = re.sub(r"\s+", " ", "".join(self.parts)).strip()
        self.prices = dollars("".join(self.own))
        self.said = re.sub(r"\s+", " ", "".join(self.own)).strip()  # without the words of the invented business and its customers
        self.plain = self.text.replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"')
        # What stands between quotation marks: the whole scorecard, and the descriptions for search engines and link previews
        rest = re.sub(r' (?:class|style)="[^"]*"', "", self.source)
        self.quoted = " | ".join(text for text in re.findall(r'"([^"\n]*)"', rest) if " " in text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "html":
            self.lang = attrs.get("lang", "")
        if (self.sample or "data-sample" in attrs) and tag not in NEVER_CLOSED:
            self.sample += 1
        if tag in ("script", "style"):
            self.skip += 1
        elif tag not in ("a", "b", "strong", "em", "i", "span", "abbr", "sup", "code", "time"):
            gap = " | " if tag in ("text", "tspan") else " "  # each piece of text in a drawing stands by itself
            self.parts.append(gap)
            self.own.append(gap)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "a" and attrs.get("href"):
            self.links.append(attrs["href"])
        elif tag != "a" and attrs.get("rel") not in ("canonical", "me") and (attrs.get("src") or attrs.get("href")):
            self.loads.append(attrs.get("src") or attrs["href"])
        for choice in (attrs.get("srcset") or "").split(","):  # the same picture for another size of screen
            if choice.strip():
                self.loads.append(choice.split()[0])

    def handle_endtag(self, tag):
        if self.sample and tag not in NEVER_CLOSED:
            self.sample -= 1
        if tag in ("script", "style"):
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)
            if not self.sample:
                self.own.append(data)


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
    """The prices and the GST line in the pages, contracts and messages for a business, and in the Word copies."""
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
        if shape and not (value.isprintable() and re.fullmatch(shape, value)):  # a copied text can end in a character that nobody sees
            problems.append(f'site-settings.js: {key} is "{value}", which is not {what}')
        elif shape and re.search(r"(?i)\bexample\.(com|net|org)\b", value):
            problems.append(f'site-settings.js: {key} is still a stand-in, "{value}". Put the real one in, or leave it empty.')
        elif key == "abn" and re.sub(r"\D", "", value) == "51824753556":
            problems.append(f"site-settings.js: abn is still a stand-in, {value}. That one is the tax office's own, and guides use it as an "
                            "example. Put yours in, or leave it empty.")
        elif key == "abn" and not is_abn(value):
            problems.append(f'site-settings.js: {value} is not a number that an ABN can have. Check it against your ABN record.')
        for name, pattern in NOT_ALLOWED.items():
            found = not shape and re.search(pattern[3:] if pattern.startswith("re:") else re.escape(pattern), value)
            if found and not (name == "an American spelling" and key.endswith("Name")):  # a person or a business can be called that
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
            entry = re.fullmatch(r'(?:\w+:\s*"(?:[^"\\]|\\.)*"|(?:policyTemplateReviewed|takenAnthropicCourse):\s*(?:true|false))\s*(,?)\s*(?://.*)?', line)
            fine = entry and (entry[1] or place == len(lines) - 1)
        if not fine:
            return number
    return 0


def check_prices(where, page, price_sheet, problems):
    """Every price on the price sheet stands on the page, each in its place, and no other price does."""
    sheet = dollars(price_sheet.partition("\n## Payment")[0])  # Payment only repeats prices from the table above it
    for price in sorted(page.prices - sheet - set(OTHER_AMOUNTS)):
        problems.append(f"{where}: the price {price} is not on the price sheet")
    if where == DETAILS:  # the main page leaves out Anthropic's own prices, and the places below cover all the others
        for price in sorted(sheet - page.prices):
            problems.append(f"{where}: the price {price} is on the price sheet but not on the page")
    # A half-day workshop can cost the same as the audit, so the two lists above can miss an old price. Look at each place.
    for offer, places in PRICE_PLACES[where].items():
        row = re.search(rf"\*\*{offer}\*\*.*", price_sheet)
        amounts = re.findall(r"\$[\d,]*\d", row.group()) if row else []
        for place in places:
            words = place.format(*amounts) if place.count("{") == len(amounts) else ""
            if words not in page.plain:
                problems.append(f'{where}: {offer} costs {" and ".join(amounts)} on the price sheet, but the page does not say "{words}". '
                                'If you changed those words on purpose, change PRICE_PLACES near the top of tools/check_website.py')


def check_sample_counts(page, problems):
    """The main page counts rows in the practice files and shows what came out of the test. If those change, the page must follow."""
    for words, names in SAMPLE_COUNTS.items():
        files = [(SAMPLE_DATA / f"{name.partition(':')[0]}.csv", name.partition(": ")[2]) for name in names]
        if all(file.is_file() for file, _ in files):
            count = sum(sum(not status or row["status"] == status for row in csv.DictReader(read(file).splitlines()))
                        for file, status in files)
            if words.format(count) not in page.plain:
                problems.append(f'{HOME}: the practice files hold "{words.format(count)}", but the page does not say so')
    for words, key in SAMPLE_RESULTS.items() if ANSWER_KEY.is_file() else ():
        if words not in page.plain or key not in read(ANSWER_KEY):
            problems.append(f'{HOME}: the page should say "{words}" and practice_lab/answer-key.md "{key}". If the result changed, '
                            "change both, and SAMPLE_RESULTS near the top of tools/check_website.py")


def main():
    for name in (HOME, DETAILS):
        if not (SITE / name).is_file():
            sys.exit(f"No page found at {SITE / name}")
    pages = {path.resolve(): Page(path.resolve()) for path in sorted(SITE.rglob("*.html"))}
    home, details = (pages[(SITE / name).resolve()] for name in (HOME, DETAILS))
    problems, missing = [], []

    for where, page, names in ((HOME, home, ON_THE_MAIN_PAGE), (DETAILS, details, SAME_EVERYWHERE)):
        for name in names:
            if SAME_EVERYWHERE.get(name, "") not in page.plain:
                problems.append(f"{where}: the sentence for {name} is missing or worded differently")
    for where, page in ((HOME, home), (DETAILS, details)):
        for item in OFF_LIMITS:
            if not re.search(rf"<li>(<span>)?{item}", page.source):
                problems.append(f'{where}: the list of what stays out does not say "{item}"')

    price_sheet = read(PRICE_SHEET).split("\n---\n")[0]
    prices = dollars(price_sheet.partition("\n## Payment")[0]).union(OTHER_AMOUNTS)
    check_prices(HOME, home, price_sheet, problems)
    check_prices(DETAILS, details, price_sheet, problems)
    check_sample_counts(home, problems)

    # The price sheet is the master copy of the promise to take the session fee off the audit price.
    promise = re.search(r"If you go on to the audit[^.]* \$[\d,]+ comes off its price[^.]*\.", " ".join(price_sheet.split()))
    for where, page in ((HOME, home), (DETAILS, details)):
        if promise and promise.group() not in page.text:
            problems.append(f'{where}: the price sheet says "{promise.group()}", but the page does not')
    for where, text in ((HOME, home.text), (DETAILS, details.text), ("launch_kit/2-price-sheet.md", price_sheet)):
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
    # The details page repeats these, so a lawyer's change to one of them must reach both pages.
    for name in IN_THE_TERMS if terms else ():
        if SAME_EVERYWHERE.get(name, "") not in terms.plain:
            problems.append(f"session-terms/index.html: the sentence for {name} is not the one on the details page. If the "
                            "contract changed, change the details page to match, and the sentence near the top of tools/check_website.py")

    for page in pages.values():
        where = page.path.relative_to(SITE)
        if page.lang != "en-AU":
            problems.append(f'{where}: the language of the page is "{page.lang}" and should be "en-AU"')
        if page not in (home, details):
            if SAME_EVERYWHERE["independence"] not in page.plain:
                problems.append(f"{where}: the sentence for independence is missing or worded differently")
            copied = (f". If it stands in a clause, change contracts/{CONTRACT.name}, then run: python3 tools/make_terms_page.py"
                      if page is terms else "")
            for price in sorted(page.prices - prices):
                problems.append(f"{where}: the price {price} is not on the price sheet{copied}")
        filled_in = re.findall(r'data-(?:site|firm-name)[^>]*>(\[[^<]*\])<', page.source)
        for gap in sorted(set(re.findall(r"\[[^\]]+\]", page.text)) - set(filled_in)):
            problems.append(f"{where}: a visitor reads {gap}, and no setting fills it in")
        for name, pattern in NOT_ALLOWED.items():
            for text in (page.said, page.quoted):
                found = re.search(pattern[3:] if pattern.startswith("re:") else re.escape(pattern), text)
                if found:
                    problems.append(f"{where}: {name}, in \"...{text[max(0, found.start() - 40):found.start() + 40]}...\"")
        for address in page.loads:
            if outside(address):
                problems.append(f"{where}: it loads {address} from another website")
        check_links(page, pages, problems)
        check_scripts(page, problems)
    check_styles(problems)

    # A copy of the site somewhere else can have your name in the policy template, so only the folder in here is compared.
    for copy in sorted((SITE / "files").glob("*")) if SITE == REPO / "website" else ():
        source = FREE_FILES / copy.name
        if source.is_file() and not filecmp.cmp(source, copy, shallow=False):
            problems.append(f"files/{copy.name}: older than the one in content/free-files/. Copy that one here.")

    settings, missing, waiting, slip = {}, [], [], 0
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
        template = re.search(r'(?im)^\s*policyTemplateReviewed:\s*"?\s*true\b', text)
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
        in_the_terms = [f"{what} ({key})" for key, what in SETTINGS_IN_THE_TERMS.items() if not filled(key)]
        if filled("sessionTermsFrom"):
            missing += in_the_terms
        else:
            waiting.append("the session terms. Visitors can write to you but not book until sessionTermsFrom has a date"
                           + (". The terms also need: " + ", ".join(in_the_terms) if in_the_terms else ""))
        if not template:
            waiting.append("the free policy template. The site does not offer it until policyTemplateReviewed is true")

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
            (missing if settings and template else waiting).append(
                f"your name in the policy template. Once it is in the settings, run: {rebuild}")
        elif name and name.replace("'", "\u2019") not in footer.replace("'", "\u2019"):  # the build prints curly ones
            problems.append(f'files/{policy.name}: the name at the bottom is not "{name}". Run: {rebuild}')

    print(f"Checked {len(pages)} page(s) in {SITE}")
    print(f"\nProblems: {len(problems) or 'none'}")
    for problem in problems:
        print(f"  - {problem}")
    if settings_path.is_file():
        print(f"\nStill to fill in before the site goes online: {'not known until site-settings.js is repaired' if slip else len(missing) or 'nothing'}")
        for item in [] if slip else missing:
            print(f"  - {item}")
        if waiting and not slip:
            print("\nWaiting for a lawyer. The site can go online without these:")
            for item in waiting:
                print(f"  - {item}")
        print(f"\nThe facts about Claude were last read on {settings.get('seatPriceCheckedOn')} (seat price) and "
              f"{settings.get('trainingFactCheckedOn')} (data training and data storage). Read them all again before you put the site online."
              + ("" if shutil.which("node") else "\nNode.js is not on this computer, so the scripts in the pages were not checked. Open each page and try its buttons."))
    return 1 if problems or FOR_UPLOAD and (missing or slip) else 0


if __name__ == "__main__":
    sys.exit(main())
