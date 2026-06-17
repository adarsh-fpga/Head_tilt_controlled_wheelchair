# Head Tilt Controlled Wheelchair Project Report

## Abstract

The Head Tilt Controlled Wheelchair is an assistive mobility prototype designed for users who have limited limb movement. The system uses a head-mounted GY-61 / ADXL335 accelerometer to detect tilt direction. An Arduino UNO reads the sensor values and sends movement commands through an NRF24L01+ wireless module. A second Arduino UNO receives the commands and drives the wheelchair motors through an L293D motor driver.

The objective is to provide a low-cost, locally buildable mobility system that can be expanded with safety monitoring, GSM alerts, and IoT reporting.

## Prototype Images

![Prototype angle view](images/prototype-angle.jpeg)

![Prototype front view](images/prototype-front.jpeg)

## System Overview

The project is divided into two main units:

1. Headband transmitter: accelerometer, Arduino UNO, and NRF24L01+ transmitter.
2. Wheelchair receiver: NRF24L01+ receiver, Arduino UNO, motor driver, batteries, and motors.

The transmitter classifies head tilt into five commands: forward, backward, left, right, and stop. The receiver uses a failsafe timeout to stop the motors if the wireless connection is lost.

## Hardware Requirements

- Arduino UNO x2
- GY-61 / ADXL335 accelerometer
- NRF24L01+ transceiver modules x2
- L293D motor driver IC/module
- DC geared motors
- 12V motor battery
- 5V and 3.3V regulated supplies
- Wheelchair chassis and seat frame
- Jumper wires, switches, connectors, and mounting hardware

## Software Requirements

- Arduino IDE or PlatformIO
- RF24 Arduino library
- Serial Monitor at 9600 baud for calibration

## Implementation

The transmitter samples X, Y, and Z analog accelerometer values. During startup it calculates the neutral head position. Movement is then calculated from the difference between current sensor readings and the neutral readings.

The receiver listens for radio packets. Each packet includes the command, raw tilt offsets, and a sequence number. The receiver maps commands to motor driver outputs and stops the motors when no valid packet is received within the timeout window.

## Testing

Initial testing should be performed with the drive wheels lifted. The following behavior is expected:

- Neutral head position stops both motors.
- Forward tilt moves the wheelchair forward.
- Left and right tilt rotate the chair in the selected direction.
- Radio loss stops the motors automatically.

## Future Scope

- Add emergency stop hardware.
- Add pulse sensor and health monitoring.
- Add GSM/GPRS module for location alerts.
- Add speed control using PWM-capable motor drivers.
- Add enclosure and strain relief for all electronics.

## References

- Arduino UNO documentation
- ADXL335 / GY-61 module datasheets
- NRF24L01+ module documentation
- L293D motor driver datasheet
- Prototype photos and video captured from the project build

