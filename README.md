# HA Marketplace

[![Validate with hassfest](https://github.com/haryp2309/ha-marketplace/actions/workflows/hassfest.yaml/badge.svg)](https://github.com/haryp2309/ha-marketplace/actions/workflows/hassfest.yaml)
[![Validate HACS / Marketplace](https://github.com/haryp2309/ha-marketplace/actions/workflows/validate.yaml/badge.svg)](https://github.com/haryp2309/ha-marketplace/actions/workflows/validate.yaml)
[![Lint](https://github.com/haryp2309/ha-marketplace/actions/workflows/lint.yaml/badge.svg)](https://github.com/haryp2309/ha-marketplace/actions/workflows/lint.yaml)
[![Tests](https://github.com/haryp2309/ha-marketplace/actions/workflows/tests.yaml/badge.svg)](https://github.com/haryp2309/ha-marketplace/actions/workflows/tests.yaml)
[![GitHub Release](https://img.shields.io/github/v/release/haryp2309/ha-marketplace)](https://github.com/haryp2309/ha-marketplace/releases)

A Home Assistant Marketplace (Home Assistant 2026.11+ / HACS) custom integration repository scaffolded with modern Home Assistant patterns, CI validation (`hassfest`, `hacs/action`, Ruff, pytest), and release automation.

## Installation

### Home Assistant Marketplace (Recommended)

1. Open Home Assistant and navigate to **Settings → Marketplace**.
2. Open the menu in the top-right corner and select **Custom repositories**.
3. Enter `https://github.com/haryp2309/ha-marketplace` and choose **Integration** as the category.
4. Click **Add**, find **HA Marketplace**, and select **Download**.
5. Restart Home Assistant, then go to **Settings → Devices & services → Add integration** and search for **HA Marketplace**.

### Manual Installation

1. Copy the `custom_components/ha_marketplace` directory into your Home Assistant `<config>/custom_components/` directory.
2. Restart Home Assistant.
3. Go to **Settings → Devices & services → Add integration** and search for **HA Marketplace**.

## Local Brand Assets (Home Assistant 2026.3+)

Custom integrations can ship local brand icons and logos directly inside `custom_components/ha_marketplace/brand/` without submitting to `home-assistant/brands`:

```text
custom_components/ha_marketplace/brand/
├── icon.png          # 256×256 PNG (transparent background, tightly trimmed)
├── icon@2x.png       # 512×512 PNG
├── dark_icon.png     # Optional dark-mode variant (256×256 PNG)
├── dark_icon@2x.png  # Optional dark-mode variant (512×512 PNG)
├── logo.png          # Landscape PNG (shortest side 128–256 px)
├── logo@2x.png       # Landscape PNG (shortest side 256–512 px)
├── dark_logo.png     # Optional dark-mode variant
└── dark_logo@2x.png  # Optional dark-mode variant
```

Only place valid `.png` files in `brand/`; `hassfest` validates all files inside that directory as PNG assets.

## Development & Testing

This project uses [`uv`](https://docs.astral.sh/uv/) and Python 3.13+:

```bash
# Install development dependencies (pytest, pytest-homeassistant-custom-component, ruff)
uv sync --dev

# Run the test suite
uv run pytest

# Run linting and formatting checks
uv run ruff check .
uv run ruff format --check .
```

To run the stdlib-only metadata checks without installing dependencies:

```bash
python3 -m unittest discover -s tests -p "test_metadata.py" -v
```

## Renaming & Publishing Checklist

If you are adapting this starter domain (`ha_marketplace`) to your own integration name and domain:

1. **Rename the integration directory**: `custom_components/ha_marketplace/` → `custom_components/<your_domain>/`.
2. **Update `custom_components/<your_domain>/const.py`**: Change `DOMAIN` and `DEFAULT_NAME`.
3. **Update `custom_components/<your_domain>/manifest.json`**:
   - Update `domain`, `name`, `codeowners`, `documentation`, and `issue_tracker`.
   - Keep `"domain"` first, `"name"` second, and all remaining keys in alphabetical order (`hassfest` enforces this).
4. **Update `hacs.json`**: Change `"name"` (and `"homeassistant"` minimum version if needed). Do not re-add deprecated keys such as `render_readme`.
5. **Update translations & strings**: Edit `strings.json` and `translations/en.json` to match your integration name.
6. **Update `.github/workflows/release.yaml`**: Update the path to `manifest.json` if the domain directory changed.
7. **Update tests & docs**: Update imports and entity IDs in `tests/` as well as `pyproject.toml` and `README.md`.
8. **Prepare GitHub repository settings for Home Assistant Marketplace**:
   - Make the GitHub repository **public**.
   - Set a clear repository **description** and relevant **topics** (e.g., `home-assistant`, `hacs`, `custom-integration`).
   - Keep **Issues** enabled.
   - Tag and publish a GitHub Release (`git tag v0.1.0 && git push origin v0.1.0`) so `release.yaml` creates a release matching `manifest.json`.
