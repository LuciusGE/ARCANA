# ARCANA Core Collection — Phase I
# 第一批核心典籍目录（20 部）

**Phase:** I · **Work count:** 20 · **Generated:** 2026-12-09 · **Status:** catalogued, rights review incomplete

---

## 1. 这一层是什么，不是什么

本目录是**作品级（work-level）**记录。它描述的是"一部文本"，不是某一份手稿，也不是某一次
扫描。这是本项目最重要的一条结构约束：

- 一部作品可以有十二份见证、五个版本、三个数字化对象——它们各有独立的权利状态；
- 把"作品"与"某个扫描件"合并，等于用一份文件的许可去授权一整部传统；
- 因此作品的元数据在 `core-20.json`，具体对象在 `catalog/editions/editions.json` 与
  `rights/register/rights-register.json`，三者互相引用但不互相替代。

本批二十部是**首批收藏候选**，不表示它们都已完成权利审核，也不表示都能合法复制到 GitHub。
其中多数目前只能登记元数据与链接。

## 2. 二十部作品

### A. 所罗门传统与仪式魔法

| # | Work ID | 作品 | 文本性质 |
|---|---|---|---|
| 01 | ARCANA-001 | *Clavicula Salomonis* 《所罗门之钥》 | `textual_complex` |
| 02 | ARCANA-002 | *Lemegeton* 《所罗门小钥匙》 | `compilation` |
| 03 | ARCANA-003 | *Ars notoria* 《神秘艺术》 | `textual_complex` |
| 04 | ARCANA-004 | *Liber iuratus Honorii* 《贺诺留斯誓书》 | `single_text` |
| 05 | ARCANA-005 | *Heptameron* 《七日书》 | `single_text` |

### B. 占星术、行星魔法与文艺复兴神秘哲学

| # | Work ID | 作品 | 文本性质 |
|---|---|---|---|
| 06 | ARCANA-006 | *Picatrix* 《皮卡特里克斯》 | `translation_tradition` |
| 07 | ARCANA-007 | *De occulta philosophia libri tres* 《神秘哲学三书》 | `single_text` |

### C. 赫尔墨斯主义

| # | Work ID | 作品 | 文本性质 |
|---|---|---|---|
| 08 | ARCANA-008 | *Corpus Hermeticum* 《赫尔墨斯文集》 | `corpus` |
| 09 | ARCANA-009 | *Asclepius* 《阿斯克勒庇俄斯篇》 | `single_text` |

### D. 犹太神秘主义

| # | Work ID | 作品 | 文本性质 |
|---|---|---|---|
| 10 | ARCANA-010 | *Sefer Yetzirah* 《创造之书》 | `textual_complex` |
| 11 | ARCANA-011 | *Zohar* 《光辉之书》 | `corpus` |
| 12 | ARCANA-012 | *Sefer Raziel HaMalakh* 《天使拉结尔之书》 | `compilation` |

### E. 古典占星与欧洲魔法史

| # | Work ID | 作品 | 文本性质 |
|---|---|---|---|
| 13 | ARCANA-013 | *Tetrabiblos* 《四书》 | `single_text` |
| 14 | ARCANA-014 | *Malleus maleficarum* 《女巫之锤》 | `single_text` |
| 15 | ARCANA-015 | *De praestigiis daemonum* 《论恶魔幻术》 | `single_text` |
| 16 | ARCANA-016 | *Compendium maleficarum* 《女巫汇编》 | `single_text` |

### F. 炼金术与图像神秘主义

| # | Work ID | 作品 | 文本性质 |
|---|---|---|---|
| 17 | ARCANA-017 | *Splendor Solis* 《太阳的光辉》 | `textual_complex` |
| 18 | ARCANA-018 | *Aurora consurgens* 《曙光初现》 | `composite_work` |
| 19 | ARCANA-019 | *Rosarium philosophorum* 《哲人玫瑰园》 | `compilation` |
| 20 | ARCANA-020 | *Atalanta fugiens* 《逃逸的阿塔兰忒》 | `single_text` |

每部作品的独立文件在 `individual/`，含历史背景（中文，约 200—500 字）、作者与断代、
版本与见证、数字化资源、权利摘要、当前可执行操作、待解决问题与分类参考来源。

## 3. 数字化发现状态：六种如实的结果

