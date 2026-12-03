"""Constants and helpers for the HA Tuya Zigbee IR Integration."""

from __future__ import annotations

DOMAIN = "tuya_zigbee_ir_custom"
ZHA_DOMAIN = "zha"
CONF_DEVICE_ID = "device_id"
CONF_IEEE = "ieee"
DEFAULT_NAME = "Tuya IR"

DEFAULT_ENDPOINT_ID = 1
ZOSUNG_IR_CONTROL_CLUSTER_ID = 0xE004
ZOSUNG_IR_SEND_COMMAND_ID = 2

_HEX_DIGITS = frozenset("0123456789abcdef")


def normalize_ieee(ieee: str) -> str:
    """Normalize a Zigbee IEEE address to 16 lowercase hex characters."""
    return ieee.lower().replace(":", "").replace("-", "").replace(" ", "")


def is_valid_ieee(ieee: str) -> bool:
    """Return True if the normalized IEEE string is 16 hex characters."""
    return len(ieee) == 16 and all(ch in _HEX_DIGITS for ch in ieee)
