#!/usr/bin/env python3
"""Makes the copy of the website that goes online, as one ZIP file. It uploads nothing.

    python3 tools/make_upload.py www.example.com.au

Put your own web address in place of www.example.com.au, in the form in which your web
host shows it: with www. or without. The ZIP file, website-upload.zip, lands beside this
repository, never in it. The copy differs from website/ in four ways:

  - Your settings stand in the pages themselves, so that search engines and link
    previews can read them too. No page needs site-settings.js any more.
  - The note at the top that lists what is missing is gone, and so are README.md
    and the comments for you, except those in the scripts and the styles.
  - Until a lawyer has read them, the session terms and the policy template are
    left out. Visitors can write to you, but not book.
  - A link to a page that someone shares shows a title and a picture, and a mistyped
    one shows a short page of your own (404.html).

It stops if tools/check_website.py finds a problem, if something is still to fill in, or if
the folder holds a file that no page uses, because everyone could read that one too.
Run it again after every change, and put the new file online in place of the old one.

    --site FOLDER    another copy of the website folder, for example a private one
    --out FILE       another name or place for the ZIP file
"""
import argparse
import json
import posixpath
import re
import subprocess
import sys
import time
import zipfile
from html import escape, unescape
from pathlib import Path
from urllib.parse import unquote

sys.dont_write_bytecode = True  # leave no __pycache__ folder behind
sys.stdout.reconfigure(errors="backslashreplace")  # Windows cannot always print every letter
from make_terms_page import END, START, read

REPO = Path(__file__).resolve().parent.parent
NOT_ONLINE = {"README.md", "site-settings.js", "Thumbs.db"}  # hidden files stay here as well
PICTURE, SIZE = "share.png", (1200, 630)  # the picture beside a shared link
# What a visitor sees after a mistyped link. Without it, most web hosts show a page of their own.
NOT_FOUND = """<!DOCTYPE html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<title>Page not found | {name}</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<link rel="stylesheet" href="/site.css">
</head>
<body>
<header class="cover">
  <div class="masthead">
    <p class="brand"><a href="/">{name}</a></p>
  </div>
</header>
<main class="cover" style="padding-block: 4rem 6rem">
  <h1>There is no page here.</h1>
  <p class="lede" style="margin-top: 1rem">The link may be old, or a letter is missing. <a href="/">Go to the main page</a></p>
</main>
</body>
</html>
"""


def settings_of(site):
    """The settings, each with its text, or with true or false."""
    text, settings = read(site / "site-settings.js"), {}
    for name, value in re.findall(r'(?m)^\s*(\w+):\s*("(?:[^"\\\n]|\\.)*"|true|false)', text):
        try:
            value = json.loads(value.replace("\\'", "'"), strict=False)
        except ValueError:
            sys.exit(f"{name} in site-settings.js has a backslash that this script cannot read. Take it out.\nNothing was made.")
        value = value.strip() if isinstance(value, str) else value
        settings[name] = value.lower() == "true" if str(value).lower() in ("true", "false") and isinstance(value, str) else value
    return settings


def cut(page, pattern, name):
    """Takes a marked part out of a page, and stops if the page no longer has it."""
    page, found = re.subn(pattern, "", page, flags=re.S)
    if not found:
        sys.exit(f"{name} no longer has the part that this script leaves out: {pattern}\nNothing was made.")
    return page


