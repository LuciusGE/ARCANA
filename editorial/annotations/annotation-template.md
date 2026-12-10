# 注释模板

```json
{
  "annotation_id": "ANN-000000",
  "work_id": "ARCANA-0NN",
  "object_id": "<object-id>",
  "page_id": "pNNNN",
  "segment_id": "<object-id>-pNNNN-sNN",
  "category": "linguistic | historical | personality | place | esoteric_term | symbol | textual | cross_reference",
  "secondary_categories": [],
  "language": "zh-Hans",
  "title": "",
  "content": "",
  "source_references": ["BIB-000000"],
  "historical_claims": [],
  "certainty": "verified | strongly_supported | probable | conjectural | unknown | disputed",
  "disputed_positions": [],
  "author": "",
  "review_status": "draft",
  "created_at": "YYYY-MM-DD",
  "updated_at": null
}
```

填写要点：

1. `source_references` 不得为空。即使观察对象本身，也指向该对象的书目条目。
2. `certainty: disputed` 必须同时填 `disputed_positions`，每条附来源。
3. `historical_claims` 与 `content` 分开：前者是会被单独核查的事实句。
4. 图形注释不写"含义"，只写位置、形态、与相邻文字的关系，释义另附来源。
