# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.1.0] - 2026-12-03

### Added
- Initial Home Assistant Marketplace repository groundwork (`hacs.json`, `pyproject.toml`, `.gitignore`, `.editorconfig`, `LICENSE`).
- Scaffolded `ha_marketplace` custom integration with `manifest.json`, `const.py`, `coordinator.py`, `config_flow.py`, `sensor.py`, `strings.json`, and `translations/en.json`.
- GitHub Actions workflows for `hassfest`, `hacs/action`, Ruff lint/format, `pytest`, and tag-driven GitHub Releases.
- Dependabot configuration and GitHub bug report / feature request issue forms.
- Metadata compliance unit tests (`tests/test_metadata.py`) and Home Assistant config flow / setup integration tests.
