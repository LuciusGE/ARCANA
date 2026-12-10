# ARCANA-001 · 所罗门之钥 / *Clavicula Salomonis*

> 文本群，非单一著作 · 中世纪仪式魔法 · 传说归于所罗门

## 1. 身份与书目

| | |
|---|---|
| 标准名 / 拉丁名 | *Clavicula Salomonis* |
| 中文 | 所罗门之钥 |
| 英文通行名 | Key of Solomon |
| 历史异名 | *Clavicule de Salamon*（BnF 14783 的著录题名）、*Clavicule de Salomon* |
| 学科分类 | `solomonic-ceremonial`、`grimoires-ritual` |
| 历史定性 | 中世纪仪式魔法（文本群） |
| 文本性质 | `textual_complex` |
| 语言 | 拉丁语；法语、意大利语、德语、英语等方言改写 |
| 类型 | 手稿、汇编 |

## 2. 作者与年代

- **历史作者：无。** 归于所罗门王是文本自身的正当性修辞，属 `pseudepigraphic`，不是已证实的作者身份。
- **年代：** 拉丁传统成形于中世纪晚期，现存见证多为 15—17 世纪；**不存在单一起始年**。某份抄本的年代不等于作品的成书年代。
- **依据：** 现存见证的年代分布与文本发展阶段；尚无独立证据支持某一祖本。

## 3. 内容与结构

以「操作」（operationes）或「钥匙」层级组织仪式材料：祝祷、灵名、印记（sigilla）、材料清单、择时规则与操作者资格。不同见证的章节次序、灵名表与印记图样差异显著，同一「书名」下可能对应结构不同的文本。

## 4. 文本见证与版本（已登记）

| 类型 | 标识 | 说明 | 证据状态 |
|---|---|---|---|
| 手稿 | BnF, Français 14783 | 15 世纪法译本；PDF 交付件 152 页已索引 | 已核实（文件自身） |
| 译本 | Mathers, *The Key of Solomon the King*, London 1889 | 十九世纪英译，长期塑造英语接受 | `to_obtain` |
| 刊本 | Gollancz, *Sepher Maphteah Shelomo*, Oxford 1903 | 希伯来文本的刊布 | `to_obtain` |

**本目录不主张存在「原本」，也不建立见证谱系。** 二十个见证的登记见 `editorial/collation/witnesses.json`。

## 5. 数字资源

| 机构 | 馆藏号 | 状态 | 备注 |
|---|---|---|---|
| BnF（Gallica） | Français 14783 | `open_access_online_viewing` | 两个 ARK 并存：`btv1b10855360r`（已取得 PDF）、`btv1b9061405q`（目录目标，本机不可达）；关系未核实 |
| BnF | 其他 *Clavicule* 抄本 | `access_status_unknown` | 未检索 |

数字对象逐条记录在 `digital-resources/digitized-objects/digital-resources.json`，权利判断在 `rights/register/`。

## 6. 翻译情况

- **ARCANA 自己的中文译本：无。** 只有著录页的四段演示（`manuscripts/clavicula-salomonis-bnf14783/translations/zh-Hans/`），标 `pipeline_demonstration`。
- **现代西文译本：** Mathers 1889 为语言中介而非校勘译本，其底本与编辑干预须核对后才可引用。

## 7. 学术研究现状

| 来源 | 类型 | 与本作品的关系 | 状态 |
|---|---|---|---|
| Klaassen, *The Transformations of Magic* (2013) | 专著 | 近代早期「博学魔法」的转型，含所罗门材料 | `to_obtain` |
| Davies, *Grimoires* (2009) | 专著 | 魔法书的印刷与近现代接受史 | `to_obtain` |

**本阶段未取得针对本作品的可核实专题论文。** 该领域的题目分散于期刊与学位论文中，须通过 `sources/academic-databases/` 所列入口逐条核实后再登记，不以搜索摘要充数。

## 8. 争议与未决

1. 是否存在单一祖本，抑或该传统自始即为汇编。
2. 法语见证（14783）与拉丁见证的谱系关系——需两份转录才能对读。
3. Mathers 译本所据底本属哪一系，其对后世想象的影响如何评估。

## 9. 下一步（本项目）

1. 取得 ≥300 ppi 图像 → 转录（当前 72 dpi 不足）。
2. 补齐 BnF 目录页（`btv1b9061405q`）与本对象的关系。
3. 逐条核实 Mathers 与 Gollancz 的版本与馆藏。

## 10. 关联

作品级：`catalog/works/works.json` · 旧目录：`catalog/core-20/individual/01-clavicula-salomonis.md` ·
见证：`editorial/collation/witnesses.json` · 术语：`TERM-000001` 等 ·
知识图谱：`ARCANA-001` 节点（attested_in / traditionally_attributed_to）

## 11. 资源检索与读书笔记（2026-12-10 补记）

- **数字资源检索**：见 `digital-resources/search-log-2026-12-10.json` 与档案 §11 生成段（本文件为手写版，故此处指路）。
- **读书笔记**：Klaassen 那本据一篇开放书评写成（`scholarship/reading-notes/PUB-000001-klaassen.md`）；
  Boudet 的中古法语魔法词汇一文已通读，其术语已入术语库（`editorial/glossary/terms.json`，`TERM-000021`–`000033`）。
- **提醒**：本档案为手写稿，生成脚本不会覆盖它（见 `scripts/build_work_dossiers.py` 的标记判断）；
  若日后要改为生成稿，需显式加 `--adopt`。
