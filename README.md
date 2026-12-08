<img src=".claude-plugin/icon.png" alt="" width="96" align="right">

# Humanizer Multilingual · 多语种外贸文案润色

群鱼学院 · `v1.0.0` · `$humanizer-multilingual` · MIT · [English](README.en.md)

外贸网站的博客和网页，不管是 AI 写的还是机器翻译的，常见三种毛病：AI 腔、工厂套话、翻译腔。这个 Skill 支持 20 种语言，帮你把这类文案改成目标市场的本地行业作者会写的样子。参数、认证、起订量、交期和 SEO 关键词一个都不改，原文缺的事实也不替你编，而是列成问题，让你去问工厂。

它是给 Agent 用的编辑规则，不是 AI 检测器，也不承诺能通过任何检测工具。默认只润色，不翻译。

## 改写前后

**英文产品页**

> **改写前：** Welcome to our website! We are a professional manufacturer of high-quality stainless steel ball valves with rich experience. With advanced equipment and strict quality control, we can provide you with the best products and competitive price. Pressure: PN16–PN64. Size: DN15–DN100. MOQ: 200 pcs. Please feel free to contact us!
>
> **改写后：** Stainless steel ball valves in SUS304 and SUS316, sizes DN15–DN100, rated PN16 to PN64, for water, oil, and gas lines. The minimum order is 200 pieces. Send the size, pressure rating, and quantity, and we will quote.
>
> **待确认：** 交期多少天？出厂做哪种压力测试？这款产品有哪些认证？

**德语 About Us**

> **改写前：** In der heutigen schnelllebigen Welt ist Verpackung nicht nur eine Hülle, sondern die Visitenkarte Ihrer Marke. Seit unserer Gründung im Jahr 2011 sind wir ein professioneller Hersteller von Hochwertigen Faltschachteln mit reicher Erfahrung.
>
> **改写后：** Wir stellen seit 2011 Faltschachteln und Versandkartons her. Unser Werk in Dongguan hat 18.000 m² Fläche und 260 Mitarbeitende.

**日语分类页**

> **改写前：** 近年、製造業においてステンレスボルトの重要性はますます高まっています。当社は豊富な経験を持つ専門メーカーとして、高品質・高精度・高耐久のステンレスボルトをご提供させていただいております。
>
> **改写后：** SUS304・SUS316製のステンレスボルトです。六角ボルト、キャップボルト、フランジボルトなどを、M3〜M24のサイズでご用意しています。

上面三段都节选自 [examples/](examples/) 里的完整示例，每篇都写明了改了哪里、为什么改，以及还要找工厂确认什么。完整示例共 6 篇：[英文博客](examples/en-blog-cnc-supplier.md)、[西语（墨西哥）产品页](examples/es-mx-product-page-led-high-bay.md)、[德语 About Us](examples/de-about-us-packaging.md)、[法语 FAQ](examples/fr-faq-silicone-kitchenware.md)、[日语分类页](examples/ja-category-fasteners.md)、[阿拉伯语产品页](examples/ar-product-page-pvc-pipe.md)。另有一个 [HTML 文件模式示例](examples/html-file-mode/)，演示直接改网页文件时哪些内容会保持不动。

## 支持的 20 种语言

每种语言有一个单独的规则文件（[languages/](skills/humanizer-multilingual/languages/)），内容包括市场和称呼、本地格式、AI 腔清单、翻译腔、外贸套话，以及产品页和博客各一组改写前后的对照。

