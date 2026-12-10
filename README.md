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
| `fluidd/makros.json` | Fluidd macro categories, aliases and visibility |
| `docs/` | Change list, verification report and macro descriptions |

## Compatibility

- Creality K3, platform code `F039`
- Firmware build `tina.ai_ro_readonly.20261204.034754`, revision `r0-14c9929e0`
- Configuration version `v1.3.2612030911`
- Four nozzles, CFS-Nano
- Klipper vendor build, Moonraker API 1.0.5, Fluidd 1.30.0

These files are for the K3. Do not use them on a K2, K1, Ender or another model, even if the vendor header says otherwise. The Creality headers are shared templates and can be misleading: `printer_params.cfg` says 300 x 300 x 300 and `motor_control.cfg` says 350 x 350 x 350, while the K3 build volume is 260 x 260 x 260.

## Installation

See [INSTALL.md](INSTALL.md) for the step-by-step guide, or [INSTALL.de.md](INSTALL.de.md) for German.

Short version:

1. Back up the current `config` folder.
2. Copy the six files from `config/` into `/mnt/UDISK/printer_data/config/`.
3. Restart Klipper with `/etc/init.d/klipper restart`.
4. Verify that Klipper is `ready` and the CFS box is `connect`.

## Important notes

- **Back up first.** A backup command is in the install guide.
- On this firmware, `FIRMWARE_RESTART` can fail with `Can not update MCU rpi config as it is shutdown`. Use `/etc/init.d/klipper restart` instead.
- After a restart, check that the CFS box is connected. If it is not, power-cycle the printer.
- `motor_control.cfg` is copied but not included by default; the include line in `printer.cfg` is commented out.
- The configuration is built for the K3 with the four-nozzle tool changer. Do not mix it with files from another firmware version.

## Fluidd macros

`fluidd/makros.json` contains seven categories, 45 visible macros with English aliases, and 85 hidden system macros. Fluidd stores this in the Moonraker database under `fluidd.macros.*`. The scripts in `fluidd/` can save, apply and restore the settings:

```bash
PRINTER=192.168.178.91 python3 fluidd/sichern.py
PRINTER=192.168.178.91 python3 fluidd/setzen.py
PRINTER=192.168.178.91 python3 fluidd/zuruecksetzen.py
```

## Repository layout

```text
config/    Klipper configuration files
fluidd/    Fluidd macro settings and scripts
docs/      Change list, verification and macro descriptions
tools/     Optional install helper
```

## Verification

The change list in `docs/AENDERUNGEN.md` shows every moved section and every translated comment. `docs/VERGLEICH.md` documents that the code lines are unchanged: 546 lines in `printer.cfg`, 1843 in `gcode_macro.cfg`, 206 in `box.cfg`, 155 in `sensorless.cfg`, 18 in `printer_params.cfg` and 67 in `motor_control.cfg`, excluding comments and macro descriptions.

## Credits

- Original configuration: Creality, from the K3 firmware.
- Restructuring, translation and documentation: SinglerGold2.

## Disclaimer

Use at your own risk. This is a community configuration, not a Creality release. Check the files against your own printer before installing, and keep the backup until you have printed successfully.
