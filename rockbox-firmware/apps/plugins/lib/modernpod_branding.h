/* Product labels only; keep upstream attribution and protocol identifiers. */
#ifndef MODERNPOD_BRANDING_H
#define MODERNPOD_BRANDING_H
#include "config.h"
#ifdef MODERNPOD_OS
#define PT_OS_NAME "ModernPod OS"
#define PT_CLIENT_NAME "ModernPodOS"
#define PT_PRIVATE_DIR ".modernpodloader"
#else
#define PT_OS_NAME "Rockbox"
#define PT_CLIENT_NAME "Rockbox"
#define PT_PRIVATE_DIR ".rockbox"
#endif
#endif
