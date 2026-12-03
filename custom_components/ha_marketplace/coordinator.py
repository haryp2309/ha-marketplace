"""DataUpdateCoordinator for the HA Marketplace integration."""

from __future__ import annotations

import logging
from datetime import timedelta
from typing import Any

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator

from .const import DEFAULT_SCAN_INTERVAL, DOMAIN

_LOGGER = logging.getLogger(__name__)


class HaMarketplaceDataUpdateCoordinator(DataUpdateCoordinator[dict[str, Any]]):
    """Manage fetching data for HA Marketplace."""

    def __init__(self, hass: HomeAssistant, config_entry: ConfigEntry) -> None:
        """Initialize the data update coordinator."""
        super().__init__(
            hass,
            _LOGGER,
            config_entry=config_entry,
            name=DOMAIN,
            update_interval=timedelta(seconds=DEFAULT_SCAN_INTERVAL),
        )

    async def _async_update_data(self) -> dict[str, Any]:
        """Fetch latest data from the target device or service.

        Replace this placeholder with real API or device polling logic and
        raise `homeassistant.helpers.update_coordinator.UpdateFailed` on errors.
        """
        return {"status": "ok"}
