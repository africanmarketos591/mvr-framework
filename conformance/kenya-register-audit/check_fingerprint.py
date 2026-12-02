"""Standalone fingerprint for the nine audited editions. Requires Python 3.9+."""
import hashlib
import json
from urllib.request import urlopen

BASE = "https://africanmarketos.com/registers/"
EXPECTED = "87160e2cdb784275330bf5ad56f321b25a70c416047fb7feffa6b890c692c2f4"
FIELDS = "no name trading_as date_licensed services schedule standing county county_as_printed".split()

def get(url):
    with urlopen(url, timeout=45) as response:
        return json.load(response)

def fingerprint():
    corpus = []
    for slug in ("kenya-digital-credit-providers", "kenya-payment-service-providers", "kenya-saccos"):
        index = get(BASE + slug + "/editions.json")
        for item in sorted(index["editions"], key=lambda e: e["edition"]):
            doc = get(item["permalink"])
            rows = sorted(doc["entries"], key=lambda r: (r.get("schedule") or "", r["no"]))
            corpus.append([doc["register_id"], doc["edition"], doc["source_sha256"],
                           [[row.get(f) for f in FIELDS] for row in rows]])
    encoded = json.dumps(corpus, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()

if __name__ == "__main__":
    actual = fingerprint()
    print(actual)
    raise SystemExit(0 if actual == EXPECTED else 1)
