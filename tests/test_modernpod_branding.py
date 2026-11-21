"""Product rename and matching bootloader installation contract."""
from pathlib import Path
import re
import hashlib
import runpy
import subprocess
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = runpy.run_path(str(ROOT / "scripts/installer_config.py"))
TARGETS = MANIFEST["TARGETS"]


class ModernPodBrandingTests(unittest.TestCase):
    def test_all_targets_use_the_new_boot_path_and_matching_loader(self):
        import json
        policy = json.loads((ROOT/"assets/installer/bootloader-requirements.json").read_text())
        for target in TARGETS:
            with self.subTest(target=target):
                config = (ROOT/f"rockbox-firmware/firmware/export/config/{target}.h").read_text()
                self.assertIn('#define BOOTDIR "/.modernpodloader"', config)
                self.assertIn('#define BOOTFILE "modernpodos." BOOTFILE_EXT', config)
                self.assertEqual(policy[target], "0.10.0")
                metadata = json.loads(MANIFEST["config"]("device-kit", "0.10.0", target))
                self.assertEqual(metadata["product"], "ModernPod OS")
                self.assertEqual(metadata["firmware_directory"], ".modernpodloader")
                self.assertEqual(metadata["firmware_file"], "modernpodos.ipod")
                self.assertEqual(metadata["minimum_bootloader_version"], "0.10.0")

    def test_public_sources_and_filenames_have_no_previous_product_name(self):
        if (ROOT/".git").exists():
            result = subprocess.check_output(
                ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
                cwd=ROOT).decode().split("\0")
        else:
            # Matching source tarballs can be tested without a Git checkout.
            result = (ROOT/"SOURCE-FILES.txt").read_text().splitlines()
        legacy = re.compile("pod" + "things?", re.IGNORECASE)
        for name in set(result):
            path = ROOT/name
            if not name or not path.is_file():
                continue  # Deleted paths remain in the index before commit.
            self.assertIsNone(legacy.search(name), name)
            data = path.read_bytes()
            if b"\0" in data:
                continue
            try:
                text = data.decode("utf-8")
            except UnicodeDecodeError:
                continue
            self.assertIsNone(legacy.search(text), name)

    def test_installer_link_and_nano_exception_are_documented(self):
        for name in ("README.md", "docs/INSTALLATION.md",
                     "docs/IPOD-PHOTO.md", "docs/INSTALLER.md"):
            text = (ROOT/name).read_text()
            self.assertIn("https://modernpod.abrendan.dev", text)
        installation = (ROOT/"docs/INSTALLATION.md").read_text()
        self.assertIn("Nano 3G is not supported by the ModernPod OS Installer", installation)
        self.assertIn("0.10.0", (ROOT/"docs/MIGRATION.md").read_text())

    def test_original_logo_shapes_and_colors_are_retained(self):
        logo = ET.parse(ROOT/"assets/branding/modernpod.svg")
        ns = "{http://www.w3.org/2000/svg}"
        fills = {node.attrib.get("fill") for node in logo.iter()}
        self.assertIn("#FFFAF1", fills)  # Warm off-white wheel, not flat white.
        stops = {node.attrib.get("stop-color") for node in logo.iter(ns+"stop")}
        self.assertIn("#FBF6EE", stops)  # Cream body gradient.
        self.assertIn("#D9CCF2", stops)  # Lavender body gradient.
        root = logo.getroot()
        for child in list(root):
            if child.tag in (ns+"title", ns+"desc"):
                root.remove(child)
        self.assertEqual(
            hashlib.sha256(ET.tostring(root)).hexdigest(),
            "33b48350368b57ff52061d29774ef7ecbb8fb40ba0f97a973aad4e71714d5cd4",
            "Product renaming must not change the logo artwork.")
