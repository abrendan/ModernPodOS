/* SPDX-License-Identifier: GPL-2.0-or-later */
#ifndef MODERNPOD_ARTWORK_H
#define MODERNPOD_ARTWORK_H
#include <stdbool.h>
#include <stddef.h>
/* Apple files are read-only. Derived indexes/bitmaps live in ROCKBOX_DIR. */
bool modernpod_itunes_art(const char *track, char *out, size_t size);
#endif
