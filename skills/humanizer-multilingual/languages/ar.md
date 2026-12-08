# Arabic (ar) · العربية

## Market and register

- Markets: Saudi Arabia, UAE, Qatar, Kuwait, Oman, Bahrain (GCC), Egypt, Iraq, Jordan, Morocco, Algeria, Tunisia. Many B2B buyers in the Gulf also read English; an Arabic page must still read as native Arabic, not translated English.
- Register: Modern Standard Arabic (الفصحى) for websites. Do not use a dialect (Egyptian, Gulf) unless the user asks for it for a specific campaign. Some Maghreb buyers prefer French; follow the user's market choice.
- Address: plural or formal "you" (أنتم / حضرتكم is rare on websites); most B2B copy uses imperative forms ("أرسلوا لنا المخطط" or singular "أرسل لنا") or impersonal phrasing. Keep one form.
- Tone: courteous and clear. Long chains of praise adjectives and religious or poetic flourishes are not expected on industrial pages.

## Local conventions

- Direction: right to left. Keep Latin model numbers, units, standards, and Incoterms in Latin script inside the Arabic sentence (SUS304، DN15–DN100، ISO 9001، FOB). Check that ranges and units do not flip when mixed with RTL text; if the user edits HTML, `dir="rtl"` belongs to the page, not to this skill.
- Punctuation: Arabic comma ، semicolon ؛ question mark ؟. The full stop is the same dot. Latin commas inside Arabic prose are a tell.
- Digits: Western Arabic digits (0–9) are standard on GCC, Egypt, and Maghreb business websites; Eastern Arabic digits (٠–٩) appear in some Gulf and Egyptian print. Follow the source and keep spec values unchanged.
- Numbers in prose: 1,250.5 with Western digits in most GCC web copy; the Arabic decimal separator ٫ is rare online.
- Currency: 1,200 ريال سعودي / 1,200 SAR; 1,200 درهم إماراتي / AED; 1,200 دولار أمريكي / USD.
- No capital letters; headings are plain phrases. Do not translate English Title Case into bold or decorative marks.
- Gulf conformity marks: SASO / SABER (Saudi Arabia), G-Mark (GSO), ECAS (UAE). Never add or strengthen them (§28).

## AI tells

| Tell | Plain alternative |
|---|---|
| في عالمنا اليوم / في ظل التطورات المتسارعة / في عصر التحول الرقمي | start with the subject |
| دعونا نتعمق في / لنغص في | cut |
| من الجدير بالذكر أن / تجدر الإشارة إلى أن / مما لا شك فيه أن | cut; state the point |
| يلعب دوراً محورياً / حيوياً / أساسياً | name the effect |
| لا يقتصر... بل يمتد إلى / ليس مجرد... بل | state both facts plainly |
| الارتقاء بأعمالكم إلى مستوى جديد | cut |
| حلول متكاملة / مبتكرة / مصممة خصيصاً | name the services |
| أحدث التقنيات، جودة عالية، متانة فائقة (stacked, no numbers) | the fact behind it |
| حيث (as a universal connector in every sentence) | split into sentences or use و / لأن |
| وفي الختام / ختاماً / خلاصة القول (closing restatement) | cut |
| ..., مما يضمن / مما يعكس (tails) | make it a sentence |

## Translation residue

From English:

- English word order (subject first in every sentence). Arabic prose often starts with the verb: "نصنع الصمامات من الفولاذ المقاوم للصدأ" rather than "نحن نقوم بتصنيع".
- "نقوم بـ + masdar" (we do the making of) for every verb: "نقوم بتصنيع" → "نصنع"; "نقوم بتقديم" → "نقدّم".
- Passive "يتم + masdar" everywhere: "يتم تصنيع الصمامات" → "نصنع الصمامات" or "تُصنع الصمامات".
- Latin punctuation and English quotation marks.
- Possessive overuse ("مخططكم، كميتكم، موعدكم") → "المخطط والكمية والموعد المطلوب".

From Chinese: "مرحباً بكم للاتصال بنا" (欢迎联系) → "أرسلوا لنا استفساركم"; "جودة عالية وسعر تنافسي"; "تعاون مربح للطرفين" as boilerplate; "حسب متطلبات العميل" → "حسب مخططاتكم".

## Trade boilerplate

"نحن شركة مصنعة محترفة لـ...", "خبرة غنية", "معدات متقدمة ورقابة صارمة على الجودة", "العميل أولاً", "سمعة طيبة في الداخل والخارج", "رضاكم هو هدفنا". Replace with facts.

Useful terms: الحد الأدنى للطلب (MOQ), مدة التسليم, عينة, عرض سعر, شروط الدفع, تغليف للتصدير, التصنيع بعلامتكم التجارية (OEM), مخطط فني, تفاوت مسموح. Keep Incoterms in Latin letters: FOB Ningbo, CIF Jebel Ali.

## Examples

The blog examples assume the three checks appear later in the same article; the rewrite only moves them to the top. Never invent them.

### Product page

**Before:**
> مرحباً بكم للاتصال بنا! نحن شركة مصنعة محترفة لصمامات كروية عالية الجودة من الفولاذ المقاوم للصدأ, ولدينا خبرة غنية. يتم تصنيع صماماتنا من SUS304/SUS316 حيث تلعب دوراً محورياً في أنظمة المياه والنفط والغاز. الضغط: PN16–PN64. المقاس: DN15–DN100. الحد الأدنى للطلب: 200 قطعة.

**After:**
> صمامات كروية من الفولاذ المقاوم للصدأ SUS304 وSUS316، بمقاسات من DN15 إلى DN100 وضغوط من PN16 إلى PN64، لخطوط المياه والنفط والغاز. الحد الأدنى للطلب 200 قطعة. أرسلوا لنا المقاس وضغط التشغيل والكمية، وسنرسل لكم عرض سعر.

**To confirm:** مدة التسليم؟ هل تحمل الصمامات شهادة مطابقة للسوق المستهدف (مثل SASO للسعودية)؟

### Blog

**Before:**
> في عالمنا اليوم، يلعب اختيار مورد التصنيع باستخدام CNC دوراً محورياً. فالأمر لا يقتصر على السعر، بل يمتد إلى الجودة والموثوقية والثقة. في هذا المقال، سنتعمق في العوامل الرئيسية.

**After:**
> قبل مقارنة أسعار التشغيل الآلي بـ CNC، تحقّق من ثلاثة أمور: التفاوتات التي يلتزم بها المورد في قطع مشابهة، وطريقة قياسها، وكيف يتعامل مع تعديلات المخطط بعد الطلب الأول.
