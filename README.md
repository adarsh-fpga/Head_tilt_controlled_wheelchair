# Head Tilt Controlled Wheelchair

An Arduino based assistive mobility prototype that maps head movement to wheelchair motion. A GY-61 / ADXL335 accelerometer is mounted on a headband, an Arduino UNO reads the tilt values, and an NRF24L01+ radio link sends movement commands to the wheelchair base. A second Arduino UNO receives those commands and drives DC motors through an L293D motor driver.

## Project Status

This repository has been reconstructed as a ready-to-use engineering project. It includes firmware, wiring notes, assembly instructions, testing documentation, a generated report, prototype photos, and the demo video.

## Prototype Preview

![Prototype angle view](docs/images/prototype-angle.jpeg)

![Prototype front view](docs/images/prototype-front.jpeg)

Demo video: [media/video/demo.mp4](media/video/demo.mp4)

## Repository Structure

```text
.
├── firmware/
│   ├── headband_transmitter/
│   │   └── headband_transmitter.ino
│   └── wheelchair_receiver/
│       └── wheelchair_receiver.ino
├── docs/
│   ├── images/
│   │   ├── prototype-angle.jpeg
│   │   └── prototype-front.jpeg
│   ├── report/
│   │   └── head_tilt_controlled_wheelchair_report.pdf
│   ├── ASSEMBLY.md
│   ├── BILL_OF_MATERIALS.md
│   ├── PROJECT_REPORT.md
│   ├── TESTING.md
│   └── WIRING.md
├── media/
│   ├── images/
│   └── video/
├── tools/
│   └── generate_report.py
├── platformio.ini
├── requirements.txt
└── README.md
```

## Hardware

- Arduino UNO x2
- GY-61 / ADXL335 accelerometer module
- NRF24L01+ wireless transceiver modules x2
- L293D motor driver IC or compatible motor driver board
- DC geared motors x2 or x4, depending on chassis
- 12V battery for motors
- 5V regulated supply for Arduino/radio modules
- Wheelchair frame, seat, footrest, wiring, switches, and mounting hardware

## Firmware Setup

### Arduino IDE

1. Install the Arduino IDE.
2. Install the `RF24` library by TMRh20 from Library Manager.
3. Open `firmware/headband_transmitter/headband_transmitter.ino`.
4. Upload it to the Arduino mounted on the headband/controller side.
5. Open `firmware/wheelchair_receiver/wheelchair_receiver.ino`.
6. Upload it to the Arduino mounted on the wheelchair base.
7. Open Serial Monitor at `9600` baud for calibration and testing.

### PlatformIO

```bash
pio run -e headband_transmitter
pio run -e wheelchair_receiver
pio run -e headband_transmitter -t upload
pio run -e wheelchair_receiver -t upload
```

## Calibration

The transmitter firmware samples the accelerometer at startup and treats the initial head position as neutral. Keep the headband still for the first three seconds after powering it on. If the chair moves when the user's head is neutral, adjust these constants in `headband_transmitter.ino`:

```cpp
const int TILT_THRESHOLD = 80;
const int DEAD_ZONE = 45;
```

Increase `TILT_THRESHOLD` for less sensitivity. Decrease it for quicker response.

## Safety Notes

- Test the motors with the wheels lifted before ground testing.
- Use a fuse or current-limited supply for motor power.
- Keep NRF24L01+ modules powered from a stable 3.3V source. Do not power them from 5V.
- Add an emergency stop switch before testing with a person seated.
- The receiver firmware includes a radio timeout that stops the motors if packets are lost.

## Documentation

- Full report: [docs/report/head_tilt_controlled_wheelchair_report.pdf](docs/report/head_tilt_controlled_wheelchair_report.pdf)
- Markdown report: [docs/PROJECT_REPORT.md](docs/PROJECT_REPORT.md)
- Wiring guide: [docs/WIRING.md](docs/WIRING.md)
- Assembly guide: [docs/ASSEMBLY.md](docs/ASSEMBLY.md)
- Testing guide: [docs/TESTING.md](docs/TESTING.md)
- Bill of materials: [docs/BILL_OF_MATERIALS.md](docs/BILL_OF_MATERIALS.md)

## Regenerate The Report

```bash
python -m pip install -r requirements.txt
python tools/generate_report.py
```

The generated PDF is written to `docs/report/head_tilt_controlled_wheelchair_report.pdf`.

