# SPDX-License-Identifier: MIT
import csv
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

def read(name):
    with Path(__file__).with_name(name).open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise ValueError(name)
    for row in rows:
        if None in row or None in row.values():
            raise ValueError("Malformed CSV row")
        date.fromisoformat(row["checked_on"])
        for key in ("source", "evidence"):
            if key in row:
                url = urlsplit(row[key])
                if url.scheme != "https" or not url.hostname:
                    raise ValueError(row[key])
    return rows

def check(today):
    seen = set()
    for r in read("offers.csv"):
        key, status = r["offer_id"], r["status"]
        if not key or key in seen or status not in {"Open", "Closed", "Not offered", "Unknown"}:
            raise ValueError(key)
        seen.add(key)
        kind, end = r["deadline_kind"], r["claim_by"]
        if kind not in {"published", "unannounced", "not_applicable", "unknown"}:
            raise ValueError(kind)
        if (kind == "published") != bool(end) or (kind == "not_applicable") != (status == "Not offered"):
            raise ValueError(key)
        if end and date.fromisoformat(end) < today and status == "Open":
            print("Review deadline:", key, end)
    campuses = read("campus.csv")
    keys = {(r["institution"], r["service"], r["affiliation"]) for r in campuses}
    if len(keys) != len(campuses):
        raise ValueError("Duplicate campus record")
    print(len(seen), "offers and", len(keys), "campus observations checked")

if __name__ == "__main__":
    check(date.today())

