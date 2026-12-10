# K3-Konfiguration: Umbau und Gegenprüfung

Stand: 2026-12-10. Arbeitsordner auf dem PC, nichts davon ist auf dem Drucker.

## printer.cfg

- Zeilen: alt 1059, neu 1115 (Differenz 56 durch Trennzeilen, Kopf und Beschreibungen)
- Abschnitte: alt 70, neu 70
- Abschnittsnamen identisch: ja
- Codezeilen (ohne Kommentare): alt 546, neu 546, identisch: ja
- Kommentarzeilen: alt 404, neu 460
- Trennzeilen mit Titel: 15 Bloecke
- Beschreibungen (`description:`): 0
- Zeilen mit chinesischen Zeichen: alt 94, neu 0

- SAVE_CONFIG-Block bytegleich: ja
- Includes am Anfang: ja

| Reihenfolgeprüfung | Ergebnis |
|---|---|
| board_pins vor stepper_x | ok |
| mcu vor stepper_x | ok |
| thermistor my_thermistor vor extruder | ok |
| thermistor custom_bed_thermistor vor heater_bed | ok |
| multi_pin heater_fans vor hotend_fan | ok |
| multi_pin heater_fan2 vor output_pin fan2_en | ok |
| chamber_temp vor heater_chamber | ok |
| outer_loop_fan1 vor heater_chamber | ok |
| prtouch_v3 vor bed_mesh | ok |
| lsm6dsoe vor resonance_tester | ok |
| lsm6dsoe vor imu_home_collision | ok |
| mcu rpi vor bl24c16f | ok |

Neue Abschnittsreihenfolge:

- include sensorless.cfg
- include gcode_macro.cfg
- include printer_params.cfg
- include box.cfg
- load_ai
- duplicate_pin_override
- board_pins mc_board
- mcu
- mcu nozzle_mcu
- mcu rpi
- bl24c16f
- pcf8574
- printer
- idle_timeout
- virtual_sdcard
- gcode_arcs
- display_status
- respond
- pause_resume
- exclude_object
- stepper_x
- mclib stepper_x
- stepper_y
- mclib stepper_y
- stepper_z
- mclib stepper_z
- motor_control
- thermistor my_thermistor
- thermistor pre_thermistor
- thermistor custom_bed_thermistor
- thermistor ntc_100k_b4300
- extruder
- extruder1
- extruder2
- extruder3
- heater_bed
- temperature_sensor chamber_temp
- verify_heater extruder
- verify_heater heater_bed
- nozzle_check
- nozzle_manager
- gcode_button ac_det
- filament_switch_sensor filament_sensor
- multi_pin heater_fans
- heater_fan hotend_fan
- heater_fan rack_fan
- output_pin fan0_en
- output_pin fan0
- static_digital_output fan1_power_control
- heater_fan outer_loop_fan1
- output_pin fan1
- multi_pin heater_fan2
- output_pin fan2_en
- output_pin fan2
- output_pin board_fan
- output_pin extruder_fan
- heater_chamber chamber
- output_pin power
- output_pin cfs_power
- prtouch_v3
- bed_mesh
- xyz_offset
- lsm6dsoe
- resonance_tester
- stepper_resonance_tester
- input_shaper
- imu_home_collision
- belt_tension
- print_mode
- pa_tester

## gcode_macro.cfg

- Zeilen: alt 2321, neu 2465 (Differenz 144 durch Trennzeilen, Kopf, Beschreibungen und PID-Parameter)
- Abschnitte: alt 109, neu 109
- Abschnittsnamen identisch: ja
- Codezeilen (ohne Kommentare): alt 1843, neu 1856, identisch: nein (+13 durch die variablen PID-Makros)
- Kommentarzeilen: alt 304, neu 342
- Trennzeilen mit Titel: 9 Bloecke
- Beschreibungen (`description:`): 105
- Zeilen mit chinesischen Zeichen: alt 106, neu 0

Neue Abschnittsreihenfolge:

- gcode_macro PRINTER_PARAM
- gcode_macro MAINTENANCE_ITEM_PARAM
- gcode_macro IF_NEED_HOME
- gcode_macro Qmode
- gcode_macro Qmode_exit
- gcode_macro M204
- gcode_macro M205
- gcode_macro ACCURATE_G28
- gcode_macro TEST_HOME
- gcode_macro A_G28_test
- delayed_gcode wait_temp
- delayed_gcode pause_fan_stop
- delayed_gcode error_pause_unlock_xy
- gcode_macro START_PRINT
- gcode_macro PRINT_PREPARED
- gcode_macro PRINT_PREPARE_CLEAR
- gcode_macro END_PRINT_POINT_WITHOUT_LIFTING
- gcode_macro END_PRINT_Z_SAFE
- gcode_macro END_PRINT_POINT
- gcode_macro END_PRINT_UNLOAD_CURRENT_NOZZLE
- gcode_macro END_PRINT
- gcode_macro M84
- gcode_macro CANCEL_PRINT_EXTERNAL
- gcode_macro FIRST_FLOOR_PAUSE
- gcode_macro FIRST_FLOOR_RESUME
- gcode_macro PAUSE
- gcode_macro ERROR_PAUSE
- gcode_macro PAUSE_BASE
- gcode_macro PAUSE_EXTERNAL
- gcode_macro PAUSE_ERROR_EXTERNAL
- gcode_macro RESUME
- gcode_macro RESUME_AFTER_CONNECT_CHECK
- gcode_macro RESUME_AFTER_ERROR_RESUME
- gcode_macro RESUME_NOZZLE_WIPE
- gcode_macro RESUME_RETURN_TO_PRINT
- gcode_macro RESUME_EXTERNAL_PROCESS
- gcode_macro RESUME_EXTERNAL_AFTER_BOX
- gcode_macro RESUME_EXTERNAL
- gcode_macro CANCEL_PRINT
- gcode_macro MOTOR_CANCEL_PRINT
- gcode_macro FILE_CANCEL_PRINT
- gcode_macro G29
- gcode_macro BED_MESH_CALIBRATE_START_PRINT
- gcode_macro LOAD_MATERIAL_CLOSE_FAN2
- gcode_macro LOAD_MATERIAL_RESTORE_FAN2
- gcode_macro LOAD_MATERIAL_HEATING
- gcode_macro LOAD_MATERIAL_MATERIAL_FLUSH
- gcode_macro LOAD_MATERIAL_END
- gcode_macro LOAD_MATERIAL
- gcode_macro QUIT_MATERIAL_HEATING
- gcode_macro QUIT_MATERIAL_CUT_MATERIAL
- gcode_macro QUIT_MATERIAL_RETRUDE_MATERIAL
- gcode_macro QUIT_MATERIAL_END
- gcode_macro QUIT_MATERIAL
- gcode_macro CALIBRATE_CUT_POS
- gcode_macro CHANGE_T_PARAM
- gcode_macro UNINSTALL_NOZZLE
- gcode_macro LOAD_NOZZLE
- gcode_macro CHANGE_T
- gcode_macro CHANGE_NOZZLE_AND_LOAD
- gcode_macro CHANGE_NOZZLE_AND_LOAD_TEST
- gcode_macro CHANGE_NOZZLE_AND_PRINT_TEST
- gcode_macro CHANGE_NOZZLE
- gcode_macro BOARD_FAN_ON
- gcode_macro BOARD_FAN_OFF
- gcode_macro M106
- gcode_macro SET_PIN
- gcode_macro M107
- gcode_macro SET_CHAMBER_FAN
- gcode_macro CANCEL_CHAMBER_FAN_SWITCH
- gcode_macro M900
- gcode_macro USER_SET_EXTRUDER_TEMPERATURE
- gcode_macro WAIT_TEMP_START
- gcode_macro WAIT_TEMP_END
- gcode_macro PRINT_TEMP_SET
- gcode_macro SET_EXTRUDER_TEMP
- gcode_macro PRINT_CALIBRATION
- gcode_macro FIRST_FLOOR_PAUSE_POSITION
- gcode_macro ZDOWN_SWITCH_SET
- gcode_macro BED_MANUAL_CAL_START
- gcode_macro BED_MANUAL_CAL_END
- gcode_macro BED_MANUAL_CAL
- gcode_macro WAIT_BED_STABLE_POS
- gcode_macro Z_AXIS_CALIBRATION
- gcode_macro PROBE_TEST
- gcode_macro MOVE_TO_XY_OFFSET_CALIB_POS
- gcode_macro Z_OFFSET_CALIBRATION
- gcode_macro Z_OFFSET_CALIBRATION_TEST
- gcode_macro AUTOTUNE_SHAPERS
- gcode_macro INPUTSHAPER
- gcode_macro BELT_TENSION
- gcode_macro TUNOFFINPUTSHAPER
- gcode_macro A_TriPress_STEP1
- gcode_macro A_TriPress_STEP2
- gcode_macro EXTRUDE_TEST
- gcode_macro START_TIMER
- gcode_macro END_TIMER
- gcode_macro LOOP_XY_OFFSETCALC
- gcode_macro AC_DET_INIT
- delayed_gcode ac_det_startup
- gcode_macro OBSERVABLE_AGING_TEST
- gcode_macro OBSERVABLE_FULL_PROCESS_TEST
- gcode_macro PROBE_AND_ECS_XY
- gcode_macro ECS_XY_RUN
- gcode_macro BEDPID
- gcode_macro NOZZLE_PID
- gcode_macro NOZZLE_PID_HIGH
- gcode_macro MAINTENANCE_ITEM
- gcode_macro RESPONSE_INFO

