# 出版物核实报告 — 2026-12-10

**方法**：对 18 条记录逐条查询 Crossref（`query.bibliographic`，取前 4 条候选）与 OpenAlex；按标题
token-Jaccard + 作者姓氏 + 年份邻近度打分；**并按出版类型过滤**——书评与章节不得冒充专著。

**结果**：9 条 `metadata_verified`（存在且元数据吻合，已记 DOI）· 6 条"确实存在但未被 DOI 索引"
（有书评为证）· 2 条未能确认 · **0 条已读**。

---

## 一、被纠正的错误

| 记录 | 原样 | 核实后 |
|---|---|---|
| PUB-000001 | 副标题 *Illegitimate Learned Magic* | **原文为 *Illicit Learned Magic***；已改正 |
| PUB-000009 | 混为「1889 年 Mathers 译本」 | Crossref 命中的是 **2012 年剑桥重印本**（`10.1017/cbo9781139176378`）；1889 原版无 DOI。两者不可互代 |
| PUB-000018 | 未区分版本 | 正式记录为 **荣格全集第 12 卷**（`10.1515/9781400850877`）；Routledge 本另为一书，不采用 |
| PUB-000017 | 年份 2003 | DOI 指向曼彻斯特大学出版社**线上 2018**；引用仍应取印刷年，待核 |

这四条正是自动匹配会做错、人工必须过目才能发现的地方。

## 二、第一轮自动匹配错在哪里（保留为方法教训）

未加类型过滤时，匹配器给出 6 条 "confirmed"，其中多条是**书评**：

- Klaassen → `10.1093/ahr/119.4.1342`，实为《美国历史评论》的书评；
- Boudet → `10.1017/s0038713400014731`，实为 *Speculum* 书评；
- Nock–Festugière → `10.1086/363209`，实为 *Classical Philology* 书评；
- Broedel → `10.4324/9781315123035-6`，实为《The Witchcraft Reader》中的一章。

书评标题里含书名，相似度因此极高。**"标题像"不是"是同一种东西"**——加类型/刊名过滤后，误判归零。

## 三、确实存在但 Crossref 不收录其书目的

这些条目**不是"不存在"**：它们各有独立书评为证，只是专著本身没有 DOI。

| 记录 | 存在证据 |
|---|---|
| PUB-000005 Page, *Magic in the Cloister* | 4 篇独立书评（*Magic, Ritual, and Witchcraft*；*AHR*；*Catholic Historical Review*；*Comitatus*） |
| PUB-000006 Pingree, *Picatrix* | *Isis* 1990、*Speculum* 1989、*JAOS* 1993 书评 |
| PUB-000008 Hedegård, *Liber iuratus Honorii* | *Speculum* 2004 书评 |
| PUB-000012 Scholem, *Major Trends* | *Journal of Religion* 1944/1948 书评 + 辞书条目 |
| PUB-000013 Matt, *Zohar: Pritzker* | 多篇分卷书评 |
| PUB-000015 Nock–Festugière, *Corpus Hermeticum* | *Classical Philology* 1949、*JNES* 1949、*JHS* 1947 书评 |

**结论**：本领域 19 世纪与 20 世纪中叶的著作，DOI 覆盖率低；核实必须回落到图书馆目录（WorldCat 本机不可达，见机构目录）。

## 四、仍未确认的两条

| 记录 | 情况 |
|---|---|
| PUB-000007 Véronèse, *L'Ars notoria* (SISMEL 2007) | 无匹配。最近的命中是**另一本** Véronèse 著作（*L'Almandal et l'Almadel*, 2013）的书评——同编者、近书名，最易被引用漂移 |
| PUB-000010 Gollancz, *Sepher Maphteah Shelomo* (1903) | 无匹配。唯一命中是 Gollancz 本人的《国家传记辞典》条目——完全不同的记录类型 |

另有 PUB-000011 Hayman 一条：Mohr Siebeck 有「Sefer Yesira」记录（线上 2020），但**与本条目所指 2004 年印本是否同一版本未确立**，故不记 DOI、不合并。

## 五、这次核实**没有**证明的事

- 没有证明任何一条的学术观点、页码、章节内容。
- `metadata_verified` 的语义是"记录存在、元数据吻合、有 DOI"，**不是"已读"**，更不是"已评估"。
- `read_count` 仍为 **0**。

下一步：取其中 3 条（Klaassen、Boudet、Broedel）实际阅读并写入研究综述——那时才可从 `metadata_verified` 升为 `read`。
