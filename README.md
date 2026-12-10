# Creality K3 Klipper Configuration

A function-grouped Klipper configuration for the **Creality K3 (F039)** with CFS-Nano and four nozzles.

The configuration was rebuilt from the vendor files without changing a single value, pin or macro body. Chinese vendor comments were translated to English, every macro has an English `description`, and the files carry a short header with the firmware version and the project link.

## What is included

| File | Content |
|---|---|
| `config/printer.cfg` | Main configuration, grouped by function into 15 sections |
| `config/gcode_macro.cfg` | 105 G-code macros, grouped by function into 9 sections |
| `config/box.cfg` | CFS-Nano filament box |
| `config/sensorless.cfg` | Sensorless homing helpers |
| `config/printer_params.cfg` | Product parameters and fan feedback |
| `config/motor_control.cfg` | Motor control options (not included by default) |
| `docs/` | Change list, verification report and macro descriptions |

## Compatibility

- Creality K3, platform code `F039`
- Firmware build `tina.ai_ro_readonly.20261204.034754`, revision `r0-14c9929e0`
- Configuration version `v1.3.2612030911`
- Four nozzles, CFS-Nano
- Klipper vendor build, Moonraker API 1.0.5, Fluidd 1.30.0

These files are for the K3. Do not use them on a K2, K1, Ender or another model, even if the vendor header says otherwise. The Creality headers are shared templates and can be misleading: `printer_params.cfg` says 300 x 300 x 300 and `motor_control.cfg` says 350 x 350 x 350, while the K3 build volume is 260 x 260 x 260.

## Enable root access on the printer

The installation uses SSH as `root`. On the K3, root access has to be enabled on the touchscreen first.

1. Open **System** and select **Root account**.
2. Turn on **Root access**.
3. Read the **Root Disclaimer**, tick the confirmation and accept.
4. Wait about 30 seconds. A dialog shows **Account: root** and the password.
5. The Root account page then shows the account, password, Fluid URL and Camera URL. Use these credentials for SSH.

The password may be unique to your printer. Use the one shown on your display. The screenshots show an example printer; your address and password may differ.

![System menu with Root account](docs/images/root-1-system.jpg)
![Root access toggle](docs/images/root-2-toggle.jpg)
![Root disclaimer](docs/images/root-3-disclaimer.jpg)
![Password dialog](docs/images/root-4-password.jpg)
![Root account page with credentials](docs/images/root-5-credentials.jpg)

## Before you install

**Back up your current configuration first.** If something goes wrong, copy the old files back and restart Klipper.

The six files in `config/` replace the existing files of the same name in `/mnt/UDISK/printer_data/config`. There is no merge.

## Installation

See [INSTALL.md](INSTALL.md) for the step-by-step guide, or [INSTALL.de.md](INSTALL.de.md) for German.

Short version:

1. Enable root access on the printer display (section above).
2. Log in: `ssh root@<printer-ip>`.
3. Run the installer and confirm with `yes`:

```bash
/usr/share/klippy-env/bin/python -c "import urllib.request;exec(urllib.request.urlopen('https://raw.githubusercontent.com/SinglerGold2/Creality_K3_Settings/main/scripts/install.py').read())"
```

The installer replaces the six files, restarts Klipper and checks that the printer is `ready` and the CFS box is `connect`. The printer needs internet access to GitHub; without it, use the manual steps in the install guide. On Windows, WinSCP can copy the files with the **SCP** protocol. On macOS and Linux, use the terminal: the K3 has no SFTP, so Finder, Cyberduck, FileZilla and Nautilus cannot connect. Both walkthroughs are in `INSTALL.md` and `INSTALL.de.md`.

## Camera

The K3 camera is a Creality WebRTC camera, not an MJPEG stream. Fluidd cannot play it directly, so the repository includes a small player page and an installer.

Run this on the printer:

```bash
/usr/share/klippy-env/bin/python -c "import urllib.request;exec(urllib.request.urlopen('https://raw.githubusercontent.com/SinglerGold2/Creality_K3_Settings/main/scripts/install-camera.py').read())"
```

The installer writes the player to the printer's video folder and registers it in Moonraker with the printer's own address. No external server is needed. Re-run it if the printer's IP address changes. Reload Fluidd; the camera appears as "Creality CAM".

## Important notes

- **Back up first.** Save your current configuration before installing. If something goes wrong, copy the old files back.
- On this firmware, `FIRMWARE_RESTART` can fail with `Can not update MCU rpi config as it is shutdown`. Use `/etc/init.d/klipper restart` instead.
- After a restart, check that the CFS box is connected. If it is not, power-cycle the printer.
- `motor_control.cfg` is copied but not included by default; the include line in `printer.cfg` is commented out.
- There is no `moonraker.conf` in this repository. Moonraker reads `/usr/share/moonraker/moonraker.conf`; a file in `printer_data/config` would be ignored. See `docs/MOONRAKER.md`.
- The configuration is built for the K3 with the four-nozzle tool changer. Do not mix it with files from another firmware version.

## Repository layout

```text
config/    Klipper configuration files
docs/      Change list, verification, macro descriptions, Moonraker notes and screenshots
scripts/   Installers for the printer (configuration and camera)
tools/     Optional install helper
```

## Verification

The change list in `docs/CHANGES.md` shows every moved section and every translated comment. `docs/COMPARISON.md` documents that the code lines are unchanged: 546 lines in `printer.cfg`, 1843 in `gcode_macro.cfg`, 206 in `box.cfg`, 155 in `sensorless.cfg`, 18 in `printer_params.cfg` and 67 in `motor_control.cfg`, excluding comments and macro descriptions.

## Credits

- Original configuration: Creality, from the K3 firmware.
- Restructuring, translation and documentation: SinglerGold2.

## No warranty

This is a community configuration, not a Creality release. The author provides no warranty and accepts no liability for damage to the printer, failed prints, data loss or any other consequence. Check the files against your own printer before installing and keep the backup until you have printed successfully. Use at your own risk.
