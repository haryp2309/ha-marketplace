"""Fixtures for HA Tuya Zigbee IR integration tests."""

from __future__ import annotations

from collections.abc import Generator
from unittest.mock import AsyncMock

import pytest
from homeassistant.core import HomeAssistant
from pytest_homeassistant_custom_component.common import MockModule, mock_integration


@pytest.fixture(autouse=True)
def auto_enable_custom_integrations(
    enable_custom_integrations: None,
) -> Generator[None]:
    """Enable loading custom_components in pytest runs."""
    yield


@pytest.fixture
def mock_zha_dependency(hass: HomeAssistant) -> None:
    """Stub the ZHA integration dependency for config flow and setup tests."""
    mock_integration(
        hass,
        MockModule("zha", async_setup=AsyncMock(return_value=True)),
    )
    hass.config.components.add("zha")
