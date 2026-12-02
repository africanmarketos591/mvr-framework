"""Compare production snapshots and original PDF bytes with the independent audit."""
import argparse
import csv
import hashlib
import json
import sys
from collections import defaultdict
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent / "2026-11-30"
BASE = "https://africanmarketos.com/registers/"
REGISTERS = {
    "dcp": ("ke-cbk-dcp", "kenya-digital-credit-providers"),
    "psp": ("ke-cbk-psp", "kenya-payment-service-providers"),
    "sacco": ("ke-sasra-sacco", "kenya-saccos"),
}
FIELDS = ("no", "name", "trading_as", "date_licensed", "services",
          "schedule", "standing", "county", "county_as_printed")

def read_csv(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))

def download(url):
    request = Request(url, headers={"User-Agent": "KenyaRegisterAudit/1.0",
                                    "Accept-Encoding": "identity"})
    with urlopen(request, timeout=45) as response:
        return response.read()

def get_json(url, json_dir):
    if json_dir is None:
        return json.loads(download(url))
    return json.loads((json_dir / url.removeprefix(BASE)).read_text(encoding="utf-8"))

def baseline():
    by_edition = defaultdict(dict)
    for row in read_csv("row-comparison.csv"):
        normalized = row["amos_county"] or None
        as_printed = None
        if row["outcome"] == "missing_published_county":
            normalized = row["independent_printed_county_column"]
        elif row["outcome"] == "printed_location_without_normalized_county":
            as_printed = row["independent_printed_county_column"]
        register, date = row["register"], row["edition"]
        aliases = row["amos_trading_names"].split(" | ") if row["amos_trading_names"] else []
        services = row["amos_services"].split(" | ") if row["amos_services"] else None
        key = row["schedule"] or None, int(row["entry"])
        by_edition[register, date][key] = dict(zip(FIELDS, (
            key[1], row["amos_name"], aliases, row["amos_licence_date"] or None,
            services, key[0], row["amos_standing"] or None, normalized, as_printed)))
    return by_edition

def compare_rows(document, expected, label):
    issues = []
    seen = set()
    for row in document["entries"]:
        key = row.get("schedule"), row["no"]
        if key in seen:
            issues.append(f"{label} duplicate {key!r}")
        seen.add(key)
        if key not in expected:
            issues.append(f"{label} unexpected {key!r}")
            continue
        for field, reference in expected[key].items():
            value = row.get(field)
            if value != reference:
                issues.append(f"{label} {key!r} {field}: expected {reference!r}, received {value!r}")
    for key in expected.keys() - seen:
        issues.append(f"{label} missing {key!r}")
    if document["entry_count"] != len(expected) or len(document["entries"]) != len(expected):
        issues.append(f"{label} entry count differs from {len(expected)}")
    return issues

def check(json_dir, pdf_dir):
    by_edition = baseline()
    hashes = read_csv("pdf-hashes.csv")
    pins = {(x["register"], x["edition"]): x for x in hashes if x["source_role"] == "edition"}
    issues = []
    for short, (reg_id, slug) in REGISTERS.items():
        index = get_json(f"{BASE}{slug}/editions.json", json_dir)
        if index["register_id"] != reg_id:
            issues.append(f"{slug} wrong register index")
        known_dates = {date for register, date in by_edition if register == short}
        dates = [edition["edition"] for edition in index["editions"]]
        if set(dates) != known_dates or len(dates) != len(set(dates)):
            issues.append(f"{slug} edition inventory differs: "
                          f"new={sorted(set(dates)-known_dates)}, missing={sorted(known_dates-set(dates))}, "
                          f"duplicates={len(dates)-len(set(dates))}")
        for entry in index["editions"]:
            date = entry["edition"]
            if date not in known_dates:
                continue
            pin = pins[reg_id, date]
            for field, key in [("source_url","source_url"), ("source_sha256","independent_sha256"),
                               ("permalink","snapshot_url")]:
                if entry.get(field) != pin[key]:
                    issues.append(f"{slug} {date} index {field} differs")
            doc = get_json(pin["snapshot_url"], json_dir)
            for field, reference in [("register_id",reg_id), ("edition",date),
                                     ("source_sha256",pin["independent_sha256"]), ("source_url",pin["source_url"])]:
                if doc.get(field) != reference:
                    issues.append(f"{slug} {date} snapshot {field} differs")
            issues.extend(compare_rows(doc, by_edition[short, date], f"{slug} {date}"))
    for source in hashes:
        digest = source["independent_sha256"]
        blob = download(source["source_url"]) if pdf_dir is None else (pdf_dir / (digest+".pdf")).read_bytes()
        if len(blob) != int(source["bytes"]) or hashlib.sha256(blob).hexdigest() != digest:
            issues.append(f"PDF bytes differ: {source['source_url']}")
    if issues:
        for problem in issues:
            print(problem, file=sys.stderr)
        return 1
    print(f"PASS: {len(by_edition)} editions, {sum(map(len,by_edition.values()))} row appearances, "
          f"{len(hashes)} PDF hashes.")
    return 0

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json-dir", type=Path, help="Read saved JSON under <slug>/ instead of HTTP.")
    parser.add_argument("--pdf-dir", type=Path, help="Read saved original PDFs named <sha256>.pdf.")
    options = parser.parse_args()
    try:
        sys.exit(check(options.json_dir, options.pdf_dir))
    except (OSError, KeyError, ValueError, TypeError) as exc:
        sys.exit(f"Audit incomplete: {exc}")
