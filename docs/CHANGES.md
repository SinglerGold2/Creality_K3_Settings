# K3-Konfiguration: Änderungsliste

Stand: 2026-12-10. Grundlage: Original und neu im Arbeitsordner. Keine Codezeile geändert; Beschreibungen ergänzt, Liste in `DESCRIPTIONS.md`.

## printer.cfg

| Neu | Abschnitt | Alt |
|---|---|---|
| 1 | `include sensorless.cfg` | 1 |
| 2 | `include gcode_macro.cfg` | 2 |
| 3 | `include printer_params.cfg` | 3 |
| 4 | `include box.cfg` | 4 |
| 5 | `load_ai` | 5 |
| 6 | `duplicate_pin_override` | 6 |
| 7 | `board_pins mc_board` | 7 |
| 8 | `mcu` | 8 |
| 9 | `mcu nozzle_mcu` | 9 |
| 10 | `mcu rpi` | 12 |
| 11 | `bl24c16f` | 13 |
| 12 | `pcf8574` | 30 |
| 13 | `printer` | 63 |
| 14 | `idle_timeout` | 14 |
| 15 | `virtual_sdcard` | 15 |
| 16 | `gcode_arcs` | 16 |
| 17 | `display_status` | 61 |
| 18 | `respond` | 62 |
| 19 | `pause_resume` | 64 |
| 20 | `exclude_object` | 65 |
| 21 | `stepper_x` | 17 |
| 22 | `mclib stepper_x` | 18 |
| 23 | `stepper_y` | 19 |
| 24 | `mclib stepper_y` | 20 |
| 25 | `stepper_z` | 21 |
| 26 | `mclib stepper_z` | 22 |
| 27 | `motor_control` | 55 |
| 28 | `thermistor my_thermistor` | 24 |
| 29 | `thermistor pre_thermistor` | 25 |
| 30 | `thermistor custom_bed_thermistor` | 33 |
| 31 | `thermistor ntc_100k_b4300` | 34 |
| 32 | `extruder` | 26 |
| 33 | `extruder1` | 27 |
| 34 | `extruder2` | 28 |
| 35 | `extruder3` | 29 |
| 36 | `heater_bed` | 35 |
| 37 | `temperature_sensor chamber_temp` | 50 |
| 38 | `verify_heater extruder` | 10 |
| 39 | `verify_heater heater_bed` | 11 |
| 40 | `nozzle_check` | 31 |
| 41 | `nozzle_manager` | 32 |
| 42 | `gcode_button ac_det` | 36 |
| 43 | `filament_switch_sensor filament_sensor` | 37 |
| 44 | `multi_pin heater_fans` | 38 |
| 45 | `heater_fan hotend_fan` | 39 |
| 46 | `heater_fan rack_fan` | 40 |
| 47 | `output_pin fan0_en` | 41 |
| 48 | `output_pin fan0` | 42 |
| 49 | `static_digital_output fan1_power_control` | 43 |
| 50 | `heater_fan outer_loop_fan1` | 44 |
| 51 | `output_pin fan1` | 45 |
| 52 | `multi_pin heater_fan2` | 46 |
| 53 | `output_pin fan2_en` | 47 |
| 54 | `output_pin fan2` | 48 |
| 55 | `output_pin board_fan` | 49 |
| 56 | `output_pin extruder_fan` | 52 |
| 57 | `heater_chamber chamber` | 51 |
| 58 | `output_pin power` | 53 |
| 59 | `output_pin cfs_power` | 54 |
| 60 | `prtouch_v3` | 58 |
| 61 | `bed_mesh` | 59 |
| 62 | `xyz_offset` | 60 |
| 63 | `lsm6dsoe` | 56 |
| 64 | `resonance_tester` | 57 |
| 65 | `stepper_resonance_tester` | 23 |
| 66 | `input_shaper` | 66 |
| 67 | `imu_home_collision` | 67 |
| 68 | `belt_tension` | 68 |
| 69 | `print_mode` | 69 |
| 70 | `pa_tester` | 70 |

Geänderte Zeilen (nur Kommentare):

