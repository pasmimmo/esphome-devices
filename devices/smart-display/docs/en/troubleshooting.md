# Troubleshooting & FAQ

## 1. Audio Hum or Crackle
* Smart Display uses dynamic power gating on `GPIO46` (`audio_amp`). Standby hiss is eliminated because the amplifier powers down 1 second after playback finishes (`on_idle`).

## 2. Screen Not Turning On
* Ensure the USB-C cable supplies 5V / 500mA+.
* Verify `GPIO42` backlight PWM uses `inverted: true`.
* If double-tapping does not wake the display, check that `CST816D` touch lines (`GPIO7`, `GPIO11`, `GPIO12`, `GPIO6`) match your board revision.

## 3. Weather Shows `--°C`
* Verify `weather_entity` under `substitutions:` in `smart-display.yaml` matches an existing `weather.*` entity in Home Assistant.
* If Home Assistant is temporarily offline, `--°C` is displayed safely without crashing.

## 4. Changing Wi-Fi Credentials Without USB
* If Wi-Fi cannot be reached, the device starts **`Smart Display Hotspot`** (password: `smart-display`) with Captive Portal.

## 5. Remote Recovery After a Bad OTA
* Trigger **Restart (Safe Mode)** in Home Assistant to boot directly into ESPHome Safe Mode.
