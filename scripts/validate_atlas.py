#!/usr/bin/env python3
"""Validate the Phase V atlas: works, witnesses, editions, resources, publications, institutions, sources.

The checks that matter are the ones that stop an atlas from lying about itself:
ids resolve, every work has a dossier, no publication carries an unchecked DOI, no resource
claims more access than its evidence, and nothing invents an institution that is not listed.
"""
from __future__ import annotations
import argparse, json, re, subprocess, sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
def L(rel):
    p = REPO / rel
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None

class R:
    def __init__(self): self.e=[]; self.w=[]; self.n=0
    def c(self): self.n+=1
    def err(self,m): self.e.append(m)
    def warn(self,m): self.w.append(m)
    def done(self,name):
        for x in self.w: print("WARN ",x)
        for x in self.e: print("ERROR",x)
        print(f"\n{name}: {self.n} checks · {len(self.e)} error(s) · {len(self.w)} warning(s)")
        print("PASSED" if not self.e else "FAILED")
        return 1 if self.e else 0

def main() -> int:
    ap=argparse.ArgumentParser(); ap.add_argument("--strict",action="store_true"); a=ap.parse_args()
    r=R()
    works=L("catalog/works/works.json"); dres=L("digital-resources/digitized-objects/digital-resources.json")
    pubs=L("scholarship/publications.json"); inst=L("digital-resources/repositories/repositories.json")
    rr=L("rights/register/rights-register.json"); wit=L("editorial/collation/witnesses.json")
    if not all([works,dres,pubs,inst]):
        print("fatal: atlas data missing",file=sys.stderr); return 2

    W=works["works"]; wid={w["work_id"] for w in W}
    r.c()
    if works["work_count"]!=len(W): r.err("works.json: work_count mismatch")
    for w in W:
        r.c()
        if not re.match(r"^ARCANA-[0-9]{3}$",w["work_id"]): r.err(f"{w['work_id']}: bad id")
        r.c()
        d=REPO/w["dossier"]
        if not d.exists(): r.err(f"{w['work_id']}: dossier {w['dossier']} missing")
        r.c()
        if w["authorship"]["attribution_status"] in {"pseudepigraphic","attributed"} and w["authorship"]["historical_author"]:
            r.err(f"{w['work_id']}: an attributed work must not carry a historical_author")
        r.c()
        if not w["open_questions"]: r.err(f"{w['work_id']}: no open_questions — every work has some")

    ids=set(); iid={i["institution_id"] for i in inst["institutions"]}
    r.c()
    if inst["institution_count"]!=len(inst["institutions"]): r.err("repositories: institution_count mismatch")
    for i in inst["institutions"]:
        r.c()
        if i["institution_id"] in ids: r.err(f"duplicate institution_id {i['institution_id']}")
        ids.add(i["institution_id"])

    rids=set()
    r.c()
    if dres["resource_count"]!=len(dres["resources"]): r.err("digital-resources: resource_count mismatch")
    for d in dres["resources"]:
        r.c()
        if d["resource_id"] in rids: r.err(f"duplicate resource_id {d['resource_id']}")
        rids.add(d["resource_id"])
        r.c()
        if d["work_id"] not in wid: r.err(f"{d['resource_id']}: unknown work {d['work_id']}")
        r.c()
        if d["institution_id"] not in iid: r.err(f"{d['resource_id']}: unknown institution {d['institution_id']}")
        r.c()
        if d["verification_status"]=="verified" and d["access_type"] in {"access_status_unknown","broken_link"}:
            r.err(f"{d['resource_id']}: verified but access_type is {d['access_type']}")
        r.c()
        if d.get("iiif_manifest_url") and "digitale-sammlungen" not in d["iiif_manifest_url"]:
            r.warn(f"{d['resource_id']}: IIIF URL recorded for an institution whose IIIF support is unverified")

    pids=set(); dois=0
    r.c()
    if pubs["publication_count"]!=len(pubs["publications"]): r.err("publications: count mismatch")
    for p in pubs["publications"]:
        r.c()
        if p["publication_id"] in pids: r.err(f"duplicate publication_id {p['publication_id']}")
        pids.add(p["publication_id"])
        r.c()
        for w in p.get("related_work_ids",[]):
            if w not in wid: r.err(f"{p['publication_id']}: unknown work {w}")
        r.c()
        if p.get("doi"):
            dois+=1
            if p["citation_status"] not in {"verified","read","metadata_verified"}:
                r.err(f"{p['publication_id']}: DOI recorded on a record marked {p['citation_status']!r}; a DOI must belong to a record whose metadata was checked or whose text was read")
            r.c()
            if p["citation_status"]=="metadata_verified" and not p.get("verification_note"):
                r.err(f"{p['publication_id']}: metadata_verified without a verification_note saying what was matched")
        r.c()
        if p["citation_status"] in {"to_obtain","cited_from_secondary","unverified"} and p.get("open_access_url"):
            r.err(f"{p['publication_id']}: unread record asserts an open-access URL")

    src=L("sources/sources.json")
    if src:
        r.c()
        if src.get("source_count")!=len(src.get("sources",[])): r.err("sources: source_count mismatch")
        seen_src=set()
        for rec in src.get("sources",[]):
            r.c()
            if rec["source_id"] in seen_src: r.err(f"duplicate source_id {rec['source_id']}")
            seen_src.add(rec["source_id"])
            r.c()
            if rec.get("source_quality") not in {"A","B","C","D","E","F"}:
                r.err(f"{rec['source_id']}: illegal source_quality {rec.get('source_quality')!r}")
            r.c()
            if not rec.get("supporting_claims"):
                r.err(f"{rec['source_id']}: no supporting_claims — a source record must say what it supports")
            for w_ in rec.get("related_work_ids",[]):
                r.c()
                if w_ not in wid: r.err(f"{rec['source_id']}: unknown work {w_}")

    r.c()
    if wit:
        for w in wit["witnesses"]:
            r.c()
            if w["work_id"] not in wid: r.err(f"{w['witness_id']}: unknown work {w['work_id']}")

    r.c()
    for row in (rr or {}).get("objects", []):
        if row["work_id"] not in wid: r.err(f"rights/{row['object_id']}: unknown work {row['work_id']}")

    if a.strict:
        try:
            import jsonschema  # noqa: PLC0415
            # The schemas describe single records; the files are wrappers, so items are checked.
            pairs = [("schemas/work.schema.json","works",W),
                     ("schemas/digital-resource.schema.json","resources",dres["resources"]),
                     ("schemas/publication.schema.json","publications",pubs["publications"]),
                     ("schemas/institution.schema.json","institutions",inst["institutions"])]
            for schema_path,key,items in pairs:
                r.c()
                schema=json.loads((REPO/schema_path).read_text(encoding="utf-8"))
                v=jsonschema.Draft202012Validator(schema)
                bad=0
                for item in items:
                    for e in v.iter_errors(item):
                        bad+=1
                        if bad<=3: r.err(f"schema/{key}/{item.get('work_id') or item.get('resource_id') or item.get('publication_id') or item.get('institution_id')}: {e.message}")
        except ImportError:
            r.warn("jsonschema missing; --strict skipped")

    r.c()
    if REPO/"reports/strategic-transformation-audit.md" not in list(REPO.glob("reports/*.md")):
        r.err("reports: audit missing")
    print(f"works {len(W)} · resources {len(dres['resources'])} · publications {len(pubs['publications'])} · institutions {len(inst['institutions'])} · DOIs {dois}")
    return r.done("validate_atlas")

if __name__=="__main__":
    sys.exit(main())
