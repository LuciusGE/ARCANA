# Graph Methodology

How an entity or relation gets into this graph, and why most candidate edges do not.

## 1. Admission

An entity enters when it has: a stable id, a Chinese label, a type, a bibliography entry, and a
certainty. A relation enters when it has, additionally, an `evidence_type` — one of:

| evidence_type | Meaning | Example in this repository |
|---|---|---|
| `textual_self_attribution` | the text itself claims it | the Solomonic works attributing themselves to Solomon |
| `catalogue_record` | the holding institution's record says it | object → holding institution |
| `scholarly_consensus` | the literature states it | Agrippa → *De occulta philosophia* |
| `scholarly_disputed` | the literature disagrees | the Malleus's joint authorship |
| `observed_in_object` | ARCANA saw it on the object | the title page stating a translation from Latin |
| `editorial_classification` | ARCANA's working grouping, nothing more | work → tradition |

An edge without one of these does not exist. That is why the graph is small.

## 2. The distinction that carries the most weight

`traditionally_attributed_to` is not `authored_by`. For a corpus where most works are pseudepigraphic,
conflating them is the single most damaging error available: it converts a text's claim about itself
into a fact about a person.

The validator treats the legendary figure as ineligible for `authored_by`, so the error cannot be made
by accident.

## 3. No identity claims

No `owl:sameAs`, no "is identical to", no entity merged across traditions. Where two things look alike,
the graph records `related_to` with `editorial_classification` and stops. Identity requires evidence
this project does not have.

## 4. Serialisation

JSON is the source of truth. `concepts.ttl` serialises the glossary as SKOS for interoperability
(`skos:Concept`, `prefLabel` per language, `altLabel`, `definition`, `scopeNote`, `broader`, `inScheme`).
No triple store is deployed and none is needed: forty-odd entities do not justify one.

## 5. What would grow this graph honestly

Transcribed pages. Every `mentions`, `depicts` and `attested_in` edge becomes checkable once there is
text to check it against. Until then, most of the potential graph is a list of plausible connections,
and this project does not store plausible connections as data.
