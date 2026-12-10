# 校勘表模板

```json
{
  "variant_id": "VAR-000000",
  "work_id": "ARCANA-0NN",
  "witness_ids": ["WIT-000001", "WIT-000002"],
  "segment_ids": ["<object-id>-pNNNN-sNN"],
  "readings": [
    { "witness_id": "WIT-000001", "reading": "…verbatim, markers included…" },
    { "witness_id": "WIT-000002", "reading": "…" }
  ],
  "variant_type": "orthographic_variant | morphological_variant | lexical_variant | syntactic_variant | omission | addition | transposition | scribal_correction | abbreviation_difference | translation_difference | layout_difference | symbol_difference | uncertain_reading",
  "editorial_note": "",
  "bibliography": ["BIB-000000"],
  "confidence": "verified | strongly_supported | probable | conjectural | disputed",
  "reviewer": ""
}
```

前置条件（缺一不可）：两个及以上见证均已 `human_corrected`；对读点已事先声明；两端的
`segment_id` 均可解析到页。

**如果只有一个可用的转录见证，不要使用本模板**，改用 `single_witness_transcription` 状态记录。
