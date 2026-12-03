"""Sensor platform for the HA Marketplace integration."""

from __future__ import annotations

from homeassistant.components.sensor import SensorEntity
from homeassistant.core import HomeAssistant
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from . import HaMarketplaceConfigEntry
from .const import DOMAIN
from .coordinator import HaMarketplaceDataUpdateCoordinator


async def async_setup_entry(
    hass: HomeAssistant,
    entry: HaMarketplaceConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up HA Marketplace sensors from a config entry."""
    async_add_entities([HaMarketplaceStatusSensor(entry)])


class HaMarketplaceStatusSensor(
    CoordinatorEntity[HaMarketplaceDataUpdateCoordinator],
    SensorEntity,
):
    """Status sensor for the HA Marketplace integration."""

    _attr_has_entity_name = True
    _attr_translation_key = "status"

    def __init__(self, entry: HaMarketplaceConfigEntry) -> None:
        """Initialize the status sensor."""
        super().__init__(entry.runtime_data)
        self._attr_unique_id = f"{entry.entry_id}_status"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, entry.entry_id)},
            name=entry.title,
        )

    @property
    def native_value(self) -> str | None:
        """Return the current status from the coordinator."""
        value = self.coordinator.data.get("status")
        return str(value) if value is not None else None
