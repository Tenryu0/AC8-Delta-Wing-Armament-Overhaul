# 三角翼武装重做
《皇牌空战8》Steam PC 版离线单人战役 MOD。[English](README.md)

## 开发初衷

让玩家只走欧洲三角翼战机路线，也能独立打完整个战役。保留格里芬 E、台风和阵风 M 的特色，重新分配空战、对地和防区外打击能力，减少原版武装对部分任务的限制。现实航空史和各国武器特色是设计参考；本项目并非单纯加强数值，也不复刻真实认证挂载。

## 最终武装

括号为战役单挂／副装弹量。

| Aircraft / 机型 | SP1 | SP2 | SP3 |
|---|---|---|---|
| Gripen E | SASM (20/10) | SOD (26/12) | LAAM (26/14) |
| Typhoon | LAAM (30/16) | SASM (20/8) | RKT (26/13) |
| Rafale M | LAAM (30/16) | LACM (18/10) | 2AAM (30/12) |

- **格里芬 E**：保留 SASM 游戏逻辑，把原版 ASRAAM 风格外观替换为米格-21bis 的 `r0` 资产，外形参考 [IRIS-T](https://www.saab.com/products/iris-t)。以 SOD 替换 6AGM，灵感来自[早期 JAS 39 的 BK M90／DWS 39](https://www.aef.se/Flygvapnet/Tidskrifter/FV_Nytt/Flygvapennytt_2000-2.pdf#page=10)。游戏中用 F/A-18E 的 SOD 弹体与发射架居中挂载，并非真实 BK90 模型。Meteor 风格的 LAAM 保持不变。
- **台风**：Meteor 风格的 LAAM 移至 SP1，SP2 换为米格-21bis 的 IRIS-T 风格 SASM。以 RKT 替代 8AGM，灵感来自[英国皇家空军 2026 年投入使用的 APKWS](https://www.raf.mod.uk/news/articles/raf-enhances-combat-air-capability-with-low-cost-precision-weapon/)。采用 A-10C 资产制作六具七联装火箭巢。管位数量不是 HUD 弹量，游戏 RKT 无制导，不等于现实 APKWS。
- **阵风 M**：把 Meteor 风格的 LAAM 移至 SP1，原 LACM 留在 SP2。SP3 用 F-16C 的 2AAM 游戏逻辑，却保留阵风原 HCAA 的 MICA EM 风格弹体，不使用 F-16C 的外观。保留 Meteor、MICA 和法系巡航导弹构成的辨识度。参见[达索的阵风介绍](https://www.dassault-aviation.com/en/defense/rafale/adapt-and-deliver/)。

## 安装、升级和卸载

用户已在 **Steam Build 27079173** 实机验收 RC6。仅用于离线单人战役，未验证其他游戏版本。本包不带前置依赖，不改 Steam、反作弊或原版游戏文件。

1. 使用已经可以正常工作的兼容 [UE4SS](https://github.com/UE4SS-RE/RE-UE4SS/releases) 和适用于 AC8 的 **IoStoreLoaderMod**。验收环境观察到加载器版本 1.3.1；不需要为了安装本 MOD 覆盖现有运行库。
2. 退出游戏。升级时先移除旧版三角翼合包或覆盖同机型的单独候选，不要叠装。
3. 将已验收压缩包内的唯一文件夹放到 `<ACE COMBAT 8>/Game/Binaries/Win64/ue4ss/Mods/IoStoreLoaderMod/`。落地目录如下，勿多套一层：

   `Game/Binaries/Win64/ue4ss/Mods/IoStoreLoaderMod/AC8_Delta_Wing_Armament_Overhaul_Gripen_Typhoon_Rafale_RC6/`

   三个同名的 `.pak`、`.utoc`、`.ucas` 保持在一起。
4. 卸载时退出游戏，删除本 MOD 文件夹即可。不要移除公共加载器、公共配置及其他 MOD；无其他同资产覆盖时恢复原版武装。已经正常购买的内容不随卸载回退。

覆盖同一架飞机的飞行／机库蓝图、武器数据表或挂架的其他 MOD 可能冲突。不同包名不能避免内部资产冲突。

## 归档状态

[下载 v1.0.0 安装包](https://github.com/Tenryu0/AC8-Delta-Wing-Armament-Overhaul/releases/download/v1.0.0/AC8_Delta_Wing_Armament_Overhaul_Gripen_Typhoon_Rafale_RC6_Build27079173_offline-test.zip)。正式版原样沿用已验收的 RC6，文件名中的 offline-test 和 RC6 目录名均保留，便于核对校验值。GitHub 自动生成的源码压缩包不能安装。见[校验值](SHA256SUMS.txt)、[变更记录](CHANGELOG.md)及[来源说明](THIRD_PARTY.md)。

已有获准使用的 RC6 三件套时，可在仓库根目录执行 `python -B tools/recover_archive.py "三件套所在目录" recovered.zip` 恢复原包。已在 Windows Python 3.13 验证。工具只接受上述三个文件，无法用 Steam 原版文件生成首次安装包。详见[分发核查](THIRD_PARTY.md)。

## 许可范围

以提交 `dc0cda18573f86369956dad3a16e61b4529bd9a1` 为界，此后由 Tenryu0 新增且独立享有版权的原创内容适用 [MIT + NO CLAUDE (MITNC-1.0)](LICENSE-MITNC)。第 2 条排除 Anthropic 等指定主体，并保留独立用户为自身目的选择工具的权利。此前版本、上游代码、第三方贡献、游戏资源及其原有授权保持不变。
