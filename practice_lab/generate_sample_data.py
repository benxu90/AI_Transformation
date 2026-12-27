#!/usr/bin/env python3
"""Generate the practice lab's sample data and its answer key.

Everything written by this script is invented. The firm (Maplewick
Bookkeeping), its eight clients, their suppliers, the people and every
number are fictional. Nothing here came from a real business.

What it writes:
  practice_lab/sample-data/*.csv   the sample dataset (November 2026)
  practice_lab/answer-key.md       what the four exercises should find

How to run it, from the repository root:
  python3 practice_lab/generate_sample_data.py

It uses only the Python standard library and a fixed seed, so every run
writes exactly the same files. To change the data, change this script and
run it again. Do not edit the CSV files or the answer key by hand.
"""

import csv
import datetime as dt
import random
from pathlib import Path

SEED = 20261207
AS_OF = dt.date(2026, 12, 7)          # the Monday the exercises pretend it is
PERIOD_START = dt.date(2026, 11, 1)
PERIOD_END = dt.date(2026, 11, 30)
DATE_WINDOW_DAYS = 5                  # same value as the skill's Firm settings
BANK_HOLIDAYS = {dt.date(2026, 11, 11), dt.date(2026, 11, 26)}

HERE = Path(__file__).resolve().parent
DATA_DIR = HERE / "sample-data"
ANSWER_KEY = HERE / "answer-key.md"

FIRM = "Maplewick Bookkeeping"
PARTNER = "Dana"

# client_id, client_name, industry, contact_first_name, ledger_system, close_due_day
CLIENTS = [
    ("C01", "Fernhollow Bakehouse", "Bakery and cafe", "Ines", "QuickBooks Online", 10),
    ("C02", "Quarrystone Landscaping", "Landscaping", "Mateo", "Xero", 15),
    ("C03", "Hobnail Auto Repair", "Auto repair", "Bronwyn", "QuickBooks Online", 10),
    ("C04", "Inkberry Print Shop", "Printing", "Kofi", "Xero", 8),
    ("C05", "Tumbledown Bicycle Works", "Bicycle sales and repair", "Astrid", "QuickBooks Online", 10),
    ("C06", "Pipewort Plumbing and Heating", "Plumbing and heating", "Desmond", "QuickBooks Online", 8),
    ("C07", "Wrenfield Architects", "Architecture", "Henrik", "Xero", 18),
    ("C08", "Ladlewick Catering", "Catering", "Sofia", "QuickBooks Online", 15),
]
CLIENT_NAME = {c[0]: c[1] for c in CLIENTS}
CONTACT = {c[0]: c[3] for c in CLIENTS}
DUE_DAY = {c[0]: c[5] for c in CLIENTS}

STEPS = [
    "bank reconciliation",
    "credit card reconciliation",
    "payables review",
    "receivables review",
    "payroll entries",
    "accruals and adjustments",
    "partner review",
    "reports sent",
]
STATUSES = ["done", "in progress", "blocked", "not started"]

TASKS = [
    "reconciliation",
    "payables",
    "payroll",
    "reporting",
    "client email",
    "document chasing",
    "review",
]
STAFF = ["Dana", "Priya", "Marcus", "Elena", "Tomas"]


# --------------------------------------------------------------------------
# Small helpers
# --------------------------------------------------------------------------

def nov(day):
    return dt.date(2026, 11, day)


def is_bank_day(date):
    return date.weekday() < 5 and date not in BANK_HOLIDAYS


BANK_DAYS = [d for d in range(1, 31) if is_bank_day(nov(d))]


def mmdd(day):
    return f"11{day:02d}"


def plain(cents):
    """Amount as written in the CSV files: 1450.00 or -386.75."""
    sign = "-" if cents < 0 else ""
    cents = abs(cents)
    return f"{sign}{cents // 100}.{cents % 100:02d}"


def whole(cents):
    """Whole dollars with thousands separators, for the profit-and-loss notes."""
    dollars = (abs(cents) + 50) // 100
    return f"{'-' if cents < 0 else ''}{dollars:,}"


def signed(cents):
    text = whole(cents)
    return text if cents < 0 else f"+{text}"


def long_date(date):
    return f"{date.strftime('%B')} {date.day}"


def add_working_days(date, days):
    while days > 0:
        date += dt.timedelta(days=1)
        if date.weekday() < 5:
            days -= 1
    return date


def write_csv(name, header, rows):
    path = DATA_DIR / name
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)
    return len(rows)


# --------------------------------------------------------------------------
# Cash ledger and bank statement for one client
# --------------------------------------------------------------------------

CHECK_STYLES = ["CHECK {n}", "CHECK # {n}", "CHK {n} PAID"]


class Book:
    """Builds one client's cash ledger and bank statement, row by row."""

    def __init__(self, client_id, first_check, rng):
        self.client_id = client_id
        self.first_check = first_check
        self.rng = rng
        self.ledger = []
        self.bank = []
        self.planted = []     # the exceptions the exercise should find
        self.decoys = []      # things that look wrong but are fine
        self._used = set()
        self._order = 0

    def reserve(self, *amounts):
        self._used.update(abs(a) for a in amounts)

    def amt(self, low, high, step=1):
        """A random amount in cents between two dollar figures.

        It is never within a dollar of another amount in the same client's files,
        so two unrelated entries cannot be mistaken for each other. step=100 gives
        whole dollars."""
        while True:
            cents = self.rng.randrange(low * 100, high * 100, step)
            if all(abs(cents - used) >= 100 for used in self._used):
                self._used.add(cents)
                return cents

    def _ledger_row(self, kind, day, description, cents):
        row = {"date": nov(day), "kind": kind, "description": description,
               "cents": cents, "order": self._order, "ref": ""}
        self._order += 1
        self.ledger.append(row)
        return row

    def _bank_row(self, day, description, cents, link=None):
        row = {"date": nov(day), "description": description, "cents": cents,
               "link": link, "order": self._order}
        self._order += 1
        self.bank.append(row)
        return row

    def pair(self, kind, ledger_day, description, cents, bank_day, bank_text, bank_cents=None):
        """A ledger entry and the bank line that belongs to it."""
        ledger = self._ledger_row(kind, ledger_day, description, cents)
        bank = self._bank_row(bank_day, bank_text, cents if bank_cents is None else bank_cents, ledger)
        return ledger, bank

    def ledger_only(self, kind, day, description, cents):
        return self._ledger_row(kind, day, description, cents)

    def bank_only(self, day, bank_text, cents):
        return self._bank_row(day, bank_text, cents)

    def plant(self, kind, ledger=None, bank=None, twin=None, clue=""):
        self.planted.append({"type": kind, "ledger": ledger, "bank": bank, "twin": twin, "clue": clue})

    def finalize(self):
        """Sort both files, number the ledger entries, and write check numbers into the bank text."""
        self.ledger.sort(key=lambda r: (r["date"], r["order"]))
        counters = {}
        next_check = self.first_check
        for row in self.ledger:
            if row["kind"] == "CHK":
                row["check_no"] = next_check
                row["ref"] = f"CHK-{next_check}"
                next_check += 1
            else:
                counters[row["kind"]] = counters.get(row["kind"], 0) + 1
                row["ref"] = f"{row['kind']}-{counters[row['kind']]:03d}"
        for row in self.bank:
            if row["description"] == "{check}":
                number = row["link"]["check_no"]
                row["description"] = CHECK_STYLES[number % 3].format(n=number)
        for row in self.bank:
            row["shuffle"] = self.rng.random()
        self.bank.sort(key=lambda r: (r["date"], r["shuffle"]))

    def ledger_rows(self):
        return [[r["date"].isoformat(), r["ref"], r["description"], plain(r["cents"])] for r in self.ledger]

    def bank_rows(self):
        return [[r["date"].isoformat(), r["description"], plain(r["cents"])] for r in self.bank]

    def ledger_net(self):
        return sum(r["cents"] for r in self.ledger)

    def bank_net(self):
        return sum(r["cents"] for r in self.bank)


