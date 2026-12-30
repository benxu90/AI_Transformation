// Builds the one-page AI acceptable-use policy template (.docx) from the markdown source.
//
// Usage: node build_policy.js <source.md> <output.docx> [config.json]
// Normally run through final.sh in this folder, which also makes the PDF and runs the checks.
//
// Needs Node.js and the "docx" package from npm (see README.md).
// The policy text is read from the source file, never retyped, so the wording cannot drift.

const fs = require('fs');
const path = require('path');
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, Footer,
  AlignmentType, BorderStyle, WidthType, ShadingType, LevelFormat, HeadingLevel,
  VerticalAlign, TableLayoutType, LineRuleType,
} = require('docx');

const [, , SRC, OUT, CFG] = process.argv;
if (!SRC || !OUT) {
  console.error('usage: node build_policy.js <source.md> <output.docx> [config.json]');
  process.exit(2);
}

// ---------------------------------------------------------------- design values
// Any of these can be overridden by a key of the same name in config.json.
const C = Object.assign({
  bodyFont: 'Arial',
  titleFont: 'Cambria',
  accent: '1D1E21',        // charcoal: the title, the headings and the first words of each rule
  brand: 'DDB300',         // dark yellow, the brand colour: one thick line under the title
  headFill: 'F4F4F5',      // light grey: the table's header row
  rule: 'BFC3C8',          // neutral grey hairlines
  gray: '595959',          // neutral grey footer text
  highlight: 'yellow',     // Word highlighter color for placeholders
  bodySize: 10,            // pt
  tableSize: 10,           // pt
  metaSize: 10,            // pt
  titleSize: 20,           // pt
  footerSize: 8,           // pt
  line: 254,               // 240 = single
  paraAfter: 84,           // twips (1440 twips = 1 inch)
  // Page geometry. A4 leaves spare room at the foot of the page, so a line that wraps one word
  // earlier in Word than in the PDF does not push the policy onto a second page.
  marginTop: 1134, marginBottom: 1134, marginLeft: 1134, marginRight: 1134, // 20 mm
  footerDist: 475,         // 0.33 in
  hang: 324,               // hanging indent of the numbered rules, twips (0.225 in)
  col: [1340, 0, 3380],    // table column widths; the middle one takes the remainder
  cellPadV: 40, cellPadH: 90,
  afterTable: 120,         // space between the table and the next rule, twips
  signBefore: 160,         // space above the sign-off rule, twips
  signGap: 400,            // space above the Name / Signature / Date row, twips
  underscores: [23, 24, 12],
  fieldGap: 4,             // spaces between the sign-off fields
  kern: null,              // null = leave unset (Word then applies no pair kerning)
  yourFirm: null,          // business name for the footer; null keeps the [Your firm] placeholder
  fillLineSize: 4,         // eighths of a point; fill-colored borders between the shaded header cells
  headerRule: false,       // no hairline under the shaded header row: the band's own edge does that job
}, CFG ? JSON.parse(fs.readFileSync(CFG, 'utf8')) : {});

const PAGE_W = 11906, PAGE_H = 16838;                 // A4
const CONTENT_W = PAGE_W - C.marginLeft - C.marginRight;
const TABLE_W = CONTENT_W - C.hang;
const COLS = [C.col[0], TABLE_W - C.col[0] - C.col[2], C.col[2]];
const hp = (pt) => Math.round(pt * 2);                // points -> half-points

