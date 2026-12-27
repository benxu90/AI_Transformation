#!/usr/bin/env python3
"""Check the policy template files (.docx and .pdf) against the markdown source.

Usage: verify.py <source.md> <file.docx> <file.pdf> [config.json]
Normally run through final.sh in this folder. Exits non-zero if any check fails.

The optional config.json is the one given to build_policy.js. If it holds "yourFirm",
the footer is expected to show that business name instead of the [Your firm] placeholder.

Needs Python 3 with pypdf and pdfplumber, and the Poppler tools pdftotext, pdffonts
and pdfimages (see README.md). The expected margins and colors below match the design
values at the top of build_policy.js: change them together.
"""
import difflib
import json
import re
import subprocess
import sys
import zipfile
from xml.etree import ElementTree as ET

if len(sys.argv) < 4:
    sys.exit('usage: verify.py <source.md> <file.docx> <file.pdf> [config.json]')
SRC, DOCX, PDF = sys.argv[1:4]
CONFIG = json.load(open(sys.argv[4], encoding='utf8')) if len(sys.argv) > 4 else {}
FIRM = CONFIG.get('yourFirm') or None
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
FOOTER_TEMPLATE = ('Template provided by [Your firm]. Not legal advice: have your attorney or compliance adviser '
                   'review before adopting. [Your firm] is not affiliated with or endorsed by Anthropic.')
FOOTER = FOOTER_TEMPLATE.replace('[Your firm]', FIRM) if FIRM else FOOTER_TEMPLATE
MARGIN_PT = 57.6          # 0.80 in
PAGE = (612.0, 792.0)     # US Letter
COLORS = {'1F3A5F', 'E3E9F0', 'BFC3C8', '595959'}   # navy accent, its pale tint, two neutral grays

fails = []


def check(ok, label, detail=''):
    print(('PASS  ' if ok else 'FAIL  ') + label + (('  ' + detail) if detail else ''))
    if not ok:
        fails.append(label)


def norm(s):
    """Wording-preserving cleanup: typographic quotes, runs of underscores, whitespace."""
    s = s.translate({0x2019: "'", 0x2018: "'", 0x201C: '"', 0x201D: '"', 0xA0: ' '})
    s = re.sub(r'_+', '_', s)
    return re.sub(r'\s+', ' ', s).strip()


# ------------------------------------------------------------------ the source
md = open(SRC, encoding='utf8').read().split('\n')
a = next(i for i, l in enumerate(md) if l.startswith('## [Firm name]'))
b = next(i for i, l in enumerate(md) if l.startswith('*I have read this policy'))
src_lines = [l for l in md[a:b + 1] if l.strip()]
src_blocks, src_cells, src_leads, src_meta_labels = [], [], [], []
for l in src_lines:
    if re.match(r'^\|\s*-', l):
        continue                                    # table separator row
    if l.startswith('|'):
        cells = [c.strip() for c in l.strip().strip('|').split('|')]
        src_cells.append(cells)
        src_blocks.extend(cells)
        continue
    if l.startswith('**Version'):
        src_meta_labels = re.findall(r'\*\*([^*]+)\*\*', l)
    else:
        m = re.match(r'^\*\*(?:\d+\.\s+)?([^*]+)\*\*', l)
        if m:
            src_leads.append(m.group(1))
    src_blocks.append(re.sub(r'^##\s+', '', l).replace('*', ''))
src_text = ' '.join(src_blocks)
src_placeholders = re.findall(r'\[[^\]]+\]', src_text)
print(f'source: lines {a + 1}-{b + 1}, {len(src_text.split())} words, {len(src_placeholders)} placeholders, '
      f'{len(src_cells)} table rows, {len(src_leads) - 1} numbered rules')
print('footer: ' + (f'business name "{FIRM}"' if FIRM else 'the [Your firm] placeholder'))

# ------------------------------------------------------------------ the .docx
z = zipfile.ZipFile(DOCX)
names = z.namelist()
doc = ET.fromstring(z.read('word/document.xml'))
ftr = ET.fromstring(z.read('word/footer1.xml'))
styles = ET.fromstring(z.read('word/styles.xml'))
numbering = ET.fromstring(z.read('word/numbering.xml'))
body = doc.find(W + 'body')


