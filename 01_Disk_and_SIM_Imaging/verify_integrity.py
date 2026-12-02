"""Forensic Integrity & Slack Space Explorer for Case Eclipse (CE-2026-0419)."""

import hashlib
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
MANIFEST = BASE / "hash_manifest.sha256"
DISK_IMG = BASE / "eclipse_laptop_partition.dd"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_hashes() -> bool:
    print("=== [1] SHA-256 INTEGRITY VERIFICATION ===")
    all_ok = True
    for line in MANIFEST.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        expected_hash, filename = line.split(None, 1)
        target = BASE / filename.strip()
        if not target.exists():
            print(f"[FAIL] Missing evidence file: {filename}")
            all_ok = False
            continue
        actual_hash = sha256_file(target)
        match = actual_hash == expected_hash
        status = "MATCH (VERIFIED)" if match else "MISMATCH (TAMPERED)"
        print(f"File     : {filename}")
        print(f"Expected : {expected_hash}")
        print(f"Actual   : {actual_hash}")
        print(f"Status   : {status}\n")
        if not match:
            all_ok = False
    return all_ok


def explore_slack_space() -> None:
    print("=== [2] SLACK SPACE EXPLORATION (Cluster 210 / Offset 0x0001A200) ===")
    data = DISK_IMG.read_bytes()
    host_slice = data[0x0001A200:0x0001A280]
    slack_slice = data[0x0001A280:0x0001A400]
    host_text = host_slice.split(b"\x00", 1)[0].decode("utf-8", errors="replace")
    slack_text = slack_slice.split(b"\x00", 1)[0].decode("utf-8", errors="replace")
    print(f"Allocated Host File : {host_text.strip()}")
    print("Recovered Slack Data:")
    print(slack_text.strip())


if __name__ == "__main__":
    ok = verify_hashes()
    explore_slack_space()
    sys.exit(0 if ok else 1)
