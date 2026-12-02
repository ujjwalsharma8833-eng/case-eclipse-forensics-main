# Case Eclipse (`CE-2026-0419`): Digital Evidence Recovery from a Tampered Laptop and Damaged SIM Card

**Assignment 4 — Unit 4: Forensic Tools and Processing of Electronic Evidence**

---

## Executive Findings Summary

A simulated forensic investigation was conducted on **Exhibit A** (a tampered Dell Latitude 5430 NVMe partition) and **Exhibit B** (a physically damaged Nano-SIM with a scratched `C3/CLK` contact pad):

1. **Bit-Stream Integrity Verified:** Pre- and post-imaging SHA-256 hashes matched 100% for both `eclipse_laptop_partition.dd` (`4d79747b8d624036...`) and `eclipse_sim_dump.bin` (`04cd91c29a717dea...`).
2. **Slack Space Evidence:** Cluster `210` slack space (`0x0001A280`) yielded `slack_fragment_01.txt`, revealing a partial SMS draft ordering a Pier 4 warehouse meetup and SIM destruction.
3. **SIM Card Recovery:** 8 entries were recovered across `EF_ADN`, `EF_SMS`, and `EF_LND`, including deleted contact `Drop_Box_09` (`+44-7700-900412`) and deleted SMS `SIM-06` (*"Wipe laptop now. Destroy SIM after 23:45."*).
4. **Deleted, Renamed & Compressed Files:** 6 artifacts were carved and cataloged in `evidence_ledger.csv`, including `exfiltrated_docs.zip` (containing `budget_q3.csv` with \$135,500 in flagged transfers) and its renamed masquerade `sys_cache_09.dat` (exact SHA-256 match).
5. **Anti-Forensics Defeated:** LSB steganography in `facility_blueprint_stego.png` (`ECLIPSE_DROP: 28.6139N, 77.2090E | 23:45 IST | AUTH:DELTA-9`), NTFS `$STANDARD_INFORMATION` time-stomping, and extension masquerading were detected and reversed.

---

## Repository Structure

```text
├── 01_Disk_and_SIM_Imaging/          # Simulated raw disk & SIM dumps, SHA-256 manifest, slack space log
├── 02_SIM_and_Mobile_Evidence/       # Recovered SIM contacts/SMS/logs (JSON/CSV) & SIM forensics analysis
├── 03_Recovered_Files_and_Metadata/  # Carved files, ZIP contents, & automated evidence ledger (CSV/JSON)
├── 04_Tool_Evaluation_and_AntiForensics/ # FTK/Autopsy/MOBILedit evaluation & anti-forensics Python suite
├── 05_Final_Case_Report/             # Final Expert Report (PDF, DOCX, and Markdown)
├── 06_Screenshots/                   # Tool UI & CLI verification screenshots (PNG)
├── .github/workflows/ci.yml          # GitHub Action: folder check, hash/carving verification, markdown lint
├── .markdownlint.json                # Markdownlint configuration
└── README.md                         # Project documentation & setup instructions
```

---

## Setup & Reproduction Instructions

### Prerequisites

- Python 3.10+
- `Pillow` (`pip install pillow`)

### Run Automated Forensic Verification

```bash
# 1. Verify SHA-256 integrity of disk & SIM images and inspect Cluster 210 slack space
python 01_Disk_and_SIM_Imaging/verify_integrity.py

# 2. Extract and parse all 8 SIM card entries from the binary dump
python 02_SIM_and_Mobile_Evidence/extract_sim_evidence.py

# 3. Verify carved file offsets against the raw disk image and regenerate the evidence ledger
python 03_Recovered_Files_and_Metadata/carve_and_ledger.py

# 4. Run anti-forensics countermeasures (LSB steganalysis, magic-byte & timestomp checks)
python 04_Tool_Evaluation_and_AntiForensics/detect_antiforensics.py
```

---

## Authorship Declaration

I hereby declare that this forensic investigation project (*Case Eclipse — Assignment 4, Unit 4*) is my original academic work. All simulated disk images, SIM dumps, evidence ledgers, Python verification scripts, and the final forensic report were authored and verified specifically for this submission, with no fabricated external case claims.