def ptext(p):
    t = ''
    for el in p.iter():
        if el.tag == W + 't':
            t += el.text or ''
        elif el.tag in (W + 'tab', W + 'br'):
            t += ' '
    return t


def run_info(parent):
    """[(text, highlighted, bold, italic, rStyle)] for every run under parent."""
    out = []
    for r in parent.iter(W + 'r'):
        rpr = r.find(W + 'rPr')
        get = (lambda tag: rpr.find(W + tag) if rpr is not None else None)
        out.append((''.join(t.text or '' for t in r.findall(W + 't')),
                    get('highlight') is not None, get('b') is not None, get('i') is not None,
                    (get('rStyle').get(W + 'val') if get('rStyle') is not None else None)))
    return out


docx_blocks, rule_paras, n = [], [], 0
tables = body.findall(W + 'tbl')
for el in body:
    if el.tag == W + 'p':
        t = ptext(el)
        if el.find(f'{W}pPr/{W}numPr') is not None:
            n += 1
            t = f'{n}. {t}'
            rule_paras.append(el)
        docx_blocks.append(t)
    elif el.tag == W + 'tbl':
        for tr in el.findall(W + 'tr'):
            for tc in tr.findall(W + 'tc'):
                docx_blocks.append(' '.join(ptext(p) for p in tc.findall(W + 'p')))
docx_text = ' '.join(docx_blocks)

check(norm(docx_text) == norm(src_text), 'docx: body wording identical to the source (quote style, underscore runs and spacing aside)')
if norm(docx_text) != norm(src_text):
    for op in difflib.ndiff(norm(src_text).split(), norm(docx_text).split()):
        if op[0] in '+-':
            print('      ', op)

# character-level differences between source and docx, to report exactly what changed
raw_src = re.sub(r'\s+', ' ', src_text).strip()
raw_docx = re.sub(r'\s+', ' ', docx_text).strip()
sm = difflib.SequenceMatcher(None, raw_src, raw_docx, autojunk=False)
diffs = [(raw_src[i1:i2], raw_docx[j1:j2]) for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag != 'equal']
kinds = {}
for s_, d_ in diffs:
    if set(s_) <= set('"\'') and set(d_) <= set('\u2018\u2019\u201c\u201d'):
        k = f'straight {s_!r} -> typographic {d_!r}'
    elif set(s_ + d_) <= set('_'):
        k = 'length of an underscore run (blank line)'
    else:
        k = f'OTHER {s_!r} -> {d_!r}'
    kinds[k] = kinds.get(k, 0) + 1
print('      character-level differences from the source:', kinds)
check(not any(k.startswith('OTHER') for k in kinds), 'docx: only quote style and blank-line length differ from the source at character level')

# numbering really is 1. to 8.
num_ids = {p.find(f'{W}pPr/{W}numPr/{W}numId').get(W + 'val') for p in rule_paras}
lvl = None
if len(num_ids) == 1:
    num = numbering.find(f"{W}num[@{W}numId='{next(iter(num_ids))}']")
    abstract_id = num.find(W + 'abstractNumId').get(W + 'val') if num is not None else None
    lvl = numbering.find(f"{W}abstractNum[@{W}abstractNumId='{abstract_id}']/{W}lvl")
num_ok = lvl is not None and lvl.find(W + 'numFmt').get(W + 'val') == 'decimal' and lvl.find(W + 'lvlText').get(W + 'val') == '%1.' \
    and lvl.find(W + 'start').get(W + 'val') == '1'
check(num_ok and len(rule_paras) == 8 and len(num_ids) == 1, 'docx: eight rules in one decimal list (1. to 8.)', f'numId {num_ids}')

# bold lead-ins
lead_style = styles.find(f"{W}style[@{W}styleId='LeadIn']")
lead_bold = lead_style is not None and lead_style.find(f'{W}rPr/{W}b') is not None
lead_paras = [el for el in body if el.tag == W + 'p' and any(ri[4] == 'LeadIn' for ri in run_info(el))]
docx_leads = [''.join(ri[0] for ri in run_info(p) if ri[4] == 'LeadIn') for p in lead_paras]
check(lead_bold and [norm(x) for x in docx_leads] == [norm(x) for x in src_leads],
      'docx: bold lead-ins match the source', f'{len(docx_leads)} lead-ins: ' + ' | '.join(docx_leads))
