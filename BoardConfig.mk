# Tibuta MasterPad E100 (ceres)
# Allwinner A133 / sun50iw10p1
# TWRP 12.1 - Recovery in BOOT

DEVICE_PATH := device/tibuta/ceres

# Platform and CPU
TARGET_BOARD_PLATFORM := ceres
TARGET_BOOTLOADER_BOARD_NAME := ceres
TARGET_NO_BOOTLOADER := true

# Stock Android uses 32-bit userspace
# The A133 CPU cores are Cortex-A53
TARGET_ARCH := arm
TARGET_ARCH_VARIANT := armv7-a-neon
TARGET_CPU_ABI := armeabi-v7a
TARGET_CPU_ABI2 := armeabi
TARGET_CPU_VARIANT := generic
TARGET_CPU_VARIANT_RUNTIME := cortex-a53
TARGET_USES_64_BIT_BINDER := true

# 64-bit stock kernel
TARGET_KERNEL_ARCH := arm64
TARGET_KERNEL_HEADER_ARCH := arm64
TARGET_PREBUILT_KERNEL := $(DEVICE_PATH)/prebuilt/kernel
BOARD_KERNEL_IMAGE_NAME := Image

# Stock boot image: Android header v3
# Legacy LZ4 ramdisk, 4096-byte pages
BOARD_BOOT_HEADER_VERSION := 3
BOARD_BOOTIMG_HEADER_VERSION := 3
BOARD_KERNEL_PAGESIZE := 4096
BOARD_RAMDISK_USE_LZ4 := true
BOARD_MKBOOTIMG_ARGS += --header_version 3

# Preserve the working Allwinner prebuilts
BOARD_PREBUILT_DTBIMAGE_DIR := $(DEVICE_PATH)/prebuilt/dtb
BOARD_INCLUDE_DTB_IN_BOOTIMG := true
BOARD_PREBUILT_VENDOR_BOOTIMAGE := $(DEVICE_PATH)/prebuilt/vendor_boot.img

# Physical partition sizes
BOARD_BOOTIMAGE_PARTITION_SIZE := 67108864
BOARD_VENDOR_BOOTIMAGE_PARTITION_SIZE := 33554432
BOARD_FLASH_BLOCK_SIZE := 131072

# A/B slots - recovery lives in BOOT
AB_OTA_UPDATER := true
BOARD_USES_RECOVERY_AS_BOOT := true
TARGET_NO_RECOVERY := true
TW_HAS_NO_RECOVERY_PARTITION := true
BOARD_BUILD_SYSTEM_ROOT_IMAGE := false
BOARD_MOVE_RECOVERY_RESOURCES_TO_VENDOR_BOOT := false

# Dynamic partitions from stock lpdump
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

# Actual active recovery fstab
TARGET_RECOVERY_FSTAB := $(DEVICE_PATH)/recovery/root/system/etc/recovery.fstab

# Display: 800x1280 at 160 DPI
# HDPI is the appropriate TWRP resolution theme
TARGET_SCREEN_WIDTH := 800
TARGET_SCREEN_HEIGHT := 1280
TARGET_SCREEN_DENSITY := 160
TW_THEME := portrait_hdpi

# Experimental fix for garbled framebuffer colors
TARGET_RECOVERY_PIXEL_FORMAT := BGRA_8888

# Android 11 file-based encryption
TW_INCLUDE_CRYPTO := false 
TW_INCLUDE_CRYPTO_FBE := true
TW_INCLUDE_FBE_METADATA_DECRYPT := true
TW_USE_FSCRYPT_POLICY := 2

# Internal storage is /data/media
RECOVERY_SDCARD_ON_DATA := true

# Install Recovery Ramdisk / image repacking
TW_INCLUDE_REPACKTOOLS := true

# Dynamic partition and recovery tools
TW_INCLUDE_LPDUMP := true
TW_INCLUDE_FASTBOOTD := true
TWRP_INCLUDE_LOGCAT := true
TARGET_USES_LOGD := true
TARGET_USES_MKE2FS := true

# TWRP preferences
TW_EXCLUDE_TWRPAPP := false 
TW_EXCLUDE_SUPERSU := true
TW_USE_TOOLBOX := true
TW_EXCLUDE_DEFAULT_USB_INIT := false
TW_EXCLUDE_MTP := true 

# Brightness requires the tablet's live sysfs path
# I'm Lazy Don't Feel like it Yet.
# TW_BRIGHTNESS_PATH := "/sys/class/backlight/DEVICE/brightness"
# TW_MAX_BRIGHTNESS := VALUE
# TW_DEFAULT_BRIGHTNESS := VALUE
