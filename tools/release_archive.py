"""Verify and optionally stage a byte-exact copy of the accepted RC6 ZIP."""
import argparse
import hashlib
import json
import shutil
import zipfile
from pathlib import Path

def verify(archive, spec):
    if archive.stat().st_size != spec["size"]:
        raise ValueError("Archive size does not match RC6")
    with archive.open("rb") as stream:
        digest = hashlib.sha256(stream.read()).hexdigest()
    if digest != spec["sha256"]:
        raise ValueError("SHA-256 does not match RC6")
    leaf = spec["leaf"]
    expected = sorted(f"{leaf}/{leaf}.{ext}" for ext in ("pak", "utoc", "ucas"))
    with zipfile.ZipFile(archive) as zf:
        entries = sorted(m.filename for m in zf.infolist() if not m.is_dir())
        if entries != expected or zf.testzip() is not None:
            raise ValueError("Unexpected ZIP members or failed CRC")
    return digest

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--copy", type=Path)
    args = parser.parse_args()
    spec = json.loads((Path(__file__).resolve().parents[1] /
                       "release-manifest.json").read_text(encoding="utf-8"))["archive"]
    digest = verify(args.archive, spec)
    if args.copy:
        with args.archive.open("rb") as src, args.copy.open("xb") as dst:
            shutil.copyfileobj(src, dst)
        assert verify(args.copy, spec) == digest
    print(f"Verified RC6 SHA-256: {digest}")

if __name__ == "__main__":
    main()
