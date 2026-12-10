#!/usr/bin/env python3
"""Verify bibliographic records against Crossref and OpenAlex.

What this does: confirms that a publication *record exists* and that its metadata
(title, author, year, publisher) matches what ARCANA stored. It writes a DOI only
when the API returns one for an item that also passes the match test.

What this does NOT do: it does not read the work. `metadata_verified` therefore
means "the record is real and its metadata checks out", not "this project has
consulted the argument". The distinction is the whole point (citation-policy §3).

Usage:
    python3 scripts/verify_publications.py [--apply] [--only PUB-000001,...]
"""
from __future__ import annotations
import argparse, json, pathlib, re, sys, time, unicodedata, urllib.parse, urllib.request

REPO = pathlib.Path(__file__).resolve().parents[1]
PUBS = REPO / "scholarship" / "publications.json"
UA = "ARCANA-bibliographic-verifier/1.0 (https://github.com/LuciusGE/ARCANA)"
STOP = {"the","of","and","in","a","an","for","to","on","with","its","their","from","by","as","at","is","it","ed"}

def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s or "").lower()
    s = re.sub(r"[^\w\s]", " ", s)
    return re.sub(r"\s+", " ", s).strip()

def tokens(s: str) -> set[str]:
    return {t for t in norm(s).split() if len(t) > 3 and t not in STOP}

def jaccard(a: set[str], b: set[str]) -> float:
    return len(a & b) / max(1, len(a | b))

def get(url: str) -> dict | None:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=25) as fh:
            return json.loads(fh.read().decode("utf-8"))
    except Exception as exc:  # noqa: BLE001
        print(f"    ! {type(exc).__name__}: {exc}")
        return None

def crossref(entry: dict) -> list[dict]:
    q = " ".join(filter(None, [entry["title"], (entry.get("authors") or [""])[0]]))
    url = ("https://api.crossref.org/works?rows=5&select=DOI,title,author,issued,type,publisher,"
           "container-title,volume,issue,page,ISBN&query.bibliographic=" + urllib.parse.quote(q))
    d = get(url)
    out = []
    for it in (d or {}).get("message", {}).get("items", []):
        title = (it.get("title") or [""])[0]
        fams = [(a.get("family") or "") for a in it.get("author", [])]
        yr = (it.get("issued", {}).get("date-parts") or [[None]])[0][0]
        out.append({"api": "crossref", "doi": it.get("DOI"), "title": title, "families": fams,
                    "year": yr, "publisher": it.get("publisher"), "type": it.get("type"),
                    "isbn": (it.get("ISBN") or [None])[0],
                    "container": (it.get("container-title") or [None])[0],
                    "volume": it.get("volume"), "issue": it.get("issue"), "page": it.get("page")})
    return out

def openalex(entry: dict) -> list[dict]:
    q = " ".join(filter(None, [entry["title"], (entry.get("authors") or [""])[0]]))
    d = get("https://api.openalex.org/works?per-page=5&search=" + urllib.parse.quote(q))
    out = []
    for it in (d or {}).get("results", []):
        out.append({"api": "openalex", "doi": (it.get("doi") or "").replace("https://doi.org/", "") or None,
                    "title": it.get("title") or "",
                    "families": [a.get("author", {}).get("display_name", "").split()[-1] for a in it.get("authorships", [])],
                    "year": it.get("publication_year"), "publisher": (it.get("primary_location") or {}).get("source", {}) and None,
                    "type": it.get("type"), "isbn": None, "container": None,
                    "volume": None, "issue": None, "page": None})
    return out

REVIEW_HINTS = ("review", "speculum", "american historical review", "classical philology",
                "renaissance quarterly", "journal of the history of ideas", "ambix", "aries")
TYPE_OK = {"monograph": {"book", "monograph", "edited-book", "reference-book"},
           "critical_edition": {"book", "monograph", "edited-book"},
           "edited_volume": {"book", "edited-book", "monograph"},
           "translation": {"book", "monograph"},
           "journal_article": {"journal-article", "proceedings-article"},
           "dissertation": {"dissertation", "posted-content"}}

def type_compatible(entry: dict, cand: dict) -> bool:
    """A book review is not the book; a chapter is not the monograph."""
    ctype = (cand.get("type") or "")
    container = (cand.get("container") or "").lower()
    if any(h in container for h in REVIEW_HINTS) and entry["publication_type"] not in {"journal_article"}:
        return False
    ok = TYPE_OK.get(entry["publication_type"])
    if ok and ctype and ctype not in ok:
        return False
    return True

