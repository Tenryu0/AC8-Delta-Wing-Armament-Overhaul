# Credits and third-party notices

- ACE COMBAT, game code and in-game aircraft/weapon/rack assets belong to their respective rights holders (Bandai Namco and other applicable owners). This is an unofficial fan project and is not endorsed by the publisher.
- UE4SS: [UE4SS-RE contributors and upstream releases](https://github.com/UE4SS-RE/RE-UE4SS/releases).
- AC8 IoStoreLoaderMod: independently supplied loader used for the manual install layout; not part of this project or repository.
- [retoc](https://github.com/trumank/retoc) by trumank and contributors was used to verify local IoStore containers. No executable or vendored dependency is distributed here.
- Published configuration entries are descriptive project metadata and references, not game resource files. No project notice grants rights in third-party assets.

## RC6 distribution review / 分发核查

The [Steam listing](https://store.steampowered.com/app/2288340/) links to the [AC8 EULA](https://store.steampowered.com//eula/2288340_eula_0). Sections 3 and 4 reserve rights in game content and restrict copying, distribution, modification and derivative works. The project owner confirmed authorization to publish this release. This does not grant others permission to redistribute game assets.

- References identify existing resources such as the MiG-21bis r0 mesh. The reference itself contains no mesh.
- The archive includes 20 cooked exports, including edited tables, aircraft blueprints, private actors and nine mesh exports. A new package name does not establish independent authorship of its contents.
- All nine BulkData payloads match stock Build 27079173 index digests (BLAKE3-160). Six match Typhoon resources and three match Gripen resources. They are embedded bytes, even where assigned new IDs.

原包中既有资源路径，也有加工后的完整导出和九份与原版索引摘要相同的 BulkData。公开的项目说明和散列不含这些数据。游戏许可第 3、4 节也涉及修改和衍生作品，本地生成只能减少随包分发的内容。项目负责人已确认拥有本次发布授权。该授权不代表其他人可以再分发游戏资产。
