# Firmware

This folder contains the two Arduino sketches required for the prototype.

## Sketches

- `headband_transmitter/headband_transmitter.ino`: reads GY-61 / ADXL335 accelerometer values and transmits a movement command over NRF24L01+.
- `wheelchair_receiver/wheelchair_receiver.ino`: receives the command and drives the motor driver.

## Required Library

Install the RF24 library:

- Arduino IDE: Library Manager -> search `RF24` -> install the library by TMRh20.
- PlatformIO: dependencies are already listed in `platformio.ini`.

## Radio Pins

Both sketches use:

| NRF24L01+ Pin | Arduino UNO Pin |
| --- | --- |
| CE | D9 |
| CSN | D10 |
| SCK | D13 |
| MOSI | D11 |
| MISO | D12 |
| VCC | 3.3V |
| GND | GND |

Use a small capacitor across NRF24L01+ VCC and GND if the radio resets during motor movement.

