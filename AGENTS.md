# Guide for agents changing this repo

- `skills/humanizer-multilingual/SKILL.md` is the prompt. It is read on every use, so keep it under 6,000 words; put language detail in `languages/<code>.md` and trade detail in `references/`.
- Patterns are numbered 1–30 without gaps. If you add, remove, or renumber one, update every `§` reference, the README tables, and CHANGELOG.
- Every language file must keep these sections: Market and register, Local conventions, AI tells, Translation residue, Trade boilerplate, Examples (Product page, Blog). Adding a language means adding a row to the SKILL.md table, the README table, and at least one test case.
- Examples must never invent facts: every fact in an "After" text must appear in its "Before" text.
- Keep one version in `SKILL.md` (`metadata.version`), `.claude-plugin/plugin.json`, and the first `CHANGELOG.md` heading.
- Before publishing run `python3 scripts/validate.py`, `npx skills add . --list`, and `claude plugin validate .`.