def for_visitors(name, page, settings, address):
    """One page as a visitor gets it. The script and style blocks stay as they are, and the settings come in."""
    blocks = []
    page = re.sub(r"(?s)<(script|style)\b.*?</\1>", lambda block: blocks.append(block[0]) or f"\0{len(blocks) - 1}\0", page)
    final, template = settings.get("sessionTermsFrom"), settings.get("policyTemplateReviewed")
    page = re.sub(r'(?s)<aside class="preview".*?</aside>\n?', "", page)
    if name == "session-terms/index.html":
        page = cut(page, r"<p [^>]*\bdata-draft>.*?</p>\n?", name)
        page = cut(page, r"<p [^>]*\bdata-not-final hidden>.*?</p>\n?" if final else re.escape(START) + ".*?" + re.escape(END) + r"\n?", name)
    page = re.sub(rf"(?s)<(\w+)\b[^>]*\b{'data-no-template' if template else 'data-template hidden'}>.*?</\1>", "", page)
    if not template:
        page = re.sub(r'<a id="template-link"[^>]*>[^<]*</a>', '<a id="template-link" href="#" hidden></a>', page)
    # The scripts in the pages show these parts and fill in these places too. This way a visitor without JavaScript,
    # a search engine and a link preview get them as well. Only the buttons still need a script.
    for mark, there in {"data-not-final": True, "data-soon": not final, "data-from": final, "data-template": template,
                        'id="free-material"': template, "data-abn": settings.get("abn"), "data-times": settings.get("sessionTimes")}.items():
        page = page.replace(f" {mark} hidden>", f" {mark}>") if there else page
    page = re.sub(r'(\bdata-site="(\w+)"[^>]*>)[^<]*', lambda place: place[1] + escape(settings.get(place[2]) or "", quote=False), page)
    if not final:
        page = re.sub(r"(<strong data-book[^>]*>)[^<]*", r"\1Email me about a working session", page)
    page = re.sub(r"(\bdata-firm-name[^>]*>)[^<]*", lambda place: place[1] + escape(settings["firmName"], quote=False), page)
    page = re.sub(r"(<noscript><p[^>]*>)(?:My name|This page)[^<]*", lambda place: f"{place[1]}The buttons on this page need JavaScript. "
                  f"Without it, write to me at {escape(settings['email'], quote=False)}.", page)
    page = re.sub(r"(?sm)^[ \t]*<!--.*?-->[ \t]*\n|[ \t]*<!--.*?-->", "", page)
    # What a shared link shows, and the one address that search engines should list for this page
    here = f"https://{address}/" + name.removesuffix("index.html")
    title = re.search(r"<title>(.*?)</title>", page)[1]
    about = re.search(r'<meta name="description" content="([^"]*)">', page)
    if not about:
        sys.exit(f'{name} needs a description: <meta name="description" content="...">\nNothing was made.')
    lines = [f'<link rel="canonical" href="{here}">', f'<meta property="og:url" content="{here}">',
             f'<meta property="og:site_name" content="{escape(settings["firmName"])}">',
             f'<meta property="og:image" content="https://{address}/{PICTURE}">',
             f'<meta property="og:image:width" content="{SIZE[0]}">', f'<meta property="og:image:height" content="{SIZE[1]}">',
             '<meta name="twitter:card" content="summary_large_image">']
    if 'property="og:title"' not in page:
        lines[1:1] = [f'<meta property="og:title" content="{title}">', f'<meta property="og:description" content="{about[1]}">',
                      '<meta property="og:type" content="website">']
    page = re.sub(r'<meta name="claude:search"[^>]*>\n?', "", page)
    page = page.replace("</title>", f" | {escape(settings['firmName'], quote=False)}</title>", 1)
    page = page.replace("</head>", "\n".join(lines) + "\n</head>", 1)
    page = re.sub(r"\0(\d+)\0", lambda mark: blocks[int(mark[1])], page)
    known = json.dumps({key: value for key, value in settings.items() if value}, ensure_ascii=False).replace("<", "\\u003c")
    return re.sub(r'<script src="[^"]*site-settings\.js"></script>', lambda _: f"<script>window.SITE_SETTINGS = {known};</script>", page)


def left_over(name, page):
    """What a visitor must never meet, or an empty text."""
    seen = re.sub(r"(?s)<(script|style)\b.*?</\1>|<!--.*?-->", "", page)
    for what, pattern in {"a placeholder": r"[^<>]*\[[a-z][^\]<>]*\]", "your own note": r"preview-note",
                          "the word Draft on the terms": r'class="flag">Draft'}.items():
        found = re.search(pattern, seen, re.I)
        if found:
            return f"{name} still shows {what}: {found.group()[:80]}"
    return ""


