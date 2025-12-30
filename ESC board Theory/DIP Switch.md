# Influence of DIP Switch on Fimware workflow

### Single main.c with Dynamic Module Loading

The `main.c` file is **the same for all hardware types**. What changes is **which modules get loaded at runtime** based on the DIP switch detection.

Here's the actual flow:

```c
// This is the SAME main.c for ALL hardware types
int main(void) {
    // 1. Initialize hardware detection system
    hardware_detection_init();
    
    // 2. Detect hardware type based on DIP switch
    hardware_detection_result_t detection_result;
    hardware_detect(&detection_result);
    
    // 3. Get the APPROPRIATE module interfaces based on detected type
    const module_interface_t* motor_interface;
    const module_interface_t* sensor_interface;
    hardware_get_module_interfaces(detection_result.detected_type, 
                                  &motor_interface, &sensor_interface);
    
    // 4. Initialize the DETECTED modules (not all modules)
    motor_interface->init();    // This could be joint_motor_control, bms_motor_control, etc.
    sensor_interface->init();   // This could be joint_sensors, bms_sensors, etc.
    
    // 5. Main loop uses the loaded modules
    while(1) {
        sensor_interface->process();  // Calls the appropriate sensor module
        motor_interface->process();   // Calls the appropriate motor module
        // Application logic
    }
}
```

## Module Registry System

The key is the **module registry** in `hardware_detection.c`:

```c
// Hardware-specific module registry
static const module_interface_t* motor_control_modules[] = {
    [HARDWARE_TYPE_JOINT] = &joint_motor_control,    // DIP switch 0x01
    [HARDWARE_TYPE_BMS] = &bms_motor_control,        // DIP switch 0x02
    [HARDWARE_TYPE_LIFT] = &lift_motor_control,      // DIP switch 0x03
    [HARDWARE_TYPE_WHEEL] = &wheel_motor_control,    // DIP switch 0x04
    [HARDWARE_TYPE_SENSOR] = &sensor_motor_control,  // DIP switch 0x05
};

static const module_interface_t* sensor_modules[] = {
    [HARDWARE_TYPE_JOINT] = &joint_sensors,          // DIP switch 0x01
    [HARDWARE_TYPE_BMS] = &bms_sensors,              // DIP switch 0x02
    [HARDWARE_TYPE_LIFT] = &lift_sensors,            // DIP switch 0x03
    [HARDWARE_TYPE_WHEEL] = &wheel_sensors,          // DIP switch 0x04
    [HARDWARE_TYPE_SENSOR] = &sensor_only,           // DIP switch 0x05
};
```

## What Actually Happens

### DIP Switch 0x01 (Joint Control):
- `main.c` detects `HARDWARE_TYPE_JOINT`
- Loads `joint_motor_control` and `joint_sensors` modules
- Calls `joint_motor_control.init()` and `joint_sensors.init()`

### DIP Switch 0x02 (BMS):
- `main.c` detects `HARDWARE_TYPE_BMS`
- Loads `bms_motor_control` and `bms_sensors` modules
- Calls `bms_motor_control.init()` and `bms_sensors.init()`

### DIP Switch 0x03 (Lift):
- `main.c` detects `HARDWARE_TYPE_LIFT`
- Loads `lift_motor_control` and `lift_sensors` modules
- Calls `lift_motor_control.init()` and `lift_sensors.init()`

## Key Points

1. **Single main.c**: There's only one `main.c` file for all hardware types
2. **Dynamic Loading**: The same `main.c` loads different modules based on DIP switch
3. **Module Selection**: DIP switch determines which hardware-specific modules get loaded
4. **Same Interface**: All modules implement the same interface, so `main.c` can call them uniformly
5. **Runtime Detection**: Hardware type is detected at startup, not compile time
