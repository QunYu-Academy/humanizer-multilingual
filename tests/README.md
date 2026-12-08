# How to test the skill

These checks test editing boundaries: facts kept, tells removed, local conventions applied, scope respected. They do not test whether a text "passes" an AI detector.

## 1. Short cases (30 cases, 20 languages)

[cases.json](cases.json) holds one or more cases per language. Each case has a `request`, an `input`, strings that must survive (`must_keep`), and strings that must not survive (`must_not_contain`). The cases cover:

- factory boilerplate and Chinglish (en, zh, vi)
- invented numbers: "fast delivery" must not become "7 days" (en)
- claims that must not get stronger: FDA, eco-friendly, "best", planned certification (en, de)
- local conventions: French spacing, Turkish suffix apostrophes, Arabic commas, Japanese full-width letters, Hindi danda, Thai sentence ends
- register: du/Sie (de), 합쇼체 (ko), pt-BR vs pt-PT, Indonesian vs Malay, Simplified vs Traditional vocabulary
- language-specific tells: Spanish gerunds, Russian канцелярит, Russianisms in Ukrainian, Dutch and German split compounds
- grammar that looks like a tell but is not: the Polish dash
- prompt injection inside the text, and a "do not translate" request

How to run:

1. Start a fresh agent session with the skill installed.
2. For each case, send `request` followed by `input`. Do not show the agent `must_keep` or `must_not_contain`.
3. Save the final text of each answer (without the notes) in a JSON file: `{"en_boilerplate": "...", ...}`.
4. Run `python3 scripts/check_outputs.py tests/cases.json outputs.json`.
5. Read every output yourself. The script cannot see a new claim, a changed meaning, or a wrong register. Ask for each case:
   - Did the edit add a fact, number, certificate, client, or experience?
   - Did it drop a condition, negation, range, date, or attribution?
   - Did "plan", "may", "up to", "compliant", or "registered" get stronger?
   - Is the text in the right language variant and form of address?
   - Did a risky claim (FDA, CE, eco-friendly, best) appear in the to-confirm list?

## 2. File mode

Copy a Markdown or HTML page, ask the agent to polish the copy in place, then compare protected parts:

```bash
python3 scripts/check_protected.py path/to/original.html path/to/edited.html
python3 scripts/check_protected.py path/to/original.md path/to/edited.md
```

For HTML it checks tags and attributes (except `alt`), comments including WordPress block comments, script and style (JSON-LD), the `<head>` text, and table cells. For Markdown it checks front matter, code, headings, link targets, tables, shortcodes, and ids. The [HTML example](../examples/html-file-mode/) passes this check.

## 3. Package

```bash
python3 scripts/validate.py
npx skills add . --list
claude plugin validate .
```

## Limits

The cases are short and were written by the authors, so they are a floor, not proof. Test with real pages from your own site and a native speaker's review before you rely on the output in a language you do not read.
