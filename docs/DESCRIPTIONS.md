# K3-Konfiguration: Makro-Beschreibungen

Stand: 2026-12-10. Englische `description:`-Zeilen für Fluidd.

## gcode_macro.cfg

| Makro | Beschreibung |
|---|---|
| `PRINTER_PARAM` | Machine limits and defaults shared by the print macros. |
| `MAINTENANCE_ITEM_PARAM` | Thresholds and labels for the maintenance counters. |
| `IF_NEED_HOME` | Home only the axes that are not homed yet. |
| `Qmode` | Switch the machine into quiet mode. |
| `Qmode_exit` | Leave quiet mode and restore the standard motion limits. |
| `M204` | Set acceleration with print and travel values. |
| `M205` | Set jerk and junction deviation limits. |
| `ACCURATE_G28` | Home all axes with the accurate probing sequence. |
| `TEST_HOME` | Test the homing sequence. |
| `A_G28_test` | Test homing and repeat-probe accuracy. |
| `START_PRINT` | Prepare the machine and start a print job. |
| `PRINT_PREPARED` | Confirm that the print preparation is complete. |
| `PRINT_PREPARE_CLEAR` | Clear the print preparation state. |
| `END_PRINT_POINT_WITHOUT_LIFTING` | Move to the end position without lifting Z. |
| `END_PRINT_Z_SAFE` | Move Z to a safe height at the end of a print. |
| `END_PRINT_POINT` | Move to the end-of-print park position. |
| `END_PRINT_UNLOAD_CURRENT_NOZZLE` | Release and unload the active nozzle. |
| `END_PRINT` | Finish a print, park the head and unload the nozzle. |
| `M84` | Disable the stepper motors. |
| `CANCEL_PRINT_EXTERNAL` | Cancel a print started from an external job. |
| `FIRST_FLOOR_PAUSE` | Pause the first floor print |
| `FIRST_FLOOR_RESUME` | Resume the first floor print |
| `PAUSE` | Pause the actual running print |
| `ERROR_PAUSE` | Nozzle-change error pause only (STAY=1); else ordinary PAUSE |
| `PAUSE_BASE` | Base pause sequence used by the other pause macros. |
| `PAUSE_EXTERNAL` | Pause a job started from an external source. |
| `PAUSE_ERROR_EXTERNAL` | Pause an external job after an error. |
| `RESUME` | Resume the actual running print |
| `RESUME_AFTER_CONNECT_CHECK` | Resume after checking the box connection. |
| `RESUME_AFTER_ERROR_RESUME` | Resume after an error pause. |
| `RESUME_NOZZLE_WIPE` | Wipe the nozzle before resuming. |
| `RESUME_RETURN_TO_PRINT` | Return to the saved print position and resume. |
| `RESUME_EXTERNAL_PROCESS` | Resume an external job after the checks. |
| `RESUME_EXTERNAL_AFTER_BOX` | Resume an external job after the box check. |
| `RESUME_EXTERNAL` | Resume an external job. |
| `CANCEL_PRINT` | Cancel the actual running print |
| `MOTOR_CANCEL_PRINT` | Cancel a job and disable the motors. |
| `FILE_CANCEL_PRINT` | Cancel a job after a file error. |
| `G29` | Run the bed mesh probing sequence. |
| `BED_MESH_CALIBRATE_START_PRINT` | Home and level the bed before a print. |
| `LOAD_MATERIAL_CLOSE_FAN2` | Close the model fan before a material load. |
| `LOAD_MATERIAL_RESTORE_FAN2` | Restore the model fan after a material load. |
| `LOAD_MATERIAL_HEATING` | Heat the nozzle for a material load. |
| `LOAD_MATERIAL_MATERIAL_FLUSH` | Flush the old material at the purge position. |
| `LOAD_MATERIAL_END` | Finish a material load and restore the fans. |
| `LOAD_MATERIAL` | Load filament into the active nozzle. |
| `QUIT_MATERIAL_HEATING` | Heat the nozzle for a material unload. |
| `QUIT_MATERIAL_CUT_MATERIAL` | Cut the filament during a material unload. |
| `QUIT_MATERIAL_RETRUDE_MATERIAL` | Retract the filament to the box. |
| `QUIT_MATERIAL_END` | Finish a material unload and park. |
| `QUIT_MATERIAL` | Unload filament from the active nozzle. |
| `CALIBRATE_CUT_POS` | Calibrate the filament cutter position. |
| `CHANGE_T_PARAM` | Set the parameters for a tool change. |
| `UNINSTALL_NOZZLE` | Release the active nozzle to its dock. |
| `LOAD_NOZZLE` | Pick up a nozzle from its dock. |
| `CHANGE_T` | Change to another tool and load its nozzle. |
| `CHANGE_NOZZLE_AND_LOAD` | Change the nozzle and load filament. |
| `CHANGE_NOZZLE_AND_LOAD_TEST` | Test the nozzle change and load sequence. |
| `CHANGE_NOZZLE_AND_PRINT_TEST` | Test a nozzle change followed by a print. |
| `CHANGE_NOZZLE` | Change the active nozzle. |
| `BOARD_FAN_ON` | Turn on the mainboard cooling fan. |
| `BOARD_FAN_OFF` | Turn off the mainboard cooling fan. |
| `M106` | Set a fan speed with the printer fan mapping. |
| `SET_PIN` | Set an output pin, with special handling for the chamber fan. |
| `M107` | Turn a fan off. |
| `SET_CHAMBER_FAN` | Set the chamber fan speed. |
| `CANCEL_CHAMBER_FAN_SWITCH` | Cancel the chamber fan switch. |
| `M900` | Set pressure advance for the active extruder. |
| `USER_SET_EXTRUDER_TEMPERATURE` | Set an extruder temperature from the UI. |
| `WAIT_TEMP_START` | Start waiting for the nozzle and bed temperatures. |
| `WAIT_TEMP_END` | End the temperature wait. |
| `PRINT_TEMP_SET` | Apply the material temperatures for a print. |
| `SET_EXTRUDER_TEMP` | Set an extruder target temperature. |
| `PRINT_CALIBRATION` | Run the pre-print calibration sequence. |
| `FIRST_FLOOR_PAUSE_POSITION` | Move to the first-layer pause position. |
| `ZDOWN_SWITCH_SET` | Enable or disable the Z-down switch guard. |
| `BED_MANUAL_CAL_START` | Start manual bed leveling. |
| `BED_MANUAL_CAL_END` | Finish manual bed leveling. |
| `BED_MANUAL_CAL` | Guide through manual bed leveling. |
| `WAIT_BED_STABLE_POS` | Wait until the bed temperature is stable. |
| `Z_AXIS_CALIBRATION` | Calibrate the Z axis and the probe offset. |
| `PROBE_TEST` | Run a probe repeatability test. |
| `MOVE_TO_XY_OFFSET_CALIB_POS` | Move toolhead to XY offset calibration position |
| `Z_OFFSET_CALIBRATION` | Calibrate the Z offset of the active nozzle. |
| `Z_OFFSET_CALIBRATION_TEST` | Test the Z offset calibration. |
| `AUTOTUNE_SHAPERS` | Run input shaper autotuning for X and Y. |
| `INPUTSHAPER` | Run input shaper calibration and show the result. |
| `BELT_TENSION` | Measure the belt tension. |
| `TUNOFFINPUTSHAPER` | Disable input shaping for a test. |
| `A_TriPress_STEP1` | First step of the three-point press test. |
| `A_TriPress_STEP2` | Second step of the three-point press test. |
| `EXTRUDE_TEST` | Test extrusion at a given temperature. |
| `START_TIMER` | Start a diagnostic timer. |
| `END_TIMER` | Stop the diagnostic timer and report the time. |
| `LOOP_XY_OFFSETCALC` | Run repeated XY offset calibration with optional camera capture. |
| `AC_DET_INIT` | Initialize the AC detection input. |
| `OBSERVABLE_AGING_TEST` | Run the observable aging test sequence. |
| `OBSERVABLE_FULL_PROCESS_TEST` | Run the full observable process test. |
| `PROBE_AND_ECS_XY` | Probe Z and run the ECS XY calibration. |
| `ECS_XY_RUN` | Run the ECS XY calibration at the current position. |
| `BEDPID` | Tune the bed PID controller at TARGET. |
| `NOZZLE_PID` | Tune a nozzle PID at TARGET. NOZZLE is 0 to 3. |
| `NOZZLE_PID_HIGH` | Tune a nozzle PID at 320 degrees. NOZZLE is 0 to 3. |
| `MAINTENANCE_ITEM` | Update or display one maintenance counter. |
| `RESPONSE_INFO` | Send an informational message to the console. |