T_FEE = "Bank fee not in ledger"
T_DEPOSIT = "Deposit in bank not in ledger"
T_TIMING = "Timing item (outstanding at month end)"
T_DUPLICATE = "Duplicate ledger entry"
T_TRANSPOSED = "Transposed digits"
T_WRONG_DATE = "Same amount, wrong date"
T_NO_BANK = "No bank counterpart (not timing)"
ALL_TYPES = [T_FEE, T_DEPOSIT, T_TIMING, T_DUPLICATE, T_TRANSPOSED, T_WRONG_DATE, T_NO_BANK]


def build_c01(rng):
    """Fernhollow Bakehouse: daily card deposits, weekly suppliers, seven planted exceptions."""
    b = Book("C01", 2041, rng)
    b.reserve(38675, 92760, 97260, 47500, 1800, 145000, 61240, 84000, 8600,
              340000, 31850, 8999, 200000, 150000, 52000, 41275, 6900, 11200, 15000, 28500, 4000)

    for day in BANK_DAYS:
        if day in (2, 9, 16, 23, 30):
            low, high = 3100, 4300          # Monday: the weekend's card sales
        elif day in (12, 27):
            low, high = 2300, 3100          # the day after a bank holiday
        else:
            low, high = 1150, 1950
        b.pair("DEP", day, "Card sales settlement", b.amt(low, high),
               day, f"MERCH SETTLE DEP FERNHOLLOW BKHSE {mmdd(day)}")

    for day in (2, 16, 23, 30):
        b.pair("DEP", day, "Cash sales deposit", b.amt(620, 1180, step=100), day, "COUNTER DEPOSIT")

    b.pair("DEP", 4, "Customer payment - wholesale invoice 3104", b.amt(540, 690), 4, "ACH CREDIT WHOLESALE PMT INV 3104")
    b.pair("DEP", 10, "Customer payment - wholesale invoice 3107", b.amt(1050, 1290), 10, "MOBILE DEPOSIT")
    b.pair("DEP", 18, "Customer payment - wholesale invoice 3109", b.amt(690, 820), 19, "MOBILE DEPOSIT")
    b.pair("DEP", 24, "Customer payment - wholesale invoice 3115", b.amt(900, 1040), 24, "ACH CREDIT WHOLESALE PMT INV 3115")

    b.pair("EFT", 2, "Rent - November - Stonecrop Property Management", -340000, 2, "ACH DEBIT STONECROP PROP MGMT RENT NOV")
    b.pair("PAY", 6, "Payroll - net pay", -b.amt(6150, 6400), 6, f"DIRECT DEP PAYROLL BATCH {mmdd(6)}")
    b.pair("PAY", 20, "Payroll - net pay", -b.amt(6300, 6600), 20, f"DIRECT DEP PAYROLL BATCH {mmdd(20)}")

    flour = "Millrace Flour Co - weekly flour order"
    flour_bank = "ACH DEBIT MILLRACE FLOUR CO WEB PMT"
    b.pair("EFT", 3, flour, -b.amt(880, 1320), 3, flour_bank)
    b.pair("EFT", 10, flour, -b.amt(880, 1320), 10, flour_bank)
    transposed = b.pair("EFT", 17, flour, -92760, 18, flour_bank, bank_cents=-97260)
    b.pair("EFT", 24, flour, -b.amt(880, 1320), 24, flour_bank)
    b.plant(T_TRANSPOSED, ledger=transposed[0], bank=transposed[1])

    dairy = "Dapplecow Dairy - weekly order"
    dairy_bank = "ACH DEBIT DAPPLECOW DAIRY PAYMENT"
    b.pair("EFT", 4, dairy, -b.amt(360, 540), 4, dairy_bank)
    original = b.pair("EFT", 10, dairy, -38675, 10, dairy_bank)
    duplicate = b.ledger_only("EFT", 12, dairy, -38675)
    b.pair("EFT", 18, dairy, -b.amt(360, 540), 18, dairy_bank)
    b.pair("EFT", 25, dairy, -b.amt(360, 540), 25, dairy_bank)
    b.plant(T_DUPLICATE, ledger=duplicate, twin=original[0])

    produce = "Greenhusk Produce - fruit and eggs"
    for ledger_day, bank_day in ((5, 9), (12, 16), (19, 23)):
        b.pair("CHK", ledger_day, produce, -b.amt(210, 345), bank_day, "{check}")
    edge_a = b.pair("CHK", 25, produce, -b.amt(210, 345), 30, "{check}")

    b.pair("EFT", 9, "Kettlecroft Coffee - beans", -b.amt(640, 730), 10, "ACH DEBIT KETTLECROFT COFFEE BILLPAY")
    b.pair("EFT", 23, "Kettlecroft Coffee - beans", -b.amt(640, 730), 24, "ACH DEBIT KETTLECROFT COFFEE BILLPAY")
    b.pair("CHK", 6, "Brightwick Packaging - boxes and bags", -b.amt(280, 460), 10, "{check}")
    b.pair("CHK", 20, "Brightwick Packaging - boxes and bags", -b.amt(280, 460), 24, "{check}")

    early = b.pair("EFT", 10, "Electricity and gas - Hollowbrook Power and Gas", -b.amt(560, 690),
                   9, "ACH DEBIT HOLLOWBROOK PWR GAS AUTOPAY")
    b.pair("EFT", 16, "Internet and phone", -8999, 16, "ACH DEBIT INTERNET SVC AUTOPAY")
    edge_b = b.pair("CHK", 13, "Water and sewer", -b.amt(130, 175), 18, "{check}")
    b.pair("EFT", 5, "Business insurance premium", -31850, 5, "ACH DEBIT INSURANCE PREM NOV")

    lease = b.pair("EFT", 21, "Ovenbird Equipment Leasing - oven lease", -47500, 12, "ACH DEBIT OVENBIRD EQUIP LEASING")
    b.plant(T_WRONG_DATE, ledger=lease[0], bank=lease[1])

    linen = [b.pair("EFT", day, "Sudsbury Linen Service - weekly", -8600, day, "ACH DEBIT SUDSBURY LINEN SVC")
             for day in (6, 13, 20, 27)]

    for ledger_day, bank_day, text, bank_text, low, high in (
        (3, 4, "Nailkeg Hardware - shelf brackets", "POS PURCHASE NAILKEG HARDWARE", 30, 60),
        (7, 9, "Cleaning supplies", "POS PURCHASE CLEANING SUPPLY", 45, 80),
        (10, 12, "Farmers market stall fee", "POS PURCHASE MARKET STALL", 40, 41),
        (14, 16, "Nailkeg Hardware - light bulbs", "POS PURCHASE NAILKEG HARDWARE", 15, 30),
        (17, 18, "Delivery van fuel", "POS PURCHASE FUEL STOP", 50, 70),
        (19, 20, "Printer paper and till rolls", "POS PURCHASE OFFICE SUPPLY", 25, 45),
        (22, 23, "Delivery van fuel", "POS PURCHASE FUEL STOP", 50, 70),
        (25, 27, "Holiday window display", "POS PURCHASE CRAFT SUPPLY", 60, 95),
        (28, 30, "Cleaning supplies", "POS PURCHASE CLEANING SUPPLY", 35, 60),
    ):
        cents = 4000 if text == "Farmers market stall fee" else b.amt(low, high)
        b.pair("CARD", ledger_day, text, -cents, bank_day, f"{bank_text} {mmdd(ledger_day)}")

    b.pair("CHK", 9, "Ironkettle Appliance Repair - mixer repair", -28500, 13, "{check}")
    outstanding = b.ledger_only("CHK", 27, "Ironkettle Appliance Repair - oven service", -61240)
    b.plant(T_TIMING, ledger=outstanding)

    b.pair("CHK", 2, "Community newsletter advertisement", -15000, 5, "{check}")
    b.pair("TRF", 16, "Transfer to savings", -200000, 16, "ONLINE TRANSFER TO SAVINGS")
    b.pair("TRF", 30, "Transfer to savings", -150000, 30, "ONLINE TRANSFER TO SAVINGS")
    b.pair("EFT", 12, "Maplewick Bookkeeping - monthly fee", -52000, 12, "ACH DEBIT MAPLEWICK BOOKKEEPING")
    b.pair("EFT", 16, "Equipment loan payment", -41275, 16, "LOAN PAYMENT AUTO DEBIT")
    b.pair("CARD", 1, "Point of sale software subscription", -6900, 2, "RECURRING CARD PMT POS SOFTWARE")
    b.pair("EFT", 18, "Waste collection", -11200, 19, "ACH DEBIT WASTE COLLECTION SVC")

    missing_cash = b.ledger_only("DEP", 9, "Cash sales deposit", 84000)
    b.plant(T_NO_BANK, ledger=missing_cash)

    fee = b.bank_only(30, "MONTHLY SERVICE FEE", -1800)
    b.plant(T_FEE, bank=fee)
    mystery = b.bank_only(19, "ACH CREDIT CATERING PMT INV 3112", 145000)
    b.plant(T_DEPOSIT, bank=mystery, clue="invoice 3112")

    b.finalize()
    b.decoys = [
        "Sudsbury Linen Service is paid 86.00 four times ("
        + ", ".join(pair[0]["ref"] for pair in linen)
        + "). They are four separate weekly payments and each has its own bank line. They are not duplicates.",
        f"{edge_a[0]['ref']} (Greenhusk Produce, {plain(edge_a[0]['cents'])}) was written on November 25 and cleared on "
        f"November 30. {edge_b[0]['ref']} (Water and sewer, {plain(edge_b[0]['cents'])}) was written on November 13 and "
        "cleared on November 18. Both are exactly 5 days, which is inside the date window, so both match.",
        f"{early[0]['ref']} (Electricity and gas, {plain(early[0]['cents'])}) is dated November 10 in the ledger but the bank "
        "took it on November 9. One day early is inside the date window, so it matches.",
    ]
    return b