| 语言 | 代码 | 主要市场 | 重点检查 |
|---|---|---|---|
| 英语 | en | 全球、北美、英国 | 美式/英式拼写统一，中式英语，Title Case |
| 西班牙语 | es | 西班牙、墨西哥、拉美 | 西班牙和拉美用词不同，¿¡，副动词错误，墨西哥用英式数字格式 |
| 葡萄牙语 | pt | 巴西、葡萄牙 | 巴西葡语和欧洲葡语不能混用，INMETRO/ANVISA 的说法 |
| 法语 | fr | 法国、比利时、瑞士、加拿大、非洲 | `: ; ! ?` 前的空格，« »，只用 vous，绿色宣传限制 |
| 德语 | de | 德国、奥地利、瑞士 | Sie/du 统一，复合词不能拆开写，„…“，不能乱用“最好” |
| 意大利语 | it | 意大利、瑞士 | Lei/tu 统一，essere 被动句，句首大写规则 |
| 荷兰语 | nl | 荷兰、比利时 | u/je 统一，复合词连写，语气要平实 |
| 波兰语 | pl | 波兰 | Państwo 敬称，„…”，破折号是语法、不算 AI 腔 |
| 捷克语 | cs | 捷克 | Vy 敬称，日期格式 12. 3. 2026，主语代词省略 |
| 俄语 | ru | 俄罗斯、中亚 | 公文腔（канцелярит），«»，破折号是语法 |
| 乌克兰语 | uk | 乌克兰 | 夹带俄语词（являється、на протязі），撇号 |
| 土耳其语 | tr | 土耳其 | 词尾撇号（ISO 9001'e），%30 的写法，İ 和 ı |
| 阿拉伯语 | ar | 沙特、阿联酋、海湾、埃及、北非 | ، ؛ ؟，从右到左排版，"نقوم بـ"，SASO 认证 |
| 印地语 | hi | 印度 | 句末用 ।，lakh/crore 计数，BIS 认证 |
| 日语 | ja | 日本 | です・ます统一，全角英数字，「させていただく」用得太多 |
| 韩语 | ko | 韩国 | 합쇼체/해요체统一，词间空格，KC 认证 |
| 越南语 | vi | 越南 | 声调符号完整，被动句 "được ... bởi"，汉越词直译 |
| 泰语 | th | 泰国 | 词间不加空格，句末不用句点，佛历年份，มอก. 认证 |
| 印尼语 / 马来语 | id | 印尼、马来西亚、新加坡 | 印尼语和马来语用词不同，数字格式不同，SNI/SIRIM/清真认证 |
| 中文 | zh | 中国大陆、台湾、香港、新马 | 简繁体用词要跟着地区换，外贸套话，“进行 + 动词” |

文本里出现表格以外的语言时，Skill 会照通用规则处理，并说明这个语种没有专门的规则文件。

## 它会做什么

- **删掉 AI 腔**：开头铺垫、假对比、凑三点、空洞拔高、结尾复述、聊天残留。每种语言都有自己的一套固定说法，比如 "En el mundo actual"、"In der heutigen schnelllebigen Welt"、«В современном мире»、「近年、〜が注目されています」。
- **删掉外贸套话**：professional manufacturer、high quality and competitive price、win-win、welcome to contact us，以及它们直译到各语种后的版本。原文里有事实的，用事实替换。
- **改掉翻译腔**：中文直译过来的语序和套话，英文直译过来的被动句、满篇所有格、假朋友词、标题每个词首字母大写。
- **换成本地格式**：标点、引号、千分位和小数点、日期、货币、称呼（du/Sie、tu/vous、tú/usted、합니다/해요）。
- **标出合规风险**：FDA approved、CE certified、eco-friendly、No.1、100% safe 这类说法，不会被改得更强，会列进待确认，说明原因。
- **把买家要的信息往前放**：产品是什么、给谁用、关键参数，然后才是证明。
- **保护网页结构**：改 HTML 文件时只动可见文字和 alt，标签、属性、JSON-LD、hreflang、WordPress 区块注释、表单字段一律不动。

## 它不会做什么

- 不编数字、客户、认证、年份和经历。原文说“交货快”，它不会写成“7 天交货”，而是在待确认里问你交期是多少天。
- 不改参数表、型号、材质牌号、Incoterms，也不换算单位和币种。
- 不默认翻译。只有你明确要求“翻译并本地化”时，它才先忠实翻译，再润色。
- 不判断一篇文章是不是 AI 写的，也不保证能通过 AI 检测器。
- 不替你做合规判断，只负责标出风险，由你或合规同事决定。

