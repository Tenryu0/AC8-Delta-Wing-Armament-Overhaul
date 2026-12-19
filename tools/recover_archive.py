"""Recover the accepted ZIP from an authorized local RC6 installation folder."""
import argparse
import hashlib
import io
import json
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

def recover(folder, destination):
    spec = json.loads((Path(__file__).resolve().parents[1] /
                       "release-manifest.json").read_text(encoding="utf8"))["archive"]
    leaf = spec["leaf"]
    data = io.BytesIO()
    with ZipFile(data, "w") as archive:
        for ext, digest in sorted(spec["members"].items()):
            name = f"{leaf}.{ext}"
            raw = (folder / name).read_bytes()
            if hashlib.sha256(raw).hexdigest() != digest:
                raise ValueError(f"Unexpected RC6 file: {name}")
            info = ZipInfo(f"{leaf}/{name}", (2026, 12, 20, 0, 0, 0))
            archive.writestr(info, raw, ZIP_DEFLATED)
    if hashlib.sha256(data.getvalue()).hexdigest() != spec["sha256"]:
        raise ValueError("ZIP differs from RC6. Check Python platform and zlib version.")
    with destination.open("xb") as out:
        out.write(data.getvalue())
    print("Verified RC6", spec["sha256"])

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    recover(args.folder, args.destination)
