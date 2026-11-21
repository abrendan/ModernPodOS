# ModernPod OS 0.10.0 migration

The full product rename changes the on-device firmware and resource paths.
This is not a theme-only update.

## New installation contract

| Item | New value |
| --- | --- |
| Product | `ModernPod OS` |
| Firmware directory | `.modernpodloader` |
| Firmware image | `modernpodos.ipod` |
| Full boot path | `/.modernpodloader/modernpodos.ipod` |
| Minimum bootloader, all models | `0.10.0` |
| Theme prefix | `modernpodos-` |
| Custom font family | `ModernPod Sans` |
| Installer website | https://modernpod.abrendan.dev |

Hardware target identifiers, Apple image checksums/model signatures and
standard Rockbox's separate `/.rockbox/rockbox.ipod` path are unchanged.

## Users

1. Back up your music and existing installation, including settings.
2. Video, Classic and Photo/Color users should obtain the **ModernPod OS
   Installer** from https://modernpod.abrendan.dev. It must support the new
   product name and installation contract before installing this release.
3. Stage the complete model-matching firmware package in `.modernpodloader`,
   including fonts, codecs, themes and plugins.
4. Install the matching 0.10.0 bootloader using the model-specific procedure.
   An older bootloader cannot find the new firmware path.
5. Safely eject and verify startup before removing any prior installation.

Nano 3G is **not supported by the desktop installer**. Its manual firmware
staging and Nano-specific dualboot DFU steps remain in
[installation and recovery](INSTALLATION.md#nano-3g-a1236). They also require
the new Nano bootloader and complete renamed firmware.

Do not format the music volume, delete Apple's firmware, mix hardware targets,
or flash the main firmware image as a bootloader.

## Separate installer project

- Accept the product name `ModernPod OS` and the existing manifest schema.
- Read new directory/filename values from `installer.config`; do not hardcode
  the previous product layout.
- All firmware-bearing manifests require bootloader 0.10.0. Unknown installed
  bootloaders cannot qualify for a firmware-only migration.
- Install the complete new resource tree before replacing a bootloader.
- Preserve the previous installation as a recovery/backup copy until the user
  has verified a successful boot. Do not delete user music or Apple artwork.
- Saved theme paths use `modernpodos-` filenames and `ModernPod-Sans` fonts.
  Do not blindly copy an old config with absolute paths into the new layout;
  preserve a backup and migrate recognized bundled-theme paths explicitly.
- Preserve user-created playlists, bookmarks, recordings and other user data
  from the previous resource tree. Migrate their resource-folder references
  where needed; never discard them as if they were generated cache files.
- Do not copy previous plugins or derived Cover Flow/artwork caches into the
  new installation. Install matching plugins and regenerate caches.

The installer itself is maintained separately; changing this firmware
repository does not update or publish that application or its website.
