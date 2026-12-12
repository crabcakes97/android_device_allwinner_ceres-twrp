# Tibuta MasterPad E100 (ceres)
# Allwinner A133 / sun50iw10p1
# TWRP 12.1 - Build 5 display/startup diagnostic
# Recovery is in BOOT, not vendor_boot.

DEVICE_PATH := device/tibuta/ceres

# Device platform; 32-bit recovery userspace on 64-bit A53 CPU.
TARGET_BOARD_PLATFORM := ceres
TARGET_BOOTLOADER_BOARD_NAME := ceres
TARGET_NO_BOOTLOADER := true
TARGET_ARCH := arm
TARGET_ARCH_VARIANT := armv7-a-neon
TARGET_CPU_ABI := armeabi-v7a
TARGET_CPU_ABI2 := armeabi
TARGET_CPU_VARIANT := generic
TARGET_CPU_VARIANT_RUNTIME := cortex-a53
TARGET_USES_64_BIT_BINDER := true

# Original Allwinner kernel (ARM64).
TARGET_KERNEL_ARCH := arm64
TARGET_KERNEL_HEADER_ARCH := arm64
TARGET_PREBUILT_KERNEL := $(DEVICE_PATH)/prebuilt/kernel
BOARD_KERNEL_IMAGE_NAME := Image

# Stock boot_a.img: header v3, legacy LZ4 ramdisk.
BOARD_BOOT_HEADER_VERSION := 3
BOARD_BOOTIMG_HEADER_VERSION := 3
BOARD_KERNEL_PAGESIZE := 4096
BOARD_RAMDISK_USE_LZ4 := true
BOARD_MKBOOTIMG_ARGS += --header_version 3

# Preserve working Allwinner boot-image inputs.
BOARD_PREBUILT_DTBIMAGE_DIR := $(DEVICE_PATH)/prebuilt/dtb
BOARD_INCLUDE_DTB_IN_BOOTIMG := true
BOARD_PREBUILT_VENDOR_BOOTIMAGE := $(DEVICE_PATH)/prebuilt/vendor_boot.img
BOARD_BOOTIMAGE_PARTITION_SIZE := 67108864
BOARD_VENDOR_BOOTIMAGE_PARTITION_SIZE := 33554432
BOARD_FLASH_BLOCK_SIZE := 131072

# A/B with recovery inside boot.img.
AB_OTA_UPDATER := true
BOARD_USES_RECOVERY_AS_BOOT := true
TARGET_NO_RECOVERY := true
TW_HAS_NO_RECOVERY_PARTITION := true
BOARD_BUILD_SYSTEM_ROOT_IMAGE := false
BOARD_MOVE_RECOVERY_RESOURCES_TO_VENDOR_BOOT := false

# From E100 lpdump (sb_a / sb_b groups).
BOARD_SUPER_PARTITION_SIZE := 3221225472
BOARD_SUPER_PARTITION_GROUPS := sb
BOARD_SB_PARTITION_LIST := system vendor product
BOARD_SB_SIZE := 3212836864

TARGET_COPY_OUT_VENDOR := vendor
TARGET_COPY_OUT_PRODUCT := product
BOARD_VENDORIMAGE_FILE_SYSTEM_TYPE := ext4
BOARD_PRODUCTIMAGE_FILE_SYSTEM_TYPE := ext4
BOARD_USERDATAIMAGE_FILE_SYSTEM_TYPE := f2fs
TARGET_USERIMAGES_USE_EXT4 := true
TARGET_USERIMAGES_USE_F2FS := true
BOARD_USES_METADATA_PARTITION := true

# One active TWRP fstab.
TARGET_RECOVERY_FSTAB := $(DEVICE_PATH)/recovery/root/system/etc/recovery.fstab

# E100: 800x1280 and 160 DPI.
# Build 5 tests BGRA framebuffer channel order.
TARGET_SCREEN_WIDTH := 800
TARGET_SCREEN_HEIGHT := 1280
TARGET_SCREEN_DENSITY := 160
TW_THEME := portrait_hdpi
TARGET_RECOVERY_PIXEL_FORMAT := RGBX_8888

# Build 5: disable encryption code during GUI debugging.
# No FBE, metadata-decrypt, or fscrypt-policy flags.
TW_INCLUDE_CRYPTO := false

# Recovery ramdisk repacking support.
TW_INCLUDE_REPACKTOOLS := true

# Recovery utilities.
TW_INCLUDE_LPDUMP := true
TW_INCLUDE_FASTBOOTD := true
TWRP_INCLUDE_LOGCAT := true
TARGET_USES_LOGD := true
TARGET_USES_MKE2FS := true

# Preferences.
TW_EXCLUDE_TWRPAPP := false
TW_EXCLUDE_SUPERSU := 
TW_USE_TOOLBOX := true
TW_EXCLUDE_DEFAULT_USB_INIT := false
TW_EXCLUDE_MTP := true

# Internal data-media support is temporarily omitted.
# Encrypted /data cannot be used as storage in this test.

# Brightness needs live tablet-specific sysfs values.
# TW_BRIGHTNESS_PATH := "/sys/class/backlight/ACTUAL_DEVICE/brightness"
# TW_MAX_BRIGHTNESS := ACTUAL_MAX
# TW_DEFAULT_BRIGHTNESS := SAFE_DEFAULT
# OrangeFox brightness configuration
TW_MAX_BRIGHTNESS := 255
TW_DEFAULT_BRIGHTNESS := 50