| Abschnitt | Alt | Neu |
|---|---|---|
| `exclude_object` | # distance_ratio: 0.85  # 向上快速运动距离的比例系数 | # distance_ratio: 0.85  # ratio of the fast upward move |
| `exclude_object` | # quick_speed: 30 # mm/s  下降速度 | # quick_speed: 30 # mm/s descent speed |
| `exclude_object` | # slow_speed: 10 # mm/s  探测速度 | # slow_speed: 10 # mm/s probe speed |
| `exclude_object` | # rising_dist: 10 # mm  首次探测到光电后的上升距离 | # rising_dist: 10 # mm rise after the first optical trigger |
| `exclude_object` | # safe_dist: 40 # mm  热床倾斜偏差安全值 一侧光电触发后，另一侧允许下降的距离 | # safe_dist: 40 # mm bed tilt safety margin, allowed descent on the other side after one optical trigger |
| `exclude_object` | # filter_cnt: 10 # 连续触发限位的次数，用作滤波 | # filter_cnt: 10 # consecutive endstop triggers used as a filter |
| `exclude_object` | # timeout: 40 # s 单次探测超时时间 | # timeout: 40 # s single probe timeout |
| `exclude_object` | # retries: 5 # 重试次数 | # retries: 5 # retry count |
| `exclude_object` | # retry_tolerance: 10  # 两个光电的调整允许的最大偏差 10步 步距是0.0025mm | # retry_tolerance: 10  # max deviation between the two optical sensors, 10 steps at 0.0025 mm |
| `exclude_object` | # # endstop_pin_z: PD12, PD13  # 光电触发,多个光电配置方式：endstop_pin_z: PA15, PA8... 最多支持4个 | # # endstop_pin_z: PD12, PD13  # optical trigger; multiple sensors: endstop_pin_z: PA15, PA8... up to 4 |
| `exclude_object` | # zd_up: 0  # 步进电机远离限位开关的电平 | # zd_up: 0  # level that moves the stepper away from the endstop |
| `exclude_object` | # zes_untrig: 1  # 限位开关未触发时的电平 | # zes_untrig: 1  # level when the endstop is not triggered |
| `exclude_object` | # zmax_safe_pox_diff: 2 # zmax_safe_pox = stepper_z中的position_max-zmax_safe_pox_diff | # zmax_safe_pox_diff: 2 # zmax_safe_pox = stepper_z position_max - zmax_safe_pox_diff |
| `exclude_object` | # ch_max_dis: 5 # 模块最大行程，单位 mm | # ch_max_dis: 5 # module maximum travel (mm) |
| `exclude_object` | # ch_best_n:  140 # 皮带最佳受力，单位 N | # ch_best_n:  140 # optimal belt tension (N) |
| `exclude_object` | # ch_best_error: 0.15   #皮带检测误差值±0.15 | # ch_best_error: 0.15   # belt measurement tolerance +-0.15 |
| `exclude_object` | # ch_max_dis: 5 # 模块最大行程，单位 mm | # ch_max_dis: 5 # module maximum travel (mm) |
| `exclude_object` | # ch_best_n:  140 # 皮带最佳受力，单位 N | # ch_best_n:  140 # optimal belt tension (N) |
| `exclude_object` | # ch_best_error: 0.15   #皮带检测误差值±0.15 | # ch_best_error: 0.15   # belt measurement tolerance +-0.15 |
| `mclib stepper_x` | sample_resitor: 0.05    # 单位：欧姆 | sample_resitor: 0.05    # unit: ohm |
| `mclib stepper_y` | sample_resitor: 0.05    # 单位：欧姆 | sample_resitor: 0.05    # unit: ohm |
| `mclib stepper_z` | sample_resitor: 0.05    # 单位：欧姆 | sample_resitor: 0.05    # unit: ohm |
| `mclib stepper_z` | # sample_resitor: 0.05    # 单位：欧姆 | # sample_resitor: 0.05    # unit: ohm |
| `motor_control` | # cut_pos_offset: 0.4  # 切刀位置补偿系数 mm | # cut_pos_offset: 0.4  # cutter position compensation factor (mm) |
| `thermistor custom_bed_thermistor` | resistance1: 100000#无需补偿 | resistance1: 100000# no compensation |
| `thermistor custom_bed_thermistor` | resistance2: 11598#补偿7℃ | resistance2: 11598# 7 C compensation |
| `thermistor custom_bed_thermistor` | resistance3: 6610#无补偿 | resistance3: 6610# no compensation |
| `extruder` | # 玻璃头喷嘴 | # glass-tip nozzle |
| `extruder1` | # 玻璃头喷嘴 | # glass-tip nozzle |
| `extruder2` | # 玻璃头喷嘴 | # glass-tip nozzle |
| `extruder3` | # 玻璃头喷嘴 | # glass-tip nozzle |
| `nozzle_check` | # 只用 fm17622,rfid的: | # fm17622/RFID only: |
| `nozzle_check` | # 只用按钮，霍尔的: | # buttons/Hall sensors only: |
| `nozzle_check` | # 同时启用 button + fm17622（顺序决定返回 tuple 的顺序）: | # enable button + fm17622 together (order defines the returned tuple): |
| `nozzle_manager` | load_silicone_x_offs: 3.0 #装载喷头途径硅胶时X轴偏右量(mm) | load_silicone_x_offs: 3.0 # X offset to the right when the nozzle passes the silicone (mm) |
| `nozzle_manager` | release_silicone_x_offs: -4.0 #释放喷头途径硅胶时X轴偏左量(mm) | release_silicone_x_offs: -4.0 # X offset to the left when the nozzle is released past the silicone (mm) |
| `nozzle_manager` | xy_calib_buttons_pos:  2.4, 310, 9.6,312.5, 263.5,312.5 #分别为x校准的button坐标P0，y校准的2个button坐标P1 P2，理论值，为(x0,y0,x1,y1,x2,y2) | xy_calib_buttons_pos:  2.4, 310, 9.6,312.5, 263.5,312.5 # X calibration button P0 and the two Y buttons P1/P2, nominal values (x0,y0,x1,y1,x2,y2) |
| `nozzle_manager` | xy_calib_buttons_result: 2.4, 312.5, 312.5 #分别为x校准的button P0结果，y校准的2个button P1 P2结果,实际值，为(x0_result,y1_result,y2_result) | xy_calib_buttons_result: 2.4, 312.5, 312.5 # measured X button P0 and Y buttons P1/P2 results, (x0_result,y1_result,y2_result) |
| `nozzle_manager` | xy_calib_buttons_pins: !PA4, !PB11, !PA5 #分别为x校准的button引脚，y校准的2个button引脚 | xy_calib_buttons_pins: !PA4, !PB11, !PA5 # pins of the X calibration button and the two Y calibration buttons |
| `nozzle_manager` | max_xy_buttons_offset:3 #x、y校准，最大偏差+-3mm | max_xy_buttons_offset:3 # X/Y calibration, maximum deviation +-3 mm |
| `nozzle_manager` | button_depth:0.4 #用于补偿y校准的2个button坐标P1 P2按钮厚度 | button_depth:0.4 # button thickness compensation for the two Y calibration buttons P1/P2 |
| `nozzle_manager` | first_cut_pos_x_offset: 56.5 #用于开机第一次打开挤出机把手,可能和切刀校准坐标相关 | first_cut_pos_x_offset: 56.5 # first extruder handle opening after boot, may relate to the cutter calibration position |
| `nozzle_manager` | extrude_move_firstly: False # True:释放喷头先开合再横移 False:先横移到位再开合 | extrude_move_firstly: False # True: open/close the nozzle before moving, False: move first, then open/close |
| `nozzle_manager` | # F039热床温度补偿参数 | # F039 bed temperature compensation parameters |
| `filament_switch_sensor filament_sensor` | # B_风扇 | # B fan |
| `filament_switch_sensor filament_sensor` | # CP_风扇 | # CP fan |
| `filament_switch_sensor filament_sensor` | # PTC腔体风扇 | # PTC chamber fan |
| `filament_switch_sensor filament_sensor` | # # 预热风扇 | # # preheat fan |
| `output_pin fan0_en` | # 模型风扇 | # model cooling fan |
| `static_digital_output fan1_power_control` | # 顶罩外排风扇（4线PWM，PB12为转速反馈） | # top-cover exhaust fan (4-wire PWM, PB12 is the tach signal) |
| `heater_fan outer_loop_fan1` | # 顶罩外排风扇手动控制（与outer_loop_fan复用PA4） | # manual control of the top-cover exhaust fan (shares PA4 with outer_loop_fan) |
| `output_pin fan1` | # 机箱风扇 | # case fan |
| `output_pin fan1` | #辅助风扇 | # auxiliary fan |
| `output_pin fan2` | # 主板散热风扇（2线，上电默认关） | # mainboard cooling fan (2-wire, off by default) |
| `output_pin board_fan` | # 喷头架背板喉管风扇 | # hotend bracket backplate heatbreak fan |
| `output_pin board_fan` | # 主板散热风扇 | # mainboard cooling fan |
| `output_pin board_fan` | # 腔体温度传感器 | # chamber temperature sensor |
| `heater_chamber chamber` | # pin: PE1 #机箱风扇联动 | # pin: PE1 # case fan link |
| `output_pin cfs_power` | # ADC模拟开关 | # ADC analog switch |
| `prtouch_v3` | # prth_tmp_comp: 26,300,0,0.135 #默认使用非线性温度补偿功能，26,300,0,0.11 使用2.5mm不削薄应变片+提高应变片激励电压方案 #26,300,0,0.135削薄应变片  | # prth_tmp_comp: 26,300,0,0.135 # non-linear temperature compensation is the default; 26,300,0,0.11 uses a 2.5 mm unthinned strain gauge with higher excitation voltage #26,300,0,0.135 thinned strain gauge  |
| `prtouch_v3` | enable_not_linear_comp:True #是否使能温度非线性补偿功能，True使能 False不使能(使用线性补偿) | enable_not_linear_comp:True # enable non-linear temperature compensation, True on, False off (linear compensation) |
| `prtouch_v3` | # prth_gas_calr:0.001 # 高斯滤波标准差的开方，0.001 ~ 10，值越小，网床平滑滤波程序越弱,注释为关闭 | # prth_gas_calr:0.001 # square root of the Gaussian filter sigma, 0.001 to 10; smaller is weaker smoothing; commented out means off |
| `prtouch_v3` | # regional_prtouch_switch: False # 区域调平开关，默认True开启 | # regional_prtouch_switch: False # regional leveling, on by default |
| `prtouch_v3` | horizontal_move_z_quick: 1 # mm 探测时的抬升高度  | horizontal_move_z_quick: 1 # mm lift height while probing  |
| `prtouch_v3` | prth_clr_brush_pos = 32, 293#64, 328   ## #硅胶刷上擦拭区的中间位置 | prth_clr_brush_pos = 32, 293#64, 328   ## # center of the wiping area on the silicone brush |
| `prtouch_v3` | prth_clr_probe_pos = 82, 264   ## #热床上擦拭区的附近位置探测高度 | prth_clr_probe_pos = 82, 264   ## # probe height near the wiping area on the bed |
| `prtouch_v3` | prth_clr_pose = 82, 269, 10    ## #热床上喷头擦拭区的位置 | prth_clr_pose = 82, 269, 10    ## # nozzle wiping position on the bed |
| `prtouch_v3` | need_steady_regional:0.8 # 需要热床稳定区域 | need_steady_regional:0.8 # bed stability region |
| `xyz_offset` | ecs_capture_pin: PA15 # 输入捕获引脚 F031引脚PD15 | ecs_capture_pin: PA15 # input capture pin, F031 pin PD15 |
| `xyz_offset` | ecs_enable_pin: PD4 # 使能引脚 F039引脚PD4,F031引脚PD14 | ecs_enable_pin: PD4 # enable pin, F039 pin PD4, F031 pin PD14 |
| `xyz_offset` | ecs_probe_pos: 36, 270 # 探测块坐标 | ecs_probe_pos: 36, 270 # probe block coordinates |
| `xyz_offset` | ecs_away_height: 0.25 # 喷嘴离涡流传感器高度 | ecs_away_height: 0.25 # nozzle height above the eddy sensor |
| `xyz_offset` | ecs_center_pos: 22, 270 # 扫面开始坐标 | ecs_center_pos: 22, 270 # scan start coordinates |
| `xyz_offset` | ecs_scan_length: 5 # 扫面长度 | ecs_scan_length: 5 # scan length |
| `xyz_offset` | ecs_scan_resolution: 0.5 # 扫面分辨率 | ecs_scan_resolution: 0.5 # scan resolution |
| `resonance_tester` | accel_chip_z: lsm6dsoe #Z轴加速度计配置 | accel_chip_z: lsm6dsoe # Z-axis accelerometer |
| `resonance_tester` | sweeping_period: 1.2 #为0时使用旧的测量方法 | sweeping_period: 1.2 # 0 uses the old measurement method |
| `imu_home_collision` | capture_distance_mm: 2    # homing_retract_dist - capture_distance_mm 二次回零开始后移动该距离，再开始探测数据 | capture_distance_mm: 2    # homing_retract_dist - capture_distance_mm: distance moved after the second home before capturing data |
| `imu_home_collision` | apply_compensation: True #False       # True 时在回零后应用 IMU 补偿 | apply_compensation: True #False       # True applies IMU compensation after homing |
| `imu_home_collision` | compensation_max_mm: 1       # 单边最大补偿（mm），超限则钳位 | compensation_max_mm: 1       # maximum compensation per side (mm), clamped |
| `imu_home_collision` | compensation_finalize_timeout_s: 3.0   # 等待 IMU 数据就绪的最长时间 | compensation_finalize_timeout_s: 3.0   # maximum wait for IMU data |
| `belt_tension` | up_test_pos:  250,10   # 上皮带轴测试位置 | up_test_pos:  250,10   # upper belt axis test position |
| `belt_tension` | down_test_pos:  10,10  # 下皮带轴测试位置 | down_test_pos:  10,10  # lower belt axis test position |
| `belt_tension` | tension_min: 36    #张力的合理范围，最小值(N) | tension_min: 36    # valid tension range, minimum (N) |
| `belt_tension` | tension_max: 40    #张力的合理范围，最大值(N) | tension_max: 40    # valid tension range, maximum (N) |
| `pa_tester` | # 传感器对象名 | # sensor object name |
| `pa_tester` | # 体积流量，单位 mm³/s | # volumetric flow (mm³/s) |
| `pa_tester` | # 首次高速预挤出长度，单位 mm | # first high-speed purge length (mm) |
| `pa_tester` | # 每个低/高流量段持续时间，单位 s | # duration of each low/high flow segment (s) |
| `pa_tester` | #重复测试次数 | # number of test repetitions |
| `pa_tester` | # 力信号三角窗滤波时间，单位 s | # triangular filter window for the force signal (s) |
| `pa_tester` | # 可选：step_response（默认）或 search_overshoot | # optional: step_response (default) or search_overshoot |
| `pa_tester` | # 可选：已知传感器极性时设置。0 表示自动识别 | # optional: set when the sensor polarity is known; 0 auto-detects |
| `pa_tester` | # NAME= 时的 CSV 保存路径 | # CSV output path for NAME= |