meta_p = [el for el in body if el.tag == W + 'p' and ptext(el).startswith('Version')][0]
check([ri[0] for ri in run_info(meta_p) if ri[2]] == src_meta_labels, 'docx: Version / Effective / AI lead / Next review row with bold labels',
      ptext(meta_p))
sign_p = [el for el in body if el.tag == W + 'p' and ptext(el).startswith('I have read')][0]
check(all(ri[3] for ri in run_info(sign_p)), 'docx: sign-off statement is italic')
fields_p = [el for el in body if el.tag == W + 'p' and ptext(el).startswith('Name ')][0]
check(re.fullmatch(r'Name _+ +Signature _+ +Date _+', ptext(fields_p)) is not None, 'docx: Name / Signature / Date line present', ptext(fields_p))

# placeholders: every [bracketed] item highlighted, nothing else highlighted
for part, root, expected in (('body', body, [norm(x) for x in src_placeholders]), ('footer', ftr, re.findall(r'\[[^\]]+\]', FOOTER))):
    infos = run_info(root)
    hl = [t for t, h, *_ in infos if h]
    bad_plain = [t for t, h, *_ in infos if not h and ('[' in t or ']' in t)]
    bad_hl = [t for t in hl if not re.fullmatch(r'\[[^\]]+\]', t)]
    label = (f'docx {part}: all {len(expected)} placeholders highlighted, nothing else highlighted' if expected
             else f'docx {part}: no placeholder left, nothing highlighted')
    check([norm(x) for x in hl] == expected and not bad_plain and not bad_hl, label, ' '.join(hl))
hl_vals = {el.get(W + 'val') for root in (body, ftr) for el in root.iter(W + 'highlight')}
check(hl_vals == {'yellow'}, 'docx: placeholders use the Word highlighter (yellow), removable with Text Highlight Color > No Color')

# table
check(len(tables) == 1, 'docx: exactly one table')
tbl = tables[0]
rows = tbl.findall(W + 'tr')
grid = [[norm(' '.join(ptext(p) for p in tc.findall(W + 'p'))) for tc in tr.findall(W + 'tc')] for tr in rows]
check(grid == [[norm(c) for c in r] for r in src_cells], 'docx: table is 4 rows x 3 columns and every cell matches the source',
      f'{len(grid)} rows x {len(grid[0])} cols')
hdr = rows[0]
fills = [tc.find(f'{W}tcPr/{W}shd').get(W + 'fill') if tc.find(f'{W}tcPr/{W}shd') is not None else None for tc in hdr.findall(W + 'tc')]
other_fills = [tc.find(f'{W}tcPr/{W}shd') for tr in rows[1:] for tc in tr.findall(W + 'tc')]
check(all(f and f.upper() not in ('AUTO', 'FFFFFF') for f in fills) and hdr.find(f'{W}trPr/{W}tblHeader') is not None and not any(x is not None for x in other_fills),
      'docx: header row shaded and marked as a header row; data rows unshaded', f'fill {fills}')
gridcols = [int(g.get(W + 'w')) for g in tbl.findall(f'{W}tblGrid/{W}gridCol')]
tblw = int(tbl.find(f'{W}tblPr/{W}tblW').get(W + 'w'))
cellw = [[int(tc.find(f'{W}tcPr/{W}tcW').get(W + 'w')) for tc in tr.findall(W + 'tc')] for tr in rows]
check(sum(gridcols) == tblw and all(r == gridcols for r in cellw), 'docx: column widths consistent (grid = cells = table width)', f'{gridcols} = {tblw}')

# footer
if FIRM:
    check(norm(ptext(ftr)) == norm(FOOTER), 'docx: footer text as specified, with the business name', ptext(ftr).strip())
else:
    check(ptext(ftr).strip() == FOOTER, 'docx: footer text exactly as specified')