## 安装

### Claude Code

在 Claude Code 里依次输入：

```text
/plugin marketplace add QunYu-Academy/humanizer-multilingual
/plugin install humanizer-multilingual@humanizer-multilingual
```

装好后重启 Claude Code。插件里的 Skill 名字带插件前缀，输入 `/humanizer-multilingual:humanizer-multilingual` 调用，也可以直接说“用 humanizer-multilingual 润色……”。

也可以在终端用 Skills CLI 安装（需要 Node.js），装好后用 `/humanizer-multilingual` 调用：

```bash
npx skills add QunYu-Academy/humanizer-multilingual --global --agent claude-code
```

### Codex

复制下面这段话发给 Codex：

```text
请用 $skill-installer 安装群鱼学院的多语种外贸文案润色 Skill。
https://github.com/QunYu-Academy/humanizer-multilingual/tree/v1.0.0/skills/humanizer-multilingual
请核对版本是 1.0.0，安装完成后告诉我如何调用。此次只安装。
```

或者在终端运行：

```bash
npx skills add QunYu-Academy/humanizer-multilingual --global --agent codex
```

### Claude 网页版 / 桌面版

从 [Releases](https://github.com/QunYu-Academy/humanizer-multilingual/releases/latest) 下载 `humanizer-multilingual-1.0.0.zip`，不用解压，在 Settings → Skills（或 Capabilities）里上传，然后打开开关。

### 其他 Agent（Cursor、Gemini CLI、GitHub Copilot、Windsurf 等）

```bash
npx skills add QunYu-Academy/humanizer-multilingual --global --agent '*'
```

去掉 `--global` 就只装到当前项目。Skills CLI 不支持的工具，把 `skills/humanizer-multilingual/` 整个文件夹复制到它的 skills 目录即可。整个文件夹都要复制：语种规则在 `languages/` 里，只拷一个 SKILL.md 是不够的。

## 使用

说明清楚三件事，效果最好：这是什么页面、给哪个市场看、关键词是什么。说明和待确认清单用你提问时的语言写，改好的正文保持原语种。

**润色一段文案**

```text
用 $humanizer-multilingual 润色这段西班牙语产品页，给墨西哥的经销商看，关键词是“campana LED industrial”：
【粘贴原文】
```

**直接改网页文件**

```text
用 $humanizer-multilingual 润色 content/de/ueber-uns.html 的正文，面向德国采购，用 Sie。直接改文件。
```

**批量处理一个文件夹**

```text
用 $humanizer-multilingual 逐个润色 blog/fr/ 下所有 .md 文件，直接改文件。每个文件告诉我改了几处、有哪些待确认。
```

**只要建议，不改原文**

```text
用 $humanizer-multilingual 审阅这篇日语博客，只列出问题和修改建议，不要改文件：
【粘贴原文或文件路径】
```

**让它学你的语气**

```text
用 $humanizer-multilingual 润色下面这篇英文博客。这是我们以前写的一段，请参考它的句长和用词，不要把里面的内容搬过去：
【样本】

要润色的文章：
【原文】
```

**翻译并本地化**（只有明确要求时才会翻译）

```text
用 $humanizer-multilingual 把这段中文产品介绍翻译成巴西葡萄牙语并做本地化。参数表、型号和 Incoterms 保持原样。
【中文原文】
```

## 30 个检查点

1–21 改编自 [blader/humanizer](https://github.com/blader/humanizer) 的通用模式，22–30 是针对外贸网站新加的。每条在 [SKILL.md](skills/humanizer-multilingual/SKILL.md) 里都有说明和例子，各语种的具体说法写在对应的语种文件里。

### A. 铺垫代替陈述

| # | 检查点 | 说明 |
|---|---|---|
| 1 | **Not X but Y** | “不仅是工厂，更是您的长期伙伴”这类假对比 |
| 2 | **One-line closers and dramatic fragments** | 段尾单句复述、“No delays. No excuses.” 碎片句 |
| 3 | **Sayings that sound deep** | “品质是信任的语言”这类假格言 |
| 4 | **Staged run-up and scene-setting openers** | “In today's competitive global market…”，各语种都有对应说法 |
| 5 | **Arguing with no one** | 反驳一个没人提出的观点 |

### B. 公式化节奏

| # | 检查点 | 说明 |
|---|---|---|
| 6 | **Forced triads** | quality, reliability, and innovation 这种硬凑的三点 |
| 7 | **Repeated sentence openings** | Our factory… Our team… Our products… |
| 8 | **Dashes as the universal connector** | 到处用破折号连接分句。俄语、波兰语等语言里破折号是语法，照常保留 |
| 9 | **Stacked qualifiers and hedges** | could potentially possibly |

### C. 拔高与借权威

| # | 检查点 | 说明 |
|---|---|---|
| 10 | **Stock AI vocabulary** | 各语种的 AI 高频词，例如 delve、robust、seamless、赋能、助力 |
| 11 | **Inflated significance** | “开启新篇章”“树立行业新标杆” |
| 12 | **Sales language and empty superlatives** | world-class、best-in-class、one-stop solution |
| 13 | **Borrowed authority** | “深受全球客户信赖”，但说不出是哪些客户 |
| 14 | **Participle and gerund tails** | 句尾挂一个“, ensuring…”“, garantizando…”来拔高 |

### D. 公式化排版

| # | 检查点 | 说明 |
|---|---|---|
| 15 | **Bold, emoji, and labeled-list decoration** | 每条都加粗、加表情。参数表的标签例外，那是信息 |
| 16 | **Decorative headings** | 英文 Title Case 被照搬到其他语种的标题上 |
| 17 | **Punctuation and quotation marks from the wrong language** | 法语少了空格，阿拉伯语用了拉丁逗号，日语里出现全角英文字母 |

### E. 聊天与草稿残留

| # | 检查点 | 说明 |
|---|---|---|
| 18 | **Chatbot residue** | “Certainly! Here is your product description”，以及漏在页面上的 [Company Name] |
| 19 | **Knowledge-limit disclaimers and guesses** | “虽然公开资料有限，但可能……” |
| 20 | **A heading repeated in the first sentence** | 标题 Why Choose Us，下一句又说 There are many reasons to choose us |
| 21 | **Writing about the document** | “In this article, we will explore…” |

### F. 外贸专项

| # | 检查点 | 说明 |
|---|---|---|
| 22 | **Factory boilerplate** | 专业厂家、经验丰富、设备先进、互利共赢，以及它们在各语种里的直译 |
| 23 | **Adjectives where the buyer needs data** | 用“高精度、交货快”代替了公差和交期 |
| 24 | **Chinglish and Chinese-source calques** | Welcome your inquiry、as your drawing、四字词排比直译 |
| 25 | **Calques from English in other languages** | 被动句、满篇所有格、假朋友词、英文习语直译 |
| 26 | **Keyword stuffing and SEO residue** | 关键词一句话里重复好几遍，alt 堆满关键词 |
| 27 | **Empty calls to action** | 每段末尾都是“欢迎联系”，却不说要发什么、多久回复 |
| 28 | **Claims that change legal meaning** | FDA approved、CE certified、eco-friendly、No.1，只标出，不加强 |
| 29 | **Mixed form of address and register** | du/Sie、tu/vous、です/だ 混用 |
| 30 | **Wrong local formats in prose** | 小数点、千分位、日期、货币位置照搬原文语言的写法 |

## 外贸文案里哪些东西不能动

完整清单见 [references/b2b-facts.md](skills/humanizer-multilingual/references/b2b-facts.md)，简单说：

- **产品身份**：型号、SKU、HS 编码
- **参数**：尺寸、公差、压力、温度、电压、防护等级，单位一起保留
- **材质牌号**：SUS304、316L、6061-T6、PA66 GF30
- **标准与认证**：ISO 9001、CE、UL、RoHS、REACH、FDA、LFGB。认证的名称和适用范围都要原样保留，测试报告不能写成认证
- **商务条款**：MOQ、价格、交期、产能、样品政策，“约”“最多”“起”这类限定词一起保留
- **贸易术语**：FOB Ningbo、CIF Hamburg 等 Incoterms 在所有语种里都保持英文
- **付款与质保**：T/T 30% 定金、L/C at sight、质保从哪天开始算
- **SEO**：目标关键词、H1、URL、图片文件名、内链和锚文本、结构化数据

各类页面（产品页、分类页、About Us、博客、FAQ、案例、落地页、表单文字）该把什么放在前面、哪些不能动，写在 [references/page-types.md](skills/humanizer-multilingual/references/page-types.md)。

## 目录结构

```text
humanizer-multilingual/
├── skills/humanizer-multilingual/   ← Skill 本体，安装的就是这个文件夹
│   ├── SKILL.md                     ← 工作流程、优先级、30 个检查点
│   ├── languages/                   ← 20 个语种规则文件（en.md … zh.md）
│   ├── references/
│   │   ├── b2b-facts.md             ← 外贸事实保护清单、合规风险说法
│   │   └── page-types.md            ← 各类页面写法与 SEO 保护
│   └── agents/openai.yaml           ← Codex 显示名称和默认提示词
├── examples/                        ← 6 篇完整示例 + HTML 文件模式示例
├── tests/                           ← 30 条多语种测试用例与测试说明
├── scripts/
│   ├── validate.py                  ← 打包校验
│   ├── check_outputs.py             ← 检查测试输出有没有丢事实、留套话
│   └── check_protected.py           ← 检查 Markdown/HTML 受保护内容有没有被改
└── .claude-plugin/                  ← Claude Code 插件与 marketplace 配置
```

## 测试与验证

```bash
python3 scripts/validate.py
python3 scripts/check_protected.py examples/html-file-mode/before.html examples/html-file-mode/after.html
```

[tests/README.md](tests/README.md) 说明了 30 条测试用例怎么跑、输出怎么人工核对。这些用例覆盖了编造数字、合规说法被加强、本地标点、称呼混用、提示词注入、“不要翻译”等边界情况。用例都比较短，只能保证基本行为。一种语言你自己看不懂的话，上线前最好请母语同事或客户看一遍。

## 致谢与来源

本项目参考了两个开源项目：

- **[blader/humanizer](https://github.com/blader/humanizer)**（Siqi Chen，MIT）：英文原版 Humanizer。它以维基百科编辑总结的 [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) 为依据，整理出 26 种 AI 写作模式。本项目第 1–21 条通用检查点改编自它的 A–E 分类，也沿用了它的工作流程（先标问题、再起草、再核对事实）、插件打包方式和校验脚本的思路。
- **[op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh)**（歸藏，MIT）：中文版 Humanizer。本项目“先保事实和确定程度，再处理表达问题”的优先级、“没问题的句子可以原样返回”的原则，以及 Markdown 结构检查脚本，都参考了它。只改中文文章的话，也可以直接用它，它的中文规则更细。

第 22–30 条外贸专项检查点、20 个语种规则文件、外贸事实清单、页面类型说明、示例和测试用例，由群鱼学院编写。

## 许可

[MIT](LICENSE)。引用的两个项目同为 MIT 许可，版权声明已一并保留在 LICENSE 中。

更新记录见 [CHANGELOG.md](CHANGELOG.md)。群鱼学院官网 Skill 页面：[qunyuai.com/skills](https://qunyuai.com/skills)。
