"""Tests for the HA Tuya Zigbee IR config flow."""

from __future__ import annotations

import pytest
from homeassistant import config_entries
from homeassistant.const import CONF_NAME
from homeassistant.core import HomeAssistant
from homeassistant.data_entry_flow import FlowResultType
from homeassistant.helpers import device_registry as dr
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.tuya_zigbee_ir_custom.const import (
    CONF_DEVICE_ID,
    CONF_IEEE,
    DOMAIN,
    ZHA_DOMAIN,
)

pytestmark = pytest.mark.usefixtures("mock_zha_dependency")


async def test_user_flow_select_zha_device(hass: HomeAssistant) -> None:
    """Test selecting a ZHA device extracts its IEEE and creates an entry."""
    zha_entry = MockConfigEntry(domain=ZHA_DOMAIN, title="Zigbee")
    zha_entry.add_to_hass(hass)

    device_registry = dr.async_get(hass)
    zha_device = device_registry.async_get_or_create(
        config_entry_id=zha_entry.entry_id,
        connections={(dr.CONNECTION_ZIGBEE, "aa:bb:cc:dd:ee:ff:00:11")},
        name="Living Room Blaster",
    )

    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": config_entries.SOURCE_USER}
    )
    assert result["type"] is FlowResultType.FORM
    assert result["step_id"] == "user"

    result = await hass.config_entries.flow.async_configure(
        result["flow_id"],
        user_input={CONF_DEVICE_ID: zha_device.id},
    )
    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert result["title"] == "Living Room Blaster"
    assert result["data"] == {
        CONF_IEEE: "aabbccddeeff0011",
        CONF_NAME: "Living Room Blaster",
    }


async def test_user_flow_manual_ieee(hass: HomeAssistant) -> None:
    """Test entering a manual IEEE address normalizes it and creates an entry."""
    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": config_entries.SOURCE_USER}
    )
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"],
        user_input={
            CONF_IEEE: "AA:BB:CC:DD:EE:FF:00:11",
            CONF_NAME: "Bedroom IR",
        },
    )
    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert result["title"] == "Bedroom IR"
    assert result["data"] == {
        CONF_IEEE: "aabbccddeeff0011",
        CONF_NAME: "Bedroom IR",
    }


async def test_user_flow_invalid_ieee(hass: HomeAssistant) -> None:
    """Test entering an invalid IEEE address shows a validation error."""
    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": config_entries.SOURCE_USER}
    )
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"],
        user_input={CONF_IEEE: "not-valid"},
    )
    assert result["type"] is FlowResultType.FORM
    assert result["errors"] == {CONF_IEEE: "invalid_ieee"}


async def test_user_flow_missing_input(hass: HomeAssistant) -> None:
    """Test submitting neither a ZHA device nor an IEEE address shows an error."""
    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": config_entries.SOURCE_USER}
    )
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"],
        user_input={},
    )
    assert result["type"] is FlowResultType.FORM
    assert result["errors"] == {"base": "missing_device_or_ieee"}


async def test_user_flow_duplicate_aborts(hass: HomeAssistant) -> None:
    """Test configuring the same Zigbee IEEE twice aborts."""
    existing = MockConfigEntry(
        domain=DOMAIN,
        title="Living Room IR",
        data={CONF_IEEE: "aabbccddeeff0011", CONF_NAME: "Living Room IR"},
        unique_id="aabbccddeeff0011",
    )
    existing.add_to_hass(hass)

    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": config_entries.SOURCE_USER}
    )
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"],
        user_input={CONF_IEEE: "AA:BB:CC:DD:EE:FF:00:11"},
    )
    assert result["type"] is FlowResultType.ABORT
    assert result["reason"] == "already_configured"