# page setup, fonts, sizes, colors, no images
sect = body.find(W + 'sectPr')
pg, mar = sect.find(W + 'pgSz'), sect.find(W + 'pgMar')
check((pg.get(W + 'w'), pg.get(W + 'h')) == ('12240', '15840'), 'docx: US Letter page (8.5 x 11 in)')
margins = {k: int(mar.get(W + k)) / 1440 for k in ('top', 'bottom', 'left', 'right')}
check(all(0.7 <= v <= 0.9 for v in margins.values()), 'docx: margins within 0.7 to 0.9 in', str(margins))
rpr = styles.find(f'{W}docDefaults/{W}rPrDefault/{W}rPr')
body_pt = int(rpr.find(W + 'sz').get(W + 'val')) / 2
body_font = rpr.find(W + 'rFonts').get(W + 'ascii')
used_styles = {el.get(W + 'val') for el in body.iter(W + 'pStyle')} | {el.get(W + 'val') for el in ftr.iter(W + 'pStyle')}
sizes = {'body': body_pt}
for sid in sorted(used_styles):
    st = styles.find(f"{W}style[@{W}styleId='{sid}']")
    sz = st.find(f'{W}rPr/{W}sz') if st is not None else None
    if sz is not None:
        sizes[sid] = int(sz.get(W + 'val')) / 2
direct_sizes = [el.get(W + 'val') for el in body.iter(W + 'sz')]
check(10 <= body_pt <= 11 and sizes.get('TableText', body_pt) >= 10 and not direct_sizes, 'docx: body text 10 to 11 pt (table text at least 10 pt)',
      f'{body_font}; sizes in pt: {sizes}')


def colors_in(root):
    out = set()
    for el in root.iter():
        if el.tag == W + 'color' and el.get(W + 'val'):
            out.add(el.get(W + 'val').upper())          # text color
        for attr in (W + 'color', W + 'fill'):            # border color, cell fill
            if el.tag != W + 'color' and el.get(attr):
                out.add(el.get(attr).upper())
    return out


# styles.xml also carries the docx package's stock definitions (Hyperlink etc.); look only at the styles in use
used_colors = set()
for root in (doc, ftr, numbering):
    used_colors |= colors_in(root)
for sid in used_styles | {'LeadIn', 'Normal'}:
    st = styles.find(f"{W}style[@{W}styleId='{sid}']")
    if st is not None:
        used_colors |= colors_in(st)
used_colors.discard('AUTO')
check(used_colors == COLORS,
      'docx: one accent color (navy 1F3A5F and its pale tint E3E9F0) plus neutral grays', str(sorted(used_colors)))
has_media = any(nm.startswith('word/media/') for nm in names)
has_drawing = any(True for _ in doc.iter(W + 'drawing')) or any(True for _ in doc.iter(W + 'pict')) or any(True for _ in ftr.iter(W + 'drawing'))
check(not has_media and not has_drawing, 'docx: no images or logos')
check(not any(nm.endswith('/') for nm in names), 'docx: no folder entries in the ZIP')
empties = [el for el in body if el.tag == W + 'p' and not ptext(el).strip()]
check(not empties, 'docx: no empty paragraphs')
check(not any(True for _ in doc.iter(W + 'ins')) and not any(True for _ in doc.iter(W + 'del')) and 'word/comments.xml' not in names,
      'docx: no tracked changes or comments')

# ------------------------------------------------------------------ the .pdf
from pypdf import PdfReader  # noqa: E402
import pdfplumber  # noqa: E402

reader = PdfReader(PDF)
box = reader.pages[0].mediabox
check(len(reader.pages) == 1, 'pdf: exactly one page', f'{len(reader.pages)} page(s)')
check((round(float(box.width), 1), round(float(box.height), 1)) == PAGE, 'pdf: US Letter page', f'{float(box.width)} x {float(box.height)} pt')
pdf_text = subprocess.run(['pdftotext', '-raw', PDF, '-'], capture_output=True, text=True).stdout.replace('\f', ' ')
expected_pdf = norm(src_text + ' ' + FOOTER)
check(norm(pdf_text) == expected_pdf, 'pdf: full text (body then footer) identical to the source wording, in order')
if norm(pdf_text) != expected_pdf:
    for op in difflib.ndiff(expected_pdf.split(), norm(pdf_text).split()):
        if op[0] in '+-':
            print('      ', op)
fonts = subprocess.run(['pdffonts', PDF], capture_output=True, text=True).stdout.strip().split('\n')[2:]
check(fonts and all(re.search(r'\byes\s+yes\s+yes\b', f) for f in fonts), 'pdf: all fonts embedded', '; '.join(f.split()[0] for f in fonts))
imgs = subprocess.run(['pdfimages', '-list', PDF], capture_output=True, text=True).stdout.strip().split('\n')[2:]
check(not imgs, 'pdf: no images')

