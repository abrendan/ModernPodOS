/* SPDX-License-Identifier: GPL-2.0-or-later */
#ifndef MODERNPOD_SCRUB_H
#define MODERNPOD_SCRUB_H
#include <stdbool.h>
#include <stdint.h>
struct modernpod_scrub {
    bool active, dirty;
    uint32_t target, length, last_input;
};
bool modernpod_scrub_begin(struct modernpod_scrub *, uint32_t position,
                          uint32_t length, uint32_t now);
void modernpod_scrub_move(struct modernpod_scrub *, int direction,
                         uint32_t step, uint32_t now);
bool modernpod_scrub_finish(struct modernpod_scrub *, bool accept, uint32_t *seek);
bool modernpod_scrub_tick(struct modernpod_scrub *, uint32_t now,
                         uint32_t settle, uint32_t timeout, uint32_t *seek);
void modernpod_scrub_follow(struct modernpod_scrub *, uint32_t position);
#endif
