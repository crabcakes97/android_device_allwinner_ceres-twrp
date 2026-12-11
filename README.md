# Tibuta MasterPad E100 (ceres) — TWRP 11

Place this repository at device/tibuta/ceres. Use minimal-manifest-twrp/platform_manifest_twrp_aosp branch twrp-11. Product: twrp_ceres-eng. Build: mka bootimage.

Verified from stock: ARM32 userspace, ARM64 Image, header v3, virtual A/B, super 3221225472, sb group 3212836864, system/vendor/product, framebuffer fb0, density 160, USB controller 5100000.udc-controller. Stock vendor_boot is retained. Stock fstab and collected evidence are under stock-reference.

Not compiled or boot tested. Product inheritance and board flags require confirmation against synced branch. FBE decryption is disabled; encrypted data may not mount. Touch, USB, fastbootd and recovery boot remain untested. No DTBO image supplied. Do not flash until image layout is checked against stock. Workflow is a first build attempt, not a verified CI run.