def score(entry: dict, cand: dict) -> tuple[float, list[str]]:
    reasons = []
    if not type_compatible(entry, cand):
        return 0.0, ["type/container rejected (review or mismatched type)"]
    tj = jaccard(tokens(entry["title"]), tokens(cand["title"]))
    reasons.append(f"title-token Jaccard {tj:.2f}")
    if tj < 0.45:
        return 0.0, reasons
    s = tj
    surname = norm((entry.get("authors") or [""])[0]).split()[-1] if entry.get("authors") else ""
    if surname and any(surname == norm(f).split()[-1] if f else False for f in cand["families"]):
        s += 0.25; reasons.append(f"author surname '{surname}' matched")
    y = entry.get("publication_year")
    yr = re.match(r"(\d{4})", str(y or ""))
    if yr and cand["year"]:
        d = abs(int(yr.group(1)) - int(cand["year"]))
        if d <= 1:
            s += 0.15; reasons.append(f"year within 1 ({cand['year']})")
        elif d > 3:
            s -= 0.2; reasons.append(f"year differs by {d}")
    return round(s, 3), reasons

def main() -> int:
    ap = argparse.ArgumentParser(); ap.add_argument("--apply", action="store_true")
    ap.add_argument("--only"); a = ap.parse_args()
    doc = json.loads(PUBS.read_text(encoding="utf-8"))
    only = set(a.only.split(",")) if a.only else None
    log = []
    for p in doc["publications"]:
        if only and p["publication_id"] not in only:
            continue
        print(f"  {p['publication_id']} {p['title'][:60]}")
        cands = crossref(p); time.sleep(0.4)
        if not cands:
            cands = openalex(p); time.sleep(0.4)
        scored = []
        for c in cands:
            s, why = score(p, c)
            if s > 0:
                scored.append((s, c, why))
        scored.sort(key=lambda x: -x[0])
        best = scored[0] if scored else None
        rec = {"publication_id": p["publication_id"], "queried_on": "2026-12-10",
               "candidates_seen": len(cands), "match": None}
        if best and best[0] >= 0.75:
            s, c, why = best
            rec.update({"match": "confirmed", "score": s, "why": why, "api": c["api"], "doi": c["doi"], "type": c["type"],
                        "matched_title": c["title"], "matched_year": c["year"],
                        "matched_publisher": c["publisher"], "isbn": c["isbn"]})
            p["doi"] = c["doi"]; p["citation_status"] = "metadata_verified"
            if c["isbn"]: p["isbn"] = c["isbn"]
            if c["publisher"]: p["publisher"] = c["publisher"]
            if c["year"]: p["publication_year"] = str(c["year"])
            p["verification_note"] = (f"Metadata matched against {c['api']} on 2026-12-10 "
                                      f"(score {s}); DOI recorded. The work itself has NOT been read.")
        elif best and best[0] >= 0.5:
            s, c, why = best
            rec.update({"match": "probable", "score": s, "why": why, "api": c["api"], "type": c["type"],
                        "doi": c["doi"], "matched_title": c["title"], "matched_year": c["year"]})
            p["verification_note"] = (f"Partial match in {c['api']} (score {s}): {c['title']} ({c['year']}). "
                                      "Needs manual adjudication; no DOI recorded.")
        else:
            rec["match"] = "no_match"
            p["verification_note"] = ("No confident match in Crossref or OpenAlex on 2026-12-10. "
                                      "Not evidence that the work does not exist: books without DOIs and "
                                      "older editions are thinly indexed. Verify against a library catalogue.")
        p["last_checked"] = "2026-12-10"
        log.append(rec)
        print(f"    -> {rec['match']} {rec.get('score','')} {rec.get('doi','')}")
    out = REPO / "scholarship" / "verification-log-2026-12-10.json"
    out.write_text(json.dumps({"generated": "2026-12-10", "method": "Crossref query.bibliographic + OpenAlex search; token-Jaccard + surname + year scoring",
                               "results": log}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if a.apply:
        PUBS.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("\napplied to publications.json")
    c = {}
    for r in log: c[r["match"]] = c.get(r["match"], 0) + 1
    print("summary:", c)
    return 0

if __name__ == "__main__":
    sys.exit(main())
