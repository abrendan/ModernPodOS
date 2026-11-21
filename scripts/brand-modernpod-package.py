#!/usr/bin/env python3
"""Normalize installed product filenames after the upstream ZIP builder."""
import sys
import zipfile
from pathlib import Path

ALIASES = {
    "rockbox_failsafe": "modernpod_failsafe",
    "rockbox_default_icons": "modernpod_default_icons",
    "rockbox-fonts.config": "modernpod-fonts.config",
    "rockbox-info.txt": "modernpod-info.txt",
    "rockbox.map": "modernpod.map",
}


def branded_name(name):
    for original, replacement in ALIASES.items():
        name = name.replace(original, replacement)
    return name


def package(source, output):
    with zipfile.ZipFile(source) as old, zipfile.ZipFile(
        output, "w", compression=zipfile.ZIP_DEFLATED
    ) as new:
        seen = set()
        for info in old.infolist():
            # This demo exists to animate the old product wordmark. It is not
            # part of the branded OS; keep its source and copyright intact.
            if info.filename == ".modernpodloader/rocks/demos/bounce.rock":
                continue
            name = branded_name(info.filename)
            if not name.startswith(".modernpodloader/"):
                raise ValueError(f"Unexpected install path: {name}")
            if "rockbox" in name.lower():
                raise ValueError(f"Unbranded installed filename: {name}")
            if name in seen:
                raise ValueError(f"Duplicate installed filename: {name}")
            seen.add(name)
            data = old.read(info)
            if name == ".modernpodloader/tagnavi.config":
                # Keep the parser signature, but fix installed paths and
                # make the native music library's labels easier to scan.
                data = data.replace(b"/.rockbox/", b"/.modernpodloader/")
                for original, replacement in (
                    (b'%menu_start "main" "Database"', b'%menu_start "main" "Music Library"'),
                    (b'"Album Artist" ->', b'"Album Artists" ->'),
                    (b'"Artist"   ->', b'"Artists"  ->'),
                    (b'"Album"    ->', b'"Albums"   ->'),
                    (b'"First Letter" ==>', b'"A-Z Jump" ==>'),
                    (b'"Tracks by"   ==>', b'"Songs"       ==>'),
                    (b'"Filename" -> basename', b'"By Filename" -> basename'),
                    (b'"Title" -> title', b'"All Songs" -> title'),
                ):
                    data = data.replace(original, replacement)
            if name.endswith((".cfg", ".wps", ".sbs", ".fms", ".wrs", ".config")):
                for original, replacement in ALIASES.items():
                    data = data.replace(original.encode(), replacement.encode())
            info.filename = name
            new.writestr(info, data)
        if ".modernpodloader/modernpodos.ipod" not in seen:
            raise ValueError("Missing native ModernPod OS firmware")
        if any(f".modernpodloader/fonts/{height}-ModernPod-Sans.fnt" in seen
               for height in (16, 22)):
            root = Path(__file__).resolve().parents[1]
            license_text = (
                "ModernPod Sans: DejaVu Sans + GNU Unifont fallback.\n\n" +
                (root / "assets/fonts/DejaVu-COPYING.txt").read_text() + "\n\n" +
                (root / "assets/fonts/FONT-SOURCES.md").read_text() + "\n\n" +
                (root / "assets/fonts/Unifont-LICENSE.txt").read_text() + "\n\n" +
                (root / "rockbox-firmware/docs/COPYING").read_text() + "\n\n" +
                (root / "rockbox-firmware/fonts/COPYING").read_text())
            new.writestr(".modernpodloader/fonts/ModernPod-Sans-LICENSES.txt",
                         license_text)
        if any(name.startswith(".modernpodloader/wps/modernpodos-liquid-glass/")
               for name in seen):
            root = Path(__file__).resolve().parents[1]
            new.writestr(".modernpodloader/themes/modernpod-licenses/Yosemite-LICENSE.txt",
                         (root / "assets/wallpapers/Yosemite-LICENSE.txt").read_bytes())
    print(f"Branded runtime package: {output}")


if __name__ == "__main__":
    package(Path(sys.argv[1]), Path(sys.argv[2]))