def main():
    words = argparse.ArgumentParser(description="Makes the copy of the website that goes online, as one ZIP file.")
    words.add_argument("address", help="your own web address, such as www.example.com.au")
    words.add_argument("--site", type=Path, default=REPO / "website", help="the website folder")
    words.add_argument("--out", type=Path, default=REPO.parent / "website-upload.zip", help="the ZIP file to write")
    given = words.parse_args()
    address = re.sub(r"(?i)^https?://|/.*$", "", re.sub(r"(?i)^https?://", "", given.address.strip())).lower()
    if not re.fullmatch(r"([a-z0-9]([a-z0-9-]*[a-z0-9])?\.)+[a-z]{2,}", address):
        sys.exit(f'"{given.address}" is not a web address. Write it like this: python3 tools/make_upload.py www.example.com.au')
    if re.search(r"(^|\.)example\.", address):
        sys.exit("www.example.com.au only shows the form. Put your own web address there.")
    out, site = given.out.resolve(), given.site.resolve()
    out = out if out.suffix.lower() == ".zip" else out / "website-upload.zip"
    if REPO in out.parents or site in out.parents:
        sys.exit("The ZIP file cannot go inside this repository or the website folder. Give another place with --out.")

    check = subprocess.run([sys.executable, "-B", REPO / "tools" / "check_website.py", site, "--online"], capture_output=True, text=True)
    if check.returncode:
        sys.exit(f"{check.stdout}{check.stderr}\nNothing was made. Put the points above right first, then run this again.")

    settings = settings_of(site)
    settings["firmName"] = settings.get("firmName") or settings["yourName"]
    settings["email"] = re.sub(r"(?i)^mailto:", "", settings["email"])
    if not settings.get("sessionTermsFrom"):
        for name in ("bookingUrl", "reviewCallUrl", "abnName", "homeState"):  # nobody books while the terms are a draft
            settings.pop(name, None)
    files, slips = {}, []
    for path in sorted(site.rglob("*")):
        name = path.relative_to(site).as_posix()
        if not path.is_file() or path.name in NOT_ONLINE or "/." in f"/{name}":
            continue
        if name.startswith("files/") and not settings.get("policyTemplateReviewed"):
            continue
        if path.suffix == ".html":
            page = for_visitors(name, read(path), settings, address)
            slips.append(left_over(name, page))
            files[name] = page.encode("utf-8")
        else:
            files[name] = path.read_bytes()
    files["404.html"] = NOT_FOUND.format(name=escape(settings["firmName"], quote=False)).encode("utf-8")
    slips = [slip for slip in slips if slip] + ([] if PICTURE in files else [f"{PICTURE} is missing: the picture beside a shared link"])
    # Every file that goes online is one that a page uses, and every file that a page links to goes online
    used = {"404.html", "fonts/OFL.txt", PICTURE}
    for name, content in files.items():
        page = content.decode("utf-8") if name.endswith((".html", ".css")) else ""
        sizes = [choice.split()[0] for group in re.findall(r'srcset="([^":]+)"', page) for choice in group.split(",") if choice.strip()]
        for link in re.findall(r'(?:(?:href|src)=|url\()"([^"#?:]+)["#?]', page) + sizes:
            used.add(posixpath.normpath(posixpath.join("/", posixpath.dirname(name), unquote(unescape(link)))).strip("/") or "index.html")
    slips += [f"{name}: no page uses this file. Take it out of the website folder, or everyone can read it" for name in files if name not in used]
    slips += [f"{name} is left out or missing, but a page links to it" for name in sorted(used - set(files) - {PICTURE, "fonts/OFL.txt"})]
    if slips:
        sys.exit("\n".join(slips) + "\nNothing was made.")

    out.parent.mkdir(parents=True, exist_ok=True)
    now = time.localtime()[:6]  # a file that looks old would stay in a visitor's browser for longer after a change
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as bundle:
        for name, content in files.items():
            entry = zipfile.ZipInfo(name, now)
            entry.compress_type, entry.external_attr = zipfile.ZIP_DEFLATED, 0o644 << 16
            bundle.writestr(entry, content)
    print(f"Made {out} for https://{address}/ with {len(files)} files, {out.stat().st_size // 1024} KB.")
    waiting = check.stdout.partition("Waiting for a lawyer.")[2].partition("\n\n")[0]
    if waiting:
        print("\nLeft out until a lawyer has read them:" + waiting.partition(":")[2])
    if settings.get("policyTemplateReviewed"):
        print("\nOpen the PDF of the policy template once: only its Word file was checked for your name.")
    facts = check.stdout.rpartition("\n\n")[2].strip()
    print(f"\n{facts}" if facts.startswith("The facts about Claude") else "")


if __name__ == "__main__":
    main()
