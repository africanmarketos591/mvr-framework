"""Reproduce the original 30 November source extraction for the nine reviewed editions."""
import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from verify_release import download, read_csv

ORIGINAL = Path(__file__).resolve().parent / "original"

def replay(pdf_dir):
    with tempfile.TemporaryDirectory() as temp:
        work = Path(temp)
        for name in ("compare.py", "records.json"):
            shutil.copyfile(ORIGINAL / name, work / name)
        for source in read_csv("pdf-hashes.csv"):
            if source["source_role"] != "edition":
                continue
            sha = source["independent_sha256"]
            if pdf_dir is None:
                data = download(source["source_url"])
            else:
                data = (pdf_dir / (sha + ".pdf")).read_bytes()
            if hashlib.sha256(data).hexdigest() != sha:
                raise ValueError(f"Original PDF hash differs: {source['source_url']}")
            key = source["register"].split("-")[-1] + source["edition"]
            path = work / (key + ".pdf")
            path.write_bytes(data)
            if key.startswith("dcp"):
                subprocess.run(["pdftotext", "-layout", str(path), str(path.with_suffix(".txt"))], check=True)
        subprocess.run([sys.executable, "compare.py"], cwd=work, check=True)
        reference = json.loads((ORIGINAL / "diff.json").read_text(encoding="utf-8"))
        observed = json.loads((work / "diff.json").read_text(encoding="utf-8"))
        if observed != reference:
            print("Extraction differs from the recorded November comparison; review before updating.",
                  file=sys.stderr)
            for edition in sorted(set(reference) | set(observed)):
                if observed.get(edition) != reference.get(edition):
                    print(edition, json.dumps(observed.get(edition), ensure_ascii=False), file=sys.stderr)
            return 1
        print("PASS: reproduced the original extraction and its recorded differences for nine PDFs.")
        return 0

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf-dir", type=Path, help="Use official PDFs saved as <sha256>.pdf.")
    args = parser.parse_args()
    try:
        sys.exit(replay(args.pdf_dir))
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        sys.exit(f"Replay incomplete: {exc}")
