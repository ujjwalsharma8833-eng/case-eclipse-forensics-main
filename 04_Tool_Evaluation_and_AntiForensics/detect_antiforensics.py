"""Anti-Forensics Detection & Countermeasure Suite for Case Eclipse (CE-2026-0419)."""

from pathlib import Path
from PIL import Image

BASE = Path(__file__).resolve().parent
REC_DIR = BASE.parent / "03_Recovered_Files_and_Metadata" / "recovered_files"


def detect_lsb_steganography(image_path: Path) -> str:
    print(f"=== [1] LSB STEGANOGRAPHY DETECTION: {image_path.name} ===")
    img = Image.open(image_path)
    bits = []
    for r, g, b in img.getdata():
        bits.extend([str(r & 1), str(g & 1), str(b & 1)])

    chars = []
    for i in range(0, len(bits) - 7, 8):
        byte_val = int("".join(bits[i:i + 8]), 2)
        if byte_val == 0:
            break
        chars.append(chr(byte_val))
        text = "".join(chars)
        if text.endswith("###END###"):
            payload = text[:-9]
            print(f"[ALERT] Hidden LSB Payload Extracted: {payload}")
            return payload
    print("[OK] No known LSB marker found.")
    return ""


def detect_extension_masquerading(target: Path) -> None:
    print(f"\n=== [2] MAGIC-BYTE EXTENSION MISMATCH CHECK: {target.name} ===")
    header = target.read_bytes()[:4]
    if target.suffix.lower() == ".dat" and header == b"PK\x03\x04":
        print(f"[ALERT] Extension Masquerading Detected! '{target.name}' has .dat extension "
              f"but ZIP magic bytes (50 4B 03 04).")
    else:
        print("[OK] File signature matches extension.")


def detect_timestomping() -> None:
    print("\n=== [3] NTFS $STANDARD_INFORMATION vs $FILE_NAME TIMESTOMP CHECK ===")
    simulated_mft = [
        {
            "file": "exfiltrated_docs.zip",
            "si_mtime": "2023-01-15T08:00:00Z",
            "fn_mtime": "2026-10-14T21:12:00Z",
        },
        {
            "file": "project_eclipse_keys.txt",
            "si_mtime": "2026-10-14T22:18:04Z",
            "fn_mtime": "2026-10-14T22:18:04Z",
        },
    ]
    for entry in simulated_mft:
        if entry["si_mtime"] != entry["fn_mtime"]:
            print(f"[ALERT] Time-stomping detected on {entry['file']}!")
            print(f"        $STANDARD_INFORMATION MTime : {entry['si_mtime']} (Forged via touch -d)")
            print(f"        $FILE_NAME MTime            : {entry['fn_mtime']} (Kernel-enforced true time)")
        else:
            print(f"[OK] {entry['file']} timestamps consistent ({entry['si_mtime']}).")


if __name__ == "__main__":
    detect_lsb_steganography(REC_DIR / "facility_blueprint_stego.png")
    detect_extension_masquerading(REC_DIR / "sys_cache_09.dat")
    detect_timestomping()