任务要求"没有找到就写没有找到"。为避免用含糊措辞掩盖差异，本目录只允许以下六种取值：

| 取值 | 含义 | 本次分布 |
|---|---|---|
| `verified_object_found` | 已核实存在官方数字化对象，且页面可读 | 0 |
| `download_available_rights_unknown` | 机构提供下载入口，权利条件未读 | 4（03、15、19；另 12 为第三方仓储） |
| `online_view_only` | 可在线浏览，无下载 | 0 |
| `catalogue_only` | 只有馆藏/目录记录，数字化状态未确认 | 10 |
| `no_resource_found` | 本次未找到任何可核实的数字对象 | 5（05、08、09、10、13） |
| （第三方仓储） | 仅第三方平台有扫描，不构成权利依据 | 记录于 `12` |

**为什么没有一部是 `verified_object_found`：** 该取值要求"对象页可读、权利声明已读、
III F/下载入口已确认"三件事同时成立。本次仅 BSB、e-rara、Wellcome 三处部分达成，而它们的
条款页（决定再分发的那一页）都未读。把状态写得比证据乐观，正是本目录要防止的事。

## 4. 如何读这部目录

- **要判断能不能发布某个文件**：看 `rights/register/rights-register.json` 的对应行。本目录
  的 `digital_object_status` 只是摘要，登记表才有逐行为判定。
- **要判断一部作品的文本是否自由**：看 `rights_overview.work_status` 与其 `work_status_basis`。
  注意：**作品的公有领域状态，从不等于其扫描件可再分发**。
- **要引用某部作品**：优先引用原始馆藏记录，其次引用本目录，并注明日期与版本。
- **要新增作品**：不要改动本批二十部；新建 `individual/21-….md` 并在 JSON 中追加记录，
  同时更新 `work_count` 与 `catalog/catalog.json` 的索引。

## 5. 汇总表

下表由 `tools/metadata/build_core20_outputs.py` 从 `core-20.json` 生成，CI 校验其与 JSON 一致。
**不要手工编辑此表。**