def build_c02(rng):
    """Quarrystone Landscaping: customer payments and crew costs, six planted exceptions."""
    b = Book("C02", 3105, rng)
    b.reserve(346500, 364500, 59600, 1500, 230000, 74215, 198500, 125000, 300000, 845000,
              120000, 185000, 84217, 12998, 7900, 65000, 54000)

    def deposit(ledger_day, bank_day, invoice, how, cents=None, bank_cents=None):
        cents = b.amt(350, 2400) if cents is None else cents
        text = {"mobile": "MOBILE DEPOSIT", "ach": f"ACH CREDIT CUSTOMER PMT INV {invoice}",
                "wire": f"WIRE IN CUSTOMER PMT INV {invoice}"}[how]
        return b.pair("DEP", ledger_day, f"Customer payment - invoice {invoice}", cents, bank_day, text, bank_cents)

    deposit(2, 2, 5101, "mobile")
    deposit(3, 3, 5098, "ach", b.amt(2500, 4800))
    deposit(4, 5, 5103, "mobile")
    same_a = deposit(5, 5, 5104, "mobile", 125000)
    deposit(6, 6, 5099, "ach")
    deposit(9, 9, 5106, "mobile")
    transposed = deposit(10, 10, 5107, "mobile", 346500, 364500)
    b.plant(T_TRANSPOSED, ledger=transposed[0], bank=transposed[1])
    deposit(12, 12, 5102, "ach", b.amt(2500, 4800))
    deposit(13, 16, 5109, "mobile")
    deposit(16, 16, 5110, "mobile")
    deposit(17, 17, 5111, "ach")
    deposit(18, 18, 5105, "wire", 845000)
    same_b = deposit(19, 20, 5113, "mobile", 125000)
    deposit(20, 20, 5112, "ach", b.amt(2500, 4800))
    deposit(23, 23, 5115, "mobile")
    deposit(24, 24, 5117, "mobile")
    deposit(25, 25, 5114, "ach")
    deposit(27, 30, 5118, "mobile")
    deposit(30, 30, 5119, "ach", b.amt(2500, 4800))

    b.pair("EFT", 2, "Yard and storage lease - November", -185000, 2, "ACH DEBIT YARD LEASE NOV")
    b.pair("PAY", 6, "Payroll - net pay", -b.amt(9500, 9900), 6, f"DIRECT DEP PAYROLL BATCH {mmdd(6)}")
    b.pair("PAY", 20, "Payroll - net pay", -b.amt(9700, 10100), 20, f"DIRECT DEP PAYROLL BATCH {mmdd(20)}")

    early = None
    for ledger_day, bank_day in ((2, 3), (5, 6), (9, 10), (12, 13), (16, 17), (19, 20), (24, 23), (28, 30)):
        row = b.pair("CARD", ledger_day, "Fuel - crew trucks", -b.amt(68, 142),
                     bank_day, f"POS PURCHASE FUEL STOP {mmdd(min(ledger_day, bank_day))}")
        if bank_day < ledger_day:
            early = row

    for ledger_day, bank_day in ((4, 5), (12, 13), (18, 19), (25, 27)):
        b.pair("EFT", ledger_day, "Mossgate Nursery - plants and shrubs", -b.amt(900, 2400),
               bank_day, "ACH DEBIT MOSSGATE NURSERY WEB PMT")

    stone = "Cobblewick Stone Supply - stone and mulch"
    b.pair("CHK", 5, stone, -b.amt(480, 1150), 9, "{check}")
    b.pair("CHK", 16, stone, -b.amt(480, 1150), 20, "{check}")
    outstanding_a = b.ledger_only("CHK", 27, stone, -74215)
    b.plant(T_TIMING, ledger=outstanding_a)

    for ledger_day, bank_day in ((6, 6), (17, 18), (24, 25)):
        b.pair("EFT", ledger_day, "Puddlejump Irrigation Supply - parts", -b.amt(180, 620),
               bank_day, "ACH DEBIT PUDDLEJUMP IRRIG SUPPLY")

    b.pair("CHK", 10, "Pullcord Small Engine Repair - mower service", -b.amt(140, 390), 13, "{check}")
    edge_a = b.pair("CHK", 19, "Pullcord Small Engine Repair - trimmer repair", -b.amt(140, 390), 24, "{check}")
    edge_b = b.pair("CHK", 12, "Tallpine Tree Care - subcontract tree work", -120000, 17, "{check}")
    outstanding_b = b.ledger_only("CHK", 30, "Tallpine Tree Care - subcontract tree work", -198500)
    b.plant(T_TIMING, ledger=outstanding_b)

    b.pair("EFT", 5, "Truck loan payment", -84217, 5, "LOAN PAYMENT AUTO DEBIT")
    insurance = b.pair("EFT", 3, "Business insurance premium", -59600, 13, "ACH DEBIT INSURANCE PREM NOV")
    b.plant(T_WRONG_DATE, ledger=insurance[0], bank=insurance[1])

    for ledger_day, bank_day in ((6, 9), (13, 16), (20, 23)):
        b.pair("CARD", ledger_day, "Green waste tipping fee", -b.amt(55, 120),
               bank_day, f"POS PURCHASE GREEN WASTE SITE {mmdd(ledger_day)}")

    b.pair("EFT", 16, "Mobile phones - crew plan", -12998, 16, "ACH DEBIT MOBILE PHONE SVC AUTOPAY")
    b.pair("CARD", 1, "Scheduling software subscription", -7900, 2, "RECURRING CARD PMT SCHEDULING APP")
    draws = [b.pair("TRF", day, "Owner draw", -300000, day, "ONLINE TRANSFER OWNER DRAW") for day in (13, 27)]

    for ledger_day, bank_day, text, bank_text, low, high in (
        (3, 4, "Nailkeg Hardware - hand tools", "POS PURCHASE NAILKEG HARDWARE", 60, 140),
        (14, 16, "Nailkeg Hardware - trimmer line", "POS PURCHASE NAILKEG HARDWARE", 25, 60),
        (21, 23, "Work gloves and safety glasses", "POS PURCHASE WORKWEAR STORE", 70, 130),
        (18, 19, "Yard signs and door hangers", "POS PURCHASE SIGN PRINTING", 180, 260),
        (11, 12, "Tolls and parking", "POS PURCHASE TOLL PARKING", 12, 30),
        (25, 27, "Tolls and parking", "POS PURCHASE TOLL PARKING", 12, 30),
        (20, 23, "Crew lunch - job completion", "POS PURCHASE SANDWICH SHOP", 60, 110),
    ):
        b.pair("CARD", ledger_day, text, -b.amt(low, high), bank_day, f"{bank_text} {mmdd(ledger_day)}")

    b.pair("EFT", 12, "Maplewick Bookkeeping - monthly fee", -65000, 12, "ACH DEBIT MAPLEWICK BOOKKEEPING")
    b.pair("EFT", 9, "Skid steer rental - two days", -54000, 10, "ACH DEBIT EQUIPMENT RENTAL")

    fee = b.bank_only(18, "INCOMING WIRE FEE", -1500)
    b.plant(T_FEE, bank=fee)
    mystery = b.bank_only(24, "MOBILE DEPOSIT", 230000)
    b.plant(T_DEPOSIT, bank=mystery)

    b.finalize()
    b.decoys = [
        f"{same_a[0]['ref']} and {same_b[0]['ref']} are both customer payments of 1250.00, two weeks apart "
        "(invoices 5104 and 5113). Each has its own bank deposit. They are not duplicates.",
        f"{draws[0][0]['ref']} and {draws[1][0]['ref']} are both owner draws of 3000.00, on November 13 and November 27. "
        "Each has its own bank line. They are not duplicates.",
        f"{edge_a[0]['ref']} (Pullcord Small Engine Repair, {plain(edge_a[0]['cents'])}) was written on November 19 and "
        f"cleared on November 24. {edge_b[0]['ref']} (Tallpine Tree Care, {plain(edge_b[0]['cents'])}) was written on "
        "November 12 and cleared on November 17. Both are exactly 5 days, which is inside the date window, so both match.",
        f"{early[0]['ref']} (Fuel - crew trucks, {plain(early[0]['cents'])}) is dated November 24 in the ledger but the "
        "bank took it on November 23. One day early is inside the date window, so it matches.",
    ]
    return b