with pdfplumber.open(PDF) as pdf:
    page = pdf.pages[0]
    words = page.extract_words()
    x0, x1 = min(w['x0'] for w in words), max(w['x1'] for w in words)
    foot_top = min(w['top'] for w in words if w['text'] == 'Template')
    body_bottom = max(w['bottom'] for w in words if w['top'] < foot_top - 1)
    foot_bottom = max(w['bottom'] for w in words)
    top = min(w['top'] for w in words)
    check(x0 >= MARGIN_PT - 0.5 and x1 <= PAGE[0] - MARGIN_PT + 0.5, 'pdf: all text inside the left and right margins',
          f'text spans x {x0:.1f} to {x1:.1f} pt; margins at {MARGIN_PT} and {PAGE[0] - MARGIN_PT:.1f}')
    check(body_bottom <= PAGE[1] - MARGIN_PT, 'pdf: body text ends above the bottom margin',
          f'last body line ends at {body_bottom:.1f} pt; limit {PAGE[1] - MARGIN_PT:.1f} pt; spare {(PAGE[1] - MARGIN_PT - body_bottom) / 72:.2f} in')
    check(foot_top > PAGE[1] - MARGIN_PT and foot_bottom <= PAGE[1] - 18, 'pdf: footer sits inside the bottom margin, clear of the page edge',
          f'footer text {foot_top:.1f} to {foot_bottom:.1f} pt of {PAGE[1]:.0f}')
    # table: grid taken from the drawing itself (header fill rectangles and the horizontal rules)
    tint = [r for r in page.rects if r['height'] > 10 and r['width'] > 20 and tuple(round(c, 2) for c in r['non_stroking_color']) not in ((1.0, 1.0, 0.0), (1.0, 1.0, 1.0))]
    col_x0 = sorted({round(r['x0'], 1) for r in tint})
    t_left, t_right = min(r['x0'] for r in tint), max(r['x1'] for r in tint)
    xs = col_x0 + [round(t_right, 1)]
    rules_y = sorted({round(l['top'], 1) for l in page.lines if abs(l['x0'] - t_left) < 0.6 and abs(l['x1'] - t_right) < 0.6})
    band_bottom = round(max(r['bottom'] for r in tint), 1)
    check(len(col_x0) == 3 and len({round(r['top'], 1) for r in tint}) == 1, 'pdf: header row is shaded across all three columns',
          f"fill RGB {tuple(round(c * 255) for c in tint[0]['non_stroking_color'])}, columns start at {col_x0}")
    check(len(rules_y) == 4, 'pdf: table has a top rule, two row dividers and a bottom rule (the header band ends on its own edge)',
          f'rules at y = {rules_y}; header band ends at y = {band_bottom}')
    ys = sorted(rules_y + [band_bottom])
    crop = page.crop((t_left - 1, ys[0] - 1, t_right + 1, ys[-1] + 1))
    t = crop.extract_table({'vertical_strategy': 'explicit', 'explicit_vertical_lines': xs,
                            'horizontal_strategy': 'explicit', 'explicit_horizontal_lines': ys})
    got = [[norm((c or '').replace('\n', ' ')) for c in r] for r in t] if t else None
    want = [[norm(c) for c in r] for r in src_cells]
    check(got == want, 'pdf: table intact, 4 rows x 3 columns, every cell matches the source',
          f'{len(got)} rows x {len(got[0])} cols; table spans x {t_left:.1f}-{t_right:.1f}, y {ys[0]}-{ys[-1]} pt' if got else 'no table found')
    if got != want:
        print('      extracted:', got)
    # nothing in the table reaches past its rules
    tw = [w for w in words if ys[0] < w['top'] < ys[-1]]
    check(all(t_left <= w['x0'] and w['x1'] <= t_right for w in tw) and max(w['bottom'] for w in tw) < ys[-1],
          'pdf: all table text sits inside the table rules')

print()
print('RESULT:', 'ALL CHECKS PASSED' if not fails else f'{len(fails)} CHECK(S) FAILED: ' + '; '.join(fails))
sys.exit(1 if fails else 0)
