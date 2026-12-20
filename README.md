<!-- SPDX-License-Identifier: BSD-2-Clause-Patent -->
<div align="center">

# OPPO Pad 4 Pro（OPD2409）运行原生 macOS

**OPPO Pad 4 Pro（`OPD2409` / `OP615CL1`，Project ID `24924`）独立适配分支**

[![base](https://img.shields.io/badge/base-v0.13.1-orange)](CHANGELOG.md) ![board](https://img.shields.io/badge/board-OPD2409%20(24924)-blue) ![macOS](https://img.shields.io/badge/macOS-27.3-lightgrey) [![license](https://img.shields.io/badge/license-BSD--2--Clause--Patent-blue)](LICENSES/)

[English](README.en.md) · [上游更新日志](CHANGELOG.md) · [实测源码](https://github.com/kurokuroneko/onepluspad-2pro-macos/tree/305988fb339e40636b2dc7db0d95ed7b3fd396f2)

</div>

## v0.13.1 适配进度

本分支基于 [yzddmr6 v0.13.1](https://github.com/yzddmr6/onepluspad-2pro-macos/releases/tag/v0.13.1)，沿用 [cescqh-cloud 的 OPPO 适配](https://github.com/cescqh-cloud/pad4pro-macos/tree/87e774d)。感谢原作者与贡献者。

**已在一台 16 GB + 512 GB 的 OPD2409 上启动 macOS 27.3 正式版（26C62）并进入桌面。** 这台三系统设备通过 `tools/install update` 从 v0.13.0 升级。ESP 中更新的 `BOOT.BIN` 和 `VERSION` 均通过回读校验。分区布局、`boot_a`、macOS 系统卷和数据卷保持不变，启动菜单仍默认进入 ColorOS。串口日志确认 Finder、Dock 和 WindowServer 正常运行。升级后未复测 ColorOS、Ubuntu 和 Android Root。

本次在 WSL2 中用本地调整的 QEMU TCG 软件模拟处理 APFS，通过 Windows USB 适配脚本安装。这些主机端调整未合入本分支，以下标准构建仍需 KVM。

| 本版变化 | 对 OPPO 的影响 |
| --- | --- |
| macOS 27.3 正式版 26C62 | 从 v0.12.x 跨版本升级需要重装 macOS |
| 开机读取 ABL 设备树 | 构建前无需导出内存表。仅实测 16 GB 机型 |
| 触控、Wi-Fi 省电、CPU 调频和 Metal | 已合入上游改动，尚未在 OPD2409 上测量功耗和图形性能 |

## 构建前检查

OPD2409（项目号 24924）与一加 OPD2413 的分区边界不同。请使用本机固件、独立的输出目录和明确的 `--board opd2409`。本分支会拒绝为 OPPO 使用一加预构建包。上游 [构建文档](docs/BUILD.md) 中的机型和预构建示例不适用于本机。

以下为 Linux x86_64 源码构建预检，需 Docker、KVM 和源码构建依赖。示例按 512 GB 三系统、Android 和 Linux 各 128 GiB 编写。其他布局须按实际分配修改。

```sh
python3 tools/build bundle --board opd2409 --from-source \
  --inputs /path/to/inputs --output /path/to/opd2409-build \
  --layout android-linux-macos --disk-gib 512 \
  --android-gib 128 --linux-gib 128 --dry-run
```

## 已有双系统或三系统

**请先备份。全新安装会清除全部用户数据，只重装 macOS 也会清空 macOS 文件和设置。** v0.12.x 不能用 `tools/install update` 升至本版。上游[只重装 macOS](docs/INSTALL.md#只重装-macos) 使用 `--keep-android-linux`，需要原安装的 Android 备份、相同布局和匹配的分区容量。预览必须显示 `PLAN GPT unchanged`，若有擦除 userdata 或 metadata 的计划，请立即停止。

## 历史资料

下列资料记录早期适配过程，旧版内存表和安装命令不适用于 v0.13.1。

[Device audit](DEVICE_AUDIT.md) · [Hardware](HARDWARE_DIFF.md) · [Porting](PORTING_PLAN.md) · [Recovery](RECOVERY_PLAN.md)

## 致谢与许可

- 本项目基于 [`yzddmr6/onepluspad-2pro-macos`](https://github.com/yzddmr6/onepluspad-2pro-macos)（`v0.13.1`）二次开发，核心 XNU 补丁、原生驱动、UEFI/UniXNU 启动链与安装器框架均源自上游作者及其引用项目（UniXNU、Leo Zhang 的 UniXNU-xiaomipad8pro、Droid-VM、Mesa/Turnip、SunUEFI 等），完整来源与许可声明见 [NOTICE](NOTICE)。
- 原创代码采用 BSD-2-Clause-Patent，XNU 补丁采用 APSL-2.0，取自 Linux 的代码采用 GPL-2.0-only，Mesa/Turnip 补丁采用 MIT，项目图片采用 CC-BY-4.0。以各文件 SPDX 标识及 [LICENSES/](LICENSES/) 全文为准。本仓库仅发布源码，不提供也不分发任何构建产物与 Apple 二进制文件。

## 免责声明

<details>
<summary>下载、构建、安装或使用本项目，即表示你已阅读并同意以下条款（点击展开）</summary>

- 本项目为实验性独立适配版本，按“现状”提供，不附带任何明示或默示担保。
- 解锁 Bootloader、重新分区和安装第三方系统存在风险，可能导致数据丢失、设备无法启动或失去保修。请自行评估风险并在操作前完成完整备份。
- 在任何情况下，本项目维护者、上游作者及贡献者均不对因使用本项目导致的任何直接或间接损失承担责任。
- 本项目与 Apple、Qualcomm、OPPO、OnePlus 均无关联，也未获得其认可。macOS 是 Apple Inc. 的商标。本仓库不包含也不分发任何 Apple 二进制文件与 macOS 系统文件，所有 Apple 文件均由用户在本地自行合法获取并遵守其软件许可协议。

</details>
