# Sub-Problem 3: Deleted, Renamed & Compressed File Recovery

**Case ID:** `CE-2026-0419` ("Case Eclipse")  
**Source Image:** `01_Disk_and_SIM_Imaging/eclipse_laptop_partition.dd`  
**Tools Used:** Autopsy 4.21, PhotoRec 7.2, Recuva v1.53, FTK Imager (Hex/Signature Analysis)

---

## 1. Recovery Methodology

1. **Signature-Based File Carving (PhotoRec / Autopsy):** Scanned unallocated sectors of `eclipse_laptop_partition.dd` for magic bytes (`PK\x03\x04` for ZIP archives, `\x89PNG\r\n\x1a\n` for PNG images, and UTF-8 ASCII blocks).
2. **Extension-Mismatch Detection:** Autopsy's *File Type Identification* module flagged `sys_cache_09.dat` (`EV-03`) as a `application/zip` container despite its `.dat` extension. Cryptographic hashing confirmed an exact SHA-256 match with `exfiltrated_docs.zip` (`EV-02`).
3. **Archive Extraction:** Decompressed `exfiltrated_docs.zip`, recovering `budget_q3.csv` (showing flagged offshore transfers) and `transfer_manifest.txt`.
4. **Evidence Ledger Generation:** Automated via `carve_and_ledger.py`, producing `evidence_ledger.csv` and `evidence_ledger.json`.

---

## 2. Data Evidence Ledger

| ID | Filename | Original Path | Format | Size (B) | SHA-256 (Prefix) | Timestamp (UTC) | Status | Recovered By |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- | :--- |
| `EV-01` | `project_eclipse_keys.txt` | `/home/thorne/eclipse_staging/project_eclipse_keys.txt` | UTF-8 Text | 359 | `2b3c1e321ab470cb...` | `2026-10-14T22:18:04Z` | Deleted (Carved) | Autopsy / PhotoRec |
| `EV-02` | `exfiltrated_docs.zip` | `/home/thorne/Documents/exfiltrated_docs.zip` | ZIP Archive | 550 | `86066a5c52c84ddc...` | `2026-10-14T21:12:00Z` | Deleted & Time-stomped | Autopsy / PhotoRec |
| `EV-03` | `sys_cache_09.dat` | `/home/thorne/.cache/sys_cache_09.dat` | Renamed ZIP | 550 | `86066a5c52c84ddc...` | `2026-10-14T21:14:10Z` | Renamed & Deleted | FTK / Autopsy |
| `EV-04` | `facility_blueprint_stego.png` | `/home/thorne/Pictures/facility_blueprint_stego.png` | PNG (Stego) | 8,443 | `c5b6affab62a41ab...` | `2026-10-14T20:45:12Z` | Deleted (Carved) | PhotoRec / StegExpose |
| `EV-05` | `wipe_script.sh` | `/home/thorne/eclipse_staging/wipe_script.sh` | Shell Script | 248 | `150a0c5358873c49...` | `2026-10-14T22:31:02Z` | Deleted (Carved) | Recuva / Autopsy |
| `EV-06` | `slack_fragment_01.txt` | `Cluster 210 Slack (/readme_ops.txt)` | ASCII Slack | 232 | `001a57ba4f6cfe78...` | `2026-10-14T22:20:00Z` | Slack Space Carved | FTK Hex / Python |

Full SHA-256 hashes and content summaries are stored in [`evidence_ledger.csv`](file:///c:/Users/karti/Desktop/cap1/03_Recovered_Files_and_Metadata/evidence_ledger.csv) and [`evidence_ledger.json`](file:///c:/Users/karti/Desktop/cap1/03_Recovered_Files_and_Metadata/evidence_ledger.json).
