"""Tests for the HA Marketplace config flow."""

from __future__ import annotations

from homeassistant import config_entries
from homeassistant.const import CONF_NAME
from homeassistant.core import HomeAssistant
from homeassistant.data_entry_flow import FlowResultType
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.ha_marketplace.const import DEFAULT_NAME, DOMAIN


async def test_user_flow_creates_entry(hass: HomeAssistant) -> None:
    """Test completing the user config flow creates a config entry."""
    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": config_entries.SOURCE_USER}
    )
    assert result["type"] is FlowResultType.FORM
    assert result["step_id"] == "user"

    result = await hass.config_entries.flow.async_configure(
        result["flow_id"],
        user_input={CONF_NAME: DEFAULT_NAME},
    )
    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert result["title"] == DEFAULT_NAME
    assert result["data"] == {CONF_NAME: DEFAULT_NAME}


async def test_user_flow_aborts_when_already_configured(
    hass: HomeAssistant,
) -> None:
    """Test duplicate entries with the same unique ID abort."""
    existing = MockConfigEntry(
        domain=DOMAIN,
        title=DEFAULT_NAME,
        data={CONF_NAME: DEFAULT_NAME},
        unique_id=DEFAULT_NAME.lower(),
    )
    existing.add_to_hass(hass)

    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": config_entries.SOURCE_USER}
    )
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"],
        user_input={CONF_NAME: DEFAULT_NAME},
    )
    assert result["type"] is FlowResultType.ABORT
    assert result["reason"] == "already_configured"