94 geänderte Zeilen in `printer.cfg`.

## gcode_macro.cfg

| Neu | Abschnitt | Alt |
|---|---|---|
| 1 | `gcode_macro PRINTER_PARAM` | 1 |
| 2 | `gcode_macro MAINTENANCE_ITEM_PARAM` | 2 |
| 3 | `gcode_macro IF_NEED_HOME` | 7 |
| 4 | `gcode_macro Qmode` | 19 |
| 5 | `gcode_macro Qmode_exit` | 20 |
| 6 | `gcode_macro M204` | 21 |
| 7 | `gcode_macro M205` | 22 |
| 8 | `gcode_macro ACCURATE_G28` | 35 |
| 9 | `gcode_macro TEST_HOME` | 82 |
| 10 | `gcode_macro A_G28_test` | 86 |
| 11 | `delayed_gcode wait_temp` | 28 |
| 12 | `delayed_gcode pause_fan_stop` | 31 |
| 13 | `delayed_gcode error_pause_unlock_xy` | 32 |
| 14 | `gcode_macro START_PRINT` | 41 |
| 15 | `gcode_macro PRINT_PREPARED` | 42 |
| 16 | `gcode_macro PRINT_PREPARE_CLEAR` | 43 |
| 17 | `gcode_macro END_PRINT_POINT_WITHOUT_LIFTING` | 44 |
| 18 | `gcode_macro END_PRINT_Z_SAFE` | 45 |
| 19 | `gcode_macro END_PRINT_POINT` | 46 |
| 20 | `gcode_macro END_PRINT_UNLOAD_CURRENT_NOZZLE` | 47 |
| 21 | `gcode_macro END_PRINT` | 48 |
| 22 | `gcode_macro M84` | 49 |
| 23 | `gcode_macro CANCEL_PRINT_EXTERNAL` | 50 |
| 24 | `gcode_macro FIRST_FLOOR_PAUSE` | 51 |
| 25 | `gcode_macro FIRST_FLOOR_RESUME` | 52 |
| 26 | `gcode_macro PAUSE` | 53 |
| 27 | `gcode_macro ERROR_PAUSE` | 54 |
| 28 | `gcode_macro PAUSE_BASE` | 55 |
| 29 | `gcode_macro PAUSE_EXTERNAL` | 56 |
| 30 | `gcode_macro PAUSE_ERROR_EXTERNAL` | 57 |
| 31 | `gcode_macro RESUME` | 65 |
| 32 | `gcode_macro RESUME_AFTER_CONNECT_CHECK` | 66 |
| 33 | `gcode_macro RESUME_AFTER_ERROR_RESUME` | 67 |
| 34 | `gcode_macro RESUME_NOZZLE_WIPE` | 68 |
| 35 | `gcode_macro RESUME_RETURN_TO_PRINT` | 69 |
| 36 | `gcode_macro RESUME_EXTERNAL_PROCESS` | 70 |
| 37 | `gcode_macro RESUME_EXTERNAL_AFTER_BOX` | 71 |
| 38 | `gcode_macro RESUME_EXTERNAL` | 72 |
| 39 | `gcode_macro CANCEL_PRINT` | 73 |
| 40 | `gcode_macro MOTOR_CANCEL_PRINT` | 74 |
| 41 | `gcode_macro FILE_CANCEL_PRINT` | 75 |
| 42 | `gcode_macro G29` | 76 |
| 43 | `gcode_macro BED_MESH_CALIBRATE_START_PRINT` | 80 |
| 44 | `gcode_macro LOAD_MATERIAL_CLOSE_FAN2` | 8 |
| 45 | `gcode_macro LOAD_MATERIAL_RESTORE_FAN2` | 9 |
| 46 | `gcode_macro LOAD_MATERIAL_HEATING` | 10 |
| 47 | `gcode_macro LOAD_MATERIAL_MATERIAL_FLUSH` | 11 |
| 48 | `gcode_macro LOAD_MATERIAL_END` | 12 |
| 49 | `gcode_macro LOAD_MATERIAL` | 13 |
| 50 | `gcode_macro QUIT_MATERIAL_HEATING` | 14 |
| 51 | `gcode_macro QUIT_MATERIAL_CUT_MATERIAL` | 15 |
| 52 | `gcode_macro QUIT_MATERIAL_RETRUDE_MATERIAL` | 16 |
| 53 | `gcode_macro QUIT_MATERIAL_END` | 17 |
| 54 | `gcode_macro QUIT_MATERIAL` | 18 |
| 55 | `gcode_macro CALIBRATE_CUT_POS` | 58 |
| 56 | `gcode_macro CHANGE_T_PARAM` | 92 |
| 57 | `gcode_macro UNINSTALL_NOZZLE` | 93 |
| 58 | `gcode_macro LOAD_NOZZLE` | 94 |
| 59 | `gcode_macro CHANGE_T` | 95 |
| 60 | `gcode_macro CHANGE_NOZZLE_AND_LOAD` | 99 |
| 61 | `gcode_macro CHANGE_NOZZLE_AND_LOAD_TEST` | 100 |
| 62 | `gcode_macro CHANGE_NOZZLE_AND_PRINT_TEST` | 101 |
| 63 | `gcode_macro CHANGE_NOZZLE` | 102 |
| 64 | `gcode_macro BOARD_FAN_ON` | 4 |
| 65 | `gcode_macro BOARD_FAN_OFF` | 5 |
| 66 | `gcode_macro M106` | 23 |
| 67 | `gcode_macro SET_PIN` | 24 |
| 68 | `gcode_macro M107` | 25 |
| 69 | `gcode_macro SET_CHAMBER_FAN` | 38 |
| 70 | `gcode_macro CANCEL_CHAMBER_FAN_SWITCH` | 90 |
| 71 | `gcode_macro M900` | 26 |
| 72 | `gcode_macro USER_SET_EXTRUDER_TEMPERATURE` | 27 |
| 73 | `gcode_macro WAIT_TEMP_START` | 29 |
| 74 | `gcode_macro WAIT_TEMP_END` | 30 |
| 75 | `gcode_macro PRINT_TEMP_SET` | 36 |
| 76 | `gcode_macro SET_EXTRUDER_TEMP` | 40 |
| 77 | `gcode_macro PRINT_CALIBRATION` | 33 |
| 78 | `gcode_macro FIRST_FLOOR_PAUSE_POSITION` | 34 |
| 79 | `gcode_macro ZDOWN_SWITCH_SET` | 37 |
| 80 | `gcode_macro BED_MANUAL_CAL_START` | 77 |
| 81 | `gcode_macro BED_MANUAL_CAL_END` | 78 |
| 82 | `gcode_macro BED_MANUAL_CAL` | 79 |
| 83 | `gcode_macro WAIT_BED_STABLE_POS` | 81 |
| 84 | `gcode_macro Z_AXIS_CALIBRATION` | 89 |
| 85 | `gcode_macro PROBE_TEST` | 91 |
| 86 | `gcode_macro MOVE_TO_XY_OFFSET_CALIB_POS` | 96 |
| 87 | `gcode_macro Z_OFFSET_CALIBRATION` | 97 |
| 88 | `gcode_macro Z_OFFSET_CALIBRATION_TEST` | 98 |
| 89 | `gcode_macro AUTOTUNE_SHAPERS` | 6 |
| 90 | `gcode_macro INPUTSHAPER` | 59 |
| 91 | `gcode_macro BELT_TENSION` | 60 |
| 92 | `gcode_macro TUNOFFINPUTSHAPER` | 64 |
| 93 | `gcode_macro A_TriPress_STEP1` | 83 |
| 94 | `gcode_macro A_TriPress_STEP2` | 84 |
| 95 | `gcode_macro EXTRUDE_TEST` | 85 |
| 96 | `gcode_macro START_TIMER` | 87 |
| 97 | `gcode_macro END_TIMER` | 88 |
| 98 | `gcode_macro LOOP_XY_OFFSETCALC` | 103 |
| 99 | `gcode_macro AC_DET_INIT` | 104 |
| 100 | `delayed_gcode ac_det_startup` | 105 |
| 101 | `gcode_macro OBSERVABLE_AGING_TEST` | 106 |
| 102 | `gcode_macro OBSERVABLE_FULL_PROCESS_TEST` | 107 |
| 103 | `gcode_macro PROBE_AND_ECS_XY` | 108 |
| 104 | `gcode_macro ECS_XY_RUN` | 109 |
| 105 | `gcode_macro BEDPID` | 61 |
| 106 | `gcode_macro NOZZLE_PID` | 62 |
| 107 | `gcode_macro NOZZLE_PID_HIGH` | 63 |
| 108 | `gcode_macro MAINTENANCE_ITEM` | 3 |
| 109 | `gcode_macro RESPONSE_INFO` | 39 |

