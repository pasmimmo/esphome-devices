# Troubleshooting & Maintenance

## 1. `Optical Sensor Fault` Active or `Hopper Status` Shows `Sensor Fault`
* **Cause:** Fine wood dust film covering the VL53L0X optical aperture on the underside of the IP55 junction box, or a loose I2C connection causing 10+ consecutive raw `NaN` readings.
* **Fix:** Wipe the sensor window gently with a dry cotton swab or microfiber cloth during routine stove cleaning, then press **Measure Now** in Home Assistant. The fault clears automatically on the first valid reading.

## 2. `Hopper Status` Shows `Calibration Error`
* **Cause:** **Full Tank Distance (100%)** is greater than or equal to **Empty Tank Distance (0%)**.
* **Fix:** Ensure the Full distance is strictly smaller than the Empty distance, or use **Set Current as Full (100%)** / **Set Current as Empty (0%)**.

## 3. Distance Reading Shown in Feet (`ft`) Instead of Meters (`m`)
* **Fix:** The firmware omits `device_class: distance` to prevent Home Assistant from auto-converting units. If Home Assistant cached `ft` from an earlier install, open the `Distance` entity -> **Settings** -> **Unit of measurement** -> select **`m`** (or **`cm`**).

## 4. Changing Home Wi-Fi Router Without Opening the Junction Box
* If the Wemos D1 Mini cannot reach your Wi-Fi network, it broadcasts a fallback hotspot named **`Pellet Level Hotspot`** (password: `pellet-level`) via Captive Portal.

## 5. Remote OTA Recovery Without Opening the Enclosure
* Trigger **Restart (Safe Mode)** from Home Assistant to boot directly into ESPHome Safe Mode and flash a known-good OTA image.
