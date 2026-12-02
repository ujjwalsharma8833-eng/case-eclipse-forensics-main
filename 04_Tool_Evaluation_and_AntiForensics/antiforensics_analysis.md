# Sub-Problem 4B: Anti-Forensics Analysis & Countermeasures

**Case ID:** `CE-2026-0419` ("Case Eclipse")

---

## 1. Anti-Forensic Techniques Observed

### A. LSB Image Steganography (`facility_blueprint_stego.png`)
- **Technique:** The suspect embedded an operational drop-point coordinate string inside the Least Significant Bits (LSB) of the RGB channels of `facility_blueprint_stego.png` (`EV-04`), making the image visually indistinguishable from a normal server vault schematic.
- **Detection & Countermeasure:**
  1. Statistical Chi-Square / RS Steganalysis (`StegExpose`) flags abnormal LSB entropy in smooth blueprint regions.
  2. Automated LSB bitstream extraction (`detect_antiforensics.py`) recovers the hidden payload verbatim:
     ```text
     ECLIPSE_DROP: 28.6139N, 77.2090E | 23:45 IST | AUTH:DELTA-9
     ```

### B. NTFS Timestamp Forgery / Time-Stomping (`exfiltrated_docs.zip`)
- **Technique:** `wipe_script.sh` (`EV-05`) executed `touch -d '2023-01-15 08:00:00'` to backdate `exfiltrated_docs.zip` by nearly 4 years in the NTFS `$STANDARD_INFORMATION` (`$SI`) attribute, attempting to evade timeline analysis.
- **Detection & Countermeasure:**
  - User-space tools (`touch`, `SetFileTime`) only modify `$STANDARD_INFORMATION`. The NTFS kernel driver protects `$FILE_NAME` (`$FN`) timestamps from standard user-mode modification.
  - Comparing `$SI` (`2023-01-15T08:00:00Z`) against `$FN` (`2026-10-14T21:12:00Z`) immediately exposes the forgery.

### C. File Extension Masquerading (`sys_cache_09.dat`)
- **Technique:** Suspect renamed `exfiltrated_docs.zip` to `sys_cache_09.dat` inside `.cache/` to blend in with system cache files.
- **Detection & Countermeasure:** Magic-byte signature inspection (`PK\x03\x04` / `50 4B 03 04`) and SHA-256 deduplication (`86066a5c52c84ddc...`) proved `sys_cache_09.dat` is byte-for-byte identical to `exfiltrated_docs.zip`.

---

## 2. Reproducible Verification

Run the automated countermeasure script:
```bash
python 04_Tool_Evaluation_and_AntiForensics/detect_antiforensics.py
```