Geänderte Zeilen (nur Kommentare):

| Abschnitt | Alt | Neu |
|---|---|---|
| `gcode_macro PRINTER_PARAM` | # 顶罩外排 fan1：UI/命令 0~255 线性映射到 0~fan1_hw_max（255*0.6=153） | # top-cover exhaust fan1: UI/command 0-255 maps linearly to 0-fan1_hw_max (255*0.6=153) |
| `gcode_macro PRINTER_PARAM` | ##### 暂停时打印XY/Z, 恢复擦嘴后先回位, 避免RESTORE大跨度移动 ##### | ##### print XY/Z on pause; after wiping, return first to avoid a long RESTORE move ##### |
| `gcode_macro PRINTER_PARAM` | ##### 0=正常暂停 1=换头报错就地停 2=其他报错去冲刷位; 报错暂停结束仅解锁XY(不动Z/热床) ##### | ##### 0=normal pause, 1=nozzle-change error stop in place, 2=other error go to purge position; on error pause end only XY is unlocked (no Z/bed move) ##### |
| `gcode_macro MAINTENANCE_ITEM_PARAM` | variable_cut_calibration: 10000    # 次数 | variable_cut_calibration: 10000    # count |
| `gcode_macro MAINTENANCE_ITEM_PARAM` | variable_shaper_calibrate: 1800000  # 秒 500小时 | variable_shaper_calibrate: 1800000  # s, 500 hours |
| `gcode_macro MAINTENANCE_ITEM_PARAM` | variable_belt_tensioning: 3600000  # 秒 1000小时 | variable_belt_tensioning: 3600000  # s, 1000 hours |
| `gcode_macro MAINTENANCE_ITEM_PARAM` | variable_motion_mechanism_lubrication: 2592000  # 秒 | variable_motion_mechanism_lubrication: 2592000  # s |
| `gcode_macro MAINTENANCE_ITEM_PARAM` | variable_camera_maintenance: 604800  # 秒 | variable_camera_maintenance: 604800  # s |
| `gcode_macro MAINTENANCE_ITEM_PARAM` | variable_fan_inspection: 604800  # 秒 | variable_fan_inspection: 604800  # s |
| `gcode_macro MAINTENANCE_ITEM_PARAM` | # variable_nozzle: 20000  # 克 | # variable_nozzle: 20000  # grams |
| `gcode_macro MAINTENANCE_ITEM_PARAM` | variable_cut: 100000  # 次 | variable_cut: 100000  # times |
| `gcode_macro MAINTENANCE_ITEM_PARAM` | variable_machine_teflon_tube: 3600000  # 秒 | variable_machine_teflon_tube: 3600000  # s |
| `gcode_macro MAINTENANCE_ITEM_PARAM` | # variable_wipe_mouth_strip: 1800000  # 秒 | # variable_wipe_mouth_strip: 1800000  # s |
| `gcode_macro MAINTENANCE_ITEM_PARAM` | variable_air_filter: 2592000  # 秒 | variable_air_filter: 2592000  # s |
| `gcode_macro MAINTENANCE_ITEM_PARAM` | variable_cfs_teflon_tube: 3600000  # 秒 | variable_cfs_teflon_tube: 3600000  # s |
| `gcode_macro MAINTENANCE_ITEM_PARAM` | variable_cfs_desiccant: 1800000  # 秒 | variable_cfs_desiccant: 1800000  # s |
| `gcode_macro MAINTENANCE_ITEM_PARAM` | # 新增保养项阈值（字段已合入，计时后续合入） | # new maintenance thresholds (fields merged, timing to follow) |
| `gcode_macro MAINTENANCE_ITEM_PARAM` | variable_manual_belt_tensioning: 2592000  # 秒 30天 手动皮带张力 | variable_manual_belt_tensioning: 2592000  # s, 30 days, manual belt tension |
| `gcode_macro MAINTENANCE_ITEM_PARAM` | variable_nozzle_lock_mechanism: 2592000  # 秒 30天 喷嘴锁扣 | variable_nozzle_lock_mechanism: 2592000  # s, 30 days, nozzle lock |
| `gcode_macro MAINTENANCE_ITEM_PARAM` | variable_nozzle_cleaning: 1209600  # 秒 14天 喷嘴清洁数组 | variable_nozzle_cleaning: 1209600  # s, 14 days, nozzle cleaning array |
| `gcode_macro MAINTENANCE_ITEM_PARAM` | variable_wipe_mouth_strips: 604800  # 秒 7天 擦嘴胶条数组 | variable_wipe_mouth_strips: 604800  # s, 7 days, wipe strip array |
| `gcode_macro MAINTENANCE_ITEM_PARAM` | # variable_hotend: 1209600  # 秒 14天 热端数组 #产品文档8月17日删除热端需求 | # variable_hotend: 1209600  # s, 14 days, hotend array # removed from the product spec on Aug 17 |
| `gcode_macro MAINTENANCE_ITEM_PARAM` | variable_nozzles: 1209600  # 秒 14天 喷嘴更换数组 | variable_nozzles: 1209600  # s, 14 days, nozzle replacement array |
| `gcode_macro MAINTENANCE_ITEM_PARAM` | variable_teflon_tubes: 1209600  # 秒 14天 铁氟龙管数组 | variable_teflon_tubes: 1209600  # s, 14 days, PTFE tube array |
| `gcode_macro MAINTENANCE_ITEM_PARAM` | variable_nano_box_cleaning: 2592000  # 秒 30天 nano清洁 | variable_nano_box_cleaning: 2592000  # s, 30 days, nano cleaning |
| `gcode_macro A_G28_test` | [gcode_macro A_G28_test] ;归零与重复探测精度测试 | [gcode_macro A_G28_test] ; homing and repeat-probe accuracy test |
| `delayed_gcode pause_fan_stop` | ##### 仅换头报错(error_pause=1)延迟再解XY; 其他报错不解电机 ##### | ##### only nozzle-change errors (error_pause=1) delay unlocking XY; other errors keep the motors locked ##### |
| `gcode_macro START_PRINT` |     #设置z轴运行电流1.5A,默认0.8A,优化噪声 |     # set Z run current to 1.5 A (default 0.8 A) to reduce noise |
| `gcode_macro START_PRINT` |     M106 S0  #需要关闭模型风扇 |     M106 S0  # turn off the model fan |
| `gcode_macro START_PRINT` |     # 精擦嘴 |     # fine nozzle wipe |
| `gcode_macro START_PRINT` |     # 精归零 |     # fine homing |
| `gcode_macro PRINT_PREPARED` |   # 临时解决: 停止加热以关闭温度检查, 避免屏幕发起打印报未按预期加热问题 |   # workaround: stop heating to disable the temperature check, avoids a screen-started print failing with unexpected heating |
| `gcode_macro END_PRINT_UNLOAD_CURRENT_NOZZLE` | ##### 打印完成: 将当前喷嘴释放回料槽 ##### | ##### print finished: release the current nozzle back to its dock ##### |
| `gcode_macro END_PRINT_UNLOAD_CURRENT_NOZZLE` | ##### 释放时开合会触发断料runout→pause_on_runout, 须先关闭断料检测 ##### | ##### releasing opens the sensor and triggers runout, so disable runout detection first ##### |
| `gcode_macro END_PRINT` |   ##### 取消暂停异步关风扇 ##### |   ##### cancel the asynchronous fan-off on pause ##### |
| `gcode_macro END_PRINT` |     ##### Z>130降到底部, Z<=130降到中间高度(只降不升) ##### |     ##### Z>130 lower to the bottom, Z<=130 lower to mid height (down only) ##### |
| `gcode_macro END_PRINT` |   ##### 所有喷嘴回到常温S0 ##### |   ##### all nozzles back to room temperature S0 ##### |
| `gcode_macro END_PRINT` |   ##### 模型风扇吹10秒后停止(异步, 不阻塞完成/停止界面) ##### |   ##### model fan runs 10 s then stops (async, does not block the finish/stop screen) ##### |
| `gcode_macro END_PRINT` |   #恢复z轴运行电流0.8A |   # restore Z run current to 0.8 A |
| `gcode_macro END_PRINT` |   ##### 停止动作完成后电机解锁 ##### |   ##### unlock the motors after the stop sequence ##### |
| `gcode_macro CANCEL_PRINT_EXTERNAL` |   ##### 取消暂停异步关风扇 ##### |   ##### cancel the asynchronous fan-off on pause ##### |
| `gcode_macro CANCEL_PRINT_EXTERNAL` |     ##### Z>130降到底部, Z<=130降到中间高度(只降不升) ##### |     ##### Z>130 lower to the bottom, Z<=130 lower to mid height (down only) ##### |
| `gcode_macro CANCEL_PRINT_EXTERNAL` |   ##### 打印头及4个喷嘴、热床降到常温S0 ##### |   ##### hotend, all four nozzles and bed back to room temperature S0 ##### |
| `gcode_macro CANCEL_PRINT_EXTERNAL` |   ##### 模型风扇吹10秒后停止(异步, 不阻塞CANCEL_PRINT_BASE/停止界面) ##### |   ##### model fan runs 10 s then stops (async, does not block CANCEL_PRINT_BASE/the stop screen) ##### |
| `gcode_macro CANCEL_PRINT_EXTERNAL` |   #恢复z轴运行电流0.8A |   # restore Z run current to 0.8 A |
| `gcode_macro CANCEL_PRINT_EXTERNAL` |   ##### 电机解锁 ##### |   ##### unlock the motors ##### |
| `gcode_macro FIRST_FLOOR_PAUSE` |   ##### 须调原始暂停, 勿调包装后的PAUSE_BASE(报错暂停) ##### |   ##### call the raw pause, not the wrapped PAUSE_BASE (error pause) ##### |
| `gcode_macro PAUSE` |     ##### 必须在PAUSE_RAW/去喷嘴位之前记录打印坐标, 否则SAVE/回位会变成右侧停靠点 ##### |     ##### record the print position before PAUSE_RAW/moving to the dock, otherwise SAVE/return uses the right dock ##### |
| `gcode_macro PAUSE` | ##### 报错暂停: 仅换头(STAY=1)走报错暂停逻辑并解锁XY; 其它调用回退普通PAUSE ##### | ##### error pause: only nozzle change (STAY=1) uses the error path and unlocks XY; other calls fall back to normal PAUSE ##### |
| `gcode_macro ERROR_PAUSE` |     ##### 已在暂停中: 换头报错补解锁XY, 方便手动放喷嘴 ##### |     ##### already paused: unlock XY for a nozzle-change error so the nozzle can be placed by hand ##### |
| `gcode_macro ERROR_PAUSE` | ##### 兼容旧报错入口(如nozzle_manager曾调PAUSE_BASE): 按换头就地停处理 ##### | ##### legacy error entry (nozzle_manager used to call PAUSE_BASE): treat as an in-place nozzle-change stop ##### |
| `gcode_macro PAUSE_EXTERNAL` |     ##### 热床下降: max(当前Z+2, 已打印峰值Z+2), 逐件打印防刮已完成件 ##### |     ##### lower the bed to max(current Z+2, printed peak Z+2) to avoid scraping finished parts ##### |
| `gcode_macro PAUSE_EXTERNAL` |     ##### save fan first (模型风扇稍后吹满10s再停) ##### |     ##### save fan first (the model fan runs 10 s before stopping) ##### |
| `gcode_macro PAUSE_EXTERNAL` |     ##### 空跑尽量最大速度 ##### |     ##### dry run at maximum speed ##### |
| `gcode_macro PAUSE_EXTERNAL` |       ##### 降床到 clear_z 后回当前喷嘴挤料冲刷位(不回抽/不擦嘴); 不在此处改写pause_xyz ##### |       ##### lower the bed to clear_z, then go to the current nozzle purge position (no retract, no wipe); do not rewrite pause_xyz here ##### |
| `gcode_macro PAUSE_EXTERNAL` |     ##### 仅任务内喷嘴待机140, 未涉及打印任务的喷嘴置0 ##### |     ##### the active nozzle idles at 140, nozzles not in the job go to 0 ##### |
| `gcode_macro PAUSE_EXTERNAL` |     ##### 模型风扇吹10秒后停止(异步, 不阻塞PAUSE结束/进入暂停态) ##### |     ##### model fan runs 10 s then stops (async, does not block the end of PAUSE/entering the paused state) ##### |
| `gcode_macro PAUSE_ERROR_EXTERNAL` |     ##### 报错暂停同样按已打印峰值+2降床(去冲刷位时防刮已完成件) ##### |     ##### error pause also lowers to printed peak +2 (avoids scraping finished parts on the way to purge) ##### |
| `gcode_macro PAUSE_ERROR_EXTERNAL` |         ##### 其他报错: 抬Z后去当前喷嘴冲刷位 ##### |         ##### other error: raise Z, then go to the current nozzle purge position ##### |
| `gcode_macro PAUSE_ERROR_EXTERNAL` |         ##### 换头报错: XY就地停, 仅抬Z防刮 ##### |         ##### nozzle-change error: stop XY in place, only raise Z to avoid scraping ##### |
| `gcode_macro PAUSE_ERROR_EXTERNAL` |     ##### 仅任务内喷嘴待机140, 未涉及打印任务的喷嘴置0 ##### |     ##### the active nozzle idles at 140, nozzles not in the job go to 0 ##### |
| `gcode_macro PAUSE_ERROR_EXTERNAL` |     ##### 暂定仅换头报错(mode=1)解锁XY; 其他报错(mode=2)保持使能 ##### |     ##### for now only nozzle-change errors (mode=1) unlock XY; other errors (mode=2) keep it enabled ##### |
| `gcode_macro RESUME` |   ##### 先查 nano; 检查与分支拆宏(同宏 jinja 先渲染看不到 resume_err) ##### |   ##### check nano first; split the check from the branch (jinja renders before resume_err is set) ##### |
| `gcode_macro RESUME_AFTER_CONNECT_CHECK` |     ##### 兜底: BOX_CHECK 未注册时也不归零, 走已有 BOX_ERROR_RESUME 弹 key1231 ##### |     ##### fallback: if BOX_CHECK is unregistered, do not home; use BOX_ERROR_RESUME and raise key1231 ##### |
| `gcode_macro RESUME_AFTER_CONNECT_CHECK` |     ##### RESUME_EXTERNAL_PROCESS 内可能再置 resume_err, 须拆宏再判 ##### |     ##### RESUME_EXTERNAL_PROCESS may set resume_err again; split the macro and check again ##### |
| `gcode_macro RESUME_AFTER_ERROR_RESUME` | ##### 恢复用擦嘴: 禁止调用BOX_NOZZLE_CLEAN(其内部会BOX_MOVE_TO_SAFE_POS到X=194右边) ##### | ##### wipe on resume: do not call BOX_NOZZLE_CLEAN (it moves to the safe position right of X=194) ##### |
| `gcode_macro RESUME_AFTER_ERROR_RESUME` | ##### 坐标与BOX_GO_TO_EXTRUDE_POS相同: 读[box]首喷头基准 + selected*nozzle_interval ##### | ##### same coordinates as BOX_GO_TO_EXTRUDE_POS: read the first nozzle base from [box] + selected*nozzle_interval ##### |
| `gcode_macro RESUME_NOZZLE_WIPE` | ##### 恢复回打印点: 独立宏确保读取到暂停时保存的pause_xyz ##### | ##### resume to the print point: a separate macro ensures pause_xyz saved at pause time is read ##### |
| `gcode_macro RESUME_RETURN_TO_PRINT` |     ##### 覆盖PAUSE_STATE为当前打印点, 避免RESUME_BASE再RESTORE斜穿跑偏 ##### |     ##### overwrite PAUSE_STATE with the current print point so RESUME_BASE does not restore a diagonal path ##### |
| `gcode_macro RESUME_RETURN_TO_PRINT` |     ##### 覆盖PAUSE_STATE为当前打印点, 避免RESUME_BASE再RESTORE跑偏 ##### |     ##### overwrite PAUSE_STATE with the current print point so RESUME_BASE does not restore off-course ##### |
| `gcode_macro RESUME_EXTERNAL_PROCESS` |   ##### G28 已挪到 BOX_ERROR_RESUME_PROCESS 内(连接检查通过后才归零) ##### |   ##### G28 moved into BOX_ERROR_RESUME_PROCESS (home only after the connection check passes) ##### |
| `gcode_macro RESUME_EXTERNAL_PROCESS` |   ##### IGNORE_PAUSE_MATCH=1: 跳过暂停喷嘴/耗材匹配门禁 ##### |   ##### IGNORE_PAUSE_MATCH=1: skip the paused nozzle/filament match gate ##### |
| `gcode_macro RESUME_EXTERNAL` |   ##### 取消暂停异步关风扇/延迟解锁, 避免恢复后被延迟任务干扰 ##### |   ##### cancel the async fan-off/delayed unlock to avoid interference after resume ##### |
| `gcode_macro RESUME_EXTERNAL` |   ##### G28已在RESUME_EXTERNAL_PROCESS做过, 此处不再重复归零XY ##### |   ##### G28 already ran in RESUME_EXTERNAL_PROCESS, do not home XY again here ##### |
| `gcode_macro RESUME_EXTERNAL` |   ##### 换头报错就地停: 回温/风扇 → 回暂停点(不擦嘴空跑) ##### |   ##### nozzle-change error stop: heat/fan, then return to the pause point (dry run, no wipe) ##### |
| `gcode_macro RESUME_EXTERNAL` |   ##### 先记下暂停前温度(同宏内后续SET看不到, 须用jinja变量) ##### |   ##### record the pre-pause temperature (later SET in the same macro cannot see it, use a jinja variable) ##### |
| `gcode_macro RESUME_EXTERNAL` |   ##### 在冲刷位回温到暂停前温度, 再挤料擦嘴 ##### |   ##### heat at the purge position to the pre-pause temperature, then extrude and wipe ##### |
| `gcode_macro RESUME_EXTERNAL` |   ##### 绝不能用BOX_NOZZLE_CLEAN: 其结尾BOX_MOVE_TO_SAFE_POS会强制去X=194右边 ##### |   ##### never use BOX_NOZZLE_CLEAN: its closing BOX_MOVE_TO_SAFE_POS forces the right side of X=194 ##### |
| `gcode_macro MOTOR_CANCEL_PRINT` |   ##### 风扇与正常取消一致: fan2 吹10s → pause_fan_stop(关 fan2/fan0/extruder_fan) ##### |   ##### fans as on a normal cancel: fan2 runs 10 s, then pause_fan_stop turns off fan2/fan0/extruder_fan ##### |
| `gcode_macro MOTOR_CANCEL_PRINT` |   #恢复z轴运行电流0.8A |   # restore Z run current to 0.8 A |
| `gcode_macro MOTOR_CANCEL_PRINT` | ##### 文件编码异常停止打印: 参考 MOTOR_CANCEL_PRINT, 额外关闭所有电机, 不走 CANCEL_PRINT ##### | ##### stop on a file encoding error: like MOTOR_CANCEL_PRINT, additionally disable all motors, do not use CANCEL_PRINT ##### |
| `gcode_macro G29` |   # 此处Z归位一定要下降,此次光电找平后,不恢复上次做Z_TILT_ADJUST记录的adjustments值 |   # Z homing must descend here; after this optical leveling, do not restore the previous Z_TILT_ADJUST values |
| `gcode_macro G29` |   # 每次调平在上面的重新做Z_TILT_ADJUST,才能得到新的adjustments调整值 |   # redo Z_TILT_ADJUST above each time to get fresh adjustment values |
| `gcode_macro G29` |   # 设置标志位 ZDOWN的时候 不恢复上次做Z_TILT_ADJUST记录的adjustments值 |   # while the ZDOWN flag is set, do not restore the previous Z_TILT_ADJUST values |
| `gcode_macro G29` |   # 精擦嘴后做一次光电找平获取最大Z轴高度值 |   # after the fine wipe, run optical leveling once to get the maximum Z height |
| `gcode_macro BED_MESH_CALIBRATE_START_PRINT` | [gcode_macro BED_MESH_CALIBRATE_START_PRINT] # 用于打印前的归位调平 | [gcode_macro BED_MESH_CALIBRATE_START_PRINT] # homing and leveling before a print |
| `gcode_macro CHANGE_T` |   # 获取喷嘴目标温度，提前升高目标温度 |   # get the nozzle target temperature and raise it early |
| `gcode_macro CHANGE_T` |   # 防止热床干涉 |   # avoid bed interference |
| `gcode_macro CHANGE_T` |   # 卸载喷嘴 |   # unload the nozzle |
| `gcode_macro CHANGE_T` |   # 装载喷嘴 |   # load the nozzle |
| `gcode_macro CHANGE_T` |   # 设置偏移 |   # set the offset |
| `gcode_macro CHANGE_T` |   # 去吐料位置 |   # go to the purge position |
| `gcode_macro CHANGE_T` |   # 等待温度稳定 |   # wait for the temperature to settle |
| `gcode_macro SET_CHAMBER_FAN` |   #     # 由于M141设置导致风扇未开启，需要恢复状态（先设置高于的温度值，再恢复） |   #     # M141 left the fan off; restore the state (set a higher temperature first, then restore) |
| `gcode_macro PRINT_TEMP_SET` |   M106 S0  #需要关闭模型风扇 |   M106 S0  # turn off the model fan |
| `gcode_macro BED_MANUAL_CAL` | [gcode_macro BED_MANUAL_CAL] ;手动调节热床后需要重新校准Z_MAX值 | [gcode_macro BED_MANUAL_CAL] ; recalibrate Z_MAX after adjusting the bed by hand |
| `gcode_macro START_TIMER` |   {% set ns = printer["system_stats"]["monotonic"]\|default(0) %}  ; 时钟sync同步精度 |   {% set ns = printer["system_stats"]["monotonic"]\|default(0) %}  ; clock sync accuracy |
| `gcode_macro OBSERVABLE_FULL_PROCESS_TEST` |     # 切换到当前喷头后，再执行多轮运动老化。 |     # after switching to the current nozzle, run several motion aging rounds |
| `gcode_macro OBSERVABLE_FULL_PROCESS_TEST` |     # 运动后归零并记录当前喷头位置偏移。 |     # home after the motion and record the current nozzle offset |
| `gcode_macro OBSERVABLE_FULL_PROCESS_TEST` |     # 退料/切料。 |     # unload/cut the filament |
| `gcode_macro OBSERVABLE_FULL_PROCESS_TEST` |     # 退料/切料后再次校准，便于对比动作前后偏移。 |     # calibrate again after unload/cut to compare the offset before and after |
| `gcode_macro OBSERVABLE_FULL_PROCESS_TEST` |     # 进料过程电流追踪。 |     # trace the current during loading |
| `gcode_macro OBSERVABLE_FULL_PROCESS_TEST` |     #多采集2s电流数据 |     # sample 2 s more current data |
| `gcode_macro OBSERVABLE_FULL_PROCESS_TEST` |     #擦嘴 |     # wipe the nozzle |
| `gcode_macro OBSERVABLE_FULL_PROCESS_TEST` |     #加热喷头 |     # heat the hotend |
| `gcode_macro OBSERVABLE_FULL_PROCESS_TEST` |     # 当前喷头流程结束，释放喷头并恢复默认网床。 |     # end the current nozzle sequence, release the nozzle and restore the default mesh |
| `gcode_macro ECS_XY_RUN` | LÄNGE 5 | LÄNGE 6 |

