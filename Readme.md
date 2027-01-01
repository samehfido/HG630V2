# Huawei HG658 V2 / HG630 V2 Multicast Recovery Guide (3BB Firmware)

This guide explains how to recover a **Huawei HG630 V2** router that has been locked behind a service-center-only firmware (e.g., `HG630V2-12V100R001C36B023_main.bin` from a *"Just Service"* folder) where the web UI login credentials are unknown.

By booting the router into **Recovery Mode** and using the **Huawei Multicast Upgrade Tool (`MUT_eng.exe`)**, you can bypass the web interface entirely and flash the ISP default firmware without needing a password.

---

## ⚠️ Prerequisites & Required Files

Before starting, make sure you have the following files placed in the **same folder**:

1. **Huawei Multicast Tool:** `MUT_eng.exe`
2. **Firmware Image:** `HG630V2-12V100R001C36B023_multicast_restore_default_pack.bin`
3. **Configuration/Manifest File:** `HG630V2-12V100R001C36B023_multicast_restore_default_pack.ini`

> **Note:** Both the `.bin` and `.ini` files are strictly required. The `.ini` file provides the metadata needed by `MUT_eng.exe` to properly package and broadcast the firmware.

---

## 🛠️ Step-by-Step Recovery Instructions

### 1. Prepare Your PC
* Connect your PC directly to one of the router's **LAN ports** using an Ethernet cable.
* Temporarily **disable Windows Firewall** and disconnect any **VPNs** or virtual network adapters to ensure multicast packets are not blocked.

### 2. Enter Recovery Mode
1. Power **OFF** the router.
2. Using a pin or paperclip, press and **hold** the recessed **Reset** button.
3. While still holding the Reset button, power **ON** the router.
4. Keep holding until you verify the router is in recovery mode:
   * **Verification:** The Ethernet port LED will remain **OFF** (unlit) instead of showing a normal link light.

### 3. Flash via Huawei Multicast Tool
1. Open `MUT_eng.exe` (run as Administrator if needed).
2. Select the correct network adapter connected to the router.
3. Choose the firmware file (`HG630V2-12V100R001C36B023_multicast_restore_default_pack.bin`).
4. Click **Start** to begin broadcasting the firmware.

**LED Status Indicators:**
* **Flashing (`Power` + `WAN` + `DSL` + `USB`):** The router is actively receiving and flashing the firmware.
* **Solid / Steadily Lit (`Power` + `WAN` + `DSL` + `USB`):** The firmware transfer is complete.

### 4. Reboot and Log In
1. Stop the multicast tool and **reboot** (power-cycle) the router.
2. Wait for the router to boot completely and open the router's web interface in your browser.
3. You should now be greeted by the **3BB** login page. Use the default credentials:
   * **Username:** `admin`
   * **Password:** `3bb`

---

`mut_flash_tool.py` — validates the .bin/.ini (size, FIRMWARE_CRC_SUM, INI_CRC_SUM) and conf.dat, then launches MUT_eng.exe for you to pick the file:

code
python mut_flash_tool.py            # validation only (tested OK for both .bin files)
python mut_flash_tool.py --launch   # validate, then start MUT_eng.exe

## ⚠️ Warnings & Troubleshooting

* **Do NOT power off mid-flash:** Interrupting power while the LEDs are blinking can corrupt the bootloader/flash partitions and brick the device.
* **Network Adapter Issues:** If the LEDs do not start blinking, double-check that `MUT_eng.exe` is bound to your active Ethernet interface and not a Wi-Fi or virtual adapter.
* **ISP Settings:** Flashing a 3BB restore pack will apply 3BB's default configurations (VLAN/DSL/TR-069). If you use a different ISP, reconfigure your WAN settings after logging in.

---
https://xdaforums.com/t/solved-download-firmware.3958127/
https://www.youtube.com/watch?v=RWMOs80_jb4

## 📄 Disclaimer

This documentation is provided for educational and device-recovery purposes. Flashing firmware carries inherent risks; proceed at your own risk.
