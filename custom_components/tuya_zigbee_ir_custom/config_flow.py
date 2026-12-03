"""Config flow for the HA Tuya Zigbee IR Integration."""

from __future__ import annotations

from typing import Any

import voluptuous as vol
from homeassistant.config_entries import ConfigFlow, ConfigFlowResult
from homeassistant.const import CONF_NAME
from homeassistant.helpers import device_registry as dr
from homeassistant.helpers import selector

from .const import (
    CONF_DEVICE_ID,
    CONF_IEEE,
    DEFAULT_NAME,
    DOMAIN,
    ZHA_DOMAIN,
    is_valid_ieee,
    normalize_ieee,
)

STEP_USER_DATA_SCHEMA = vol.Schema(
    {
        vol.Optional(CONF_DEVICE_ID): selector.DeviceSelector(
            selector.DeviceSelectorConfig(integration=ZHA_DOMAIN)
        ),
        vol.Optional(CONF_IEEE): selector.TextSelector(),
        vol.Optional(CONF_NAME): selector.TextSelector(),
    }
)


def _extract_ieee_from_device(device: dr.DeviceEntry) -> str | None:
    """Extract and normalize a Zigbee IEEE address from a device entry."""
    for conn_type, conn_value in device.connections:
        if conn_type == dr.CONNECTION_ZIGBEE:
            normalized = normalize_ieee(conn_value)
            if is_valid_ieee(normalized):
                return normalized

    for id_domain, id_value in device.identifiers:
        if id_domain == ZHA_DOMAIN:
            normalized = normalize_ieee(id_value)
            if is_valid_ieee(normalized):
                return normalized

    return None


class TuyaZigbeeIRConfigFlow(ConfigFlow, domain=DOMAIN):
    """Handle a config flow for HA Tuya Zigbee IR Integration."""

    VERSION = 1

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Handle the initial configuration step."""
        errors: dict[str, str] = {}

        if user_input is not None:
            device_id = user_input.get(CONF_DEVICE_ID)
            raw_ieee = (user_input.get(CONF_IEEE) or "").strip()
            custom_name = (user_input.get(CONF_NAME) or "").strip()
            ieee = ""
            default_name = DEFAULT_NAME

            if device_id:
                device = dr.async_get(self.hass).async_get(device_id)
                if device is None:
                    errors[CONF_DEVICE_ID] = "device_not_found"
                else:
                    extracted = _extract_ieee_from_device(device)
                    if extracted is None:
                        errors[CONF_DEVICE_ID] = "no_zigbee_ieee"
                    else:
                        ieee = extracted
                        default_name = (
                            device.name_by_user or device.name or DEFAULT_NAME
                        )
            elif raw_ieee:
                normalized = normalize_ieee(raw_ieee)
                if not is_valid_ieee(normalized):
                    errors[CONF_IEEE] = "invalid_ieee"
                else:
                    ieee = normalized
            else:
                errors["base"] = "missing_device_or_ieee"

            if not errors:
                name = custom_name or default_name
                await self.async_set_unique_id(ieee)
                self._abort_if_unique_id_configured()

                return self.async_create_entry(
                    title=name,
                    data={
                        CONF_IEEE: ieee,
                        CONF_NAME: name,
                    },
                )

        return self.async_show_form(
            step_id="user",
            data_schema=STEP_USER_DATA_SCHEMA,
            errors=errors,
        )