106 geänderte Zeilen in `gcode_macro.cfg`.

## box.cfg

| Neu | Abschnitt | Alt |
|---|---|---|
| 1 | `serial_485 serial485` | 1 |
| 2 | `auto_addr` | 2 |
| 3 | `filament_rack` | 3 |
| 4 | `cut` | 4 |
| 5 | `box` | 5 |
| 6 | `rfid` | 6 |
| 7 | `gcode_macro BOX_LOAD_MATERIAL_HEATING` | 7 |
| 8 | `gcode_macro BOX_LOAD_MATERIAL_CUT_MATERIAL` | 8 |
| 9 | `gcode_macro BOX_LOAD_MATERIAL_RETRUDE_MATERIAL` | 9 |
| 10 | `gcode_macro BOX_LOAD_MATERIAL_EXTRUDE_MATERIAL` | 10 |
| 11 | `gcode_macro BOX_LOAD_MATERIAL_REPLACE_NOZZLE` | 11 |
| 12 | `gcode_macro BOX_LOAD_MATERIAL_MATERIAL_FLUSH` | 13 |
| 13 | `gcode_macro BOX_LOAD_MATERIAL_END` | 14 |
| 14 | `gcode_macro BOX_LOAD_MATERIAL` | 15 |
| 15 | `gcode_macro BOX_QUIT_MATERIAL_HEATING` | 16 |
| 16 | `gcode_macro BOX_QUIT_MATERIAL_REPLACE_NOZZLE` | 12 |
| 17 | `gcode_macro BOX_QUIT_MATERIAL_CUT_MATERIAL` | 17 |
| 18 | `gcode_macro BOX_QUIT_MATERIAL_RETRUDE_MATERIAL` | 18 |
| 19 | `gcode_macro BOX_QUIT_MATERIAL_END` | 19 |
| 20 | `gcode_macro BOX_QUIT_MATERIAL` | 20 |
| 21 | `gcode_macro BOX_INFO_REFRESH` | 21 |
| 22 | `gcode_macro M8200` | 22 |
| 23 | `gcode_macro F_R_TEST` | 23 |