// ---------------------------------------------------------------- read the source
const md = fs.readFileSync(SRC, 'utf8').split(/\r?\n/);
const first = md.findIndex((l) => /^##\s+\[Business name\]/.test(l));
const last = md.findIndex((l) => /^\*I have read this policy/.test(l));
if (first < 0 || last < 0 || last < first) throw new Error('policy block not found in source');
const block = md.slice(first, last + 1).filter((l) => l.trim() !== '');

// Typographic quotes only; no other character is touched.
const typo = (s) => s
  .replace(/(^|[\s(\[])"/g, '$1\u201C').replace(/"/g, '\u201D')
  .replace(/(^|[\s(\[])'/g, '$1\u2018').replace(/'/g, '\u2019');

// **bold** / *italic* / plain -> [{text, bold, italics}]
function inline(s) {
  const out = [];
  const re = /\*\*([^*]+)\*\*|\*([^*]+)\*/g;
  let i = 0, m;
  while ((m = re.exec(s))) {
    if (m.index > i) out.push({ text: s.slice(i, m.index) });
    out.push(m[1] !== undefined ? { text: m[1], bold: true } : { text: m[2], italics: true });
    i = re.lastIndex;
  }
  if (i < s.length) out.push({ text: s.slice(i) });
  return out;
}

// Text -> runs, with every [placeholder] highlighted.
function runs(text, opts = {}) {
  return typo(text).split(/(\[[^\]]+\])/g).filter((p) => p.length).map((p) => new TextRun({
    text: p, ...opts, ...(/^\[.*\]$/.test(p) ? { highlight: C.highlight } : {}),
  }));
}

let title = null, meta = null, why = null, sign = null;
const rules = [], tableRows = [];
for (const l of block) {
  let m;
  if ((m = /^##\s+(.*)$/.exec(l))) title = m[1];
  else if (/^\*\*Version\*\*/.test(l)) meta = l;
  else if ((m = /^\*\*(\d+)\.\s+([^*]+)\*\*\s*(.*)$/.exec(l))) rules.push({ n: +m[1], lead: m[2], body: m[3] });
  else if ((m = /^\*\*([^*]+)\*\*\s+(.*)$/.exec(l))) why = { lead: m[1], body: m[2] };
  else if (/^\|/.test(l)) {
    if (!/^\|\s*-+/.test(l)) tableRows.push(l.replace(/^\|/, '').replace(/\|\s*$/, '').split('|').map((c) => c.trim()));
  } else if ((m = /^\*([^*]+)\*\s+(.*)$/.exec(l))) sign = { statement: m[1], fields: [...m[2].matchAll(/(\S+)\s+_+/g)].map((x) => x[1]) };
  else throw new Error('unrecognized source line: ' + l);
}
if (!title || !meta || !why || !sign) throw new Error('missing a block in the source');
if (rules.length !== 8 || rules.some((r, i) => r.n !== i + 1)) throw new Error('expected rules 1 to 8');
if (tableRows.length !== 4 || tableRows.some((r) => r.length !== 3)) throw new Error('expected a 3 x 4 table');
if (sign.fields.length !== 3) throw new Error('expected three sign-off fields');

// ---------------------------------------------------------------- building blocks
const hair = { style: BorderStyle.SINGLE, size: 4, color: C.rule };
const none = { style: BorderStyle.NONE, size: 0, color: 'auto' };
// Cell-level "no border" as Word itself writes it (w:val="nil") when one cell's border is removed
// from a table that has borders. Used on both sides of the header row's lower edge.
const nil = { style: BorderStyle.NIL, size: 0, color: 'auto' };
const accentLine = { style: BorderStyle.SINGLE, size: 6, color: C.accent };
// Borders in the fill color between the shaded header cells: without them, PDF viewers
// show hairline gaps between adjoining shaded cells at some zoom levels.
const fillLine = { style: BorderStyle.SINGLE, size: C.fillLineSize, color: C.headFill };
const cellMargins = { top: C.cellPadV, bottom: C.cellPadV, left: C.cellPadH, right: C.cellPadH };

function cell(text, width, { header = false, firstData = false, bold = false, col = 0, cols = 1 } = {}) {
  const headerBorders = {
    ...(col > 0 ? { left: fillLine } : {}),
    ...(col < cols - 1 ? { right: fillLine } : {}),
    ...(C.headerRule ? {} : { bottom: nil }),
  };
  return new TableCell({
    width: { size: width, type: WidthType.DXA },
    margins: cellMargins,
    verticalAlign: VerticalAlign.TOP,
    ...(header ? { shading: { type: ShadingType.CLEAR, color: 'auto', fill: C.headFill }, borders: headerBorders } : {}),
    ...(firstData && !C.headerRule ? { borders: { top: nil } } : {}),
    children: [new Paragraph({
      style: header ? 'TableHeading' : 'TableText',
      children: runs(text, bold ? { bold: true } : {}),
    })],
  });
}

const dataTable = new Table({
  width: { size: TABLE_W, type: WidthType.DXA },
  columnWidths: COLS,
  indent: { size: C.hang, type: WidthType.DXA },
  layout: TableLayoutType.FIXED,
  borders: { top: accentLine, bottom: hair, left: none, right: none, insideHorizontal: hair, insideVertical: none },
  rows: tableRows.map((r, i) => new TableRow({
    tableHeader: i === 0,
    cantSplit: true,
    children: r.map((t, j) => cell(t, COLS[j], { header: i === 0, firstData: i === 1, bold: i > 0 && j === 0, col: j, cols: r.length })),
  })),
});

const children = [];

children.push(new Paragraph({ heading: HeadingLevel.TITLE, children: runs(title) }));

children.push(new Paragraph({
  style: 'PolicyDetails',
  children: inline(meta).flatMap((t) => runs(t.text, t.bold ? { bold: true } : {})),
}));

children.push(new Paragraph({
  style: 'PolicyIntro',
  children: [...runs(why.lead, { style: 'LeadIn' }), ...runs(' ' + why.body)],
}));

for (const r of rules) {
  const hasTable = r.n === 2;
  const afterTable = r.n === 3;
  children.push(new Paragraph({
    style: 'PolicyRule',
    numbering: { reference: 'policy-rules', level: 0 },
    ...(hasTable ? { keepNext: true } : {}),
    ...(afterTable ? { spacing: { before: C.afterTable } } : {}),
    children: [...runs(r.lead, { style: 'LeadIn' }), ...(r.body ? runs(' ' + r.body) : [])],
  }));
  if (hasTable) children.push(dataTable);
}

children.push(new Paragraph({ style: 'SignOff', children: runs(sign.statement, { italics: true }) }));
children.push(new Paragraph({
  style: 'SignOffFields',
  children: [new TextRun({
    text: sign.fields.map((f, i) => f + ' ' + '_'.repeat(C.underscores[i])).join(' '.repeat(C.fieldGap)),
  })],
}));

const FOOTER_TEXT = 'Template provided by [Your firm]. Not legal advice: have your lawyer or compliance adviser review it before you adopt it. [Your firm] is not affiliated with or endorsed by Anthropic.';
// Optional: {"yourFirm": "Name"} in the config prints the business name instead of the [Your firm] placeholder.
const FOOTER = C.yourFirm ? FOOTER_TEXT.split('[Your firm]').join(C.yourFirm) : FOOTER_TEXT;
const footer = new Footer({ children: [new Paragraph({ style: 'Footer', children: runs(FOOTER) })] });

// ---------------------------------------------------------------- styles
const kern = C.kern === null ? {} : { kern: C.kern };
const doc = new Document({
  creator: '',
  lastModifiedBy: '',
  title: 'AI acceptable-use policy template',
  description: 'One-page AI acceptable-use policy template for a business that uses Claude in its marketing and sales work.',
  styles: {
    default: {
      document: {
        run: { font: C.bodyFont, size: hp(C.bodySize), language: { value: 'en-AU' }, ...kern },
        paragraph: { spacing: { after: C.paraAfter, line: C.line, lineRule: LineRuleType.AUTO } },
      },
      title: {
        run: { font: C.titleFont, size: hp(C.titleSize), bold: true, color: C.accent, ...kern },
        paragraph: { spacing: { before: 0, after: 80, line: 240, lineRule: LineRuleType.AUTO }, keepNext: true },
      },
      // Not used on the page; styled so that a heading a business adds stays in the same palette.
      ...Object.fromEntries([13, 12, 11, 10.5, 10.5, 10.5].map((pt, i) => ['heading' + (i + 1), {
        run: { font: C.bodyFont, size: hp(pt), bold: true, color: C.accent },
        paragraph: { spacing: { before: 200, after: 80 }, keepNext: true },
      }])),
    },
    characterStyles: [
      { id: 'LeadIn', name: 'Lead-in', basedOn: 'DefaultParagraphFont', quickFormat: true, run: { bold: true, color: C.accent } },
    ],
    paragraphStyles: [
      {
        id: 'PolicyDetails', name: 'Policy Details', basedOn: 'Normal', next: 'Normal', quickFormat: true,
        run: { size: hp(C.metaSize) },
        paragraph: {
          spacing: { before: 0, after: 180, line: 240, lineRule: LineRuleType.AUTO },
          border: { bottom: { style: BorderStyle.SINGLE, size: 18, color: C.brand, space: 7 } },
        },
      },
      {
        id: 'PolicyIntro', name: 'Policy Intro', basedOn: 'Normal', next: 'PolicyRule', quickFormat: true,
        paragraph: { spacing: { after: C.paraAfter + 20 } },
      },
      {
        id: 'PolicyRule', name: 'Policy Rule', basedOn: 'Normal', quickFormat: true,
        paragraph: { keepLines: true },
      },
      {
        id: 'TableText', name: 'Table Text', basedOn: 'Normal', quickFormat: true,
        run: { size: hp(C.tableSize) },
        paragraph: { spacing: { before: 0, after: 0, line: 240, lineRule: LineRuleType.AUTO } },
      },
      {
        id: 'TableHeading', name: 'Table Heading', basedOn: 'TableText', next: 'TableText', quickFormat: true,
        run: { bold: true, color: C.accent },
      },
      {
        id: 'SignOff', name: 'Sign-off', basedOn: 'Normal', next: 'SignOffFields', quickFormat: true,
        paragraph: {
          keepNext: true,
          spacing: { before: C.signBefore, after: 0 },
          border: { top: { style: BorderStyle.SINGLE, size: 4, color: C.rule, space: 8 } },
        },
      },
      {
        id: 'SignOffFields', name: 'Sign-off Fields', basedOn: 'Normal', quickFormat: true,
        paragraph: { spacing: { before: C.signGap, after: 0 } },
      },
      {
        id: 'Footer', name: 'footer', basedOn: 'Normal', quickFormat: false,
        run: { size: hp(C.footerSize), color: C.gray },
        paragraph: {
          spacing: { before: 0, after: 0, line: 240, lineRule: LineRuleType.AUTO },
          border: { top: { style: BorderStyle.SINGLE, size: 4, color: C.rule, space: 5 } },
        },
      },
    ],
  },
  numbering: {
    config: [{
      reference: 'policy-rules',
      levels: [{
        level: 0, format: LevelFormat.DECIMAL, text: '%1.', alignment: AlignmentType.LEFT,
        style: {
          paragraph: { indent: { left: C.hang, hanging: C.hang } },
          run: { bold: true, color: C.accent },
        },
      }],
    }],
  },
  sections: [{
    properties: {
      page: {
        size: { width: PAGE_W, height: PAGE_H },
        margin: {
          top: C.marginTop, bottom: C.marginBottom, left: C.marginLeft, right: C.marginRight,
          header: C.footerDist, footer: C.footerDist,
        },
      },
    },
    footers: { default: footer },
    children,
  }],
});

// ---------------------------------------------------------------- write the file
// Two small repairs to what the docx package produces:
// 1. It flags every list level as "tentative" (defined but not in use). Level 0 of the rules list
//    is in use, so the flag is cleared: Word may redefine a tentative level when the list is edited.
// 2. It stores folder entries in the .docx archive. They are left out, because Word has refused
//    files that have them when they are opened through a cloud co-editing service.
// jszip is installed together with the docx package, so it is loaded from there.
async function finishPackage(buf) {
  const JSZip = require(require.resolve('jszip', { paths: [path.dirname(require.resolve('docx'))] }));
  const zip = await JSZip.loadAsync(buf);
  const out = new JSZip();
  // The rules list: the list definition whose first level is numbered "1."
  const rulesList = /<w:abstractNum\b[^>]*>(?:(?!<\/w:abstractNum>).)*?<w:lvlText w:val="%1\."\/>/s;
  let listFound = false;
  for (const name of Object.keys(zip.files)) {
    const entry = zip.files[name];
    if (entry.dir) continue;
    let data = await entry.async('nodebuffer');
    if (name === 'word/numbering.xml') {
      const xml = data.toString('utf8');
      listFound = rulesList.test(xml);
      data = Buffer.from(xml.replace(rulesList, (m) => m.replace(' w:tentative="1"', '')), 'utf8');
    }
    out.file(name, data, { createFolders: false });
  }
  if (!listFound) throw new Error('rules list not found in numbering.xml');
  return out.generateAsync({ type: 'nodebuffer', compression: 'DEFLATE' });
}

Packer.toBuffer(doc).then(finishPackage).then((buf) => {
  fs.writeFileSync(OUT, buf);
  console.log('wrote', OUT, buf.length, 'bytes');
}).catch((err) => {
  console.error(err.message || err);
  process.exit(1);
});
