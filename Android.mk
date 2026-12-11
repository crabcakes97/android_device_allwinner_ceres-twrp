LOCAL_PATH := $(call my-dir)
ifeq ($(TARGET_DEVICE),ceres)
include $(call all-makefiles-under,$(LOCAL_PATH))
endif
