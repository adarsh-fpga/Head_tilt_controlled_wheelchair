# Assembly Guide

## 1. Frame And Mechanical Build

1. Fabricate or prepare the wheelchair frame.
2. Mount the seat board and back support securely.
3. Mount the motors under the lower frame with proper shaft alignment.
4. Add the front footrest plate.
5. Keep the electronics tray accessible for maintenance.

## 2. Receiver Electronics

1. Mount the Arduino UNO, motor driver, receiver NRF24L01+, battery, and regulators on the electronics tray.
2. Connect motor outputs to the left and right drive motors.
3. Keep motor power wiring physically separated from radio and sensor wiring.
4. Add an emergency stop switch in series with the motor supply.

## 3. Headband Electronics

1. Fix the GY-61 / ADXL335 module to a headband or lightweight helmet.
2. Keep the sensor orientation consistent with the firmware.
3. Mount the Arduino and NRF24L01+ module securely.
4. Provide strain relief for sensor wires.

## 4. First Power-Up

1. Lift the wheelchair wheels off the ground.
2. Power the receiver first.
3. Power the transmitter while keeping the headband still for calibration.
4. Open Serial Monitor at `9600` baud on both Arduinos, if available.
5. Verify the command values before allowing ground movement.

## 5. Final Checks

- Confirm all frame bolts are tight.
- Confirm motor wires do not touch moving parts.
- Confirm the radio link failsafe stops the motors when the transmitter is powered off.
- Confirm the emergency stop cuts motor power immediately.

