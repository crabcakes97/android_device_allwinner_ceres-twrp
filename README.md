TWRP device tree for the Tibuta MasterPad E100, powered by the Allwinner A133 ("sun50iw10p1").

Developed and maintained by "RomLord14495" (https://github.com/crabcakes97).

This port was developed using the tablet's original firmware, boot images, partition layout, and hardware configuration.

What started as an attempt to get a custom recovery running on an obscure Allwinner tablet turned into a much larger project involving firmware extraction, root access, bootloader investigation, and hardware bring-up.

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

The Firmware and Rooting Battle

Getting TWRP to boot was only part of the challenge.

Unlike mainstream Android devices, the Tibuta MasterPad E100 has very limited development resources. Finding usable firmware, partition documentation, and device-specific information was considerably more difficult than expected.

Ironically, unlocking the bootloader was one of the easiest parts of the entire project.

The real problems started afterward.

Getting a usable firmware backup meant working through Allwinner-specific tools, USB connection issues, raw partition extraction, and the tablet's boot process.

The development process involved:

- Investigating Allwinner FEL mode and USB communication.
- Working with "sunxi-fel" and Allwinner-specific boot tools.
- Investigating the device's U-Boot firmware and bootloader layout.
- Identifying the correct eMMC partitions and offsets.
- Extracting original boot and firmware components.
- Obtaining root access and using it to investigate the running system.
- Dumping the tablet's original partitions for backup and analysis.
- Investigating the Android boot image, kernel, and ramdisk.
- Identifying the A/B and dynamic partition layout.
- Building a device tree from the collected firmware information.
- Getting TWRP to initialize the display and touchscreen.

This was not a simple case of downloading factory firmware, extracting a boot image, and compiling recovery.

A large portion of the work involved obtaining the information needed to build recovery in the first place.

The Short Version

Unlocking the bootloader: Easy.

Finding usable firmware: Not easy.

Getting root and extracting everything needed: An entire project of its own.

Understanding Allwinner's boot layout: Another project.

Getting TWRP to boot: Finally.

Getting the touchscreen working: Success.

Getting everything else working: Still fighting the tablet.

The bootloader was cooperative. Pretty much everything afterward had other plans.

🐔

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

Development Notes

The recovery was built using information extracted from the original E100 firmware.

The Motorola Moto G Play 2026 (Nevada) device tree was used as a configuration reference when reviewing recovery features.

No Motorola-specific kernel, firmware, or recovery layout is included.

The E100 uses its own Allwinner kernel, device configuration, and recovery-as-boot layout.

Known Issues

Display colors, UI scaling, storage decryption, backup/restore functionality, brightness control, and recovery ramdisk installation require further work.

The updated TWRP 12.1 configuration is experimental until successfully compiled and tested on hardware.

The initial Android 11-based recovery has already been confirmed to boot with working touchscreen input.

Credits

RomLord14495

GitHub: "crabcakes97" (https://github.com/crabcakes97)

- Device-tree development and maintenance.
- Original firmware investigation and extraction.
- Allwinner FEL and U-Boot research.
- Rooting and partition analysis.
- Boot image and ramdisk investigation.
- TWRP porting and configuration.
- Kernel and hardware integration.
- Recovery bring-up and testing.

Team Win Recovery Project

Original TWRP source code, recovery framework, and build system.

Thanks to the Android and Allwinner development communities for the publicly available tools and documentation.

---

Maintainer: RomLord14495
Device: Tibuta MasterPad E100 (ceres)
Status: Active development

The bootloader was the easy part.

🐔

🗿🗿🗿STOCK FIRMWARE DOWNLOAD🗿🗿🗿
https://drive.google.com/file/d/1aTxOIkh8lKavvUIkO8TidfRcww5DnUxA/view?usp=drivesdk
