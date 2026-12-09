# tools/htr/

Handwritten text recognition for manuscript hands.

**State: empty, and deliberately so.**

## Why nothing is here yet

Because HTR on a hand nobody has transcribed is an experiment with no baseline.

The ARCANA sequence is: transcribe five pages **by hand**, then evaluate any machine output
against that sample. Deploying HTR first means having no standard by which to judge the
result — and a model's output always looks plausible, which is exactly the problem
(`AI_POLICY.md` §3).

There is also a rights precondition: whether BnF permits automated processing of its
surrogates is unresolved and recorded as question 3 in the pilot record's `rights.md`.
Uploading images to a third-party platform before that question is answered would be a
rights decision taken by accident.

## Engines under consideration

| Tool | Model of deployment | Assessment |
|---|---|---|
| **Transkribus** | Commercial platform; images uploaded | Strong on vernacular European hands. The upload is the rights problem: for institutions that restrict processing, this is not usable |
| **eScriptorium** | Open source, self-hosted | Preferred where images must stay local. Heavier to operate, needs a segmentation model and a trained recognition model |
| **Kraken** | Open source, local | Good for reproducible pipelines and for training project models on ARCANA's own transcriptions |
| **TrOCR-class models** | Local, needs fine-tuning | Promising on clean hands; not trustworthy out of the box on fifteenth-century abbreviations |

The deciding factor for ARCANA is not accuracy in the abstract. It is **where the images
go**.

## What any HTR output must carry

Per `AI_POLICY.md` §2.2, every file containing machine output begins with:

```markdown
<!--
provenance: machine-draft | machine-draft-human-corrected
model: <name> <version or model id>
generated: YYYY-MM-DD
corrected-by: <handle or 'none'>
corrected-on: YYYY-MM-DD
coverage: <pages covered>
verification: none | spot-checked | fully-collated
-->
```

And per §2.3, only `fully-collated` text may be called a transcription.

## Evaluation, once a baseline exists

1. Hand-transcribe a stratified sample: clearest page, hardest page, one page per hand.
2. Run the engine on the same pages.
3. Compute character error rate per page, and classify errors:
   - abbreviation marks resolved wrongly;
   - `ſ`/`f`, `c`/`t`, `n`/`u`, `i`/`j` confusions;
   - minim-count errors;
   - omitted lines (a common and dangerous failure: the output looks complete).
4. Record the error profile in the transcription header, so the next reviewer knows where to
   look.
5. Only then decide whether HTR is worth using for this hand.

## What will not be built

- A pipeline that ingests images and publishes text without a human comparing it to the
  page.
- Any component that "completes" illegible passages.
- Any automatic download of images from an institution.

Those are excluded by policy, not by lack of time: `AI_POLICY.md` §3 and
`RIGHTS_POLICY.md` rule 6.
