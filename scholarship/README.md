# scholarship/

Phase V 的学术层：出版物库、文献综述、史学史与研究前沿。

| 路径 | 内容 |
|---|---|
| `publications.json` | 18 条出版目标，**全部 `to_obtain`：本项目一条都未读过** |
| `literature-reviews/` | 每部作品的研究综述（由档案 §10 承载，后续独立成文） |
| `historiography/` | 研究史分期与范式变化（骨架） |
| `research-frontiers/` | 前沿与空白（骨架） |

## 必须先读的一句话

`publications.json` 的 `read_count` 是 **0**。它是一个**带结构的目标清单**，不是文献综述。
把目标清单冒充综述，是本领域最常见也最难察觉的失实——因为它看起来完全像真的。

扩充规则：每读一条，把 `citation_status` 改为 `read` 或 `verified`，补 `verification_note` 与 `last_checked`；
DOI 只有在能解析到真实出版物时才允许写入（校验器会拒绝其他情况）。
