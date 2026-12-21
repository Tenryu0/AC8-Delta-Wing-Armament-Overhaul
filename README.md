# Delta Wing Armament Overhaul
*ACE COMBAT 8: WINGS OF THEVE* · Steam PC · Offline single-player campaign  
[简体中文](README.zh-CN.md) · [Change log](CHANGELOG.md) · [Development notes](DEVELOPMENT.md) · [Credits](THIRD_PARTY.md)

## Why this mod exists

The goal is to make the European delta-wing branch a self-contained route through the entire campaign. The three aircraft retain distinct identities while gaining a more useful balance of air-to-air combat, ground attack and stand-off options. This is a loadout redesign, not a blanket stat buff. Real aviation history informs the theme; the loadouts and behavior are designed for AC8, not as certified real-world configurations.

## Final loadouts

Figures are campaign single-equipped / secondary-equipped ammunition.

| Aircraft / 机型 | SP1 | SP2 | SP3 |
|---|---|---|---|
| Gripen E | SASM (20/10) | SOD (26/12) | LAAM (26/14) |
| Typhoon | LAAM (30/16) | SASM (20/8) | RKT (26/13) |
| Rafale M | LAAM (30/16) | LACM (18/10) | 2AAM (30/12) |

- **Gripen E:** SASM keeps its original behavior but replaces the stock ASRAAM-style appearance with AC8’s MiG-21bis SASM `r0` mesh, an IRIS-T-style choice that fits the [Gripen E’s real weapons family](https://www.saab.com/products/iris-t). SOD replaces 6AGM. The historical cue was the [BK M90 / DWS 39 seen on an early JAS 39](https://www.aef.se/Flygvapnet/Tidskrifter/FV_Nytt/Flygvapennytt_2000-2.pdf#page=10); the centered mount and dispenser use AC8 F/A-18E assets and do not reproduce the BK90. Meteor-style LAAM is unchanged.
- **Typhoon:** Meteor-style LAAM moves to SP1, and SP2 gains MiG-21bis's IRIS-T-style SASM asset. RKT replaces 8AGM, inspired by the [RAF’s 2026 adoption of APKWS](https://www.raf.mod.uk/news/articles/raf-enhances-combat-air-capability-with-low-cost-precision-weapon/). Six seven-tube pods use AC8 A-10C assets. Those are model positions, not HUD ammo. AC8 RKT is unguided and is not a simulation of APKWS.
- **Rafale M:** Meteor-style LAAM moves to SP1. The French-style LACM stays in SP2. SP3 combines the F-16C’s AC8 2AAM behavior with Rafale’s existing HCAA MICA EM-style mesh. This retains the French weapon look without implying the real Rafale uses an American missile. See [Dassault’s Rafale overview](https://www.dassault-aviation.com/en/defense/rafale/adapt-and-deliver/).

## Installation and removal

The owner manually accepted RC6 on **Steam Build 27079173**. Other builds are not claimed to be tested. Use only in offline single-player. The package does not supply or manage runtime dependencies and does not change Steam, anti-cheat, or base-game files.

1. Prerequisites: a working compatible [UE4SS runtime](https://github.com/UE4SS-RE/RE-UE4SS/releases) and AC8 **IoStoreLoaderMod**, installed separately. IoStoreLoaderMod 1.3.1 was observed in the test environment. Do not replace a working runtime to install this mod.
2. Close the game. When upgrading, remove any earlier Delta Wing or standalone Gripen/Typhoon/Rafale test pack from the loader first. Do not stack releases.
3. For the accepted archive, place its single folder under `<ACE COMBAT 8>/Game/Binaries/Win64/ue4ss/Mods/IoStoreLoaderMod/`, with no extra nesting. The resulting path is:

   `Game/Binaries/Win64/ue4ss/Mods/IoStoreLoaderMod/AC8_Delta_Wing_Armament_Overhaul_Gripen_Typhoon_Rafale_RC6/`

   Keep the same-base-name `.pak`, `.utoc` and `.ucas` together. No other files from this project are required.
4. To uninstall, exit the game and remove only that folder. Keep UE4SS, IoStoreLoaderMod, its unrelated configuration and mods. With no overlapping overrides present, the game uses its stock weapon data. Normal in-game purchases already saved are not rolled back.

Mods overriding the same aircraft player/display Blueprints, weapon tables or racks can conflict. Use one override set for the affected aircraft; a different filename alone does not resolve an asset collision.

## Release status

The owner's locally accepted ZIP is retained byte-for-byte. [Download the v1.0.0 installation ZIP](https://github.com/Tenryu0/AC8-Delta-Wing-Armament-Overhaul/releases/download/v1.0.0/AC8_Delta_Wing_Armament_Overhaul_Gripen_Typhoon_Rafale_RC6_Build27079173_offline-test.zip). The RC6 folder name and offline-test filename are preserved for checksum compatibility. Do not download GitHub's source archive expecting a playable package. See [the checksum](SHA256SUMS.txt), [release manifest](release-manifest.json) and [verification tool](tools/release_archive.py).

For authorized holders of an existing RC6 triplet, run `python -B tools/recover_archive.py "path/to/RC6-folder" recovered.zip` from the repository root on Windows (tested with Python 3.13). The folder must contain the three files listed above. This restores a lost archive and cannot generate a first installation from Steam files. See the [distribution review](THIRD_PARTY.md).

## License scope

[MIT + NO CLAUDE (MITNC-1.0)](LICENSE-MITNC) applies to new original contributions solely owned by Tenryu0 introduced after commit `dc0cda18573f86369956dad3a16e61b4529bd9a1`. Section 2 excludes Anthropic and other defined parties while preserving independent users’ choice of tools for their own purposes. Prior versions, upstream code, third-party contributions and game assets retain their existing terms.
