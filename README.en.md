<!-- SPDX-License-Identifier: BSD-2-Clause-Patent -->
<div align="center">

# Native macOS on OPPO Pad 4 Pro (OPD2409)

**Independent port for OPPO Pad 4 Pro (`OPD2409` / `OP615CL1`, Project ID `24924`)**

[![base](https://img.shields.io/badge/base-v0.13.0-orange)](CHANGELOG.md) ![board](https://img.shields.io/badge/board-OPD2409%20(24924)-blue) ![macOS](https://img.shields.io/badge/macOS-27.3-lightgrey) [![license](https://img.shields.io/badge/license-BSD--2--Clause--Patent-blue)](LICENSES/)

[中文](README.md) · [Upstream changelog](CHANGELOG.en.md) · [Tested source revision](https://github.com/kurokuroneko/onepluspad-2pro-macos/tree/e3018b249bf4ca93cd26e892d637dff8132924e7)

</div>

## v0.13.0 port status

Based on [yzddmr6 v0.13.0](https://github.com/yzddmr6/onepluspad-2pro-macos/releases/tag/v0.13.0) and [cescqh-cloud's OPPO port](https://github.com/cescqh-cloud/pad4pro-macos/tree/87e774d). Thanks to both authors and all contributors.

**macOS 27.3 (26C62) reached the desktop on one 16 GB + 512 GB OPD2409.** We reinstalled macOS over v0.12.2 on a triple-boot device. Both the trial boot and the final boot reached Finder, Dock and WindowServer. The installer verified the full `boot_a` readback. The GPT and ColorOS default menu entry were preserved. We did not retest ColorOS, Ubuntu or Android root after installation.

The build used a local QEMU TCG configuration for APFS under WSL2 and a Windows USB adapter for installation. These host-specific changes are outside this branch. The standard build below requires KVM.

| Change | OPPO status |
| --- | --- |
| macOS 27.3 release 26C62 | Requires reinstalling macOS from v0.12.x |
| RAM layout from the live ABL device tree | No memory export required. Tested on the 16 GB model only |
| Low Power Mode and Turnip updates | Source merged, power and graphics untested |

## Source preflight

OPD2409 (project 24924) and OnePlus OPD2413 have different partition boundaries. Use device-specific firmware, a separate output directory and explicit `--board opd2409`. The OPPO target rejects OnePlus prebuilt archives. Skip OnePlus-specific examples in the [upstream build guide](docs/BUILD.en.md).

This x86_64 Linux source preflight requires Docker, KVM and source build dependencies. The example assumes a 512 GB triple-boot device with 128 GiB each for Android and Linux. Adjust to match your actual layout.

```sh
python3 tools/build bundle --board opd2409 --from-source \
  --inputs /path/to/inputs --output /path/to/opd2409-build \
  --layout android-linux-macos --disk-gib 512 \
  --android-gib 128 --linux-gib 128 --dry-run
```

## Existing dual or triple boot

**Back up first. A fresh install erases all user data. Reinstalling macOS alone erases macOS files and settings.** The v0.12.x system disk is incompatible with `tools/install update`. The upstream [macOS-only reinstall](docs/INSTALL.en.md#reinstalling-macos-only) uses `--keep-android-linux` and requires the original Android backup and matching layout and sizes. Stop unless the preview shows `PLAN GPT unchanged` and no userdata or metadata erase.

## Historical references

Earlier notes use obsolete memory export and installation steps.

[Device audit](DEVICE_AUDIT.md) · [Hardware](HARDWARE_DIFF.md) · [Porting](PORTING_PLAN.md) · [Recovery](RECOVERY_PLAN.md)

## Credits and License

Built on top of [`yzddmr6/onepluspad-2pro-macos`](https://github.com/yzddmr6/onepluspad-2pro-macos) (`v0.13.0`) and its upstream credits (UniXNU, UniXNU-xiaomipad8pro, Droid-VM, Mesa/Turnip, SunUEFI, etc.; see [NOTICE](NOTICE)). All original licenses and SPDX identifiers under [LICENSES/](LICENSES/) apply. This repository contains source code only and distributes no Apple binaries or build artifacts.