Geänderte Zeilen (nur Kommentare):

| Abschnitt | Alt | Neu |
|---|---|---|
| `cut` | cut_pos_offset: 0.3         #切刀位置补偿系数 mm | cut_pos_offset: 0.3         # cutter position compensation factor (mm) |
| `cut` | pre_cut_pos_x: 260#350           #预撞刀的位置，保证垂直撞刀 | pre_cut_pos_x: 260#350           # pre-cut position for a vertical cut |
| `cut` | pre_cut_cal_pos_x: 262#355#-5        #预切刀校准位置，减少校准时间 | pre_cut_cal_pos_x: 262#355#-5        # pre-cut calibration position to shorten calibration |
| `cut` | check_cut_pos_x_max: 267#-6.8   #切刀校准最大值 | check_cut_pos_x_max: 267#-6.8   # cutter calibration maximum |
| `cut` | check_cut_pos_x_min: 263#-9.5   #切刀校准最小值 | check_cut_pos_x_min: 263#-9.5   # cutter calibration minimum |
| `cut` | # port0: 255 # 0xff 8个引脚都是输入 | # port0: 255 # 0xff, all eight pins are inputs |
| `box` | Tn_retrude: -10             #切料后，使耗材退出挤出齿轮的长度 | Tn_retrude: -10             # length to pull the filament out of the extruder gear after cutting |
| `box` | Tn_retrude_velocity: 600    #回抽速度 | Tn_retrude_velocity: 600    # retract speed |
| `box` | Tn_extrude_temp: 220        #挤出温度 | Tn_extrude_temp: 220        # extrusion temperature |
| `box` | Tn_extrude: 140             #如果当前温度设置温度，预加热刀120 | Tn_extrude: 140             # if the current temperature is set, preheat the cutter to 120 |
| `box` | Tn_extrude_velocity: 360    #挤出速度 | Tn_extrude_velocity: 360    # extrusion speed |
| `box` | buffer_empty_len: 30        #缓冲器回抽预留长度，需要挤出缓冲器预留的长度 （切断挤出机内撞刀到挤出齿轮的长度） | buffer_empty_len: 30        # buffer retract reserve length, from the cutter inside the extruder to the extruder gear |
| `box` | clean_left_pos_x: 32#73#62        #料槽吐完料摆动 后边界 | clean_left_pos_x: 32#73#62        # rear boundary of the tray swing after purging |
| `box` | clean_right_pos_x: 42#73#62       #料槽吐完料摆动 前边界 | clean_right_pos_x: 42#73#62       # front boundary of the tray swing after purging |
| `box` | extrude_pos_x: 49#73#62           #切换料吐料的位置 | extrude_pos_x: 49#73#62           # filament change purge position |
| `box` | cut_waste_pos_x: 69#73#62         #切断吐料丝的位置 | cut_waste_pos_x: 69#73#62         # cut position for the purge strand |
| `box` | has_extrude_pos: 1          #有没有吐料需要  区分K1_MAX和f008 | has_extrude_pos: 1          # purge needed; distinguishes K1_MAX and F008 |
| `box` | safe_pos_y: 260             #安全位置 | safe_pos_y: 260             # safe position |
| `box` | clean_pos_left_x: 33#70#59        #擦喷嘴 硅胶的左边界的坐标 | clean_pos_left_x: 33#70#59        # left edge of the silicone nozzle wipe |
| `box` | clean_pos_right_x:40#80#69        #擦喷嘴 硅胶的右边界的坐标 | clean_pos_right_x:40#80#69        # right edge of the silicone nozzle wipe |
| `box` | clean_pos_middle_y:298      #擦喷嘴 硅胶的Y轴中间坐标 | clean_pos_middle_y:298      # Y center of the silicone nozzle wipe |
| `box` | preload_feed_len: 580 #预上料进料长度 | preload_feed_len: 580 # preload feed length |
| `box` | preload_retract_len: 95 #预上料退料长度 | preload_retract_len: 95 # preload retract length |
| `box` | tpu_cold_pull_temp: 200 # TPU冷拔加热温度 | tpu_cold_pull_temp: 200 # TPU cold-pull temperature |
| `box` | tpu_push_len: 6 # TPU换喷头送料长度 | tpu_push_len: 6 # TPU nozzle-change feed length |
| `box` | # first_nozzle_pos_x: 55.2#63#52 11号机的数据 | # first_nozzle_pos_x: 55.2#63#52 data from machine 11 |
| `gcode_macro BOX_LOAD_MATERIAL_MATERIAL_FLUSH` |   ; RFID 仅当前料槽打印模式(A=1/B=2/C=4/D=8), 0=print 1=idle |   ; RFID print mode of the current slot only (A=1/B=2/C=4/D=8), 0=print 1=idle |
| `gcode_macro BOX_LOAD_MATERIAL_MATERIAL_FLUSH` |   ; RFID 仅当前料槽打印模式(A=1/B=2/C=4/D=8), 0=print 1=idle |   ; RFID print mode of the current slot only (A=1/B=2/C=4/D=8), 0=print 1=idle |
| `gcode_macro BOX_INFO_REFRESH` | # 准备换耗材：M8200 P S[next]          CR_BOX_PRE_OPT | # prepare a filament change: M8200 P S[next] CR_BOX_PRE_OPT |
| `gcode_macro BOX_INFO_REFRESH` | # 切刀动作 M8200 C S0                  CR_BOX_CUT | # cutter action: M8200 C S0 CR_BOX_CUT |
| `gcode_macro BOX_INFO_REFRESH` | # 料盒退料动作：M8200 R I[pre] p0      CR_BOX_RETRUDE | # box retract: M8200 R I[pre] p0 CR_BOX_RETRUDE |
| `gcode_macro BOX_INFO_REFRESH` | # 料盒进料动作：M8200 L I[next] p1     CR_BOX_EXTRUDE | # box feed: M8200 L I[next] p1 CR_BOX_EXTRUDE |
| `gcode_macro BOX_INFO_REFRESH` | # 冲刷动作：M8200  F S[speed]L[length] CR_BOX_FLUSH | # flush: M8200 F S[speed]L[length] CR_BOX_FLUSH |
| `gcode_macro BOX_INFO_REFRESH` | # 结束M8200 O S[next]                  CR_BOX_END_OPT | # finish: M8200 O S[next] CR_BOX_END_OPT |
| `gcode_macro M8200` |     # 准备换耗材：M8200 P S[next] |     # prepare a filament change: M8200 P S[next] |
| `gcode_macro M8200` |     # 切刀动作 M8200 C S0 |     # cutter action: M8200 C S0 |
| `gcode_macro M8200` |     # 料盒退料动作：M8200 R I[pre] p0 |     # box retract: M8200 R I[pre] p0 |
| `gcode_macro M8200` |     # 料盒进料动作：M8200 L I[next] p1 |     # box feed: M8200 L I[next] p1 |
| `gcode_macro M8200` |   #   # 冲刷动作：M8200  F S[speed]L[length] |   #   # flush: M8200 F S[speed]L[length] |
| `gcode_macro M8200` |     # 结束M8200 O S[next] |     # finish: M8200 O S[next] |
| `gcode_macro M8200` | ##### 举例T0可由以下宏命令替换 ##### | ##### example: T0 can be replaced by the following macros ##### |
| `gcode_macro M8200` | # # T命令拆解后替换 | # # T command decomposed and replaced |
| `gcode_macro M8200` | # # 此处示例T0（假设均为同类型耗材，当前Z坐标50，已有耗材进去，当前挤出温度220，T0最大挤出温度为240） | # # T0 example (same filament type, current Z 50, filament loaded, extrusion temperature 220, T0 max 240) |
| `gcode_macro M8200` | # ## 1. 抬升Z轴，防止刮模型 | # ## 1. raise Z to avoid scraping the model |
| `gcode_macro M8200` | # ## 2. 预处理处理 | # ## 2. preprocessing |
| `gcode_macro M8200` | # ## 3. 移动到预切刀位置 | # ## 3. move to the pre-cut position |
| `gcode_macro M8200` | # ## 4. 设置撞刀的速度、加速度与加减速度 | # ## 4. set cut speed, acceleration and deceleration |
| `gcode_macro M8200` | # ## 5. 执行切刀动作 | # ## 5. run the cutter |
| `gcode_macro M8200` | # ## 6. 移动到挤出位置 | # ## 6. move to the extrusion position |
| `gcode_macro M8200` | # ### 先移动Y轴 | # ### move Y first |
| `gcode_macro M8200` | # ### 6.1. 移动X轴，对准废料槽，此位置直行无碰撞风险 | # ### 6.1 move X to the waste tray, no collision risk |
| `gcode_macro M8200` | # ### 6.2. 移动Y轴，进入废料槽 | # ### 6.2 move Y into the waste tray |
| `gcode_macro M8200` | # ### 6.3. 移动X轴抬起挡板，易于接收废料，使其成型 | # ### 6.3 move X to lift the flap so the waste can form |
| `gcode_macro M8200` | # ## 7. 耗材退到料盒 | # ## 7. retract the filament to the box |
| `gcode_macro M8200` | # ## 8. 提前设置耗材挤出温度 | # ## 8. set the extrusion temperature early |
| `gcode_macro M8200` | # ## 9. 料盒进料 | # ## 9. feed from the box |
| `gcode_macro M8200` | # ## 10. 冲刷（只展示一次） | # ## 10. flush (shown once) |
| `gcode_macro M8200` | # ### 10.1. 设置一下加速度与加减速，横擦一下，使用钢片割断耗材 | # ### 10.1 set acceleration, wipe sideways, cut the filament with the steel blade |
| `gcode_macro M8200` | # ### 10.2 胶条上圆圈擦拭 | # ### 10.2 circular wipe on the strip |
| `gcode_macro M8200` | # ### 10.3 横擦抖动，并回到挤出位置 | # ### 10.3 shake while wiping sideways, then return to the extrusion position |
| `gcode_macro M8200` | # ## 11. 移动出废料槽 | # ## 11. move out of the waste tray |
| `gcode_macro M8200` | # ## 12. 结束处理 | # ## 12. finish |
| `gcode_macro M8200` | # ## 13. 恢复Z轴（或者移动回模型后再恢复Z轴） | # ## 13. restore Z (or move back to the model first) |

