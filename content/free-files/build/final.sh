#!/usr/bin/env bash
# Rebuilds the two free policy files from the policy source and checks them.
#
#   bash final.sh                         prints the name the website uses in the footer: firmName
#                                         in website/site-settings.js, or else yourName. While both
#                                         are empty, the footer keeps the [Your firm] placeholder.
#   bash final.sh "Another name"          prints that name instead
#
# What the computer needs is listed in README.md in this folder. This script installs nothing.
# Working files go to a temporary folder outside the repository. The two finished files are
# replaced only after every check has passed.
#
# Optional settings (environment variables):
#   OUT_DIR=/some/folder     write the two files there instead of the folder above this one
#   POLICY_SOURCE=/a/file    read the policy text from another markdown file
#   SOFFICE="command"        the LibreOffice command, if it is not found automatically
#   DOCX_VALIDATOR=/a/file   a Python script that checks a .docx against the Word file format
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO="$(cd "$HERE/../../.." && pwd)"
SRC="${POLICY_SOURCE:-$REPO/launch_kit/3-ai-acceptable-use-policy-template.md}"
OUT_DIR="${OUT_DIR:-$(cd "$HERE/.." && pwd)}"
NAME=ai-acceptable-use-policy-template
FIRM="${1:-}"

fail() { echo "STOPPED: $*" >&2; exit 1; }

# ---------------------------------------------------------------- what this script needs
[ -f "$SRC" ] || fail "policy source not found: $SRC"
[ -d "$OUT_DIR" ] || fail "output folder not found: $OUT_DIR"
for tool in node python3 pdftotext pdftoppm pdfinfo pdffonts pdfimages; do
  command -v "$tool" >/dev/null 2>&1 || fail "'$tool' is not installed. See README.md in $HERE"
done
if ! (cd "$HERE" && node -e "require('docx')") >/dev/null 2>&1; then
  # Node does not look in the global package folder unless NODE_PATH names it.
  NODE_PATH="$(npm root -g 2>/dev/null || true)${NODE_PATH:+:$NODE_PATH}"
  export NODE_PATH
  (cd "$HERE" && node -e "require('docx')") >/dev/null 2>&1 \
    || fail "the 'docx' package for Node.js is missing. Install it with: npm install -g docx"
fi
python3 -c "import pypdf, pdfplumber, PIL" >/dev/null 2>&1 \
  || fail "Python is missing a package. Install them with: python3 -m pip install pypdf pdfplumber Pillow"
OFFICE_COMMAND="${SOFFICE:-}"
if [ -z "$OFFICE_COMMAND" ]; then
  for candidate in soffice libreoffice /Applications/LibreOffice.app/Contents/MacOS/soffice; do
    if command -v "$candidate" >/dev/null 2>&1; then OFFICE_COMMAND="$candidate"; break; fi
  done
fi
[ -n "$OFFICE_COMMAND" ] || fail "LibreOffice is not installed (no 'soffice' command). See README.md in $HERE"
read -r -a OFFICE <<< "$OFFICE_COMMAND"
SETTINGS="$REPO/website/site-settings.js"
if [ "$#" -eq 0 ] && [ -f "$SETTINGS" ]; then
  FIRM="$(node -e '
    global.window = {};
    require(process.argv[1]);
    const { firmName, yourName } = window.SITE_SETTINGS;
    const filled = (name) => typeof name === "string" && name.trim() !== "" && !/[\[\]]/.test(name);
    process.stdout.write(([firmName, yourName].find(filled) || "").trim());
  ' "$SETTINGS" 2>/dev/null)" || fail "cannot read $SETTINGS. This names the line to fix: python3 tools/check_website.py"
  echo "Name in the footer, from website/site-settings.js: ${FIRM:-none yet, so it stays [Your firm]}"
fi
case "$FIRM" in *"["*|*"]"*) fail "type the business name without square brackets" ;; esac

TEMP_BASE="${TMPDIR:-/tmp}"
WORK="$(mktemp -d "${TEMP_BASE%/}/policy-build.XXXXXX")"
mkdir -p "$WORK/pages"
trap 'echo "STOPPED: a step failed. The files in $OUT_DIR were not changed. Working files: $WORK" >&2' ERR

# The footer setting, passed to the build and to the checks.
python3 -c 'import json, sys; json.dump({"yourFirm": sys.argv[1]} if sys.argv[1] else {}, open(sys.argv[2], "w", encoding="utf8"))' "$FIRM" "$WORK/config.json"

# Tagged PDF (readable by screen readers) that opens on the page, with no bookmark pane.
PDF_OPTIONS='pdf:writer_pdf_Export:{"UseTaggedPDF":{"type":"boolean","value":"true"},"ExportBookmarks":{"type":"boolean","value":"false"},"InitialView":{"type":"long","value":"0"}}'

to_pdf() {   # to_pdf <file.docx> <output folder> <export setting>
  # A profile folder of its own keeps this run apart from any LibreOffice that is open.
  "${OFFICE[@]}" "-env:UserInstallation=file://$WORK/office-profile" --headless --convert-to "$3" --outdir "$2" "$1" >"$WORK/office.log" 2>&1 \
    || { cat "$WORK/office.log" >&2; fail "LibreOffice could not convert $1"; }
  [ -s "$2/$(basename "${1%.docx}").pdf" ] || { cat "$WORK/office.log" >&2; fail "LibreOffice did not write a PDF for $1"; }
}

