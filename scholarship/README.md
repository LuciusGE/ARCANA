# scholarship/

Phase V 的学术层：出版物库、文献综述、史学史与研究前沿。

| 路径 | 内容 |
|---|---|
| `publications.json` | 18 条出版目标，**全部 `to_obtain`：本项目一条都未读过** |
| `literature-reviews/` | 每部作品的研究综述（由档案 §10 承载，后续独立成文） |
| `historiography/` | 研究史分期与范式变化（骨架） |
| `research-frontiers/` | 前沿与空白（骨架） |

## 必须先读的一句话

`publications.json` 的 `read_count` 为 **6**（Boudet 六篇；其余 20 条未读）。它是一个**带结构的目标清单**，不是文献综述。

**2026-12-10 更新：** 18 条已逐条对照 Crossref/OpenAlex 核实 —— 9 条 `metadata_verified`（存在且有 DOI），
6 条「确实存在但未被 DOI 索引」（有书评为证），2 条未确认。核实过程与四条被纠正的错误见
[`verification-2026-12-10.md`](verification-2026-12-10.md)。**"元数据已核实"不等于"已读"**：
`read_count` 仍为 0。
把目标清单冒充综述，是本领域最常见也最难察觉的失实——因为它看起来完全像真的。

扩充规则：每读一条，把 `citation_status` 改为 `read` 或 `verified`，补 `verification_note` 与 `last_checked`；
DOI 只有在能解析到真实出版物时才允许写入（校验器会拒绝其他情况）。

## 读书笔记

| 笔记 | 对象 | 读了什么 | 状态 |
|---|---|---|---|
| [`reading-notes/PUB-000001-klaassen.md`](reading-notes/PUB-000001-klaassen.md) | Klaassen, *The Transformations of Magic* | **一篇开放书评全文**（TMR 2013），专著未读 | `metadata_verified` + 二手阅读 |
| [`reading-notes/PUB-000004-boudet.md`](reading-notes/PUB-000004-boudet.md) | Boudet, *Entre science et nigromance* | **仅书目与目录**（Crossref 章节记录）；全文与书评均不可达 | `metadata_verified`，未读 |
| [`reading-notes/PUB-000017-broedel.md`](reading-notes/PUB-000017-broedel.md) | Broedel, *The Malleus Maleficarum…* | **仅书目与目录**（Crossref 章节记录）；章节展示 403 | `metadata_verified`，未读 |
| [`reading-notes/PUB-000019-boudet-2019.md`](reading-notes/PUB-000019-boudet-2019.md) | Boudet, "Naissance et conception" (2019) | **全文已读**（HAL，12 页） | `read` ✓ |
| [`reading-notes/boudet-hal-corpus-2026-12-10.md`](reading-notes/boudet-hal-corpus-2026-12-10.md) | Boudet 在 HAL 的其余全文（5 篇） | 5 篇已读（1 通读 + 4 首尾），2 篇下载截断未读 | `read` ×5 / `to_obtain` ×2 |

规则：读书笔记可以据书评写，但**必须在开头声明读了什么、没读什么**，并对每处转述署明出处。
`read_count` 只在读完**著作本身**后才增加。
