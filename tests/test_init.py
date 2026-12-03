"""Tests for HA Marketplace setup, sensor entity, and unload."""

from __future__ import annotations

from homeassistant.config_entries import ConfigEntryState
from homeassistant.const import CONF_NAME
from homeassistant.core import HomeAssistant
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.ha_marketplace.const import DEFAULT_NAME, DOMAIN


async def test_setup_sensor_and_unload(hass: HomeAssistant) -> None:
    """Test setting up the integration, reading the status sensor, and unloading."""
    entry = MockConfigEntry(
        domain=DOMAIN,
        title=DEFAULT_NAME,
        data={CONF_NAME: DEFAULT_NAME},
        unique_id=DEFAULT_NAME.lower(),
    )
    entry.add_to_hass(hass)

    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()

    assert entry.state is ConfigEntryState.LOADED

    state = hass.states.get("sensor.ha_marketplace_status")
    assert state is not None
    assert state.state == "ok"

    assert await hass.config_entries.async_unload(entry.entry_id)
    await hass.async_block_till_done()

    assert entry.state is ConfigEntryState.NOT_LOADED