## box.cfg

- Zeilen: alt 358, neu 408 (Differenz 50 durch Trennzeilen, Kopf und Beschreibungen)
- Abschnitte: alt 23, neu 23
- Abschnittsnamen identisch: ja
- Codezeilen (ohne Kommentare): alt 206, neu 206, identisch: ja
- Kommentarzeilen: alt 124, neu 156
- Trennzeilen mit Titel: 7 Bloecke
- Beschreibungen (`description:`): 17
- Zeilen mit chinesischen Zeichen: alt 63, neu 0

Neue Abschnittsreihenfolge:

- serial_485 serial485
- auto_addr
- filament_rack
- cut
- box
- rfid
- gcode_macro BOX_LOAD_MATERIAL_HEATING
- gcode_macro BOX_LOAD_MATERIAL_CUT_MATERIAL
- gcode_macro BOX_LOAD_MATERIAL_RETRUDE_MATERIAL
- gcode_macro BOX_LOAD_MATERIAL_EXTRUDE_MATERIAL
- gcode_macro BOX_LOAD_MATERIAL_REPLACE_NOZZLE
- gcode_macro BOX_LOAD_MATERIAL_MATERIAL_FLUSH
- gcode_macro BOX_LOAD_MATERIAL_END
- gcode_macro BOX_LOAD_MATERIAL
- gcode_macro BOX_QUIT_MATERIAL_HEATING
- gcode_macro BOX_QUIT_MATERIAL_REPLACE_NOZZLE
- gcode_macro BOX_QUIT_MATERIAL_CUT_MATERIAL
- gcode_macro BOX_QUIT_MATERIAL_RETRUDE_MATERIAL
- gcode_macro BOX_QUIT_MATERIAL_END
- gcode_macro BOX_QUIT_MATERIAL
- gcode_macro BOX_INFO_REFRESH
- gcode_macro M8200
- gcode_macro F_R_TEST

## sensorless.cfg

- Zeilen: alt 219, neu 249 (Differenz 30 durch Trennzeilen, Kopf und Beschreibungen)
- Abschnitte: alt 9, neu 9
- Abschnittsnamen identisch: ja
- Codezeilen (ohne Kommentare): alt 155, neu 155, identisch: ja
- Kommentarzeilen: alt 37, neu 60
- Trennzeilen mit Titel: 4 Bloecke
- Beschreibungen (`description:`): 7
- Zeilen mit chinesischen Zeichen: alt 3, neu 0

Neue Abschnittsreihenfolge:

- force_move
- gcode_macro xyz_ready
- gcode_macro _IF_HOME_Z
- gcode_macro _IF_MOVE_XY
- gcode_macro _HOME_X
- gcode_macro _HOME_Y
- gcode_macro _HOME_Z
- gcode_macro LEAVE_FLUSH_AREA
- homing_override

## printer_params.cfg

