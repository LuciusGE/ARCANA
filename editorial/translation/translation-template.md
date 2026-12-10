# 译本模板 — <work_id> / <object_id> / <lang>

复制本模板前先确认准入条件（`../policies/translation-policy.md` §2）。**没有 `human_corrected`
及以上转录者，不得开始正式翻译**；只能建立 `pipeline_demonstration: true` 的演示集。

```markdown
<!--
translation_id: TR-<object-id>-<lang>
work_id: ARCANA-0NN
object_id: <object-id>
target_language: zh-Hans
source_text_version: <transcription file @ commit, or the exact source of a non-manuscript text>
source_text_status: human_corrected | human_verified | catalogue_text | machine_draft
translation_type: faithful | annotated | reading
pipeline_demonstration: false
quality: draft
review_status: pending
-->

# <标题>

## p0001 · s01
**原文（<lang>）**
> <verbatim, with uncertainty markers>

**中文**
> <translation>

状态：`certain_translation` · 注释 `<ANN ids>` · 术语 `<TERM ids>`
说明：<为什么这样译，或为什么标为 ambiguous>
```

规则：一个段落一段；不合并、不拆分原文段落；不确定处保留标记；不设占位译文。
