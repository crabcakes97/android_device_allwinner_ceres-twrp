TWRP for Tibuta MasterPad E100 (ceres)

TWRP device tree for the Tibuta MasterPad E100, powered by the Allwinner A133 ("sun50iw10p1").

Developed and maintained by "RomLord14495" (https://github.com/crabcakes97).

This port was developed using the tablet's original firmware, boot images, partition layout, and hardware configuration.

Device Specifications

Specification| Details
Device| Tibuta MasterPad E100
Codename| ceres
Platform| Allwinner A133
CPU| Quad-core ARM Cortex-A53
Architecture| ARM32 userspace / ARM64 kernel
RAM| 2 GB
Storage| 32 GB eMMC
Display| 800 × 1280
Density| 160 DPI
Stock Android| Android 11
Boot Header| Version 3
Ramdisk| Legacy LZ4
Partition Layout| A/B, dynamic partitions
Recovery Location| boot

Development Status

The initial TWRP 3.7.1_14 port successfully booted on the tablet with a functional touchscreen.

Development is moving toward the TWRP 12.1 source branch.

Feature| Status
Recovery Boot| Working on original build
Touchscreen| Working
Display| Working, color issues
UI Scaling| Under development
ADB| Needs verification
Backup / Restore| Partially working
Internal Storage| Encryption issues
FBE Decryption| Under development
Dynamic Partitions| Configured, testing required
FastbootD| Needs testing
USB OTG| Needs testing
MicroSD| Needs testing
Install Recovery Ramdisk| Under development
Brightness Control| Not configured
MTP| Needs testing

Building

Initialize TWRP 12.1 sources:

repo init --depth=1 \
  -u https://github.com/minimal-manifest-twrp/platform_manifest_twrp_aosp.git \
  -b twrp-12.1

repo sync -j4

Place the device tree at:

device/tibuta/ceres

Configure and build:

source build/envsetup.sh
lunch twrp_ceres-eng
mka bootimage

The resulting image should be located at:

out/target/product/ceres/boot.img

The device tree supports the configured "twrp_ceres" and "omni_ceres" lunch variants.

GitHub Actions build automation is also included.

Partition Information

The E100 uses recovery-as-boot with Android boot image header version 3.

Unlike devices that place recovery resources inside "vendor_boot", this device uses the "boot" partition for recovery.

The original stock kernel and device-specific components are retained where required.

The "super" partition contains dynamic system, vendor, and product partitions.

Do not flash the recovery boot image to vendor_boot.

Keep backups of the original boot images before testing development builds.

Device Tree Structure

- "BoardConfig.mk" — Board configuration and recovery flags.
- "device.mk" — Device packages and properties.
- "twrp_ceres.mk" — TWRP product configuration.
- "omni_ceres.mk" — Alternative product configuration.
- "AndroidProducts.mk" — Product definitions and lunch choices.
- "recovery/root/system/etc/recovery.fstab" — Active recovery fstab.
- "stock-reference/" — Stock firmware references.
- "prebuilt/" — Device-specific kernel and hardware components.
- ".github/workflows/" — Build automation.

Development

The port involved:

- Stock firmware extraction and partition backups.
- Allwinner FEL and bootloader investigation.
- Stock boot image and ramdisk analysis.
- A/B partition identification.
- Recovery device-tree development.
- Kernel and hardware integration.
- Touchscreen bring-up.
- Successful initial TWRP boot.
- Display and encryption debugging.
- Migration to newer TWRP sources.

The Motorola Moto G Play 2026 (Nevada) device tree was used as a configuration reference. No Motorola-specific kernel, firmware, or recovery layout is included.

Known Issues

Display colors, UI scaling, storage decryption, backup/restore functionality, brightness control, and recovery ramdisk installation require further work.

The updated TWRP 12.1 configuration is experimental until successfully compiled and tested on hardware.

Credits

RomLord14495 ("@crabcakes97" (https://github.com/crabcakes97))

Device-tree development, reverse engineering, firmware investigation, TWRP porting, hardware testing, and maintenance.

"Team Win Recovery Project" (https://twrp.me/)

Original TWRP source code and recovery framework.

Thanks to the Android and Allwinner development communities for their public tools and documentation.

---

Maintainer: RomLord14495
GitHub: crabcakes97
Device: Tibuta MasterPad E100 (ceres)
Status: Active development

The Coop expands to Allwinner.

🐔