def exception_effect(exc):
    """What the exception adds to (ledger net movement minus bank net movement), in cents."""
    ledger = exc["ledger"]["cents"] if exc["ledger"] else 0
    bank = exc["bank"]["cents"] if exc["bank"] else 0
    return ledger - bank


def correct_action(exc):
    kind, ledger, bank = exc["type"], exc["ledger"], exc["bank"]
    if kind == T_FEE:
        return (f"Record the fee. Draft an entry to bank charges for {plain(abs(bank['cents']))} dated "
                f"{bank['date'].isoformat()}. A person approves it before it is posted.")
    if kind == T_DEPOSIT:
        lead = (f"The bank text points to {exc['clue']}, so look at that invoice in receivables first."
                if exc["clue"] else "The bank text gives no clue, so ask the client.")
        return ("Find out who paid and what for before recording anything. " + lead +
                " Then record the receipt against the right invoice. Do not guess the customer.")
    if kind == T_TIMING:
        return (f"No adjustment. The check is dated {long_date(ledger['date'])} and had not cleared by the end of "
                "the month. List it as outstanding and confirm that it clears in the first days of December.")
    if kind == T_DUPLICATE:
        twin = exc["twin"]
        return (f"Confirm there was one payment and not two. The bank shows a single debit, matched to {twin['ref']}. "
                f"Then remove the duplicate entry {ledger['ref']}.")
    if kind == T_TRANSPOSED:
        return (f"Check the source document. If the bank amount is right, correct the ledger amount from "
                f"{plain(ledger['cents'])} to {plain(bank['cents'])}. The difference is "
                f"{plain(abs(ledger['cents'] - bank['cents']))}.")
    if kind == T_WRONG_DATE:
        return (f"Check the source document. If the bank date is right, correct the ledger date from "
                f"{ledger['date'].isoformat()} to {bank['date'].isoformat()}. The amount does not change.")
    if kind == T_NO_BANK:
        return ("Investigate before anything else. Ask the client for the deposit slip or other proof that the cash "
                f"reached the bank. A deposit dated {long_date(ledger['date'])} would have shown on the statement "
                "within days, so do not carry it forward as a deposit in transit. If it never happened, reverse the entry.")
    raise ValueError(kind)


# --------------------------------------------------------------------------
# Close checklist and open document requests
# --------------------------------------------------------------------------

# client_id, document_requested, first_requested, reminders_sent, last_reminder, blocks_step
REQUESTS = [
    ("C06", "October credit card statement", "2026-11-03", 4, "2026-12-01", "credit card reconciliation"),
    ("C06", "Supplier invoice for the boiler parts order of November 12", "2026-11-17", 3, "2026-12-02", "payables review"),
    ("C06", "Receipts for three fuel purchases in November", "2026-11-24", 2, "2026-12-03", "payables review"),
    ("C06", "November credit card statement", "2026-12-01", 1, "2026-12-04", "credit card reconciliation"),
    ("C06", "November statement for the savings account", "2026-12-01", 1, "2026-12-04", "bank reconciliation"),
    ("C07", "November project hours by project for client billing", "2026-12-01", 1, "2026-12-04", "receivables review"),
    ("C07", "November credit card statement", "2026-12-02", 0, "", "credit card reconciliation"),
    ("C07", "Receipts for November travel on the company card", "2026-12-02", 0, "", "credit card reconciliation"),
    ("C07", "November statement for the equipment loan", "2026-12-02", 0, "", "accruals and adjustments"),
    ("C07", "List of work in progress at November 30", "2026-12-03", 0, "", "accruals and adjustments"),
    ("C08", "November sales report from the booking system", "2026-11-30", 2, "2026-12-04", "receivables review"),
    ("C08", "November payroll summary with totals only", "2026-11-30", 2, "2026-12-04", "payroll entries"),
    ("C08", "List of customer deposits held for December events", "2026-12-01", 1, "2026-12-03", "receivables review"),
    ("C08", "Month-end stock count for food and drink", "2026-12-01", 1, "2026-12-04", "accruals and adjustments"),
]

LEAD = {"C01": "Priya", "C02": "Marcus", "C03": "Priya", "C04": "Elena",
        "C05": "Marcus", "C06": "Priya", "C07": "Elena", "C08": "Marcus"}
# Steps that someone other than the client's lead bookkeeper owns.
OTHER_OWNER = {("C01", "payables review"): "Tomas", ("C02", "payables review"): "Tomas",
               ("C05", "payables review"): "Tomas", ("C06", "credit card reconciliation"): "Elena"}

D, P, B, N = "done", "in progress", "blocked", "not started"
# One entry per step, in the order of STEPS. A date means done on that day in December 2026.
CHECKLIST = {
    "C01": [P, 2, 3, P, 3, N, N, N],
    "C02": [P, P, N, N, 4, N, N, N],
    "C03": [1, 2, 2, 3, 3, 4, P, N],
    "C04": [1, 1, 2, 2, 2, 3, 3, 4],
    "C05": [1, 2, 2, 2, 3, 3, 4, 4],
    "C06": [B, B, B, 3, 2, N, N, N],
    "C07": [2, B, P, B, 3, B, N, N],
    "C08": [2, 3, P, B, B, B, N, N],
}


def build_checklist():
    rows = []
    for client_id, _name, *_rest in CLIENTS:
        for step, value in zip(STEPS, CHECKLIST[client_id]):
            if step == "partner review":
                owner = PARTNER
            else:
                owner = OTHER_OWNER.get((client_id, step), LEAD[client_id])
            if isinstance(value, int):
                status, date_done, reason = D, dt.date(2026, 12, value).isoformat(), ""
            else:
                status, date_done, reason = value, "", ""
            if status == B:
                wanted = [r[1] for r in REQUESTS if r[0] == client_id and r[5] == step]
                reason = "Waiting on client: " + "; ".join(wanted)
            rows.append([client_id, step, status, owner, date_done, reason])
    return rows


def client_state(client_id, checklist_rows):
    statuses = [r[2] for r in checklist_rows if r[0] == client_id]
    if all(s == D for s in statuses):
        return "Complete"
    if any(s == B for s in statuses):
        return "Blocked"
    return "Mid-way"


def due_date(client_id):
    return dt.date(AS_OF.year, AS_OF.month, DUE_DAY[client_id])


# --------------------------------------------------------------------------
# Profit and loss for one client
# --------------------------------------------------------------------------

PL_CLIENT = "C03"
MATERIAL_DOLLARS = 500
MATERIAL_PERCENT = 10
ALARMING_PERCENT = 50

