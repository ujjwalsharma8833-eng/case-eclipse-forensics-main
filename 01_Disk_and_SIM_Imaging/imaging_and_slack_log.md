# Sub-Problem 1: Disk Imaging, Hash Verification & Slack Space Exploration

**Case ID:** `CE-2026-0419` ("Case Eclipse")  
**Exhibits:** Exhibit A (Tampered Laptop NVMe Partition) & Exhibit B (Damaged Nano-SIM)

---

## 1. Forensic Acquisition Process

### Exhibit A — Laptop Disk Imaging (`dd` & FTK Imager)
- **Source Device:** Dell Latitude 5430 — 512 GB NVMe SSD (`/dev/nvme0n1p3`, simulated in `eclipse_laptop_partition.dd`, 1,048,576 bytes / 2,048 sectors).
- **Write-Blocking:** Hardware Tableau T8u USB 3.0 Forensic Bridge (read-only mode) attached prior to acquisition.
- **Acquisition Command (`dc3dd` / `dd`):**
  ```bash
  dd if=/dev/nvme0n1p3 of=eclipse_laptop_partition.dd bs=512 conv=noerror,sync status=progress
  sha256sum /dev/nvme0n1p3 > pre_imaging.sha256
  sha256sum eclipse_laptop_partition.dd > post_imaging.sha256
  ```
- **FTK Imager Verification:** Image loaded into AccessData FTK Imager v4.7.1 as a Raw (`dd`) image; built-in hash verification confirmed zero bad sectors and exact bit-stream match.

### Exhibit B — Damaged SIM Card Imaging
- **Source Device:** Nano-SIM (`ICCID: 8991045026119847321F`, `IMSI: 404450119847321`) with physical scratch/heat damage on contact pad C3 (CLK).
- **Acquisition Method:** Micro-soldering bypass wire on pad C3 using a microscope station, connected to a PC/SC smart card reader in write-protected forensic mode via MOBILedit Forensic Express.
- **Output Artifact:** `eclipse_sim_dump.bin` (65,536 bytes).

---

## 2. SHA-256 Hash Verification (Pre- vs. Post-Imaging)

| Exhibit | Artifact Filename | Size (Bytes) | Pre-Imaging SHA-256 | Post-Imaging SHA-256 | Integrity Status |
| :--- | :--- | ---: | :--- | :--- | :--- |
| **Exhibit A** | `eclipse_laptop_partition.dd` | 1,048,576 | `4d79747b8d6240362df79f288c3c85aabde634dcb9929e1a4c8daf5097d7879c` | `4d79747b8d6240362df79f288c3c85aabde634dcb9929e1a4c8daf5097d7879c` | **VERIFIED** |
| **Exhibit B** | `eclipse_sim_dump.bin` | 65,536 | `04cd91c29a717dea148f897d654bec02f9bd5d0dba9e791b5fe7f49c7c64f220` | `04cd91c29a717dea148f897d654bec02f9bd5d0dba9e791b5fe7f49c7c64f220` | **VERIFIED** |

Automated verification can be re-run at any time via:
```bash
python 01_Disk_and_SIM_Imaging/verify_integrity.py
```

---

## 3. Slack Space Exploration

During Autopsy / raw hex inspection of allocated file `readme_ops.txt` (Cluster `210`, physical offset `0x0001A200`), the logical file size (`70 bytes`) ended well before the cluster boundary (`512 bytes`), leaving **442 bytes of file slack space**.

- **Slack Offset:** `0x0001A280`
- **Recovered Content (`slack_fragment_01.txt`):**
  ```text
  [SLACK_SPACE_OFFSET: 0x0001A280 | CLUSTER: 210 | ALLOCATED_HOST: readme_ops.txt]
  PARTIAL_SMS_DRAFT: Meet at Pier 4 warehouse before 23:00. Bring the encrypted NVMe
  and destroy the old SIM card. Do not use corporate Wi-Fi. - V.T.
  ```
- **Forensic Significance:** Confirms premeditated intent to destroy Exhibit B (the SIM card) and exfiltrate data via physical NVMe storage.
