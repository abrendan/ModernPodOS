#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-2.0-or-later
# Create a theme-only archive. Never replaces firmware or flashes a device.
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
version="${MODERNPOD_VERSION:-$(cat "$root/VERSION")}"
python3 "$root/scripts/generate-modernpod-logo.py"
read -ra variants <<< "$(python3 -c "import runpy; print(' '.join(runpy.run_path('$root/scripts/generate-modernpod-logo.py')['THEMES']))")"
for target in ipodvideo ipod6g ipodnano3g; do
    parser="$root/generated-artifacts/rockbox/$target-checkwps/checkwps.$target"
    # Incremental rebuild is essential when the fork adds a skin tag. Merely
    # finding an old executable can reject valid new skins or validate the
    # wrong grammar. The build wrapper supplies the host-tool adaptations.
    bash "$root/scripts/rockbox-build.sh" "$target" checkwps
done

stage="$root/generated-artifacts/modernpod-theme-package"
archive="$root/generated-artifacts/modernpodos-themes-$version.zip"
mkdir -p "$stage/.modernpodloader"/{wps,themes,fonts,icons,backdrops}
(
    cd "$root/generated-artifacts/rockbox/ipodvideo-checkwps"
    "$root/rockbox-firmware/wps/wpsbuild.pl" \
        --root="$root/rockbox-firmware" --modelname=ipodvideo \
        --tempdir="$stage/.modernpodloader" --rbdir=.modernpodloader \
        "$root/rockbox-firmware/wps/WPSLIST" -DIPOD_VIDEO
)
# Check the installed filenames: source filenames have resolution suffixes,
# which otherwise make the native parser look in the wrong bitmap directory.
for target in ipodvideo ipod6g ipodnano3g; do
    parser="$root/generated-artifacts/rockbox/$target-checkwps/checkwps.$target"
    for variant in "${variants[@]}"; do
        "$parser" "$stage/.modernpodloader/wps/modernpodos-$variant."{wps,sbs}
    done
done
for variant in "${variants[@]}"; do
    cmp "$root/rockbox-firmware/wps/modernpodos-$variant.320x240x16.wps" \
        "$stage/.modernpodloader/wps/modernpodos-$variant.wps"
    test -s "$stage/.modernpodloader/themes/modernpodos-$variant.cfg"
    cmp "$root/rockbox-firmware/wps/modernpodos-$variant.320x240x16.sbs" \
        "$stage/.modernpodloader/wps/modernpodos-$variant.sbs"
    for image in "$root/rockbox-firmware/wps/modernpodos-$variant/"*.bmp; do
        [[ "${image##*/}" == photo-* ]] && continue # Native Photo assets are not installed here.
        cmp "$image" "$stage/.modernpodloader/wps/modernpodos-$variant/$(basename "$image")"
    done
done
test -s "$stage/.modernpodloader/fonts/22-ModernPod-Sans.fnt"
test -s "$stage/.modernpodloader/fonts/16-ModernPod-Sans.fnt"

licenses="$stage/.modernpodloader/themes/modernpod-licenses"
mkdir -p "$licenses"
cp "$root/rockbox-firmware/docs/COPYING" "$licenses/GPL-2.0.txt"
cp "$root/rockbox-firmware/fonts/COPYING" "$licenses/fonts-COPYING.txt"
cp "$root/assets/fonts/DejaVu-COPYING.txt" "$licenses/"
cp "$root/assets/fonts/Unifont-LICENSE.txt" "$licenses/"
cp "$root/assets/wallpapers/Yosemite-LICENSE.txt" "$licenses/"
python3 "$root/scripts/installer_config.py" themes "$version" "$stage/installer.config"

rm -f "$archive"
members=()
for variant in "${variants[@]}"; do
    members+=(".modernpodloader/themes/modernpodos-$variant.cfg"
              ".modernpodloader/wps/modernpodos-$variant.wps"
              ".modernpodloader/wps/modernpodos-$variant.sbs")
    for image in "$stage/.modernpodloader/wps/modernpodos-$variant/"*.bmp; do
        [[ "${image##*/}" == photo-* ]] && continue # 220x176 assets belong in the Photo kit.
        members+=("${image#"$stage/"}")
    done
done
(
    cd "$stage"
    zip -q "$archive" \
        installer.config \
        "${members[@]}" \
        .modernpodloader/fonts/22-ModernPod-Sans.fnt \
        .modernpodloader/fonts/16-ModernPod-Sans.fnt \
        .modernpodloader/themes/modernpod-licenses/*
)
printf 'Theme-only pack: %s\n' "$archive"
