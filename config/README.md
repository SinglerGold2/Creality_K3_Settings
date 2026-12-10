# Configuration files

| File | Purpose |
|---|---|
| `printer.cfg` | Main configuration: board, MCUs, kinematics, extruders, heaters, fans, probe, mesh, sensors and test modules |
| `gcode_macro.cfg` | Print lifecycle, pause and resume, filament handling, nozzle change, calibration and maintenance macros |
| `box.cfg` | CFS-Nano: serial bus, cutter, box geometry, RFID and load and unload macros |
| `sensorless.cfg` | Sensorless homing helpers and the homing override |
| `printer_params.cfg` | Product parameters, fan feedback and shared defaults |
| `motor_control.cfg` | Motor control options; **not included** by default |

## Notes

- `motor_control.cfg` is present but the include line in `printer.cfg` is commented out:
  `#[include motor_control.cfg]`. Copy it if you want it, but it only takes effect after enabling the include.
- The Creality headers are misleading. They are shared templates:
  - `printer.cfg` says `F039`, which is correct for the K3.
  - `gcode_macro.cfg` says `F008`, which is a different platform.
  - `printer_params.cfg` says `300x300x300`.
  - `motor_control.cfg` says `350x350x350`.
  - The K3 build volume is **260 x 260 x 260 mm**.
- Every macro has an English `description:` so Fluidd can show it in the macro list.
- The files are grouped by function. The banners use `#` lines with a title.