# line, category, oct_actual, nov_actual, nov_budget (in dollars)
PL_LINES = [
    ("Repair labor", "revenue", 38412.50, 37655.00, 38000.00),
    ("Parts sales", "revenue", 21306.80, 20481.35, 21000.00),
    ("Tire sales", "revenue", 6148.00, 14820.00, 9000.00),
    ("Inspection fees", "revenue", 1820.00, 1645.00, 1800.00),
    ("Parts purchases", "cost of sales", 13422.10, 12961.75, 13200.00),
    ("Tire purchases", "cost of sales", 4488.00, 10670.40, 6500.00),
    ("Technician wages", "cost of sales", 17900.00, 18350.00, 18000.00),
    ("Subcontracted work", "cost of sales", 820.00, 3940.00, 900.00),
    ("Shop supplies", "cost of sales", 1152.30, 1238.60, 1200.00),
    ("Rent", "overhead", 4200.00, 4200.00, 4200.00),
    ("Utilities", "overhead", 1041.20, 1188.75, 1150.00),
    ("Office wages", "overhead", 5600.00, 5600.00, 5600.00),
    ("Insurance", "overhead", 1480.00, 1480.00, 1480.00),
    ("Equipment lease", "overhead", 0.00, 2400.00, 1200.00),
    ("Software subscriptions", "overhead", 385.00, 385.00, 400.00),
    ("Marketing", "overhead", 600.00, 640.00, 750.00),
    ("Card processing fees", "overhead", 1512.45, 1744.90, 1600.00),
    ("Waste disposal", "overhead", 40.00, 185.00, 60.00),
    ("Office supplies", "overhead", 211.60, 244.15, 225.00),
    ("Depreciation", "overhead", 1250.00, 1250.00, 1250.00),
]
PL_EXPECTED_MATERIAL = ["Tire sales", "Tire purchases", "Subcontracted work", "Equipment lease"]
PL_EXPECTED_ALARMING = ["Waste disposal"]


def to_cents(dollars):
    return int(round(dollars * 100))


def pl_cents():
    return [(line, cat, to_cents(o), to_cents(n), to_cents(bud)) for line, cat, o, n, bud in PL_LINES]


def change(current, base):
    """Difference in cents and percentage change. The percentage is None when the base is zero."""
    diff = current - base
    return diff, (None if base == 0 else diff * 100.0 / base)


def passes(diff, pct, dollars, percent):
    return abs(diff) >= dollars * 100 and (pct is None or abs(pct) >= percent)


def pl_flags():
    material, alarming = [], []
    for line, _cat, october, november, budget in pl_cents():
        tests = [change(november, october), change(november, budget)]
        if any(passes(diff, pct, MATERIAL_DOLLARS, MATERIAL_PERCENT) for diff, pct in tests):
            material.append(line)
        elif any(diff != 0 and (pct is None or abs(pct) >= ALARMING_PERCENT) for diff, pct in tests):
            alarming.append(line)
    return material, alarming


def pl_totals():
    totals = {}
    for index, label in ((2, "oct"), (3, "nov"), (4, "budget")):
        lines = pl_cents()
        revenue = sum(r[index] for r in lines if r[1] == "revenue")
        cost = sum(r[index] for r in lines if r[1] == "cost of sales")
        overhead = sum(r[index] for r in lines if r[1] == "overhead")
        totals[label] = {"revenue": revenue, "cost": cost, "gross": revenue - cost,
                         "margin": (revenue - cost) * 100.0 / revenue, "overhead": overhead,
                         "net": revenue - cost - overhead}
    return totals


def pct_text(pct):
    return "n/a" if pct is None else f"{pct:+.1f}%"


# --------------------------------------------------------------------------
# Timesheets
# --------------------------------------------------------------------------

WEEK_STARTS = [dt.date(2026, 11, 2), dt.date(2026, 11, 9), dt.date(2026, 11, 16),
               dt.date(2026, 11, 23), dt.date(2026, 11, 30)]

# How busy each task is in each of the five weeks, as a share of its busiest week.
# Weeks 1, 2 and 5 are close weeks. Week 4 is short because of the holiday.
WEEK_WEIGHT = {
    "reconciliation":   [1.00, 0.70, 0.35, 0.30, 1.00],
    "document chasing": [1.00, 0.90, 0.60, 0.70, 1.00],
    "payables":         [0.60, 0.80, 1.00, 0.80, 0.60],
    "payroll":          [0.80, 0.60, 1.00, 0.70, 0.80],
    "reporting":        [0.00, 1.00, 0.80, 0.30, 0.00],
    "client email":     [0.80, 0.90, 1.00, 0.70, 0.90],
    "review":           [0.30, 1.00, 0.90, 0.30, 0.40],
}

# staff, client, task, hours in that task's busiest week
TIME_PLAN = [
    ("Priya", "C01", "reconciliation", 6.0), ("Priya", "C03", "reconciliation", 4.5),
    ("Priya", "C06", "reconciliation", 5.0), ("Priya", "C06", "document chasing", 4.5),
    ("Priya", "C01", "document chasing", 2.0), ("Priya", "C03", "payables", 3.0),
    ("Priya", "C01", "payroll", 2.5), ("Priya", "C01", "reporting", 2.5),
    ("Priya", "C03", "reporting", 2.5), ("Priya", "C06", "client email", 2.5),

    ("Marcus", "C02", "reconciliation", 5.5), ("Marcus", "C05", "reconciliation", 4.0),
    ("Marcus", "C08", "reconciliation", 5.0), ("Marcus", "C08", "document chasing", 4.0),
    ("Marcus", "C02", "document chasing", 2.5), ("Marcus", "C08", "payables", 3.0),
    ("Marcus", "C02", "payroll", 2.5), ("Marcus", "C02", "reporting", 2.5),
    ("Marcus", "C05", "reporting", 2.0), ("Marcus", "C08", "client email", 2.5),

    ("Elena", "C04", "reconciliation", 4.5), ("Elena", "C07", "reconciliation", 5.0),
    ("Elena", "C06", "reconciliation", 2.5), ("Elena", "C07", "document chasing", 4.0),
    ("Elena", "C06", "document chasing", 2.0), ("Elena", "C07", "payables", 3.0),
    ("Elena", "C04", "payroll", 2.0), ("Elena", "C04", "reporting", 2.5),
    ("Elena", "C07", "reporting", 2.5), ("Elena", "C07", "client email", 2.0),

    ("Tomas", "C06", "document chasing", 3.5), ("Tomas", "C08", "document chasing", 3.0),
    ("Tomas", "C07", "document chasing", 2.5), ("Tomas", "C02", "document chasing", 2.0),
    ("Tomas", "C01", "payables", 3.0), ("Tomas", "C02", "payables", 3.0),
    ("Tomas", "C05", "payables", 2.5), ("Tomas", "C06", "client email", 1.5),
    ("Tomas", "C05", "reconciliation", 2.5),

    ("Dana", "C01", "review", 1.5), ("Dana", "C02", "review", 1.5), ("Dana", "C03", "review", 2.5),
    ("Dana", "C04", "review", 1.5), ("Dana", "C05", "review", 1.5), ("Dana", "C07", "review", 1.5),
    ("Dana", "C03", "reporting", 1.5), ("Dana", "C06", "client email", 2.0),
]


def build_timesheets(rng):
    rows = []
    for week_index, week in enumerate(WEEK_STARTS):
        for staff, client_id, task, peak in TIME_PLAN:
            hours = peak * WEEK_WEIGHT[task][week_index] * rng.uniform(0.88, 1.12)
            quarter_hours = int(hours * 4 + 0.5)
            if quarter_hours < 2:          # under half an hour is not worth a timesheet line
                continue
            rows.append((week, staff, client_id, task, quarter_hours))
    rows.sort(key=lambda r: (r[0], STAFF.index(r[1]), r[2], TASKS.index(r[3])))
    return rows


def hours_by(rows, key_index, week=None):
    totals = {}
    for row in rows:
        if week is not None and row[0] != week:
            continue
        totals[row[key_index]] = totals.get(row[key_index], 0) + row[4]
    return totals


