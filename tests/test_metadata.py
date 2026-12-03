"""Metadata and Marketplace compliance tests using Python stdlib only."""

from __future__ import annotations

import json
import re
import struct
import unittest
from pathlib import Path
from typing import Any

ROOT_DIR = Path(__file__).resolve().parent.parent
CUSTOM_COMPONENTS_DIR = ROOT_DIR / "custom_components"
DOMAIN = "tuya_zigbee_ir_custom"
INTEGRATION_DIR = CUSTOM_COMPONENTS_DIR / DOMAIN

DEPRECATED_HACS_KEYS = {"render_readme", "domains", "iot_class"}
REQUIRED_MANIFEST_KEYS = {
    "domain",
    "name",
    "codeowners",
    "documentation",
    "iot_class",
    "issue_tracker",
    "version",
}
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?$")


def _iter_strings(obj: Any) -> list[str]:
    """Collect all string values recursively from a JSON-like structure."""
    if isinstance(obj, str):
        return [obj]
    if isinstance(obj, dict):
        result: list[str] = []
        for value in obj.values():
            result.extend(_iter_strings(value))
        return result
    if isinstance(obj, list):
        result = []
        for item in obj:
            result.extend(_iter_strings(item))
        return result
    return []


class TestMetadata(unittest.TestCase):
    """Validate Marketplace and hassfest repository metadata."""

    def test_single_integration_directory(self) -> None:
        """HACS/Marketplace requires exactly one integration directory."""
        subdirs = [
            path.name
            for path in CUSTOM_COMPONENTS_DIR.iterdir()
            if path.is_dir() and path.name != "__pycache__"
        ]
        self.assertEqual(subdirs, [DOMAIN])

    def test_hacs_json(self) -> None:
        """Verify hacs.json exists, has a name, and uses no deprecated keys."""
        hacs_path = ROOT_DIR / "hacs.json"
        self.assertTrue(hacs_path.is_file(), "hacs.json must exist at repository root")

        data = json.loads(hacs_path.read_text(encoding="utf-8"))
        self.assertIsInstance(data, dict)
        self.assertIsInstance(data.get("name"), str)
        self.assertTrue(data["name"].strip(), "hacs.json name must be non-empty")

        found_deprecated = DEPRECATED_HACS_KEYS & set(data.keys())
        self.assertEqual(
            found_deprecated,
            set(),
            f"Deprecated keys in hacs.json: {sorted(found_deprecated)}",
        )

    def test_manifest_json(self) -> None:
        """Verify manifest.json required fields, ZHA dep, and hassfest key order."""
        manifest_path = INTEGRATION_DIR / "manifest.json"
        self.assertTrue(manifest_path.is_file(), "manifest.json must exist")

        data = json.loads(manifest_path.read_text(encoding="utf-8"))
        self.assertIsInstance(data, dict)
        self.assertEqual(data.get("domain"), DOMAIN)
        self.assertIn("zha", data.get("dependencies", []))

        missing = REQUIRED_MANIFEST_KEYS - set(data.keys())
        self.assertEqual(missing, set(), f"Missing manifest keys: {sorted(missing)}")

        keys = list(data.keys())
        self.assertGreaterEqual(len(keys), 2)
        self.assertEqual(keys[0], "domain", "First manifest key must be 'domain'")
        self.assertEqual(keys[1], "name", "Second manifest key must be 'name'")
        remaining = keys[2:]
        self.assertEqual(
            remaining,
            sorted(remaining),
            "Keys after 'domain' and 'name' must be sorted alphabetically",
        )

        self.assertRegex(
            str(data["version"]),
            SEMVER_RE,
            "manifest.json version must follow semantic versioning",
        )

    def test_brand_icon_png(self) -> None:
        """Verify local brand/icon.png exists and is a valid 256x256 PNG."""
        icon_path = INTEGRATION_DIR / "brand" / "icon.png"
        self.assertTrue(icon_path.is_file(), "brand/icon.png must exist")

        header = icon_path.read_bytes()[:24]
        self.assertEqual(header[:8], b"\x89PNG\r\n\x1a\n")
        width, height = struct.unpack("!II", header[16:24])
        self.assertEqual((width, height), (256, 256))

    def test_translations_parity_if_present(self) -> None:
        """Verify strings.json and translations/en.json match when present."""
        strings_path = INTEGRATION_DIR / "strings.json"
        en_path = INTEGRATION_DIR / "translations" / "en.json"

        if not strings_path.exists() and not en_path.exists():
            return

        self.assertTrue(strings_path.is_file(), "strings.json must exist")
        self.assertTrue(en_path.is_file(), "translations/en.json must exist")

        strings_data = json.loads(strings_path.read_text(encoding="utf-8"))
        en_data = json.loads(en_path.read_text(encoding="utf-8"))

        self.assertEqual(strings_data, en_data)

        for value in _iter_strings(strings_data):
            self.assertNotIn(
                "[%key:",
                value,
                "Custom integrations should not use Core [%key:...] references",
            )


if __name__ == "__main__":
    unittest.main()
