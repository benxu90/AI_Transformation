# The second design

The same website as [`website/`](../website/), with the same words, prices and links, in another look: charcoal, white and dark yellow, which is the brand colour. Nothing here is online.

## Look at it

- **On your computer:** on GitHub, choose Code, then Download ZIP. Unzip it, open the `website_second_design` folder and double-click `index.html`.
- **In Claude:** a private copy is saved in your Claude account under the title "AI workflows for Australian bookkeeping and accounting firms (second design)". Only you can open it.

## What is different

| | First design, `website/` | Second design, this folder |
|---|---|---|
| **Feels like** | An account book: green cloth, ledger lines, yellow for what is still to sign | The report of an advisory firm: large serif headings, a grid, a schedule of fees in four columns |
| **Colours** | Green, cream and yellow | Charcoal, white, greys and dark yellow |
| **Good at** | It is hard to confuse with another firm's site | It looks more formal, and it matches the documents and the policy template, which are in the brand colour |
| **Less good at** | It does not match the brand colour | Many advisory firms look a little like this |
| **Dark theme** | Follows the visitor's device | One light look only |

In the second design, solid dark yellow marks the places where a person decides or acts: the booking button, the first paid step, the last section, and "Checked by" on the sample draft. Do not fill anything else with it. The codes and the rules are in [`content/brand-colour.md`](../content/brand-colour.md).

## Choose one

**To use the second design**, tell Claude "Use the second design". Claude then:

1. copies `index.html`, `site.css`, `fonts/`, `scorecard/` and `session-terms/` from this folder over the ones in `website/`, and deletes the two old font files there,
2. keeps the `site-settings.js` and the `files/` that are in `website/`,
3. puts the row below into the last table of `website/README.md`, in place of the present row "The look",
4. runs `python3 tools/make_terms_page.py` and `python3 tools/check_website.py`, and looks at all three pages,
5. deletes this folder, its row in the main README and in `CLAUDE.md`, and the section "Two looks for the website" in `CLAUDE.md`.

> | **The look** | The colours, the fonts and the buttons of all three pages are in `site.css`. The brand colour is dark yellow, `#DDB300`. It marks where a person decides or acts, and nothing else. Use it as a filled area with dark text on it, never for text on white, where it is too pale to read. What only one page needs is at the top of that page. |

**To keep the first design**, tell Claude "Keep the first design". Claude then does only step 5.

Until you choose, every change of words goes into both. Check this one with:

```bash
python3 tools/check_website.py website_second_design
```
