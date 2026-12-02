# Sub-Problem 2: SIM Card & Mobile Evidence Recovery

**Case ID:** `CE-2026-0419` ("Case Eclipse")  
**Exhibit B:** Damaged Nano-SIM (`ICCID: 8991045026119847321F`, `IMSI: 404450119847321`, `MSISDN: +91-98201-44719`)  
**Tools Simulated:** MOBILedit Forensic Express v9.2, SIMexplorer, PC/SC Smart Card Reader

---

## 1. Recovered SIM Entries (8 Entries)

| Entry ID | Elementary File (EF) | Slot | Status | Timestamp (UTC) | Party / Number | Recovered Content |
| :--- | :--- | :---: | :--- | :--- | :--- | :--- |
| `SIM-01` | Contact (`EF_ADN`) | 1 | Active | `2026-10-01T09:12:00Z` | `V. Thorne` (`+91-98201-44719`) | Primary suspect alias |
| `SIM-02` | Contact (`EF_ADN`) | 2 | Active | `2026-10-03T14:22:10Z` | `K. Rao (Ops)` (`+91-98112-33091`) | Internal accomplice |
| `SIM-03` | Contact (`EF_ADN`) | 3 | **Deleted (Recovered)** | `2026-10-10T18:05:44Z` | `Drop_Box_09` (`+44-7700-900412`) | External exfiltration handler |
| `SIM-04` | SMS (`EF_SMS`) | 1 | Active (Inbox) | `2026-10-14T21:10:05Z` | `+91-98112-33091` | *"Did you move the Q3 files to the zip?"* |
| `SIM-05` | SMS (`EF_SMS`) | 2 | Active (Sent) | `2026-10-14T21:14:32Z` | `+91-98112-33091` | *"Yes, renamed to sys_cache_09.dat. Keys in txt."* |
| `SIM-06` | SMS (`EF_SMS`) | 4 | **Deleted (Recovered)** | `2026-10-14T22:30:19Z` | `+44-7700-900412` | *"Wipe laptop now. Destroy SIM after 23:45."* |
| `SIM-07` | Call Log (`EF_LND`) | 1 | Active (Outgoing) | `2026-10-14T22:25:00Z` | `+44-7700-900412` | Duration: `00:02:41` |
| `SIM-08` | Call Log (`EF_LND`) | 2 | Active (Incoming) | `2026-10-14T22:29:10Z` | `+91-98112-33091` | Duration: `00:00:54` |

---

## 2. Challenges in Mobile & SIM Forensics

1. **Physical Hardware Damage:** Contact pad `C3` (Clock / CLK) on Exhibit B was intentionally scratched and exposed to localized heat, preventing standard USB SIM readers from establishing an ATR (Answer to Reset) handshake. Micro-soldering a 0.1 mm jumper wire under stereo magnification was required before logical/raw acquisition.
2. **PIN/PUK Lockouts & Retry Counters:** SIM cards enforce strict hardware retry counters (typically 3 PIN attempts, 10 PUK attempts) before permanently locking (`CHV1` blocked). Investigators must never guess PINs; instead, ICCID/network-operator lawful requests or chip-level probing are required if PIN-locked.
3. **Limited On-SIM Storage & Wear-Leveling:** Modern smartphones store most messages and contacts in internal NAND flash (SQLite databases) rather than the UICC/SIM. When SMS are deleted on `EF_SMS`, the status byte is flipped from `0x01`/`0x03` to `0x00` (free), and unless overwritten, residual PDU bytes remain recoverable—though wear-leveling or `0xFF` zeroing by newer UICCs can destroy deleted slots immediately.
4. **Clock Skew & Timezone Ambiguity:** `EF_SMS` Service Center Timestamps (SCTS) reflect the carrier SMSC timezone, which may differ from the laptop's UTC/local timestamps, requiring careful timeline normalization.

---

## 3. Anti-Forensics Techniques Encountered

- **Physical Tampering (Pad C3 Destruction):** Attempted physical destruction of the clock line to render the UICC unreadable. Countered via micro-soldering bypass and Faraday-shielded reader acquisition.
- **Selective Deletion of `EF_SMS` (Slot 4) & `EF_ADN` (Slot 3):** Suspect deleted the incriminating handler contact (`Drop_Box_09`) and the final wipe-order SMS (`SIM-06`). Because the SIM was not overwritten with new messages before seizure, MOBILedit/SIMexplorer recovered the intact PDU records from unallocated slots.
- **Cross-Device Compartmentalization:** Suspect used an international virtual/burner number (`+44-7700-900412`) and avoided corporate Wi-Fi (corroborated by `slack_fragment_01.txt`).
