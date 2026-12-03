"""Infrared platform for the HA Tuya Zigbee IR Integration."""

from __future__ import annotations

import logging
from typing import Any

import voluptuous as vol
from homeassistant.components.infrared import InfraredCommand, InfraredEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CONF_NAME
from homeassistant.core import HomeAssistant
from homeassistant.helpers import config_validation as cv
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.typing import ConfigType, DiscoveryInfoType

from .const import (
    CONF_IEEE,
    DEFAULT_ENDPOINT_ID,
    DEFAULT_NAME,
    DOMAIN,
    ZHA_DOMAIN,
    ZOSUNG_IR_CONTROL_CLUSTER_ID,
    ZOSUNG_IR_SEND_COMMAND_ID,
    normalize_ieee,
)
from .encoding import encode_tuya_ir

_LOGGER = logging.getLogger(__name__)

PLATFORM_SCHEMA = cv.PLATFORM_SCHEMA.extend(
    {
        vol.Required(CONF_IEEE): cv.string,
        vol.Optional(CONF_NAME, default=DEFAULT_NAME): cv.string,
    }
)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up Tuya Zigbee IR entity from a config entry."""
    ieee = normalize_ieee(entry.data[CONF_IEEE])
    name = entry.data.get(CONF_NAME, entry.title or DEFAULT_NAME)

    async_add_entities([TuyaZigbeeIREmitter(ieee, name)])


async def async_setup_platform(
    hass: HomeAssistant,
    config: ConfigType,
    async_add_entities: AddEntitiesCallback,
    discovery_info: DiscoveryInfoType | None = None,
) -> None:
    """Set up Tuya Zigbee IR entity from YAML."""
    ieee = normalize_ieee(config[CONF_IEEE])
    name = config.get(CONF_NAME, DEFAULT_NAME)

    async_add_entities([TuyaZigbeeIREmitter(ieee, name)])


class TuyaZigbeeIREmitter(InfraredEntity):
    """Tuya Zosung Zigbee IR emitter backed by ZHA cluster commands."""

    def __init__(self, ieee: str, name: str) -> None:
        """Initialize the Tuya Zigbee IR emitter entity."""
        self._ieee = ieee
        self._attr_name = name
        self._attr_unique_id = f"tuya_ir_{ieee}"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, ieee)},
            name=name,
            manufacturer="Tuya",
            model="Zosung Zigbee IR",
            connections={("zigbee", ieee)},
        )

    async def async_send_command(self, command: InfraredCommand, **kwargs: Any) -> None:
        """Encode an IR command and send it via ZHA cluster 0xE004."""
        code = encode_tuya_ir(command.get_raw_timings())
        _LOGGER.debug("Sending IR command to %s: %s", self._ieee, code)

        await self.hass.services.async_call(
            ZHA_DOMAIN,
            "issue_zigbee_cluster_command",
            {
                "cluster_type": "in",
                "ieee": self._ieee,
                "endpoint_id": DEFAULT_ENDPOINT_ID,
                "cluster_id": ZOSUNG_IR_CONTROL_CLUSTER_ID,
                "command": ZOSUNG_IR_SEND_COMMAND_ID,
                "command_type": "server",
                "params": {"code": code},
            },
        )