- Zeilen: alt 35, neu 53 (Differenz 18 durch Trennzeilen, Kopf und Beschreibungen)
- Abschnitte: alt 3, neu 3
- Abschnittsnamen identisch: ja
- Codezeilen (ohne Kommentare): alt 18, neu 18, identisch: ja
- Kommentarzeilen: alt 14, neu 31
- Trennzeilen mit Titel: 2 Bloecke
- Beschreibungen (`description:`): 1
- Zeilen mit chinesischen Zeichen: alt 5, neu 0

Neue Abschnittsreihenfolge:

- fan_feedback
- custom_macro
- gcode_macro product_param

## motor_control.cfg

- Zeilen: alt 341, neu 355 (Differenz 14 durch Trennzeilen, Kopf und Beschreibungen)
- Abschnitte: alt 1, neu 1
- Abschnittsnamen identisch: ja
- Codezeilen (ohne Kommentare): alt 67, neu 67, identisch: ja
- Kommentarzeilen: alt 218, neu 232
- Trennzeilen mit Titel: 1 Bloecke
- Beschreibungen (`description:`): 0
- Zeilen mit chinesischen Zeichen: alt 1, neu 0

Neue Abschnittsreihenfolge:

- motor_control

## Prüfsummen

| Datei | SHA-256 |
|---|---|
| original/printer.cfg | `57f77e66d8014b1b4405be2ed734c1f88e9929334ce297a04bbe77adb5c98302` |
| neu/printer.cfg | `1bb034e6b79dc766847274516e66e546afbdaa19e7e3d3f5af8d3681eb84fd56` |
| original/gcode_macro.cfg | `48f044e37b7431ef241e834173c1e5c2065e59773f2604aed1c9c9b3b88fde59` |
| neu/gcode_macro.cfg | `b8efbc727c700d3b30d3903b0c8acab7cac281de0be29d403a61d669bc6f1d50` |
| original/box.cfg | `7f34a65fac42e3eb2d6a05afc1bd5a40ba0038cf15a33c3353a62af997478eec` |
| neu/box.cfg | `01973ffe6ca702998dcda650d0d13f4f5d5c19098cdae0b84cc8fa135e9bed62` |
| original/sensorless.cfg | `fd85c8adc21aab26f5f8597ade7f02e4c93bc7cfb558f718de84e0835577781c` |
| neu/sensorless.cfg | `199efd736023a9849e97b24ca8db0d42ecddf90995680090decd357ab3298ad0` |
| original/printer_params.cfg | `a262b61c3051b56e11a27e5d10c73237037ec3c93e9584cdfb729dc86670d8c6` |
| neu/printer_params.cfg | `f9b1baf705a61b31ed18848756308be017ff8f921a0c35765a3ed0230620eaef` |
| original/motor_control.cfg | `c76a231d4f8167ec3ca5b632a199ac7660621ce717f23ddbeddccb8a02fbb461` |
| neu/motor_control.cfg | `e4bbc8e9d3c78b850988420f208996edff4969e85c723229687bb0e2f845af35` |

## Was noch nicht geprüft ist

Die wirksame Klipper-Konfiguration lässt sich nur auf dem Drucker vergleichen. Der Codevergleich zeigt, dass alle Werte, Pins und Makro-Rümpfe gleich geblieben sind; der letzte Beweis ist der Vergleich von `configfile.config` vor und nach dem Aufspielen.

## Offene Punkte

- Die wirksame Konfiguration und `ready` lassen sich erst nach dem Kopieren prüfen.
- `motor_control.cfg` ist in `printer.cfg` auskommentiert und erscheint nicht in der wirksamen Konfiguration; dort trägt der Codevergleich die Prüfung.
- Der Drucker steht auf dem alten Stand; die neue Fassung liegt nur im Arbeitsordner.

## Ablauf für das Kopieren (erst nach Freigabe)

1. Drucker `ready`, Box `connect`.
2. Wirksame Konfiguration vorher lesen.
3. Dateien sichern; das Skript legt `*.bak.<Zeitstempel>` an.
4. Neue Dateien über stdin kopieren.
5. `/etc/init.d/klipper restart` statt `FIRMWARE_RESTART`, weil der Host-MCU `rpi` sonst in den Shutdown geht.
6. `ready` abwarten, wirksame Konfiguration nachher lesen und vergleichen.
7. Bei Abweichung zurückstellen.

