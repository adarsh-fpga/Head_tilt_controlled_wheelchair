# Wiring Guide

## Headband Transmitter

| Module | Module Pin | Arduino UNO Pin |
| --- | --- | --- |
| GY-61 / ADXL335 | VCC | 5V or 3.3V as supported by module |
| GY-61 / ADXL335 | GND | GND |
| GY-61 / ADXL335 | X | A0 |
| GY-61 / ADXL335 | Y | A1 |
| GY-61 / ADXL335 | Z | A2 |
| NRF24L01+ | CE | D9 |
| NRF24L01+ | CSN | D10 |
| NRF24L01+ | SCK | D13 |
| NRF24L01+ | MOSI | D11 |
| NRF24L01+ | MISO | D12 |
| NRF24L01+ | VCC | 3.3V |
| NRF24L01+ | GND | GND |

## Wheelchair Receiver

| Module | Module Pin | Arduino UNO Pin |
| --- | --- | --- |
| NRF24L01+ | CE | D9 |
| NRF24L01+ | CSN | D10 |
| NRF24L01+ | SCK | D13 |
| NRF24L01+ | MOSI | D11 |
| NRF24L01+ | MISO | D12 |
| NRF24L01+ | VCC | 3.3V |
| NRF24L01+ | GND | GND |
| Motor driver | LEFT_IN1 | D2 |
| Motor driver | LEFT_IN2 | D3 |
| Motor driver | RIGHT_IN1 | D4 |
| Motor driver | RIGHT_IN2 | D5 |
| Motor driver | LEFT_ENABLE | D6 |
| Motor driver | RIGHT_ENABLE | D7 |

## Command Mapping

| Head Movement | Command | Receiver Action |
| --- | --- | --- |
| Neutral | `S` | Stop |
| Tilt forward | `F` | Move forward |
| Tilt backward | `B` | Move backward |
| Tilt left | `L` | Turn left |
| Tilt right | `R` | Turn right |

If the chair moves opposite to the expected direction, reverse the sign checks in `classifyCommand()` or swap motor wires for the affected side.

