# 译本审阅表模板

每条译本审阅必须能回答四个问题：谁看的、看了哪几段、改了什么、还剩什么。

```csv
segment_id,page_id,reviewer,review_date,review_status,second_reader,changes_made,note
```

| 列 | 说明 |
|---|---|
| `reviewer` | 具名。不得写 "ARCANA team"。 |
| `review_status` | `draft` / `editorially_reviewed` / `scholarly_reviewed` |
| `second_reader` | 第二读者姓名；无则写 `none`，且该段不得越过 `draft` |
| `changes_made` | 具体改动，不是"润色" |
| `note` | 未决问题、歧义取舍、需专家介入之处 |

## 状态提升的条件

| 从 → 到 | 条件 |
|---|---|
| draft → editorially_reviewed | 逐段对照原文完成；差异已修正或记录 |
| editorially_reviewed → scholarly_reviewed | 具名的语言/古文书学专家实际审阅；仅维护者一人时不得使用 |

`scholarly_reviewed` 不是"再审一遍"的意思，而是"另有专家看过"。本项目目前没有这样的专家，
因此没有一段达到该状态，记录上也如此写。
