"""Unit tests for Tuya Zosung IR payload compression and encoding."""

from __future__ import annotations

import base64
import importlib.util
import unittest
from dataclasses import dataclass
from pathlib import Path

try:
    from custom_components.tuya_zigbee_ir_custom.encoding import (
        compress_tuya_block,
        encode_tuya_ir,
    )
except ModuleNotFoundError:
    _ENCODING_PATH = (
        Path(__file__).resolve().parent.parent
        / "custom_components"
        / "tuya_zigbee_ir_custom"
        / "encoding.py"
    )
    _SPEC = importlib.util.spec_from_file_location("encoding", _ENCODING_PATH)
    assert _SPEC is not None and _SPEC.loader is not None
    _MOD = importlib.util.module_from_spec(_SPEC)
    _SPEC.loader.exec_module(_MOD)
    compress_tuya_block = _MOD.compress_tuya_block
    encode_tuya_ir = _MOD.encode_tuya_ir


@dataclass
class FakeTiming:
    """Minimal stand-in for infrared_protocols Timing."""

    high_us: int
    low_us: int


class TestEncoding(unittest.TestCase):
    """Verify Tuya literal-block compression and base64 encoding."""

    def test_compress_empty(self) -> None:
        """Empty byte input compresses to empty bytes."""
        self.assertEqual(compress_tuya_block(b""), b"")

    def test_compress_single_short_block(self) -> None:
        """Data under 32 bytes produces one block with length - 1 header."""
        payload = b"\x01\x02\x03\x04"
        self.assertEqual(compress_tuya_block(payload), b"\x03" + payload)

    def test_compress_exact_32_bytes(self) -> None:
        """Exactly 32 bytes produces a single block with header 31."""
        payload = bytes(range(32))
        self.assertEqual(compress_tuya_block(payload), b"\x1f" + payload)

    def test_compress_multi_chunk(self) -> None:
        """Data longer than 32 bytes splits into 32-byte blocks plus remainder."""
        payload = bytes(range(40))
        expected = b"\x1f" + payload[:32] + b"\x07" + payload[32:]
        self.assertEqual(compress_tuya_block(payload), expected)

    def test_encode_flat_and_timing_objects_match(self) -> None:
        """Flat int timings (including negatives) match Timing objects."""
        flat = [9000, -4500, 560, -560]
        objects = [FakeTiming(9000, 4500), FakeTiming(560, 560)]

        encoded_flat = encode_tuya_ir(flat)
        encoded_objects = encode_tuya_ir(objects)

        self.assertEqual(encoded_flat, encoded_objects)
        decoded = base64.b64decode(encoded_flat)
        # 4 uint16 values = 8 bytes -> header byte 7 followed by 8 little-endian bytes.
        self.assertEqual(len(decoded), 9)
        self.assertEqual(decoded[0], 7)


if __name__ == "__main__":
    unittest.main()
