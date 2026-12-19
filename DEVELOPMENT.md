# RC6 engineering and verification

RC6 followed the earlier hangar-only trials with flight-specific mounts and separate display versus runtime asset verification. For Typhoon, the RKT fit retained six stations while adding seven visual positions per pod in both views. Slots and ammunition are independent of those model positions.

Gripen SASM and Rafale 2AAM use separate aircraft-private weapon actor dependencies rather than globally changing native donors. The manifest describes final loadouts, asset references and preserved donor behavior. Rafale's intermediate Mirage 4AAM candidate is not part of RC6. The accepted artifact is the sole release authority; this repository does not reconstruct engine payloads or provide stock exports.

Static verification found 30 IoStore chunks, 398 aligned blocks and a valid ZIP CRC. Compared with RC5, 22 gameplay chunks were byte-identical, two were replaced and five were added. The RC6 archive and installed triplet matched exactly. Gameplay acceptance was reported by the owner, separate from the static tests.

Use `python tools/release_archive.py path/to/accepted.zip` to verify the archive. Add `--copy path/to/new/archive.zip` to stage a byte-for-byte copy without rewriting the ZIP or overwriting a destination. This script does not modify the game or build a new engine container.

Excluded from the public tree: all candidates and stock game material, local build paths, developer caches, third-party binaries and repackable game payloads. The original local build history remains separate.

## v1.0.0 release handover

Verified the archived RC6 ZIP and all 30 chunks. A temporary rebuild with the original RC5 input and seven staged exports reproduced the accepted ZIP byte for byte. Five additions and two replacements preserve the other 22 asset chunks. This route depends on processed development inputs unavailable in a clean Steam installation. A stock-only generator would need authorized asset access and permission for the transformations described in [the distribution review](THIRD_PARTY.md).

The recovery tool regenerated the same ZIP from the three accepted files and refused an existing destination. No gameplay test was repeated. The public repository contains verification and recovery code. The v1.0.0 installation release remains a draft without attachments until distribution rights are established.