echo "== 1. Build the Word file from $SRC"
node "$HERE/build_policy.js" "$SRC" "$WORK/$NAME.docx" "$WORK/config.json"
if [ -n "${DOCX_VALIDATOR:-}" ]; then
  echo "== Check the Word file against the file format"
  python3 "$DOCX_VALIDATOR" "$WORK/$NAME.docx"
fi

echo "== 2. Make the PDF from the Word file"
to_pdf "$WORK/$NAME.docx" "$WORK" "$PDF_OPTIONS"
echo "made $WORK/$NAME.pdf"

echo "== 3. Check both files against the source"
python3 "$HERE/verify.py" "$SRC" "$WORK/$NAME.docx" "$WORK/$NAME.pdf" "$WORK/config.json"

echo "== 4. Draw each file as a picture"
# The Word file is drawn through LibreOffice with its default settings. The PDF is drawn directly.
mkdir -p "$WORK/pages/from-word"
cp "$WORK/$NAME.docx" "$WORK/pages/from-word/$NAME.docx"
to_pdf "$WORK/pages/from-word/$NAME.docx" "$WORK/pages/from-word" pdf
echo "Word file: $(pdfinfo "$WORK/pages/from-word/$NAME.pdf" | awk '/^Pages/{print $2}') page(s)"
echo "PDF:       $(pdfinfo "$WORK/$NAME.pdf" | awk '/^Pages/{print $2}') page(s)"
pdftoppm -png -r 150 "$WORK/pages/from-word/$NAME.pdf" "$WORK/pages/word-file-page"
pdftoppm -png -r 150 "$WORK/$NAME.pdf" "$WORK/pages/pdf-page"

echo "== 5. Check the pictures"
python3 - "$WORK/pages" <<'EOF'
import glob, sys
from PIL import Image, ImageChops
word = sorted(glob.glob(sys.argv[1] + '/word-file-page-*.png'))
pdf = sorted(glob.glob(sys.argv[1] + '/pdf-page-*.png'))
print('pictures: Word file', len(word), '| PDF', len(pdf))
assert len(word) == 1 and len(pdf) == 1, 'expected exactly one page picture per file'
a, b = Image.open(word[0]).convert('RGB'), Image.open(pdf[0]).convert('RGB')
print('picture size', a.size, b.size, '(150 dots per inch; 8.5 x 11 in = 1275 x 1650)')
print('difference between the two pictures:', ImageChops.difference(a, b).getbbox() or 'none')
for name, im in (('Word file', a), ('PDF', b)):
    white = Image.new('RGB', im.size, (255, 255, 255))
    left, top, right, bottom = ImageChops.difference(im, white).getbbox()
    w, h = im.size
    print(f'{name}: content starts {left / 150:.2f} in from the left, {(w - right) / 150:.2f} in from the right, '
          f'{top / 150:.2f} in from the top, {(h - bottom) / 150:.2f} in from the bottom')
    assert left / 150 >= 0.78 and (w - right) / 150 >= 0.78 and top / 150 >= 0.78 and (h - bottom) / 150 >= 0.30, \
        'content is too close to the page edge'
print('nothing is drawn outside the margins (the footer sits in the bottom margin by design)')
EOF

echo "== 6. Put the two files in place"
trap 'echo "STOPPED while copying the files into $OUT_DIR. Check both files there. Good copies: $WORK" >&2' ERR
cp "$WORK/$NAME.docx" "$OUT_DIR/$NAME.docx"
cp "$WORK/$NAME.pdf" "$OUT_DIR/$NAME.pdf"
cmp "$WORK/$NAME.docx" "$OUT_DIR/$NAME.docx"
cmp "$WORK/$NAME.pdf" "$OUT_DIR/$NAME.pdf"

# The website gives away the same two files. A build into another folder leaves it alone.
SITE_FILES="$REPO/website/files"
if [ "$OUT_DIR" = "$(cd "$HERE/.." && pwd)" ] && [ -d "$SITE_FILES" ]; then
  echo "== 7. Refresh the copies on the website"
  trap 'echo "STOPPED while copying the files into $SITE_FILES. The files in $OUT_DIR are good." >&2' ERR
  cp "$OUT_DIR/$NAME.docx" "$OUT_DIR/$NAME.pdf" "$SITE_FILES/"
  cmp "$OUT_DIR/$NAME.docx" "$SITE_FILES/$NAME.docx"
  cmp "$OUT_DIR/$NAME.pdf" "$SITE_FILES/$NAME.pdf"
fi

echo
echo "DONE. Every check passed and both files are one page."
echo "  $OUT_DIR/$NAME.docx"
echo "  $OUT_DIR/$NAME.pdf"
echo "Look at the two page pictures before you publish:"
echo "  $WORK/pages/word-file-page-1.png"
echo "  $WORK/pages/pdf-page-1.png"
