# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- UI configuration flow (`config_flow.py`) with a ZHA device selector, manual Zigbee IEEE fallback, optional name override, and English translations (`strings.json`, `translations/en.json`).
- Config entry setup and unload (`async_setup_entry` / `async_unload_entry`) alongside existing YAML platform support.

## [1.0.0] - 2026-12-03

### Added
- `tuya_zigbee_ir_custom` integration (`infrared` platform) supporting Tuya/Zosung Zigbee IR blasters via ZHA cluster `0xE004`.
- `encoding.py` with Tuya literal-block compression and support for both flat integer timings and `infrared-protocols` `Timing` objects.
- Local `brand/icon.png` (256×256) and `brand/icon@2x.png` (512×512) assets.
- Unit tests (`tests/test_encoding.py`, `tests/test_infrared.py`) and updated metadata validation (`tests/test_metadata.py`).

### Removed
- Initial `ha_marketplace` starter scaffold and placeholder config flow/sensor tests.

## [0.1.0] - 2026-12-03

### Added
- Initial Home Assistant Marketplace repository groundwork (`hacs.json`, `pyproject.toml`, `.gitignore`, `.editorconfig`, `LICENSE`).
- GitHub Actions workflows for `hassfest`, `hacs/action`, Ruff lint/format, `pytest`, and tag-driven GitHub Releases.
- Dependabot configuration and GitHub bug report / feature request issue forms.
