# Rebuilding the policy template files

The three scripts in this folder make the two free files in the folder above:

- `ai-acceptable-use-policy-template.docx`
- `ai-acceptable-use-policy-template.pdf`

Both are built from the policy text in `launch_kit/3-ai-acceptable-use-policy-template.md`. Change the wording there, not in the Word file, then rebuild.

## How to rebuild

From the top folder of this repository:

```
bash content/free-files/build/final.sh
```

The footer shows the name the website uses. The script takes it from `website/site-settings.js`: `firmName`, or else `yourName`. While both are empty, the footer keeps `[Your firm]`. To print another name, type it inside quotes, without square brackets:

```
bash content/free-files/build/final.sh "Another name"
```

The script builds the Word file, makes the PDF from it, runs the checks and draws a picture of each page. It ends with `DONE` if every check passed. If a check fails it stops and leaves the two finished files as they were. Look at the two page pictures before you publish. The script prints where they are.

To try a change without replacing the finished files, send the output somewhere else:

```
OUT_DIR=/some/other/folder bash content/free-files/build/final.sh
```

## What the scripts need

The scripts install nothing, and no packages are kept in this repository. The computer needs:

| Need | Used for | Tested with |
|---|---|---|
| A bash shell (Mac or Linux) | runs `final.sh` | bash 5.2 |
| Node.js | runs `build_policy.js` | 22.24 |
| The `docx` package from npm | writes the Word file | 9.8.1 |
| LibreOffice | turns the Word file into the PDF | 24.2 |
| Python 3 with `pypdf`, `pdfplumber` and `Pillow` | runs the checks | Python 3.13, pypdf 6.21, pdfplumber 0.11, Pillow 13.0 |
| Poppler tools: `pdftotext`, `pdftoppm`, `pdfinfo`, `pdffonts`, `pdfimages` | read and draw the PDF | 24.02 |
| Fonts: Arial and Cambria, or Liberation Sans and Caladea | the same line breaks as the published files | Liberation Sans, Caladea |

Install the two sets of packages like this. The `-g` keeps `node_modules` out of this repository:

```
npm install -g docx
python3 -m pip install pypdf pdfplumber Pillow
```

Tested on Linux on 29 December 2026. Not tested on a Mac or on Windows.

## What each script does

| File | What it does |
|---|---|
| `final.sh` | Runs everything in order. Start here. |
| `build_policy.js` | Reads the policy text from the source and writes the Word file. The design values (fonts, sizes, colours, margins) are at the top. |
| `verify.py` | Checks both files against the source: one page each, the same words, the table intact, the placeholders highlighted. |

If you change the margins or colours in `build_policy.js`, change the matching values at the top of `verify.py` too.

The checks open the Word file with LibreOffice, not with Microsoft Word. Open the `.docx` in Word once before you publish it.