<!-- BEGIN GENERATED TABLE -->
| 编号 | 典籍 | 主要语言 | 重要版本 | 官方数字化来源 | 下载状态 | 版权状态 | 当前可执行操作 |
|---|---|---|---|---|---|---|---|
| 01 | **Clavicula Salomonis**<br>所罗门之钥 | Latin、Middle French、Italian、German、English | Mathers, The Key of Solomon the King (Clavicula Salomonis) 1889；Gollancz, Sepher Maphteah Shelomo (Book of the Key of Solomon) 1903 | Bibliothèque nationale de France｜Français 14783 | 有下载入口（权利未定）；未核实 | 仅元数据与链接 / 可发布文本 | 仅元数据与链接 |
| 02 | **Lemegeton (The Lesser Key of Solomon)**<br>所罗门小钥匙 | English、Latin | 现代英语刊本（十九至二十世纪多种） | British Library｜Sloane MS 3648 | 仅馆藏目录 | 暂停，待许可 | 暂停，待许可 |
| 03 | **Ars notoria**<br>神秘艺术 | Latin | Véronèse (ed.), L'Ars notoria au Moyen Âge 2007 | Bayerische Staatsbibliothek｜Clm 30010 | 有下载入口（权利未定） | 仅元数据与链接 | 仅元数据与链接 |
| 04 | **Liber iuratus Honorii**<br>贺诺留斯誓书 | Latin | Hedegård, Liber iuratus Honorii: A Critical Edition of the Latin Version 2002 | 未找到已核实的官方数字化对象 | — | 未审核（无登记行） | 仅元数据与链接 |
| 05 | **Heptameron (Magical Elements)**<br>七日书 | Latin | 十六世纪附于 Agrippa, Opera 的刊本 | 未找到已核实的官方数字化对象 | — | 未审核（无登记行） | 仅元数据与链接 |
| 06 | **Picatrix**<br>皮卡特里克斯 | Arabic、Castilian、Latin | Pingree (ed.), Picatrix: The Latin Version of the Ghayat al-Hakim 1986 | Biblioteca Apostolica Vaticana｜Reg. lat. 1283a | 受限 | 暂停，待许可 | 暂停，待许可 |
| 07 | **De occulta philosophia libri tres**<br>神秘哲学三书 | Latin | Two books, Antwerp 1531；Libri tres, Cologne 1533；Perrone Compagni (ed.), De occulta philosophia libri tres 1992 | Library of Congress｜LC item 20007812 | 未核实 | 暂停，待许可 | 暂停，待许可 |
| 08 | **Corpus Hermeticum**<br>赫尔墨斯文集 | Greek、Latin | Pimander (Ficino, Latin) 1471；Nock & Festugière (eds.), Corpus Hermeticum | 未找到已核实的官方数字化对象 | — | 未审核（无登记行） | 仅元数据与链接 |
| 09 | **Asclepius**<br>阿斯克勒庇俄斯篇 | Latin、Greek | Nock & Festugière (eds.), Corpus Hermeticum IV (Asclepius) | 未找到已核实的官方数字化对象 | — | 未审核（无登记行） | 仅元数据与链接 |
| 10 | **Sefer Yetzirah**<br>创造之书 | Hebrew | Hayman, Sefer Yesira: Edition, Translation and Text-Critical Commentary 2004 | 未找到已核实的官方数字化对象 | — | 未审核（无登记行） | 仅元数据与链接 |
| 11 | **Zohar**<br>光辉之书 | Aramaic、Hebrew | Matt (trans.), The Zohar: Pritzker Edition | 未找到已核实的官方数字化对象 | — | 未审核（无登记行） | 仅元数据与链接 |
| 12 | **Sefer Raziel HaMalakh**<br>天使拉结尔之书 | Hebrew、Aramaic | Amsterdam, 1701 (Hebrew) 1701 | University of Southern Maine (digital repository)｜not recorded | 未核实 | 未审核（无登记行） | 仅元数据与链接 |
| 13 | **Tetrabiblos**<br>四书 | Greek、Latin、Arabic | Greek edition, Nuremberg c. 1535；Robbins (trans.), Tetrabiblos (Loeb) | 未找到已核实的官方数字化对象 | — | 未审核（无登记行） | 仅元数据与链接 |
| 14 | **Malleus maleficarum**<br>女巫之锤 | Latin | Speyer, Peter Drach 1487；Nuremberg, Anton Koberger 1494 | Library of Congress｜LC item 2012663406 | 未核实 | 暂停，待许可 | 暂停，待许可 |
| 15 | **De praestigiis daemonum**<br>论恶魔幻术 | Latin | De praestigiis daemonum… Libri V, Basel (Oporinus) 1563；… Libri sex, aucti et recogniti 1568 | Universitätsbibliothek Basel (via e-rara)｜e-rara:99943 | 仅在线浏览；有下载入口（权利未定） | 暂停，待许可 / 仅元数据与链接 | 暂停，待许可 |
| 16 | **Compendium maleficarum**<br>女巫汇编 | Latin | Milan 1608；Milan (enlarged) 1626 | University of Pennsylvania Libraries (Colenda)｜not confirmed | 未核实 | 未审核（无登记行） | 仅元数据与链接 |
| 17 | **Splendor Solis**<br>太阳的光辉 | German | Harley MS 3469 (manuscript copy) 1582 | British Library｜Harley MS 3469 | 未核实 | 暂停，待许可 | 暂停，待许可 |
| 18 | **Aurora consurgens**<br>曙光初现 | Latin | von Franz, Aurora Consurgens (study and edition) | Zentralbibliothek Zürich (via e-codices)｜Ms. Rh. 172 | 未核实 | 暂停，待许可 | 暂停，待许可 |
| 19 | **Rosarium philosophorum**<br>哲人玫瑰园 | Latin | Rosarium philosophorum. Secunda pars alchimiae…, Frankfurt am Main 1550 | Stiftung der Werke von C. G. Jung, Zürich (via e-rara)｜e-rara:10570 | 有下载入口（权利未定） | 仅元数据与链接 | 仅元数据与链接 |
| 20 | **Atalanta fugiens**<br>逃逸的阿塔兰忒 | Latin | Atalanta fugiens, Oppenheim 1617 | 未找到已核实的官方数字化对象 | — | 未审核（无登记行） | 仅元数据与链接 |
<!-- END GENERATED TABLE -->

---

*本目录属于 `ARCANA Core Collection — Phase I`。权利结论以 `rights/register/` 为准；
两者不一致时，以登记表为准并修正本目录。*
