"""SIM Card Evidence Extractor for Case Eclipse (CE-2026-0419)."""

import csv
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
SIM_DUMP = BASE.parent / "01_Disk_and_SIM_Imaging" / "eclipse_sim_dump.bin"


def extract_sim() -> None:
    raw = SIM_DUMP.read_bytes()
    header_raw = raw[:0x0400].split(b"\x00", 1)[0].decode("utf-8", errors="replace")
    payload_raw = raw[0x0400:].split(b"\xFF\xFF", 1)[0].decode("utf-8", errors="replace").strip()
    records = json.loads(payload_raw)

    out_json = BASE / "recovered_sim_data.json"
    out_csv = BASE / "recovered_sim_data.csv"

    output = {
        "case_id": "CE-2026-0419",
        "exhibit": "Exhibit B - Damaged Nano-SIM",
        "header_metadata": header_raw,
        "total_recovered_entries": len(records),
        "records": records,
    }
    out_json.write_text(json.dumps(output, indent=2), encoding="utf-8")

    fieldnames = ["id", "type", "slot", "status", "timestamp", "party", "number", "content"]
    with open(out_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for r in records:
            writer.writerow({k: r.get(k, "") for k in fieldnames})

    print(f"Header  : {header_raw}")
    print(f"Entries : {len(records)} recovered -> saved to CSV and JSON.")


if __name__ == "__main__":
    extract_sim()
