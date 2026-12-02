"""File Carving & Evidence Metadata Ledger Generator for Case Eclipse (CE-2026-0419)."""

import csv
import hashlib
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
DISK_IMG = BASE.parent / "01_Disk_and_SIM_Imaging" / "eclipse_laptop_partition.dd"
REC_DIR = BASE / "recovered_files"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()


EVIDENCE_CATALOG = [
    {
        "evidence_id": "EV-01",
        "filename": "project_eclipse_keys.txt",
        "original_path": "/home/thorne/eclipse_staging/project_eclipse_keys.txt",
        "offset_hex": "0x00030000",
        "format": "UTF-8 Plain Text",
        "timestamp_utc": "2026-10-14T22:18:04Z",
        "status": "Deleted (Carved from Unallocated)",
        "recovered_by": "Autopsy 4.21 / PhotoRec",
        "possible_content": "PGP fingerprint, vault token part 1, SFTP dropzone IP",
    },
    {
        "evidence_id": "EV-02",
        "filename": "exfiltrated_docs.zip",
        "original_path": "/home/thorne/Documents/exfiltrated_docs.zip",
        "offset_hex": "0x00040000",
        "format": "ZIP Archive (PK\\x03\\x04)",
        "timestamp_utc": "2026-10-14T21:12:00Z (SI Time-stomped to 2023-01-15)",
        "status": "Deleted & Time-stomped (Recovered)",
        "recovered_by": "Autopsy 4.21 / PhotoRec",
        "possible_content": "Contains budget_q3.csv and transfer_manifest.txt",
    },
    {
        "evidence_id": "EV-03",
        "filename": "sys_cache_09.dat",
        "original_path": "/home/thorne/.cache/sys_cache_09.dat",
        "offset_hex": "0x00090000",
        "format": "Renamed ZIP Archive (.dat -> .zip)",
        "timestamp_utc": "2026-10-14T21:14:10Z",
        "status": "Renamed & Deleted (Hash-matched to EV-02)",
        "recovered_by": "FTK Imager / Autopsy File Type ID",
        "possible_content": "Identical SHA-256 to exfiltrated_docs.zip (masqueraded extension)",
    },
    {
        "evidence_id": "EV-04",
        "filename": "facility_blueprint_stego.png",
        "original_path": "/home/thorne/Pictures/facility_blueprint_stego.png",
        "offset_hex": "0x00050000",
        "format": "PNG Image (8-bit RGB, Steganography)",
        "timestamp_utc": "2026-10-14T20:45:12Z",
        "status": "Deleted (Carved via PNG Header/IEND)",
        "recovered_by": "PhotoRec 7.2 / StegExpose",
        "possible_content": "Server vault blueprint + LSB hidden drop coordinates",
    },
    {
        "evidence_id": "EV-05",
        "filename": "wipe_script.sh",
        "original_path": "/home/thorne/eclipse_staging/wipe_script.sh",
        "offset_hex": "0x00080000",
        "format": "POSIX Shell Script",
        "timestamp_utc": "2026-10-14T22:31:02Z",
        "status": "Deleted (Carved from Unallocated)",
        "recovered_by": "Recuva / Autopsy Keyword Search",
        "possible_content": "Anti-forensic shred, touch time-stomp, and history wipe commands",
    },
    {
        "evidence_id": "EV-06",
        "filename": "slack_fragment_01.txt",
        "original_path": "Cluster 210 Slack (Host: /readme_ops.txt)",
        "offset_hex": "0x0001A280",
        "format": "Raw ASCII Slack Fragment",
        "timestamp_utc": "2026-10-14T22:20:00Z (Inferred)",
        "status": "Carved from File Slack Space",
        "recovered_by": "FTK Imager Hex / verify_integrity.py",
        "possible_content": "Partial SMS draft ordering Pier 4 meetup and SIM destruction",
    },
]


def build_ledger() -> None:
    disk_bytes = DISK_IMG.read_bytes()
    ledger = []
    for item in EVIDENCE_CATALOG:
        fpath = REC_DIR / item["filename"]
        fbytes = fpath.read_bytes()
        offset = int(item["offset_hex"], 16)
        carve_verified = disk_bytes[offset:offset + len(fbytes)] == fbytes
        entry = {
            **item,
            "size_bytes": len(fbytes),
            "sha256_hash": sha256_file(fpath),
            "disk_offset_verified": carve_verified,
        }
        ledger.append(entry)
        print(f"[{entry['evidence_id']}] {entry['filename']} | {entry['size_bytes']} B | "
              f"SHA256={entry['sha256_hash'][:16]}... | DiskMatch={carve_verified}")

    (BASE / "evidence_ledger.json").write_text(json.dumps(ledger, indent=2), encoding="utf-8")

    fieldnames = [
        "evidence_id", "filename", "original_path", "offset_hex", "format",
        "size_bytes", "sha256_hash", "timestamp_utc", "status", "recovered_by",
        "disk_offset_verified", "possible_content",
    ]
    with open(BASE / "evidence_ledger.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(ledger)

    print("Saved evidence_ledger.csv and evidence_ledger.json.")


if __name__ == "__main__":
    build_ledger()
