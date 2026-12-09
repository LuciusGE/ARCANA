# 01 · Clavicula Salomonis 《所罗门之钥》

| | |
|---|---|
| **Work ID** | `ARCANA-001` |
| **分类** | `solomonic-ceremonial`、`grimoires-ritual` |
| **文本性质** | `textual_complex` — 文本群，而非单一固定作品 |
| **作者状态** | `pseudepigraphic`（传统归属于所罗门，属传说性归属） |
| **成书年代** | 拉丁文文本传统成形于中世纪晚期；现存见证多为 15—17 世纪（`partially_established`） |
| **原始语言** | 拉丁语；并有大量法语、意大利语、德语、英语等方言改写与译本 |
| **文献类型** | `manuscript`、`compiled`（汇编性） |
| **数字化发现状态** | `catalogue_only`（已定位官方数字化对象，但页面本次不可读取） |
| **权利结论** | `METADATA_AND_LINK_ONLY` |

## 一、历史背景

《所罗门之钥》（*Clavicula Salomonis*）是中世纪晚期至近代早期欧洲仪式魔法文献中影响最广的文本群之一。它并非一部在某一时刻写定的著作，而是在数百年间不断被编纂、增补、节译和改写的复合传统：不同见证在仪式序列、灵名表、印记图样与祝祷文上差异显著，某些抄本把材料组织为"操作"（operationes）的次序，另一些则以"钥匙"的层级来排列。文本以拉丁语为核心，却在传播中迅速方言化——十五世纪的法国抄本、十六世纪的意大利与德语改编本、十七世纪的英语编译本，往往彼此不能逐句对应。

在学术史上，这一文本群的重要性不在于其"魔法"内容本身，而在于它是研究以下问题的关键材料：中世纪晚期教士与世俗学者如何界定"自然操作"与"魔鬼操作"的边界；书面仪式知识如何在教会禁令与宫廷需求之间流通；以及"所罗门"这一权威符号如何被反复借用以赋予文本正当性。二十世纪以前，几乎所有关于该文本的通行认识都经由 1889 年的一个英译本中介，而该译本在文本选择与编辑上都带有强烈的时代色彩，这一点在使用早期研究时须格外注意。

## 二、作者与断代

归于所罗门王是传说性归属，不是已证实的作者身份。没有任何一部见证具备可核实的同时代作者署名；文本自身的"所罗门"框架是正当性修辞，本身即是研究对象。ARCANA 将其记录为 `traditional_author: Solomon`，并在 `historical_author_status` 中标为 `pseudepigraphic`。

断代按见证分别处理：不同抄本的年代差异可达两个世纪以上，把"该作品成书于某年"当作单一事实是现代目录学的常见简化。本目录只登记作品级的时间框架，具体年代留给对象级记录（`catalog/editions/`、`rights/register/`）。

## 三、版本与见证

| 类型 | 标识 | 说明 | 证据状态 |
|---|---|---|---|
| 手稿见证 | BnF, Français 14783（15 世纪，法语） | ARCANA 试点对象；见 `manuscripts/clavicula-salomonis-bnf14783/` | 已登记，元数据层面 |
| 印刷/译本 | Mathers, *The Key of Solomon the King (Clavicula Salomonis)*, London: George Redway, 1889 | 十九世纪英译本，长期塑造了英语世界的接受；其文本基础与现代校勘标准不符，**不得作为本手稿的见证** | 学界通行引用，本次未核对副本 |
| 印刷/译本 | Gollancz, *Sepher Maphteah Shelomo (Book of the Key of Solomon)*, Oxford, 1903 | 希伯来文本的刊布，用于对照该传统的多语传播 | 学界通行引用，本次未核对副本 |

**各见证不等于同一版本。** 本目录不主张存在一个"原本"，也不对见证之间的谱系关系作出结论——该问题需要逐本对读，尚未进行。

## 四、数字化资源

| 机构 | 馆藏号 | 链接 | 访问状态 | 核实日期 |
|---|---|---|---|---|
| Bibliothèque nationale de France | Français 14783 | https://gallica.bnf.fr/ark:/12148/btv1b9061405q | `unverified` — 请求返回 HTTP 403 | 2026-12-09 |

其他见证的数字化副本尚未核实。ARCANA 不构造推测性的深度链接：未确认的对象页一律记为门户首页并注明。

## 五、权利审核摘要

| 项目 | 值 |
|---|---|
| 作品权利状态 | `public_domain_confirmed` —— 十五世纪文本，著作权保护期早已届满；依据为成书年代，而非"古籍即自由"的推定 |
| 数字对象状态 | `unknown` —— BnF 使用条款未能读取（HTTP 403） |
| 审核状态 / 可信度 | `in_review` / `low` |
| 结论 | `METADATA_AND_LINK_ONLY` |

详见 `rights/reviews/BNF-FR14783.md` 与登记行 `bnf-fr14783`。

## 六、当前允许的项目操作

- 🟢 发布元数据、馆藏编号、ARK 与官方链接；发布 ARCANA 自撰的学术说明。
- 🟡 引用学界通行文献时须标注其证据状态（本目录中多为"未核对"）。
- 🔴 发布任何 BnF 图像、转录文本或译本——权利未明；八项问询见 `rights/reviews/BNF-FR14783.md` §8。

## 七、待解决问题

1. BnF 条款是否允许非商业、开放许可的学术转录与图像再分发（问询 1—3）。
2. 各见证之间的文本谱系尚未建立；不存在可据以断代的比较基础。
3. 是否存在现代权威校勘本，以及本手稿属于哪一支系——未确定。

## 八、参考来源

| 类型 | 条目 | 状态 |
|---|---|---|
| `primary_source` | Paris, BnF, Français 14783, ark:/12148/btv1b9061405q | 标识符已记录；对象未查验 |
| `official_catalogue` | BnF 目录描述（经项目委托方转述） | `to_obtain` — 未直接读取 |
| `academic_secondary` | Klaassen, *The Transformations of Magic* (2013) | `unverified` |
| `academic_secondary` | Davies, *Grimoires: A History of Magic Books* (2009) | `unverified` |
| `third_party_discovery` | Mathers 1889 英译本 | 仅作接受史线索，非权利依据 |

---

*本文件属于 `ARCANA Core Collection — Phase I`。权利判断以 `rights/register/rights-register.json` 为准；两者不一致时以登记表为准并修正本文件。*
