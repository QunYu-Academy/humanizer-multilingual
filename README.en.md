<img src=".claude-plugin/icon.png" alt="" width="96" align="right">

# Humanizer Multilingual

QunYu Academy · `v1.0.0` · `$humanizer-multilingual` · MIT · [中文](README.md)

Export websites are full of copy that sounds machine-made: AI phrasing, factory boilerplate ("professional manufacturer", "high quality and competitive price", "welcome to contact us"), and translation residue. Humanizer Multilingual is an agent skill that rewrites blog posts and web pages in 20 languages so a buyer in the target market reads them as copy by a native industry writer. It keeps every spec, certificate, MOQ, lead time, and SEO keyword. When the copy needs a fact it does not have, the skill asks you for it instead of inventing one.

It edits for human buyers. It does not detect AI text and does not try to pass AI detectors. It does not translate unless you ask.

**Before:**
> Welcome to our website! We are a professional manufacturer of high-quality stainless steel ball valves with rich experience. With advanced equipment and strict quality control, we can provide you with the best products and competitive price. Pressure: PN16–PN64. Size: DN15–DN100. MOQ: 200 pcs. Please feel free to contact us!

**After:**
> Stainless steel ball valves in SUS304 and SUS316, sizes DN15–DN100, rated PN16 to PN64, for water, oil, and gas lines. The minimum order is 200 pieces. Send the size, pressure rating, and quantity, and we will quote.

**To confirm:** lead time; pressure test standard; certificates for this product.

## Languages

English, Spanish, Portuguese, French, German, Italian, Dutch, Polish, Czech, Russian, Ukrainian, Turkish, Arabic, Hindi, Japanese, Korean, Vietnamese, Thai, Indonesian/Malay, and Chinese. Each language has its own file in [`skills/humanizer-multilingual/languages/`](skills/humanizer-multilingual/languages/) with market variants and form of address, local formats, the AI tells, translation residue, and trade boilerplate common in that language, plus before-and-after examples for a product page and a blog post.

## Install

**Claude Code**

```text
/plugin marketplace add QunYu-Academy/humanizer-multilingual
/plugin install humanizer-multilingual@humanizer-multilingual
```

**Codex, Cursor, Gemini CLI, Copilot, Windsurf, and other agents** (needs Node.js)

```bash
npx skills add QunYu-Academy/humanizer-multilingual --global --agent codex
npx skills add QunYu-Academy/humanizer-multilingual --global --agent '*'
```

**Claude.ai and Claude Desktop:** download `humanizer-multilingual-1.0.0.zip` from [Releases](https://github.com/QunYu-Academy/humanizer-multilingual/releases/latest) and upload it in Settings → Skills.

Copy the whole `skills/humanizer-multilingual/` folder for any other agent. The language files are part of the skill, so `SKILL.md` alone is not enough.

## Use

```text
Use $humanizer-multilingual to polish this Spanish product page for distributors in Mexico. Keyword: "campana LED industrial".
[paste text]
```

```text
Use $humanizer-multilingual to polish the prose in content/de/about.html for German buyers (Sie). Edit the file.
```

The skill edits text in its own language and writes notes and the to-confirm list in the language you use. In HTML files it changes only visible text and `alt` text, and keeps tags, attributes, JSON-LD, hreflang, WordPress block comments, and form fields unchanged.

## How it works

When rules conflict, the skill applies these priorities in order (details in [SKILL.md](skills/humanizer-multilingual/SKILL.md)):

1. Keep facts and their certainty.
2. Keep SEO targets and page structure.
3. Respect the scope, register, and market variant.
4. Match the writer's voice.
5. Fix the tells.

Patterns 1–21 are universal. Patterns 22–30 are specific to export trade: factory boilerplate, adjectives in place of data, Chinglish, English calques, keyword stuffing, empty CTAs, claims with legal weight (FDA approved, CE certified, eco-friendly, No. 1), mixed forms of address, and wrong local formats.

See [examples/](examples/) for six full examples (English, Spanish, German, French, Japanese, Arabic) and an HTML file-mode example, and [tests/](tests/) for 30 cases across all 20 languages.

## Credits

This project builds on:

- **[blader/humanizer](https://github.com/blader/humanizer)** by Siqi Chen (MIT): the English Humanizer, based on Wikipedia's [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing). Universal patterns 1–21, the mark-draft-check workflow, and the packaging approach are adapted from it.
- **[op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh)** by 歸藏 (MIT): the Chinese Humanizer. The fact-first priorities, returning clean text unchanged, and the Markdown structure check follow it.

Export-trade patterns 22–30, the language files, the reference notes, examples, and tests are by QunYu Academy.

## License

[MIT](LICENSE)
