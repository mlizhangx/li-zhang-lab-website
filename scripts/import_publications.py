"""Merge publication spreadsheets uploaded to imports/ into data/publications.json.

Reads every .csv / .xlsx / .xls file directly inside imports/, maps its columns,
skips rows that duplicate an existing paper (same DOI, PMID, or title), and moves
each processed file to imports/done/. The categories column takes one or more
categories separated by ";" (or "," / "|"). When a row duplicates an existing paper,
its categories are still added to that paper, so a re-import can tag old entries. Mode "replace" discards the current list first.

Usage: python scripts/import_publications.py [append|replace]
"""
import csv, json, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "publications.json"
IMPORTS = ROOT / "imports"
DONE = IMPORTS / "done"

ALIASES = {
    "title": ["title", "article title", "publication title"],
    "authors": ["authors", "author", "author list"],
    "journal": ["journal", "journal/book", "source", "publication", "venue"],
    "year": ["year", "publication year", "pub year", "date"],
    "categories": ["categories", "category", "research area", "research areas", "topic", "topics"],
    "pmid": ["pmid", "pubmed id"],
    "doi": ["doi"],
    "pdf": ["pdf", "pdf link"],
}


def norm(s):
    return re.sub(r"\s+", " ", str(s or "")).strip()


def key_of(header):
    h = norm(header).lower()
    for k, names in ALIASES.items():
        if h in names:
            return k
    return None


def read_rows(path):
    suffix = path.suffix.lower()
    if suffix == ".csv":
        with open(path, newline="", encoding="utf-8-sig") as f:
            return list(csv.reader(f))
    if suffix in (".xlsx", ".xls"):
        import openpyxl  # installed by the workflow
        wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
        ws = wb.worksheets[0]
        rows = [["" if c is None else c for c in row] for row in ws.iter_rows(values_only=True)]
        wb.close()
        return rows
    return []


def to_items(rows):
    if not rows:
        return []
    cols = [key_of(h) for h in rows[0]]
    if "title" not in cols:
        raise SystemExit("No 'title' column found. Use the headers in scripts/publications_template.csv.")
    out = []
    for row in rows[1:]:
        rec = {k: "" for k in ALIASES}
        for k, v in zip(cols, row):
            if k:
                rec[k] = norm(v)
        if not rec["title"] or rec["title"].startswith("["):
            continue
        m = re.search(r"(19|20)\d{2}", rec["year"])
        rec["year"] = int(m.group(0)) if m else ""
        rec["categories"] = split_cats(rec["categories"])
        rec["pmid"] = re.sub(r"\D", "", rec["pmid"])
        rec["doi"] = re.sub(r"^https?://(dx\.)?doi\.org/", "", rec["doi"], flags=re.I)
        out.append(rec)
    return out


def split_cats(value):
    out = []
    for c in re.split(r"[;,|\n]", str(value or "")):
        c = norm(c)
        if c and c.lower() not in (x.lower() for x in out):
            out.append(c)
    return out


def merge_cats(existing, new):
    cats = list(existing.get("categories") or [])
    added = [c for c in new if c.lower() not in (x.lower() for x in cats)]
    if added:
        existing["categories"] = cats + added
    return bool(added)


def ident(p):
    return {
        ("doi", str(p.get("doi", "")).lower()) if p.get("doi") else None,
        ("pmid", str(p.get("pmid", ""))) if p.get("pmid") else None,
        ("title", re.sub(r"\W+", "", str(p.get("title", "")).lower())),
    } - {None}


def main():
    mode = (sys.argv[1] if len(sys.argv) > 1 else "append").lower()
    files = sorted(p for p in IMPORTS.iterdir() if p.is_file() and p.suffix.lower() in (".csv", ".xlsx", ".xls"))
    if not files:
        print("No .csv or .xlsx files found in imports/.")
        return
    current = [] if mode == "replace" else json.loads(DATA.read_text(encoding="utf-8"))
    seen = set()
    for p in current:
        seen |= ident(p)
    added = tagged = 0
    for path in files:
        for rec in to_items(read_rows(path)):
            ids = ident(rec)
            if ids & seen:
                if rec["categories"]:
                    for p in current:
                        if ident(p) & ids and merge_cats(p, rec["categories"]):
                            tagged += 1
                            break
                continue
            current.append(rec)
            seen |= ids
            added += 1
        DONE.mkdir(exist_ok=True)
        shutil.move(str(path), DONE / path.name)
    current.sort(key=lambda p: (-(p["year"] if isinstance(p.get("year"), int) else 0), p.get("title", "")))
    DATA.write_text(json.dumps(current, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Added {added} publication(s) from {len(files)} file(s); "
          f"added categories to {tagged} existing publication(s); {len(current)} in total.")


if __name__ == "__main__":
    main()
