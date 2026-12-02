# Forensic Expert Report — Case Eclipse (`CE-2026-0419`)

**Title:** Digital Evidence Recovery from a Tampered Laptop and Damaged SIM Card  
**Prepared By:** Digital Forensics Investigation Unit (Simulated Lab)  
**Date:** October 15, 2026  
**Classification:** Confidential — Legal & Academic Submission

---

## 1. Scene Overview & Acquisition Process

On October 14, 2026, two primary electronic exhibits were seized under search authorization **WARRANT-2026-1014-ECLIPSE**:
- **Exhibit A:** Compromised Dell Latitude 5430 laptop (512 GB NVMe SSD, simulated partition `eclipse_laptop_partition.dd`, 1,048,576 bytes). Acquired through a hardware write-blocker (`Tableau T8u`) using `dd` and verified in AccessData FTK Imager.
- **Exhibit B:** Physically damaged Nano-SIM (`ICCID: 8991045026119847321F`, `IMSI: 404450119847321`) exhibiting intentional scratching on contact pad `C3` (CLK). Acquired via micro-soldered jumper bypass and MOBILedit Forensic Express (`eclipse_sim_dump.bin`, 65,536 bytes).

### Cryptographic Integrity Verification
- `eclipse_laptop_partition.dd` SHA-256: `4d79747b8d6240362df79f288c3c85aabde634dcb9929e1a4c8daf5097d7879c` (**MATCH**)
- `eclipse_sim_dump.bin` SHA-256: `04cd91c29a717dea148f897d654bec02f9bd5d0dba9e791b5fe7f49c7c64f220` (**MATCH**)

---

## 2. SIM & Mobile Evidence Extracted

Eight (8) total entries were recovered across `EF_ADN`, `EF_SMS`, and `EF_LND` (including 2 deleted records recovered from unallocated `0x00` slots):
- **Contacts (`EF_ADN`):** `V. Thorne` (`+91-98201-44719`), `K. Rao (Ops)` (`+91-98112-33091`), and deleted handler `Drop_Box_09` (`+44-7700-900412`).
- **SMS (`EF_SMS`):** Exchange confirming Q3 files were renamed to `sys_cache_09.dat` (`SIM-04`, `SIM-05`), plus deleted SMS (`SIM-06`, Slot 4): *"Wipe laptop now. Destroy SIM after 23:45."*
- **Call Logs (`EF_LND`):** Outgoing call to `+44-7700-900412` (`00:02:41`) and incoming call from `+91-98112-33091` (`00:00:54`).

---

## 3. Evidence Metadata Table & Findings

| ID | Filename | Format | Size (B) | SHA-256 (Prefix) | Status | Key Finding |
| :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| `EV-01` | `project_eclipse_keys.txt` | UTF-8 Text | 359 | `2b3c1e321ab470cb...` | Deleted (Carved) | PGP fingerprint, SFTP dropzone IP, vault token |
| `EV-02` | `exfiltrated_docs.zip` | ZIP Archive | 550 | `86066a5c52c84ddc...` | Deleted & Time-stomped | `budget_q3.csv` (\$135,500 transfers) & manifest |
| `EV-03` | `sys_cache_09.dat` | Renamed ZIP | 550 | `86066a5c52c84ddc...` | Renamed & Deleted | Identical SHA-256 to `EV-02` (masqueraded) |
| `EV-04` | `facility_blueprint_stego.png` | PNG (Stego) | 8,443 | `c5b6affab62a41ab...` | Deleted (Carved) | LSB payload: `ECLIPSE_DROP: 28.6139N, 77.2090E` |
| `EV-05` | `wipe_script.sh` | Shell Script | 248 | `150a0c5358873c49...` | Deleted (Carved) | `shred`, `touch -d` time-stomp, history wipe |
| `EV-06` | `slack_fragment_01.txt` | ASCII Slack | 232 | `001a57ba4f6cfe78...` | Slack Space Carved | Pier 4 meetup & SIM destruction order |

---

## 4. Tool Screenshots & Recovered Evidence

- [`01_ftk_imager_hash_and_slack.png`](file:///c:/Users/karti/Desktop/cap1/06_Screenshots/01_ftk_imager_hash_and_slack.png) — FTK Imager SHA-256 verification and Cluster 210 slack space hex view.
- [`02_autopsy_carved_files.png`](file:///c:/Users/karti/Desktop/cap1/06_Screenshots/02_autopsy_carved_files.png) — Autopsy carved files and extension-mismatch detection.
- [`03_mobiledit_sim_recovery.png`](file:///c:/Users/karti/Desktop/cap1/06_Screenshots/03_mobiledit_sim_recovery.png) — MOBILedit SIM extraction including deleted `EF_ADN` and `EF_SMS` slots.
- [`04_antiforensics_cli_verification.png`](file:///c:/Users/karti/Desktop/cap1/06_Screenshots/04_antiforensics_cli_verification.png) — Automated Python integrity & anti-forensics verification output.

---

## 5. Anti-Forensics Observed & Counter-Strategies

1. **LSB Steganography (`EV-04`):** Countered via statistical steganalysis and automated LSB bitstream extraction (`detect_antiforensics.py`).
2. **NTFS Time-Stomping (`EV-02`):** `touch -d '2023-01-15'` altered `$STANDARD_INFORMATION`, but `$FILE_NAME` retained the true `2026-10-14T21:12:00Z` timestamp.
3. **Extension Masquerading (`EV-03`):** Countered via magic-byte signature verification (`PK\x03\x04`) and SHA-256 hash matching.
4. **SIM Pad C3 Tampering:** Countered via micro-soldering bypass and Faraday-shielded acquisition.

---

## 6. Legal & Ethical Considerations

- **Search Authorization & Scope:** Acquisition was strictly bounded by `WARRANT-2026-1014-ECLIPSE`, limiting examination to the seized corporate laptop and associated UICC/SIM.
- **Chain of Custody & Handling:** Hardware write-blocking (`Tableau T8u`), Faraday shielding for Exhibit B, and dual-point SHA-256 hashing ensure zero spoliation of evidence.
- **Admissibility (FRE 901 / Section 65B / Daubert):** Use of validated, court-accepted tools (FTK, Autopsy/TSK, MOBILedit) with reproducible CLI logs and cryptographic hashes satisfies authentication and scientific reliability standards.
- **Privacy & Proportionality:** Unrelated personal files outside the warrant scope were excluded from extraction and reporting.
