# HA Tuya Zigbee IR Integration

[![Validate with hassfest](https://github.com/haryp2309/ha-tuya-zigbee-ir/actions/workflows/hassfest.yaml/badge.svg)](https://github.com/haryp2309/ha-tuya-zigbee-ir/actions/workflows/hassfest.yaml)
[![Validate HACS / Marketplace](https://github.com/haryp2309/ha-tuya-zigbee-ir/actions/workflows/validate.yaml/badge.svg)](https://github.com/haryp2309/ha-tuya-zigbee-ir/actions/workflows/validate.yaml)
[![Lint](https://github.com/haryp2309/ha-tuya-zigbee-ir/actions/workflows/lint.yaml/badge.svg)](https://github.com/haryp2309/ha-tuya-zigbee-ir/actions/workflows/lint.yaml)
[![Tests](https://github.com/haryp2309/ha-tuya-zigbee-ir/actions/workflows/tests.yaml/badge.svg)](https://github.com/haryp2309/ha-tuya-zigbee-ir/actions/workflows/tests.yaml)
[![GitHub Release](https://img.shields.io/github/v/release/haryp2309/ha-tuya-zigbee-ir)](https://github.com/haryp2309/ha-tuya-zigbee-ir/releases)

A Home Assistant Marketplace (Home Assistant 2026.11+ / HACS) custom integration that exposes Tuya/Zosung Zigbee IR controllers paired via **ZHA** (for example, [this Tuya Zigbee IR Controller on AliExpress](https://www.aliexpress.com/item/1005010549279931.html) / ZS06 / UFO-R11 / TS1201) as native Home Assistant `infrared` emitter entities.

It translates `InfraredCommand` raw timings into Tuya's base64 literal-block payload and dispatches them through ZHA cluster `0xE004` (`ZosungIRControl`, command `2`).

## Prerequisites

- The built-in **ZHA** (`zha`) integration configured in Home Assistant.
- Your Tuya/Zosung Zigbee IR controller paired in ZHA.

## Installation

### Home Assistant Marketplace (Recommended)

1. Open Home Assistant and navigate to **Settings → Marketplace**.
2. Open the menu in the top-right corner and select **Custom repositories**.
3. Enter `https://github.com/haryp2309/ha-tuya-zigbee-ir` and choose **Integration** as the category.
4. Click **Add**, find **HA Tuya Zigbee IR Integration**, and select **Download**.
5. Restart Home Assistant.

### Manual Installation

1. Copy `custom_components/tuya_zigbee_ir_custom` into your Home Assistant `<config>/custom_components/` directory.
2. Restart Home Assistant.

## Configuration

### UI Configuration (Recommended)

1. Go to **Settings → Devices & services → Add integration**.
2. Search for **HA Tuya Zigbee IR Integration**.
3. Pick your paired IR controller from the **ZHA device** dropdown (its Zigbee IEEE address is extracted automatically), or enter the **Zigbee IEEE address** manually and optionally customize the entity **Name**.

### YAML Configuration (Optional)

You can also configure the `tuya_zigbee_ir_custom` platform under `infrared:` in `configuration.yaml`:

```yaml
infrared:
  - platform: tuya_zigbee_ir_custom
    ieee: "aa:bb:cc:dd:ee:ff:00:11"
    name: "Living Room IR"
```

### Finding Your Device IEEE Address

1. Go to **Settings → Devices & services → Zigbee Home Automation (ZHA)**.
2. Open your Tuya Zigbee IR device.
3. Expand **Zigbee info** and copy the **IEEE** address (colons and uppercase letters are normalized automatically).

## Local Brand Assets (Home Assistant 2026.3+)

Brand icons are shipped locally inside `custom_components/tuya_zigbee_ir_custom/brand/`:

- `icon.png` (256×256 PNG)
- `icon@2x.png` (512×512 PNG)

Only place valid `.png` files in `brand/`; `hassfest` validates all files inside that directory as PNG assets.

## Development & Testing

This project uses [`uv`](https://docs.astral.sh/uv/) and Python 3.14+:

```bash
# Install development dependencies (pytest, pytest-homeassistant-custom-component, ruff)
uv sync --dev

# Run the full test suite
uv run pytest

# Run linting and formatting checks
uv run ruff check .
uv run ruff format --check .
```

To run the stdlib-only metadata and encoding unit tests without installing dependencies:

```bash
python3 -m unittest discover -s tests -p "test_metadata.py" -v
python3 -m unittest discover -s tests -p "test_encoding.py" -v
```