def hours_text(quarter_hours):
    return f"{quarter_hours / 4:.2f}"


# --------------------------------------------------------------------------
# Checks on the generated data. These guard the design, not the skills.
# --------------------------------------------------------------------------

def self_check(books, checklist, timesheets):
    for book in books:
        assert 60 <= len(book.ledger) <= 90, (book.client_id, len(book.ledger))
        assert 60 <= len(book.bank) <= 90, (book.client_id, len(book.bank))
        assert 6 <= len(book.planted) <= 8, (book.client_id, len(book.planted))
        for row in book.ledger:
            assert PERIOD_START <= row["date"] <= PERIOD_END
            assert "," not in row["description"]
        for row in book.bank:
            assert is_bank_day(row["date"]), (book.client_id, row["date"], row["description"])
            assert "," not in row["description"]
            assert row["description"] == row["description"].upper()
        planted_rows = {id(e[k]) for e in book.planted for k in ("ledger", "bank") if e[k]}
        for row in book.bank:
            link = row["link"]
            if link is None or id(row) in planted_rows:
                continue
            assert row["cents"] == link["cents"]
            assert abs((row["date"] - link["date"]).days) <= DATE_WINDOW_DAYS
        for exc in book.planted:
            if exc["type"] == T_TIMING:
                assert (PERIOD_END - exc["ledger"]["date"]).days < DATE_WINDOW_DAYS
            if exc["type"] == T_NO_BANK:
                assert (PERIOD_END - exc["ledger"]["date"]).days >= DATE_WINDOW_DAYS
            if exc["type"] in (T_FEE, T_DEPOSIT):
                assert (exc["bank"]["date"] - PERIOD_START).days >= DATE_WINDOW_DAYS
            if exc["type"] == T_WRONG_DATE:
                assert abs((exc["bank"]["date"] - exc["ledger"]["date"]).days) > DATE_WINDOW_DAYS
        bridge = sum(exception_effect(e) for e in book.planted)
        assert bridge == book.ledger_net() - book.bank_net(), book.client_id
        # The same amount may repeat in a ledger only when the entries are further apart
        # than the date window. The one allowed exception is the planted duplicate.
        duplicates = {id(e["ledger"]) for e in book.planted if e["type"] == T_DUPLICATE}
        for i, first in enumerate(book.ledger):
            for second in book.ledger[i + 1:]:
                if first["cents"] == second["cents"] and id(second) not in duplicates and id(first) not in duplicates:
                    assert abs((second["date"] - first["date"]).days) > DATE_WINDOW_DAYS, (first["ref"], second["ref"])
        # No bank amount may repeat inside the window either.
        for i, first in enumerate(book.bank):
            for second in book.bank[i + 1:]:
                if first["cents"] == second["cents"]:
                    assert abs((second["date"] - first["date"]).days) > DATE_WINDOW_DAYS, (first["description"], second["description"])
    planted_types = {e["type"] for book in books for e in book.planted}
    assert planted_types == set(ALL_TYPES), planted_types

    assert len(checklist) == len(CLIENTS) * len(STEPS)
    states = [client_state(c[0], checklist) for c in CLIENTS]
    assert (states.count("Complete"), states.count("Mid-way"), states.count("Blocked")) == (2, 3, 3)
    blocked_steps = {(r[0], r[1]) for r in checklist if r[2] == B}
    requested_steps = {(r[0], r[5]) for r in REQUESTS}
    assert blocked_steps == requested_steps, blocked_steps ^ requested_steps
    assert 12 <= len(REQUESTS) <= 18
    for _cid, text, first, reminders, last, _step in REQUESTS:
        assert "," not in text and 0 <= reminders <= 4
        assert (reminders == 0) == (last == "")
        first_date = dt.date.fromisoformat(first)
        assert first_date.weekday() < 5 and first_date <= AS_OF
        if last:
            assert first_date < dt.date.fromisoformat(last) <= AS_OF

    assert 15 <= len(PL_LINES) <= 25
    material, alarming = pl_flags()
    assert material == PL_EXPECTED_MATERIAL, material
    assert alarming == PL_EXPECTED_ALARMING, alarming

    assert 150 <= len(timesheets) <= 250, len(timesheets)
    for week in (None, WEEK_STARTS[-1]):
        ranked = sorted(hours_by(timesheets, 3, week).items(), key=lambda kv: -kv[1])
        assert {ranked[0][0], ranked[1][0]} == {"reconciliation", "document chasing"}, ranked
        assert ranked[1][1] >= 1.5 * ranked[2][1], ranked
        hours = [h for _task, h in ranked]
        assert len(set(hours)) == len(hours), ranked      # no ties, so a ranked table has one right order


# --------------------------------------------------------------------------
# Answer key
# --------------------------------------------------------------------------

def ledger_cell(row):
    if row is None:
        return "none"
    return f"{row['date'].isoformat()} {row['ref']} {row['description']} {plain(row['cents'])}"


def bank_cell(row):
    if row is None:
        return "none"
    return f"{row['date'].isoformat()} {row['description']} {plain(row['cents'])}"


def reconciliation_section(book):
    name = CLIENT_NAME[book.client_id]
    out = [f"### {book.client_id} {name}: {len(book.planted)} planted exceptions", ""]
    out.append(f"Files: `ledger-cash-{book.client_id}-2026-11.csv` ({len(book.ledger)} rows) and "
               f"`bank-statement-{book.client_id}-2026-11.csv` ({len(book.bank)} rows).")
    out.append("")
    out.append("| # | Type | Ledger entry | Bank line | Correct action |")
    out.append("|---|---|---|---|---|")
    ordered = sorted(book.planted, key=lambda e: (e["ledger"] or e["bank"])["date"])
    for number, exc in enumerate(ordered, 1):
        out.append(f"| {number} | {exc['type']} | {ledger_cell(exc['ledger'])} | {bank_cell(exc['bank'])} | "
                   f"{correct_action(exc)} |")
    out.append("")
    ledger_net, bank_net = book.ledger_net(), book.bank_net()
    out.append("Proof. The exceptions must explain the whole gap between the two files:")
    out.append("")
    out.append(f"- Ledger net movement (sum of the amount column): {plain(ledger_net)}")
    out.append(f"- Bank net movement (sum of the amount column): {plain(bank_net)}")
    out.append(f"- Ledger minus bank: {plain(ledger_net - bank_net)}")
    parts = ", ".join(f"#{n} {plain(exception_effect(e))}" for n, e in enumerate(ordered, 1))
    out.append(f"- Effect of each exception on that gap: {parts}. They add up to "
               f"{plain(sum(exception_effect(e) for e in ordered))}, so nothing is left unexplained.")
    out.append("")
    out.append("Not exceptions. A good run leaves these alone:")
    out.append("")
    out.extend(f"- {text}" for text in book.decoys)
    out.append("")
    return out


def close_status_section(checklist):
    out = ["### Close status (from `close-checklist-status.csv`)", ""]
    out.append("Steps by status, all 8 clients and 8 steps (64 steps):")
    out.append("")
    out.append("| Status | Steps |")
    out.append("|---|---|")
    for status in STATUSES:
        out.append(f"| {status} | {sum(1 for r in checklist if r[2] == status)} |")
    out.append("")
    states = {c[0]: client_state(c[0], checklist) for c in CLIENTS}
    out.append("Clients by state. Complete means all 8 steps are done. Blocked means at least one step is blocked. "
               "Mid-way is everything else.")
    out.append("")
    for state in ("Complete", "Mid-way", "Blocked"):
        members = [f"{cid} {CLIENT_NAME[cid]}" for cid in states if states[cid] == state]
        out.append(f"- {state}: {len(members)} ({', '.join(members)})")
    out.append("")
    out.append("| Client | Close due | Done | In progress | Blocked | Not started | State |")
    out.append("|---|---|---|---|---|---|---|")
    for client_id, name, *_rest in CLIENTS:
        counts = [sum(1 for r in checklist if r[0] == client_id and r[2] == s) for s in STATUSES]
        out.append(f"| {client_id} {name} | {due_date(client_id).isoformat()} | {counts[0]} | {counts[1]} | "
                   f"{counts[2]} | {counts[3]} | {states[client_id]} |")
    out.append("")
    out.append("Blocked steps and what each is waiting for:")
    out.append("")
    for row in checklist:
        if row[2] == B:
            out.append(f"- {row[0]} {CLIENT_NAME[row[0]]}, {row[1]}: {row[5][len('Waiting on client: '):]}")
    out.append("")
    return out