63 geänderte Zeilen in `box.cfg`.

## sensorless.cfg

| Neu | Abschnitt | Alt |
|---|---|---|
| 1 | `force_move` | 1 |
| 2 | `gcode_macro xyz_ready` | 2 |
| 3 | `gcode_macro _IF_HOME_Z` | 3 |
| 4 | `gcode_macro _IF_MOVE_XY` | 4 |
| 5 | `gcode_macro _HOME_X` | 5 |
| 6 | `gcode_macro _HOME_Y` | 6 |
| 7 | `gcode_macro _HOME_Z` | 7 |
| 8 | `gcode_macro LEAVE_FLUSH_AREA` | 8 |
| 9 | `homing_override` | 9 |

Geänderte Zeilen (nur Kommentare):

| Abschnitt | Alt | Neu |
|---|---|---|
| `gcode_macro _IF_HOME_Z` |         FORCE_MOVE STEPPER=stepper_z DISTANCE=0.1 VELOCITY=10 ACCEL=1000   #rock_20240120 强制移动单Z   |         FORCE_MOVE STEPPER=stepper_z DISTANCE=0.1 VELOCITY=10 ACCEL=1000   # rock_20240120 force-move a single Z   |
| `gcode_macro _HOME_Z` |   # 计算归零中点，根据bed_mesh参数计算，适配多种不同机器 |   # compute the homing center from the bed_mesh parameters for different machines |
| `gcode_macro _HOME_Z` |     # 粗归零：两段下探停中心-3，避开中心残料；精归零分类探点由 prec_get_zeor_z 单独做 |     # coarse home: two probes stop at center-3 to avoid residue; fine probing is done by prec_get_zeor_z |

