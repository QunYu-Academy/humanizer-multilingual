# Export-trade facts: what to keep, what buyers look for, what to flag

Read this before editing a product page, a spec section, an About Us page, or any sentence with a compliance claim.

## Facts that must survive unchanged

Copy these exactly. Do not round, convert, reformat inside tables, translate codes, or move them into a different claim.

| Kind | Examples | Notes |
|---|---|---|
| Product identity | model numbers, SKUs, series names, HS codes | Never translate or re-case a model number (`BV-316L-2PC` stays as is). |
| Specs | dimensions, tolerances (±0.01 mm), pressure (PN16, Class 150), temperature range, voltage, power, IP rating, capacity | Keep the unit and its symbol. In prose you may localize the decimal separator (§30); in tables, never. |
| Materials and grades | SUS304, 316L, 6061-T6, Q235, PA66 GF30, EPDM, food-grade silicone | Grades are names, not words. "304 stainless steel" may become "acero inoxidable 304", never "acero inoxidable de alta calidad". |
| Standards and certificates | ISO 9001, ISO 13485, IATF 16949, CE, UKCA, UL, ETL, FCC, RoHS, REACH, FDA, LFGB, SGS report, BSCI, Sedex | Keep the exact name and scope. A test report is not a certificate; "complies with" is not "certified by". |
| Commercial terms | MOQ, unit price, price validity, sample cost and time, lead time, production capacity per month | "Lead time 15–20 days" keeps both ends and the unit. "About", "from", "up to" stay. |
| Trade terms | FOB Ningbo, CIF Hamburg, EXW, DDP, DAP (Incoterms® 2020) | Keep Incoterms in English capitals with the named place, in every language. |
| Payment | T/T 30% deposit, 70% before shipment; L/C at sight; PayPal for samples | Keep percentages and the order of events. |
| Logistics | port, packaging (cartons per pallet, export plywood case), container load (20GP, 40HQ), shipping marks | Keep counts and container codes. |
| Warranty and service | 12 months, 2 years after installation, spare parts for 10 years | Keep the start point of the warranty. |
| Company facts | founding year, plant area, staff count, number of machines or lines, markets, named clients, awards | Never add a client, award, or country the source does not name. |
| SEO identity | target keyword, H1, URL slug, image file names, anchor text, internal links | See `page-types.md`. |

## What buyers look for

Polishing often means moving these to the front, not adding them. Use them only when the source contains them.

- **Distributors and importers:** price level, MOQ, lead time, packaging, private label (OEM), exclusivity, certificates for their market, payment terms, sample policy.
- **Engineers and technical buyers:** specs, tolerances, materials, standards, test methods, drawings and file formats accepted (STEP, IGES, DWG, PDF), process capability.
- **Procurement and quality managers:** QC process (incoming, in-process, final inspection), inspection reports, traceability, audits, capacity, on-time delivery record.
- **Project buyers (construction, energy, infrastructure):** references with location and year, compliance documents, delivery schedule, installation support.

## Missing facts become questions, not sentences

When a sentence needs a fact the source lacks, write it plainly and add a to-confirm item phrased as a question the user can pass to the factory:

- "High precision" with no number → "Typical tolerance for this part (e.g. ±0.05 mm)?"
- "Fast delivery" → "Standard lead time after deposit, in days?"
- "Many certificates" → "Which certificates, issued by whom, and do they cover this product?"
- "Exported to many countries" → "Main markets you can name publicly?"

## Claims to flag (§28)

Flag these with a short reason. Do not rewrite them into stronger forms and do not delete them silently; the user decides.

| Claim | Why it needs care |
|---|---|
| "FDA approved" | FDA approves drugs and some devices. Food-contact materials and most products are "FDA compliant" (materials meet 21 CFR), and facilities are "FDA registered". |
| "CE certified" | Many products carry CE under the manufacturer's own declaration of conformity. Say "CE marked" unless a notified body certificate exists. |
| "Eco-friendly", "green", "environmentally friendly", "climate neutral" | The EU bans generic environmental claims without recognized proof (Directive (EU) 2024/825, applying from 27 September 2026). Name the specific property instead (recycled content %, RoHS compliant) if the source gives it. |
| "Best", "No. 1", "leading" | Unproven superlatives are risky in Germany (UWG), France, and other EU markets, and on Amazon and Google Ads. |
| "Non-toxic", "100% safe", "harmless" | Absolute safety claims need test evidence; name the test (e.g. "LFGB tested") if the source gives it. |
| "Lifetime warranty", "guaranteed" | Warranty wording creates obligations; keep the source's exact terms. |
| Medical, health, or performance claims | Keep as written and flag; local regulators (FDA, EU MDR, ANVISA, SFDA, PMDA) restrict them. |

## Units, numbers, and terms across markets

- Keep the source units. Do not convert mm to inches, bar to psi, or USD to EUR unless the user asks; a conversion is a new fact that someone must check.
- Prose number formats change by locale (see each language file). Spec tables, data sheets, and model numbers keep the source format.
- Keep standard trade abbreviations that buyers search for (MOQ, OEM, ODM, FOB, CNC, PCB) in Latin letters in every language; add the local expansion once if the language file says the market expects it.
