# Testing Guide

## Test Environment

- Test with the wheels lifted before ground testing.
- Use a low speed or current-limited supply during first trials.
- Keep a manual power switch or emergency stop within reach.

## Functional Tests

| Test | Procedure | Expected Result |
| --- | --- | --- |
| Neutral position | Power transmitter while headband is still | Receiver command remains `S` and motors stay stopped |
| Forward tilt | Tilt head forward | Both motors rotate forward |
| Backward tilt | Tilt head backward | Both motors rotate backward |
| Left tilt | Tilt head left | Wheelchair turns left |
| Right tilt | Tilt head right | Wheelchair turns right |
| Radio timeout | Turn off transmitter | Receiver stops motors within 500 ms |

## Observed Prototype Evidence

The repository includes real prototype media:

- Angle view: `media/images/prototype-angle.jpeg`
- Front view: `media/images/prototype-front.jpeg`
- Demo video: `media/video/demo.mp4`

## Calibration Log Template

| Date | Neutral X | Neutral Y | Threshold | Result |
| --- | ---: | ---: | ---: | --- |
| 2026-06-17 | To be measured | To be measured | 80 | Initial reconstructed firmware defaults |

