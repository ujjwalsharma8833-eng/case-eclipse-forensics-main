# Sub-Problem 4A: Forensic Tool Evaluation & Configurations

**Case ID:** `CE-2026-0419` ("Case Eclipse")  
**Evaluated Tools:** AccessData FTK (Forensic Toolkit) v7.6, Autopsy v4.21 (The Sleuth Kit), MOBILedit Forensic Express v9.2

---

## 1. Comparative Evaluation Matrix

| Criterion | AccessData FTK (v7.6) | Autopsy (v4.21 / TSK) | MOBILedit Forensic Express (v9.2) |
| :--- | :--- | :--- | :--- |
| **Primary Domain** | Enterprise Disk, Memory & Email Forensics | Open-Source Disk & File System Forensics | Mobile, UICC/SIM & Cloud Forensics |
| **Accuracy & Carving** | Very High; indexed dtSearch engine finds keywords across unallocated & slack space rapidly. | High; relies on The Sleuth Kit (TSK) + PhotoRec carver; occasional false positives on raw carved fragments. | High for SIM `EF_ADN`/`EF_SMS`/`EF_LND` & Android/iOS logical/physical dumps; limited on desktop filesystems. |
| **GUI & Usability** | Tabbed, database-driven enterprise UI; steep learning curve for first-time analysts. | Clean, modular tree-view UI with timeline & keyword tabs; beginner-friendly. | Wizard-driven extraction workflow; clear contact/SMS/call-log correlation views. |
| **Audit Logging** | Comprehensive tamper-evident case logs, examiner action trails, and automated hash reports. | Ingest module logs, `autopsy.log`, and SQLite case database (`autopsy.db`). | Detailed extraction logs, ATR/ICCID/IMSI hardware read logs, and PDF/HTML report export. |
| **Format Support** | `RAW/dd`, `E01`, `AFF`, `VMDK`, `VHD`, `AD1`, NTFS, ext4, APFS, HFS+, PST/OST. | `RAW/dd`, `E01`, `AFF`, `VMDK`, `VHD`, NTFS, FAT32, exFAT, ext2/3/4, HFS+, APFS. | PC/SC SIM, `.bin` UICC dumps, ADB/iTunes backups, Cellebrite `.ufdr` import. |
| **Legal Acceptability** | **Court-proven** (Daubert/Frye compliant); widely accepted by law enforcement & courts globally. | **Court-accepted**; open-source transparency allows independent verification of TSK algorithms. | **Court-accepted** in mobile forensics when paired with write-blocking and hash verification. |

---

## 2. Tool Configurations & CLI Logs

### Autopsy / The Sleuth Kit (TSK) Configuration
- **Ingest Modules Enabled:**
  - `Recent Activity`, `Hash Lookup (NSRL)`, `File Type Identification`, `Extension Mismatch Detector`, `PhotoRec Carver`, `Keyword Search (Index: "ECLIPSE", "Pier 4", "Thorne")`.
- **TSK CLI Verification Log (`fls` & `icat`):**
  ```text
  $ fls -r -p -o 0 eclipse_laptop_partition.dd
  r/r 210-128-1:  readme_ops.txt
  d/d * 0:        $Unalloc (Carved: project_eclipse_keys.txt, exfiltrated_docs.zip, wipe_script.sh)

  $ sha256sum 01_Disk_and_SIM_Imaging/eclipse_laptop_partition.dd
  4d79747b8d6240362df79f288c3c85aabde634dcb9929e1a4c8daf5097d7879c  eclipse_laptop_partition.dd
  ```

### FTK Imager Configuration
- **Verification Mode:** `Verify images after they are created` = **Enabled** (`SHA-256` & `MD5` dual-hashing).
- **Evidence Tree:** Raw (`dd`) image mounted read-only; Hex Value Interpreter used at offset `0x0001A280` to inspect Cluster 210 slack space.

### MOBILedit Forensic Express Configuration
- **Reader Interface:** PC/SC Smart Card Reader (Read-Only Forensic Mode, PIN retry protection active).
- **Extraction Profile:** Full SIM Elementary File (`EF_ICCID`, `EF_IMSI`, `EF_ADN`, `EF_SMS`, `EF_LND`) including deleted slot recovery (`0x00` status records).
