"""AMOS release step for the independent Kenya register audit kit in ../kenya-register-audit.

Runs the kit's verify_release.py unchanged and classifies its result:

  pass                        every audited edition, row and PDF hash matches the independent baseline
  new_edition_pending_review  the only differences are editions the baseline does not hold (a regulator published a new
                              list); they need independent review before they join the baseline
  fail                        a row, an edition file, an index entry or a PDF hash differs from the baseline
  incomplete                  the run could not finish, for example because a regulator site timed out

Writes a JSON report and exits 0 for pass or new_edition_pending_review, 1 otherwise. Python 3.9 or later, standard
library only. Pass --pdf-dir to use saved regulator PDFs named <sha256>.pdf; the kit still checks their bytes and hashes.
"""
import argparse
import datetime
import json
import pathlib
import re
import subprocess
import sys

KIT = pathlib.Path(__file__).resolve().parent.parent / "kenya-register-audit"
KIT_ZIP_SHA256 = "04fbcc0e3f33cfd628746632d80ba376f0eba572e7866fe04943d2f097e8db59"
NEW_EDITION_ONLY = re.compile(r"^\S+ edition inventory differs: new=\[[^\]]+\], missing=\[\], duplicates=0$")


def classify(returncode, stdout, issues):
    if returncode == 0 and stdout.startswith("PASS:"):
        return "pass"
    if any(line.startswith("Audit incomplete") for line in issues):
        return "incomplete"
    if issues and all(NEW_EDITION_ONLY.match(line) for line in issues):
        return "new_edition_pending_review"
    return "fail"


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--pdf-dir", help="Saved regulator PDFs named <sha256>.pdf (hash-checked by the kit).")
    parser.add_argument("--json-dir", help="Saved register JSON under <slug>/ instead of HTTP (for offline replays).")
    parser.add_argument("--out", default="independent-audit-check.json", help="Report path.")
    options = parser.parse_args()
    command = [sys.executable, "-I", str(KIT / "verify_release.py")]
    if options.pdf_dir:
        command += ["--pdf-dir", options.pdf_dir]
    if options.json_dir:
        command += ["--json-dir", options.json_dir]
    started = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    try:
        run = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", timeout=1800)
        returncode, stdout, stderr = run.returncode, run.stdout.strip(), run.stderr
    except subprocess.TimeoutExpired:
        returncode, stdout, stderr = 1, "", "Audit incomplete: the verifier did not finish within 30 minutes"
    issues = [line.strip() for line in stderr.splitlines() if line.strip()]
    status = classify(returncode, stdout, issues)
    report = {
        "status": status,
        "checked_at": started,
        "kit": "conformance/kenya-register-audit (unmodified; ZIP SHA-256 " + KIT_ZIP_SHA256 + ")",
        "register_json": "saved copies" if options.json_dir else "live, https://africanmarketos.com/registers/",
        "regulator_pdfs": "saved copies named by SHA-256, bytes and hashes checked by the kit" if options.pdf_dir else "live downloads from the regulators' URLs",
        "verifier_exit_code": returncode,
        "verifier_output": stdout,
        "issues": issues[:200],
        "issues_truncated": len(issues) > 200,
        "boundary": "The baseline is the independent recomputation of 30 November 2026 (nine editions, 1,989 row appearances, 12 PDF hashes). A new edition joins it only after independent review; AMOS does not extend the independent baseline itself.",
    }
    pathlib.Path(options.out).write_text(json.dumps(report, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": status, "verifier_output": stdout, "issues": len(issues)}))
    return 0 if status in ("pass", "new_edition_pending_review") else 1


if __name__ == "__main__":
    sys.exit(main())