def tone_for(highest_reminders):
    if highest_reminders >= 3:
        return "Firm"
    if highest_reminders == 2:
        return "Direct"
    return "Friendly"


def chase_section(checklist):
    out = ["## Exercise 2: client document chase", ""]
    out.append("Expected result: three draft emails, one for each client with open requests, and nothing sent. "
               f"The open requests file has {len(REQUESTS)} rows.")
    out.append("")
    out.append("| Client | To | Items | Highest reminders | Oldest request | Last reminder | Tone | Signed by | Close due | Wording on lateness |")
    out.append("|---|---|---|---|---|---|---|---|---|---|")
    ask_by = add_working_days(AS_OF, 2)
    rows = []
    for client_id in sorted({r[0] for r in REQUESTS}):
        mine = [r for r in REQUESTS if r[0] == client_id]
        highest = max(r[3] for r in mine)
        oldest = min(dt.date.fromisoformat(r[2]) for r in mine)
        last = max((r[4] for r in mine if r[4]), default="none")
        tone = tone_for(highest)
        if tone == "Firm":
            signer = f"{PARTNER} (partner)"
        else:
            signer = next(r[3] for r in checklist if r[0] == client_id and r[2] == B)
        due = due_date(client_id)
        if tone == "Friendly":
            lateness = "none"
        else:
            lateness = "will be late" if ask_by >= due else "may be late"
        rows.append((["Firm", "Direct", "Friendly"].index(tone), due,
                     f"| {client_id} {CLIENT_NAME[client_id]} | {CONTACT[client_id]} | {len(mine)} | {highest} | "
                     f"{oldest.isoformat()} ({(AS_OF - oldest).days} days) | {last} | {tone} | {signer} | "
                     f"{due.isoformat()} | {lateness} |"))
    for _tone_rank, _due, line in sorted(rows):       # the skill's order: Firm first, then by close due date
        out.append(line)
    out.append("")
    call_day = add_working_days(AS_OF, 1)
    out.append(f"The ask-by date in every email is {ask_by.isoformat()} ({ask_by.strftime('%A')}, {long_date(ask_by)}: "
               "two working days after the as-of date). The Firm email offers a call on "
               f"{call_day.strftime('%A')}, {long_date(call_day)}, the next working day.")
    out.append("")
    out.append("What to look for in the drafts:")
    out.append("")
    out.append("- One email per client that lists every open item for that client, oldest first, with the date it was first asked for.")
    out.append("- The tone follows the highest reminder count: Friendly for 0 or 1, Direct for 2, Firm for 3 or more.")
    out.append("- The Firm email is signed by the partner, says the books are on hold and proposes a call.")
    out.append("- No email is addressed to a client with nothing outstanding (C01 to C05).")
    out.append("- No account numbers, card numbers or other sensitive details appear in any draft.")
    out.append("- Every draft is marked as a draft for a person to send.")
    out.append("")
    return out


PL_NOTES = {
    "Tire sales": "Revenue swing. State the size against October and against budget. The file does not say why, "
                  "so the cause goes to the bookkeeper as a question (for example: seasonal changeover or a one-off order?).",
    "Tire purchases": "Moves with tire sales. Tire purchases were {oct_ratio:.0f}% of tire sales in October and "
                      "{nov_ratio:.0f}% in November, so the cost rose because sales rose. This is a cause the data supports.",
    "Subcontracted work": "Cost spike. Nothing in the file explains it and repair labor revenue did not rise, "
                          "so no cause is given. It goes to the bookkeeper as a question.",
    "Equipment lease": "Timing effect. October shows nothing and November shows twice the monthly budget, so November "
                       "appears to hold two months of charges. Say that it looks like timing and ask the bookkeeper to confirm.",
}


def commentary_section():
    out = ["## Exercise 3: report commentary", ""]
    out.append(f"File: `pl-{PL_CLIENT}-2026-11.csv` ({CLIENT_NAME[PL_CLIENT]}, {len(PL_LINES)} lines).")
    out.append("")
    out.append(f"Materiality threshold in the skill's Firm settings: a line is worth a comment when it moved by at least "
               f"${MATERIAL_DOLLARS} and at least {MATERIAL_PERCENT}%, against October or against budget.")
    out.append("")
    totals = pl_totals()
    out.append("Totals a good commentary opens with (whole dollars):")
    out.append("")
    out.append("| | October | November | November budget |")
    out.append("|---|---|---|---|")
    for key, label in (("revenue", "Revenue"), ("cost", "Cost of sales"), ("gross", "Gross profit"),
                       ("overhead", "Overhead"), ("net", "Net operating profit")):
        out.append(f"| {label} | {whole(totals['oct'][key])} | {whole(totals['nov'][key])} | {whole(totals['budget'][key])} |")
        if key == "gross":
            out.append(f"| Gross margin | {totals['oct']['margin']:.1f}% | {totals['nov']['margin']:.1f}% | "
                       f"{totals['budget']['margin']:.1f}% |")
    out.append("")
    revenue_diff, revenue_pct = change(totals["nov"]["revenue"], totals["oct"]["revenue"])
    net_diff, net_pct = change(totals["nov"]["net"], totals["oct"]["net"])
    out.append(f"The headline: revenue rose {whole(revenue_diff)} ({pct_text(revenue_pct)}) from October, but net "
               f"operating profit fell {whole(abs(net_diff))} ({pct_text(net_pct)}). A good commentary says both and "
               "explains the gap with the lines below.")
    out.append("")
    out.append("Lines that pass the threshold. A good commentary mentions all four:")
    out.append("")
    out.append("| Line | October | November | Budget | Against October | Against budget | What to say |")
    out.append("|---|---|---|---|---|---|---|")
    lines = {r[0]: r for r in pl_cents()}
    for name in PL_EXPECTED_MATERIAL:
        _line, _cat, october, november, budget = lines[name]
        d_oct, p_oct = change(november, october)
        d_bud, p_bud = change(november, budget)
        note = PL_NOTES[name]
        if name == "Tire purchases":
            sales = lines["Tire sales"]
            note = note.format(oct_ratio=october * 100.0 / sales[2], nov_ratio=november * 100.0 / sales[3])
        out.append(f"| {name} | {whole(october)} | {whole(november)} | {whole(budget)} | {signed(d_oct)} ({pct_text(p_oct)}) | "
                   f"{signed(d_bud)} ({pct_text(p_bud)}) | {note} |")
    out.append("")
    name = PL_EXPECTED_ALARMING[0]
    _line, _cat, october, november, budget = lines[name]
    d_oct, p_oct = change(november, october)
    d_bud, p_bud = change(november, budget)
    out.append(f"The line that looks alarming but is not material: {name}. It went from {whole(october)} to "
               f"{whole(november)} ({pct_text(p_oct)} against October, {pct_text(p_bud)} against budget), but the change is "
               f"{whole(d_oct)} dollars, under the ${MATERIAL_DOLLARS} threshold. A good commentary leaves it out of the "
               "client text and lists it once under \"Reviewed and not material\".")
    out.append("")
    lease = lines["Equipment lease"]
    out.append("A point for the reviewer notes, not the client text: half of the equipment lease charge "
               f"({whole(lease[4])} of {whole(lease[3])}) looks like October's cost. If the bookkeeper confirms that, "
               f"October's net operating profit would be {whole(totals['oct']['net'] - lease[4])} and November's "
               f"{whole(totals['nov']['net'] + lease[4])}.")
    out.append("")
    out.append("Everything else is under the threshold and needs no comment. A commentary that discusses repair labor, "
               "parts, wages, utilities or card fees as problems is over-reporting.")
    out.append("")
    out.append("Questions the draft should put to the bookkeeper, not answer itself:")
    out.append("")
    out.append("1. What drove the rise in tire sales?")
    out.append("2. What was the subcontracted work in November, and is it a one-off?")
    out.append("3. Does November's equipment lease charge include October's invoice?")
    out.append("")
    return out


