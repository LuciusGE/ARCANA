# digitization/scripts/

Seven tools. Each states its input, its output, and what it refuses to do. None of them needs a
network connection; three need `Pillow`, one benefits from `lxml`, and the rest are standard library.

| Script | Purpose | Needs | Tested against |
|---|---|---|---|
| `validate_manifest.py` | CI gate: manifests, state consistency, rights linkage, no images in git, secrets, file size | stdlib (+`jsonschema` for `--strict`) | the repository's own manifests — **1221 checks** |
| `calculate_checksums.py` | SHA-256 per file, `sha256sum -c` compatible | stdlib | three real BSB images |
| `inspect_images.py` | dimensions, mode, format, DPI, checksum, perceptual duplicate detection | `Pillow` | three real BSB images (867×1199, 848×1199, RGB JPEG) |
| `generate_page_index.py` | IIIF v2/v3 manifest → page index, optionally patched with what was fetched | stdlib | a real BSB IIIF v2 manifest → 53 pages |
| `calculate_cer_wer.py` | CER/WER with explicit comparison modes | stdlib | strings with known edit distances (1 sub in 5 chars → exactly 20.00%) |
| `validate_tei.py` | TEI namespace, header parts, `<pb>`, marker counts, optional RelaxNG | stdlib (+`lxml` for RelaxNG) | a compliant fixture and a deliberately broken one |
| `generate_reports.py` | dashboard and the three Phase III reports, from the manifests | stdlib | the repository's manifests |

## Usage

```bash
python3 digitization/scripts/validate_manifest.py --strict
python3 digitization/scripts/calculate_checksums.py <dir> --out digitization/manifests/checksums.sha256
python3 digitization/scripts/inspect_images.py <dir> --json /tmp/metrics.json
python3 digitization/scripts/generate_page_index.py --manifest m.json --object-id X --metrics /tmp/metrics.json \
        --merge-into digitization/manifests/page-manifest.json
python3 digitization/scripts/calculate_cer_wer.py --draft d.txt --truth t.txt --json report.json
python3 digitization/scripts/validate_tei.py file.xml [--schema arcana.rng]
python3 digitization/scripts/generate_reports.py [--check]
```

## What none of them does

- **Download anything.** Acquisition is a human act with a rights decision attached; a script that
  fetches files would let the decision be skipped (`../DIGITIZATION_POLICY.md` §2).
- **Decide quality.** `image_quality: poor` is a human judgement; the scripts measure pixels.
- **Promote a text to verified.** Only a reviewer can, and CI checks the claim.
- **Guess a folio.** `folio_label` stays null until someone reads the page.

## Why `validate_manifest.py` is long and the others are short

The others compute something. The validator is the place where the project's rules become
executable: it is the only mechanism that stops an object being recorded as transcribed when no text
exists, or an image being committed while redistribution is `unknown`. Rules that exist only in prose
get violated by people acting in good faith; rules that fail a build do not.
