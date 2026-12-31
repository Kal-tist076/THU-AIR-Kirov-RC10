# THU AIR Kirov for Aerofly RC 10

清华 Kirov 双发载重航模的社区适配版，适用于 Aerofly RC 10。翼展 6 m，参考翼面积 2.455 m²。支持收放起落架、襟翼、双侧扰流板和分段结构损伤。

## 安装

解压下载的源码包，将其中的 `kirov` 文件夹复制到 Windows 文档目录下的 `aerofly RC 10/aircraft/`。更新前将旧版移出 aircraft 目录备份。启动模拟器，搜索 **THU AIR Kirov**。详见[中文安装说明](安装说明.txt)。

| 菜单装载量 | 总质量 | 可编辑的物理定义 |
|---|---:|---|
| 0 kg | 14.95 kg | [空载](kirov/kirov__fit00.tmd) |
| 6 kg | 20.95 kg | [半载，基础配置](kirov/kirov.tmd) |
| 12 kg | 26.95 kg | [满载](kirov/kirov__fit12.tmd) |

默认双发电压为 11 V，可自行调整。三个版本共享外形与贴图。轻载重心采用等效配平，原始静态气动表覆盖 −6° 至 14°。超出该范围的失速行为和结构损伤极限未经过真机验证。仅供模拟飞行使用。

## 修改与打包

直接编辑对应的 TMD 物理文件和 TMC 菜单配置。TMB、TTX 为游戏用二进制资源。此仓库提供可编辑的 RC 10 机型定义与安装包生成工具，不含开发期参数拟合流水线、模拟器或 SDK。

在仓库根目录运行 `python package.py`，使用 Python 3.10 或更新版本即可。脚本校验三种配置，生成安装包并回读核对。提交改动时请说明装载量、电压和复现步骤。

## 来源与许可

改编自 Pan Chenliang 的 [THU AIR Kirov](https://github.com/Pan-Chenliang/THU_AIR_Kirov/tree/acd69798d4d4a32a53ac26acfe416ce339c234d9)，原工程提供几何、质量、气动与动力数据。本项目为独立社区适配，未获官方认证。

适配代码和机型配置采用 [MIT License](LICENSE)。分发时请保留[上游原始许可](kirov/LICENSE.txt)。Aerofly RC 10 及其 SDK 归各自权利人所有。
