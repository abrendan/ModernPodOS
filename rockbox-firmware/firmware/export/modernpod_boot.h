/* SPDX-License-Identifier: GPL-2.0-or-later */
#ifndef MODERNPOD_BOOT_H
#define MODERNPOD_BOOT_H

#include <stdbool.h>

/* No persistent boot preference is changed by these operations. */
bool modernpod_request_official_boot(void);
bool modernpod_cancel_official_boot(void);
/* 1: consumed and flushed; 0: absent; -1: invalid or could not be cleared. */
int modernpod_consume_official_boot(void);

enum modernpod_boot_target {
    MODERNPOD_BOOT_OS = 0,
    MODERNPOD_BOOT_APPLE = 1,
    MODERNPOD_BOOT_ROCKBOX = 2,
    MODERNPOD_BOOT_DISK = 3 /* One-time only; never a saved default. */
};
int modernpod_boot_default(void);
bool modernpod_set_boot_default(int target);
/* Hold always selects ModernPod OS for either alternative default. */
int modernpod_boot_select(int target, bool hold);
int modernpod_boot_resolve(int target, bool hold, int official_once, int rockbox_once);
bool modernpod_request_rockbox_boot(void);
bool modernpod_cancel_rockbox_boot(void);
int modernpod_consume_rockbox_boot(void);
bool modernpod_request_disk_boot(void);
bool modernpod_cancel_disk_boot(void);
int modernpod_consume_disk_boot(void);
int modernpod_boot_resolve_disk(int target, bool hold, int official_once,
                               int rockbox_once, int disk_once);

#endif
