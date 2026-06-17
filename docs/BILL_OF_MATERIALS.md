# Bill Of Materials

| Item | Quantity | Notes |
| --- | ---: | --- |
| Arduino UNO | 2 | One transmitter controller, one receiver controller |
| GY-61 / ADXL335 accelerometer | 1 | Mounted on headband or helmet |
| NRF24L01+ transceiver | 2 | 2.4 GHz wireless link |
| L293D motor driver IC or module | 1 | Drives left and right DC motors |
| DC geared motors | 2 or 4 | Choose based on chassis load |
| 12V rechargeable battery | 1 | Motor power |
| 5V regulator | 1 | Arduino logic supply |
| 3.3V regulator | 1 | Stable NRF24L01+ radio supply |
| Wheelchair frame/chassis | 1 | Prototype uses fabricated metal frame |
| Seat board and back support | 1 set | Mounted on frame |
| Footrest plate | 1 | Mounted at front |
| Jumper wires and connectors | As required | Keep motor wiring separate from signal wiring |
| Emergency stop switch | 1 | Strongly recommended before user testing |

## Notes

- The NRF24L01+ module must use 3.3V, not 5V.
- Add a capacitor near each radio module if wireless communication is unstable.
- Motor current should be checked before final driver selection. L293D is suitable for small prototype motors; use a higher current driver for heavier loads.

