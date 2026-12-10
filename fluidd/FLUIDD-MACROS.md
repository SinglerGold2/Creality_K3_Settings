# Fluidd-Makros: Kategorien, Aliasse, Sichtbarkeit

Stand: 2026-12-10. Wird als `fluidd.macros.stored`, `.categories` und `.expanded` in der Moonraker-Datenbank gespeichert.

## Druck

| Alias | Makro |
|---|---|
| Start print | `START_PRINT` |
| Pause | `PAUSE` |
| Resume | `RESUME` |
| Cancel print | `CANCEL_PRINT` |
| Finish print | `END_PRINT` |
| Pause after first layer | `FIRST_FLOOR_PAUSE` |
| Resume after first layer | `FIRST_FLOOR_RESUME` |
| Quiet mode | `Qmode` |
| Quiet mode off | `Qmode_exit` |
| Motors off | `M84` |

## Filament und Box

| Alias | Makro |
|---|---|
| Load filament | `LOAD_MATERIAL` |
| Unload filament | `QUIT_MATERIAL` |
| Box: load | `BOX_LOAD_MATERIAL` |
| Box: unload | `BOX_QUIT_MATERIAL` |
| Box: status | `BOX_INFO_REFRESH` |
| Calibrate cutter | `CALIBRATE_CUT_POS` |

## Düsenwechsel

| Alias | Makro |
|---|---|
| Change tool | `CHANGE_T` |
| Change nozzle | `CHANGE_NOZZLE` |
| Change nozzle and load | `CHANGE_NOZZLE_AND_LOAD` |
| Release nozzle | `UNINSTALL_NOZZLE` |
| Pick up nozzle | `LOAD_NOZZLE` |

## Kalibrierung

| Alias | Makro |
|---|---|
| Probe bed | `G29` |
| Probe bed before print | `BED_MESH_CALIBRATE_START_PRINT` |
| Manual bed leveling | `BED_MANUAL_CAL` |
| Measure input shaper | `INPUTSHAPER` |
| Autotune input shaper | `AUTOTUNE_SHAPERS` |
| Measure belt tension | `BELT_TENSION` |
| Tune bed PID | `BEDPID` |
| Tune nozzle PID | `NOZZLE_PID` |
| Tune nozzle PID high | `NOZZLE_PID_HIGH` |
| Calibrate Z offset | `Z_OFFSET_CALIBRATION` |
| Calibrate Z axis | `Z_AXIS_CALIBRATION` |
| Test probe | `PROBE_TEST` |
| Accurate homing | `ACCURATE_G28` |
| Test homing | `TEST_HOME` |
| Test extrusion | `EXTRUDE_TEST` |
| Input shaper off | `TUNOFFINPUTSHAPER` |

## Wartung

| Alias | Makro |
|---|---|
| Log maintenance | `MAINTENANCE_ITEM` |
| Board fan on | `BOARD_FAN_ON` |
| Board fan off | `BOARD_FAN_OFF` |

## Temperaturen und Lüfter

| Alias | Makro |
|---|---|
| Set fan | `M106` |
| Fan off | `M107` |
| Set chamber fan | `SET_CHAMBER_FAN` |
| Set nozzle temperature | `SET_EXTRUDER_TEMP` |
| Set print temperatures | `PRINT_TEMP_SET` |

## System (ausgeblendet)

| Alias | Makro |
|---|---|

## Ausgeblendet

85 Makros mit `visible: false`:

- `BOX_LOAD_MATERIAL_HEATING`
- `BOX_LOAD_MATERIAL_CUT_MATERIAL`
- `BOX_LOAD_MATERIAL_RETRUDE_MATERIAL`
- `BOX_LOAD_MATERIAL_EXTRUDE_MATERIAL`
- `BOX_LOAD_MATERIAL_REPLACE_NOZZLE`
- `BOX_LOAD_MATERIAL_MATERIAL_FLUSH`
- `BOX_LOAD_MATERIAL_END`
- `BOX_QUIT_MATERIAL_HEATING`
- `BOX_QUIT_MATERIAL_REPLACE_NOZZLE`
- `BOX_QUIT_MATERIAL_CUT_MATERIAL`
- `BOX_QUIT_MATERIAL_RETRUDE_MATERIAL`
- `BOX_QUIT_MATERIAL_END`
- `M8200`
- `F_R_TEST`
- `PRINTER_PARAM`
- `MAINTENANCE_ITEM_PARAM`
- `IF_NEED_HOME`
- `M204`
- `M205`
- `A_G28_test`
- `PRINT_PREPARED`
- `PRINT_PREPARE_CLEAR`
- `END_PRINT_POINT_WITHOUT_LIFTING`
- `END_PRINT_Z_SAFE`
- `END_PRINT_POINT`
- `END_PRINT_UNLOAD_CURRENT_NOZZLE`
- `CANCEL_PRINT_EXTERNAL`
- `ERROR_PAUSE`
- `PAUSE_BASE`
- `PAUSE_EXTERNAL`
- `PAUSE_ERROR_EXTERNAL`
- `RESUME_AFTER_CONNECT_CHECK`
- `RESUME_AFTER_ERROR_RESUME`
- `RESUME_NOZZLE_WIPE`
- `RESUME_RETURN_TO_PRINT`
- `RESUME_EXTERNAL_PROCESS`
- `RESUME_EXTERNAL_AFTER_BOX`
- `RESUME_EXTERNAL`
- `MOTOR_CANCEL_PRINT`
- `FILE_CANCEL_PRINT`
- `LOAD_MATERIAL_CLOSE_FAN2`
- `LOAD_MATERIAL_RESTORE_FAN2`
- `LOAD_MATERIAL_HEATING`
- `LOAD_MATERIAL_MATERIAL_FLUSH`
- `LOAD_MATERIAL_END`
- `QUIT_MATERIAL_HEATING`
- `QUIT_MATERIAL_CUT_MATERIAL`
- `QUIT_MATERIAL_RETRUDE_MATERIAL`
- `QUIT_MATERIAL_END`
- `CHANGE_T_PARAM`
- `CHANGE_NOZZLE_AND_LOAD_TEST`
- `CHANGE_NOZZLE_AND_PRINT_TEST`
- `SET_PIN`
- `CANCEL_CHAMBER_FAN_SWITCH`
- `M900`
- `USER_SET_EXTRUDER_TEMPERATURE`
- `WAIT_TEMP_START`
- `WAIT_TEMP_END`
- `PRINT_CALIBRATION`
- `FIRST_FLOOR_PAUSE_POSITION`
- `ZDOWN_SWITCH_SET`
- `BED_MANUAL_CAL_START`
- `BED_MANUAL_CAL_END`
- `WAIT_BED_STABLE_POS`
- `MOVE_TO_XY_OFFSET_CALIB_POS`
- `Z_OFFSET_CALIBRATION_TEST`
- `A_TriPress_STEP1`
- `A_TriPress_STEP2`
- `START_TIMER`
- `END_TIMER`
- `LOOP_XY_OFFSETCALC`
- `AC_DET_INIT`
- `OBSERVABLE_AGING_TEST`
- `OBSERVABLE_FULL_PROCESS_TEST`
- `PROBE_AND_ECS_XY`
- `ECS_XY_RUN`
- `RESPONSE_INFO`
- `product_param`
- `xyz_ready`
- `_IF_HOME_Z`
- `_IF_MOVE_XY`
- `_HOME_X`
- `_HOME_Y`
- `_HOME_Z`
- `LEAVE_FLUSH_AREA`