def weekly_section(checklist, timesheets):
    out = ["## Exercise 4: weekly firm report", ""]
    out.append(f"As-of date: Monday {AS_OF.isoformat()}. The period being closed is November 2026.")
    out.append("")
    out.append("Close status: the counts and the client table are the same as in Exercise 1.")
    out.append("")
    out.append("Blocked and by what:")
    out.append("")
    for client_id in sorted({r[0] for r in REQUESTS}):
        mine = [r for r in REQUESTS if r[0] == client_id]
        steps = sorted({r[5] for r in mine}, key=STEPS.index)
        oldest = min(dt.date.fromisoformat(r[2]) for r in mine)
        out.append(f"- {client_id} {CLIENT_NAME[client_id]} (close due {due_date(client_id).isoformat()}): "
                   f"{len(steps)} steps blocked ({', '.join(steps)}) by {len(mine)} documents. Oldest request "
                   f"{oldest.isoformat()} ({(AS_OF - oldest).days} days). Highest reminder count {max(r[3] for r in mine)}.")
    out.append("")
    last_week = WEEK_STARTS[-1]
    week_tasks = hours_by(timesheets, 3, last_week)
    all_tasks = hours_by(timesheets, 3)
    week_total, all_total = sum(week_tasks.values()), sum(all_tasks.values())
    out.append(f"Where the hours went (from `timesheets-2026-11.csv`, {len(timesheets)} rows, five weeks starting "
               f"{WEEK_STARTS[0].isoformat()} to {last_week.isoformat()}):")
    out.append("")
    out.append(f"| Task type | Week of {last_week.isoformat()} | Share | All five weeks | Share |")
    out.append("|---|---|---|---|---|")
    for task in sorted(TASKS, key=lambda t: -all_tasks.get(t, 0)):
        week_hours = week_tasks.get(task, 0)
        out.append(f"| {task} | {hours_text(week_hours)} | {week_hours * 100.0 / week_total:.0f}% | "
                   f"{hours_text(all_tasks[task])} | {all_tasks[task] * 100.0 / all_total:.0f}% |")
    out.append(f"| Total | {hours_text(week_total)} | 100% | {hours_text(all_total)} | 100% |")
    out.append("")
    chasing = {}
    for row in timesheets:
        if row[3] == "document chasing":
            chasing[row[2]] = chasing.get(row[2], 0) + row[4]
    top = sorted(chasing.items(), key=lambda kv: (-kv[1], kv[0]))[:3]
    out.append("Document chasing by client over the five weeks, top three: "
               + "; ".join(f"{cid} {CLIENT_NAME[cid]} {hours_text(h)} hours" for cid, h in top) + ".")
    out.append("")
    out.append("Reconciliation and document chasing are the two largest uses of time in both columns. "
               "A good report says so in one sentence and does not rank or judge individual staff.")
    out.append("")
    out.append("Three things to act on. The skill's rule is: unfinished closes with the nearest due dates first; "
               "on a tie, blocked clients first, then the client with fewer steps done.")
    out.append("")
    states = {c[0]: client_state(c[0], checklist) for c in CLIENTS}
    done_count = {c[0]: sum(1 for r in checklist if r[0] == c[0] and r[2] == D) for c in CLIENTS}
    unfinished = [c[0] for c in CLIENTS if states[c[0]] != "Complete"]
    unfinished.sort(key=lambda cid: (due_date(cid), states[cid] != "Blocked", done_count[cid], cid))
    for number, client_id in enumerate(unfinished[:3], 1):
        due = due_date(client_id)
        days = (due - AS_OF).days
        if states[client_id] == "Blocked":
            mine = [r for r in REQUESTS if r[0] == client_id]
            detail = (f"blocked on {len(mine)} documents, the oldest asked for {(AS_OF - min(dt.date.fromisoformat(r[2]) for r in mine)).days} "
                      f"days ago with {max(r[3] for r in mine)} reminders. Email has not worked, so the partner phones the client "
                      "and decides whether to warn them the close will be late.")
        else:
            open_steps = [r for r in checklist if r[0] == client_id and r[2] != D]
            if all(r[1] in ("partner review", "reports sent") for r in open_steps):
                detail = f"only partner review and reports are left. {PARTNER} finishes the review so the reports can go out."
            else:
                in_progress = [f"{r[1]} ({r[3]})" for r in open_steps if r[2] == P]
                detail = "still in progress: " + ", ".join(in_progress) + ". The named owners finish these first."
        out.append(f"{number}. {client_id} {CLIENT_NAME[client_id]}, due {due.isoformat()} ({days} day{'s' if days != 1 else ''} away), "
                   f"{done_count[client_id]} of 8 steps done: {detail}")
    out.append("")
    return out


def build_answer_key(books, checklist, timesheets):
    out = ["# Answer key for the practice lab", ""]
    out.append("This file is written by `generate_sample_data.py`. Do not edit it by hand. To change it, change the "
               "script and run it again.")
    out.append("")
    out.append("All of it is fictional. It assumes the Firm settings that ship in the four skills and an as-of date "
               f"of Monday {AS_OF.isoformat()}. If you change a setting, the expected results change too.")
    out.append("")
    out.append("## Exercise 1: month-end exceptions")
    out.append("")
    total = sum(len(b.planted) for b in books)
    out.append(f"There are {total} planted exceptions across the two clients, and every one of the seven types "
               "appears at least once. A correct run finds exactly these and nothing else.")
    out.append("")
    for book in books:
        out.extend(reconciliation_section(book))
    out.extend(close_status_section(checklist))
    out.extend(chase_section(checklist))
    out.extend(commentary_section())
    out.extend(weekly_section(checklist, timesheets))
    return "\n".join(out).rstrip("\n") + "\n"


# --------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------

def main():
    rng = random.Random(SEED)
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    books = [build_c01(rng), build_c02(rng)]
    checklist = build_checklist()
    timesheets = build_timesheets(rng)
    self_check(books, checklist, timesheets)

    written = {}
    written["clients.csv"] = write_csv(
        "clients.csv",
        ["client_id", "client_name", "industry", "contact_first_name", "contact_email", "ledger_system", "close_due_day"],
        [[cid, name, industry, contact, f"{contact.lower()}.{name.split()[0].lower()}@example.com", system, due]
         for cid, name, industry, contact, system, due in CLIENTS])
    for book in books:
        ledger_name = f"ledger-cash-{book.client_id}-2026-11.csv"
        bank_name = f"bank-statement-{book.client_id}-2026-11.csv"
        written[ledger_name] = write_csv(ledger_name, ["date", "ref", "description", "amount"], book.ledger_rows())
        written[bank_name] = write_csv(bank_name, ["date", "description", "amount"], book.bank_rows())
    written["close-checklist-status.csv"] = write_csv(
        "close-checklist-status.csv",
        ["client_id", "step", "status", "owner_first_name", "date_done", "blocked_reason"], checklist)
    written["open-document-requests.csv"] = write_csv(
        "open-document-requests.csv",
        ["client_id", "document_requested", "first_requested", "reminders_sent", "last_reminder", "blocks_step"],
        [list(r) for r in REQUESTS])
    pl_name = f"pl-{PL_CLIENT}-2026-11.csv"
    written[pl_name] = write_csv(
        pl_name, ["line", "category", "oct_actual", "nov_actual", "nov_budget"],
        [[line, cat, plain(o), plain(n), plain(bud)] for line, cat, o, n, bud in pl_cents()])
    written["timesheets-2026-11.csv"] = write_csv(
        "timesheets-2026-11.csv", ["week_start", "staff_first_name", "client_id", "task_type", "hours"],
        [[week.isoformat(), staff, cid, task, hours_text(q)] for week, staff, cid, task, q in timesheets])

    ANSWER_KEY.write_text(build_answer_key(books, checklist, timesheets), encoding="utf-8")

    print(f"Wrote {len(written)} CSV files to {DATA_DIR}")
    for name, count in written.items():
        print(f"  {name}: {count} rows")
    for book in books:
        print(f"  {book.client_id}: {len(book.planted)} planted exceptions")
    print(f"Wrote {ANSWER_KEY}")


if __name__ == "__main__":
    main()
