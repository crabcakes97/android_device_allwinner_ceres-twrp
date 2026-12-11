# Tibuta MasterPad E100 / Allwinner A133
# TWRP and future OrangeFox product configurations

PRODUCT_MAKEFILES := \
    $(LOCAL_DIR)/twrp_ceres.mk \
    $(LOCAL_DIR)/omni_ceres.mk

COMMON_LUNCH_CHOICES := \
    twrp_ceres-user \
    twrp_ceres-userdebug \
    twrp_ceres-eng \
    omni_ceres-user \
    omni_ceres-userdebug \
    omni_ceres-eng
