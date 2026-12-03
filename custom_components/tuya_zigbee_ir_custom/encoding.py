"""Tuya/Zosung infrared timing compression and base64 encoding."""

from __future__ import annotations

import base64
from collections.abc import Sequence
from struct import pack
from typing import Any

MAX_LITERAL_BLOCK_BYTES = 32


def compress_tuya_block(data: bytes | bytearray) -> bytes:
    """Compress raw timing bytes into Tuya literal blocks (max 32 bytes each)."""
    output = bytearray()
    index = 0
    while index < len(data):
        chunk = data[index : index + MAX_LITERAL_BLOCK_BYTES]
        # Header byte: 000 + (length - 1) for uncompressed literal blocks.
        output.append(len(chunk) - 1)
        output.extend(chunk)
        index += len(chunk)
    return bytes(output)


def encode_tuya_ir(timings: Sequence[Any]) -> str:
    """Encode IR pulse/space timings to a base64 Tuya Zosung payload.

    Accepts either flat integer microsecond values or `infrared-protocols`
    `Timing` objects exposing `high_us` and `low_us` attributes.
    """
    raw_data = bytearray()
    for timing in timings:
        if hasattr(timing, "high_us") and hasattr(timing, "low_us"):
            raw_data.extend(pack("<H", abs(int(timing.high_us))))
            raw_data.extend(pack("<H", abs(int(timing.low_us))))
        else:
            raw_data.extend(pack("<H", abs(int(timing))))

    compressed = compress_tuya_block(raw_data)
    return base64.b64encode(compressed).decode("utf-8")