## box.cfg

| Makro | Beschreibung |
|---|---|
| `BOX_LOAD_MATERIAL_HEATING` | Heat the nozzle for a box material load. |
| `BOX_LOAD_MATERIAL_CUT_MATERIAL` | Cut the filament during a box load. |
| `BOX_LOAD_MATERIAL_RETRUDE_MATERIAL` | Retract the old filament to the box. |
| `BOX_LOAD_MATERIAL_EXTRUDE_MATERIAL` | Feed the new filament from the box. |
| `BOX_LOAD_MATERIAL_REPLACE_NOZZLE` | Replace the nozzle during a box load. |
| `BOX_LOAD_MATERIAL_MATERIAL_FLUSH` | Flush the new material after a box load. |
| `BOX_LOAD_MATERIAL_END` | Finish a box material load. |
| `BOX_LOAD_MATERIAL` | Load filament from the box into the active nozzle. |
| `BOX_QUIT_MATERIAL_HEATING` | Heat the nozzle for a box unload. |
| `BOX_QUIT_MATERIAL_REPLACE_NOZZLE` | Replace the nozzle during a box unload. |
| `BOX_QUIT_MATERIAL_CUT_MATERIAL` | Cut the filament during a box unload. |
| `BOX_QUIT_MATERIAL_RETRUDE_MATERIAL` | Retract the filament to the box. |
| `BOX_QUIT_MATERIAL_END` | Finish a box material unload. |
| `BOX_QUIT_MATERIAL` | Unload filament from the active nozzle to the box. |
| `BOX_INFO_REFRESH` | Refresh the box slot and RFID information. |
| `M8200` | Box command dispatcher for load, cut, retract, feed, flush and end. |
| `F_R_TEST` | Test the box feeder and retract direction. |

## sensorless.cfg

| Makro | Beschreibung |
|---|---|
| `xyz_ready` | Report whether X, Y and Z are homed. |
| `_IF_HOME_Z` | Home Z if it is not homed. |
| `_IF_MOVE_XY` | Home XY if needed before a move. |
| `_HOME_X` | Home the X axis without an endstop. |
| `_HOME_Y` | Home the Y axis without an endstop. |
| `_HOME_Z` | Home the Z axis with the probe. |
| `LEAVE_FLUSH_AREA` | Move out of the flush area. |

## printer_params.cfg

| Makro | Beschreibung |
|---|---|
| `product_param` | Product parameters for build size, temperatures and limits. |

130 Makros mit Beschreibung.
