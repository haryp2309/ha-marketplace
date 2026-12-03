"""Tests for the Tuya Zigbee IR platform."""

from __future__ import annotations

from dataclasses import dataclass
from unittest.mock import MagicMock

from homeassistant.const import CONF_NAME
from homeassistant.core import HomeAssistant
from pytest_homeassistant_custom_component.common import async_mock_service

from custom_components.tuya_zigbee_ir_custom.const import (
    CONF_IEEE,
    DEFAULT_ENDPOINT_ID,
    ZOSUNG_IR_CONTROL_CLUSTER_ID,
    ZOSUNG_IR_SEND_COMMAND_ID,
)
from custom_components.tuya_zigbee_ir_custom.encoding import encode_tuya_ir
from custom_components.tuya_zigbee_ir_custom.infrared import (
    TuyaZigbeeIREmitter,
    async_setup_platform,
)


@dataclass
class FakeTiming:
    """Minimal stand-in for infrared_protocols Timing."""

    high_us: int
    low_us: int


async def test_setup_platform_normalizes_ieee(hass: HomeAssistant) -> None:
    """Verify async_setup_platform normalizes IEEE and sets entity metadata."""
    added_entities: list[TuyaZigbeeIREmitter] = []

    await async_setup_platform(
        hass,
        {
            CONF_IEEE: "AA:BB:CC:DD:EE:FF:00:11",
            CONF_NAME: "Living Room IR",
        },
        lambda entities: added_entities.extend(entities),
    )

    assert len(added_entities) == 1
    entity = added_entities[0]
    assert entity.name == "Living Room IR"
    assert entity.unique_id == "tuya_ir_aabbccddeeff0011"
    assert entity.device_info is not None
    assert ("zigbee", "aabbccddeeff0011") in entity.device_info["connections"]


async def test_send_command_calls_zha_service(hass: HomeAssistant) -> None:
    """Verify async_send_command encodes timings and calls ZHA cluster command."""
    calls = async_mock_service(hass, "zha", "issue_zigbee_cluster_command")

    entity = TuyaZigbeeIREmitter("aabbccddeeff0011", "Living Room IR")
    entity.hass = hass

    timings = [FakeTiming(9000, 4500), FakeTiming(560, 560)]
    command = MagicMock()
    command.get_raw_timings.return_value = timings

    await entity.async_send_command(command)

    assert len(calls) == 1
    assert calls[0].data == {
        "cluster_type": "in",
        "ieee": "aabbccddeeff0011",
        "endpoint_id": DEFAULT_ENDPOINT_ID,
        "cluster_id": ZOSUNG_IR_CONTROL_CLUSTER_ID,
        "command": ZOSUNG_IR_SEND_COMMAND_ID,
        "command_type": "server",
        "params": {"code": encode_tuya_ir(timings)},
    }
