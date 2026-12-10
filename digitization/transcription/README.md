# transcription/

The four-layer transcription standard: what a text is, what it may be called, and what has to be
true before it may be called that.

## Files

| File | Purpose |
|---|---|
| `transcription-policy.md` | The four layers, their headers, and the promotions between them |
| `diplomatic-transcription.md` | Layer 2 in detail: what is preserved, and how |
| `normalization-policy.md` | Layer 3: what may be regularised, and how it stays reversible |

Character-level conventions (abbreviation marks, long s, Tironian notes, uncertainty markers) are in
`../../documentation/transcription-guidelines.md` and are not duplicated here.

## The four layers, in one table

| Layer | Name | Produced by | May be published as | Exists today |
|---|---|---|---|---|
| 1 | Machine draft | OCR/HTR engine | "machine draft, unverified" | **No** — no engine available |
| 2 | Diplomatic transcription | Human, from the image | "transcription" (with coverage) | **No** — no text transcribed |
| 3 | Normalized transcription | Human, derived from layer 2 | "normalised transcription" | **No** |
| 4 | Verified transcription | Human + second reader | "transcription, verified" | **No** |

**Nothing in this repository is at any layer.** Every object is `transcription_status: not_started`,
and the page manifest agrees. That is the honest state, and it is the state CI checks.

## Why the layers are not a formality

The difference between layer 1 and layer 4 is the difference between a draft and evidence. A project
that conflates them produces fluent text of unknown reliability, which is worse than no text at all —
because a reader can tell that an empty file contains nothing, but cannot tell that a clean-looking
transcription contains six invented words.

The single sentence that matters most in this folder:

> **A machine draft is a draft even when it is 99% correct, because the 1% is unmarked.**

## Missing before any layer can be produced

| Requirement | State |
|---|---|
| Rights permission to publish text from the object | `unknown` for every object — see the register |
| Full-resolution images | Only three access derivatives held, at ~1200 px |
| A recognition engine | Absent from this environment (`../models/model-evaluation.md` §1) |
| A ground truth sample | None |
| A second reader | None appointed; the role is vacant |
| A TEI schema for ARCANA | Not written yet; `validate_tei.py` checks structure, not a project schema |
