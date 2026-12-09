# Quality Control

What "verified" means in ARCANA, how it is measured, and what happens when it is not
achieved.

---

## 1. The problem this document addresses

In a project like this one, the failure mode is not an empty repository. It is a full one
whose contents nobody can trust: transcriptions that read well and are wrong, translations
that are fluent and unfounded, metadata that is precise and invented.

Quality control here is therefore not a final inspection. It is a set of constraints that
make untrustworthy output **difficult to produce by accident** — because the accidental
version is the common one.

## 2. The two-reader rule

| Artifact | First reader | Second reader | Minimum |
|---|---|---|---|
| Diplomatic transcription | Transcriber | A different person | 100% of the covered pages compared to the image |
| Normalised transcription | Normaliser | A different person | A sample, plus every marked uncertainty |
| Translation | Translator | A person competent in target language **and** able to read the source | A stated proportion, declared in the header |
| Collation | Collator | A different person | The apparatus re-checked against the witnesses at the sample points |
| Annotations | Annotator | Maintainer | Sources checked; inferences flagged |
| Metadata | Contributor | Maintainer | Every "verified" claim must be repeatable |

The second reader is **named** in the file header and in `metadata.json`. An unnamed
review is not a review.

**Where no second reader exists**, the material is published with
`verification: spot-checked` or `none`, and the record says so. Publishing unreviewed text
as reviewed is the one thing that cannot be fixed later, because the correction never
travels as far as the claim.

## 3. The verification scale

| Level | Definition | May be called |
|---|---|---|
| `none` | No human has compared the text to the image | "machine draft, unverified" |
| `spot-checked` | A stated sample compared; error pattern noted | "machine draft, spot-checked" |
| `fully-collated` | Every line compared by a named reviewer | "transcription" |

Downstream files inherit the weakest level of what they were derived from. A translation
made from a `spot-checked` transcription is not `fully-collated`, whatever the translator
did.

## 4. Measuring transcription accuracy

Accuracy is measured, not asserted.

**For a hand-transcribed text:** the second reader's corrections are counted. Report
corrections per 1,000 characters, and classify them:

| Class | Meaning |
|---|---|
| `substantive` | Changes the word or the sense (misread letter, wrong expansion) |
| `orthographic` | Same word, different spelling or capitalisation |
| `markup` | Marker or line-break error |
| `omission` | A word or line missing |
| `addition` | A word or line present that is not in the manuscript |

A text with zero corrections from a second reader is either excellent or unexamined. The
number of corrections is the evidence; the claim is not.

**For machine-assisted text:** measure character error rate (CER) against the images on a
sample of at least two full pages, and record it in the file header. CER from the model's
own confidence output is not a measurement.

## 5. Sampling

- **Minimum sample:** two full pages, chosen before looking at the output (first and a
  random later page), so that the sample is not chosen to flatter the result.
- **Stratify by difficulty.** A sample of the clearest pages measures nothing. Include the
  pages the transcriber found hard.
- **Stratify by hand.** If the manuscript has more than one hand, sample each.
- **Re-sample after corrections.** A text corrected in 40 places may have introduced new
  errors in the corrected passages.

## 6. The error log

Maintained per manuscript in the transcription file header or in a short log, recording:

- systematic misreadings (a model or a transcriber consistently confusing `c`/`t`, `ſ`/`f`,
  `n`/`u`);
- abbreviation resolutions that were later revised;
- pages that should be re-checked if better images become available.

The log's purpose is predictive: it tells the next reviewer where to look. It is more useful
than a summary accuracy figure.

## 7. Defect classes and their handling

| Defect | Severity | Action |
|---|---|---|
| Invented word or passage | **Critical** | Revert the passage; record in `CHANGELOG.md`; if repeated, close the contributor's PRs pending discussion |
| Fabricated citation, shelfmark or date | **Critical** | Remove; audit the contributor's other entries |
| Machine output labelled human-verified | **Critical** | Correct the label; re-review the text |
| Modern edition's text presented as the manuscript's | **Critical** | Remove; the record needs an edition record and a declaration |
| Image without a rights basis | **Critical** | Remove within 7 days; rights record updated |
| Missing coverage statement | Major | Add it; the file is uncitable without it |
| Wrong page numbering | Major | Fix and re-check all references in the file |
| Unmarked expansion in a diplomatic text | Major | Restore the marker |
| Inconsistent terminology (translation) | Minor | Glossary revision |
| Broken link | Minor | Fix or mark |
| Typo in a policy document | Trivial | Fix directly |

"Critical" defects are not style disagreements. They are the failure mode the whole project
is built to prevent, and they are treated as incidents rather than as review comments.

## 8. Sign-off

A transcription or translation is signed off when its header says who reviewed it, what
proportion they checked, and at what date. The sign-off is a claim the reviewer makes and
can be asked about — not a checkbox.

Sign-off is **not** permanent. A text signed off in 2027 may be revised in 2029 by better
images or better reading; the file's changelog records the revision, and the earlier review
is not erased.

## 9. Automated checks and their limits

CI verifies, on every pull request:

- JSON parses;
- records validate against the schemas;
- required fields present;
- IDs unique, and folder name = id;
- rights-status values from the closed vocabulary;
- `rights.md` exists and has the required structure;
- `catalog.json` agrees with each record.

CI cannot verify that a transcription is faithful, a translation accurate, or a date
correct. Those require a person looking at a page. Passing CI is the beginning of review,
not the end of it.

## 10. Reviewing someone else's work

Order of attention, for a text contribution:

1. **Does the covered range actually exist?** Randomly open the file at three points and
   find those pages in the images. If they do not correspond, stop.
2. **Are the uncertainties marked?** A difficult page with no `[unclear]` is suspicious.
3. **Check the hard places.** Abbreviations, numerals, names, corrections, marginalia.
4. **Check the easy places.** Omissions are most common where a transcriber relaxed.
5. **Compare a full page, line by line.** One page in full tells you more than ten pages
   skimmed.
6. **Check the header.** Provenance, coverage, review level.
7. **Check the metadata record.** Status fields must match reality.

For a metadata contribution: pick the three fields most likely to be wrong (date, extent,
attribution) and try to verify them. If they cannot be verified from the cited source, the
record is not ready.

## 11. When quality control fails

It will. What matters is that the failure is recorded:

- the record is corrected, not deleted (`DATA_POLICY.md` §10);
- `CHANGELOG.md` records what was wrong and when it was fixed;
- if the error was published and citable, the correction is stated in the release notes,
  because readers who cited the wrong version need to know.

A project that never records a correction has either perfect contributors or no audit
trail. The second is far more likely.
