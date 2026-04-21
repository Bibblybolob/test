# ESP32 FluidNC 4-Axis Starter

This repository now includes a starter FluidNC setup for an ESP32-based 4-axis machine (X/Y/Z/A) and a deploy routine that can be triggered by user input.

## Files

- `fluidnc/esp32-4axis.yaml`: FluidNC machine configuration for 4 axes.
- `fluidnc/deploy.nc`: Example deploy routine using the A axis.
- `fluidnc/pin-diagram.md`: ESP32-to-stepper-driver wiring and pin diagram.
- `fluidnc/calibrate.nc`: Slow axis-move routine for measuring real travel.
- `fluidnc/calc_steps.py`: Interactive calculator for updated `steps_per_mm`.

## What "user input deploy" means here

The config maps a physical button input to FluidNC `cycle_start_pin`.
When you press the button, FluidNC starts the currently loaded G-code file.
If `deploy.nc` is loaded, pressing the button executes the deploy routine.

## Wiring for deploy input button

1. Connect one side of the momentary button to GPIO36.
2. Connect the other side of the button to GND.
3. The config enables pull-up on GPIO36, so no external pull-up resistor is required in most setups.

## Basic bring-up steps

1. Flash FluidNC firmware onto your ESP32 board.
2. Upload `fluidnc/esp32-4axis.yaml` as your active config.
3. Reboot the controller and verify axes and pin mapping.
4. Load `fluidnc/deploy.nc` in your sender.
5. Press the deploy input button (GPIO36 -> GND) to run deployment.

## Important tuning

- Update all GPIO pins to match your ESP32 carrier board.
- Tune `steps_per_mm`, rates, and acceleration for each axis.
- Set soft/hard limits and homing switches before production use.
- Validate A-axis direction and travel with low feed values first.

## Easy stepper calibration (X/Y/Z/A)

1. Load and run `fluidnc/calibrate.nc`.
2. For each axis, measure the actual travel:
	- X expected: 100 mm
	- Y expected: 100 mm
	- Z expected: 20 mm (from Z20 to Z40)
	- A expected: 90 degrees
3. Run `python3 fluidnc/calc_steps.py`.
4. Enter current `steps_per_mm`, commanded move, and measured move.
5. Copy the new value into `fluidnc/esp32-4axis.yaml` under that axis.
6. Reboot FluidNC and run one more calibration pass.

Calibration formula used by the script:

`new_steps = old_steps * (commanded / measured)`

## Using 2.4A stepper motors

- 2.4A is the motor rating, not a value set directly in this FluidNC YAML.
- ESP32 GPIO pins cannot drive stepper motors directly; use external stepper drivers for all 4 motors.
- With generic STEP/DIR drivers, set motor current on the driver hardware (Vref or DIP switch).
- A4988/DRV8825-class modules are usually not suitable for continuous 2.4A operation.
- Prefer drivers that can handle your target current with thermal margin (for example TB6600/DM542-class or other properly rated drivers).
- Start around 80-90% of rated motor current, test motion at low speed, then increase gradually while monitoring driver and motor temperature.