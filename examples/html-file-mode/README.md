# File mode: an HTML product page (pt-BR)

Prompt: `Use $humanizer-multilingual to polish the visible text in examples/html-file-mode/before.html for Brazilian buyers. Edit the file.`

What the skill may change: visible text in `<h1>`, `<p>`, link text, and `alt` text.

What it must not change: `<title>` and meta description (not asked), `hreflang`, JSON-LD, WordPress block comments, `id`, `class`, `src`, `href`, form field names, the spec table, and the model number.

Changes in `after.html`:

- H1: Title Case and "De Alta Qualidade" removed (§16, §12); the keyword "Luvas nitrílicas descartáveis" kept.
- Intro: scene-setting opener (§4), boilerplate (§22), and "garantindo segurança e higiene" (§14, §28) removed; the facts from the table are stated in the first paragraph.
- Alt text: "imagem de" and keyword stuffing removed (§26); the image file name says the gloves are blue (`ng-400-azul.jpg`), so the alt says so.
- "Não apenas... mas também..." (§1) and "Bem-vindo a nos contatar" (§24, §27) replaced by one concrete CTA. The link target is unchanged.

To confirm: is there a food-contact test report (ANVISA, or FDA 21 CFR 177.2600) to support "indústria de alimentos"? Lead time?

Check that protected parts are unchanged:

```bash
python3 scripts/check_protected.py examples/html-file-mode/before.html examples/html-file-mode/after.html
```