3 geänderte Zeilen in `sensorless.cfg`.

## printer_params.cfg

| Neu | Abschnitt | Alt |
|---|---|---|
| 1 | `fan_feedback` | 1 |
| 2 | `custom_macro` | 2 |
| 3 | `gcode_macro product_param` | 3 |

Geänderte Zeilen (nur Kommentare):

| Abschnitt | Alt | Neu |
|---|---|---|
| `fan_feedback` | fan1_pin: nozzle_mcu:PA12 # 喉管散热风扇 | fan1_pin: nozzle_mcu:PA12 # heatbreak cooling fan |
| `fan_feedback` | fan2_pin: nozzle_mcu:PC13 # 模型散热风扇 | fan2_pin: nozzle_mcu:PC13 # model cooling fan |
| `custom_macro` | # 产品定义参数 | # product parameters |
| `gcode_macro product_param` | # 模型成型尺寸 | # build size |
| `gcode_macro product_param` | # 支持最高温度 | # maximum supported temperature |

5 geänderte Zeilen in `printer_params.cfg`.

## motor_control.cfg

| Neu | Abschnitt | Alt |
|---|---|---|
| 1 | `motor_control` | 1 |

Geänderte Zeilen (nur Kommentare):

| Abschnitt | Alt | Neu |
|---|---|---|
| `motor_control` | # cut_pos_offset: 0.4  # 切刀位置补偿系数 mm | # cut_pos_offset: 0.4  # cutter position compensation factor (mm) |

1 geänderte Zeilen in `motor_control.cfg`.

## PID-Makros

`BEDPID`, `NOZZLE_PID` und `NOZZLE_PID_HIGH` nehmen jetzt `TARGET` und `NOZZLE` als Parameter an. Die Defaults bleiben 100, 230 und 320 Grad; `NOZZLE` waehlt `extruder` bis `extruder3`. Dadurch 13 zusaetzliche Codezeilen in `gcode_macro.cfg`.
