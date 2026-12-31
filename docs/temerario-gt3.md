# Lamborghini Temerario GT3

Assign [the dashboard](../dashes/gt3-iracing/lamborghini-temerario-gt3-iracing.json) to
`IRacing | lamborghinitemerariogt3` in FX Unleashed Enhanced 0.8.12.

| RACE1 | QUALI |
| --- | --- |
| ![Race page](images/lamborghini-temerario-gt3-iracing.png) | ![Qualifying page](images/temerario-quali.png) |

The first plugin page follows iRacing's display selector. RACE1 shows the engine readings, fuel
use and timing strip. QUALI moves balance, lap and compound to the right and expands the timing
fields. Use the second plugin page to keep QUALI selected manually.

## Pit limiter

![Pit limiter page](images/temerario-pit.png)

Switching the limiter on selects PIT. Switching it off restores the current page, even inside
the pit lane. The speed window shows RPM, speed and the limit. The background turns magenta
at 0.2 km/h over the limit, using the unrounded difference. The preview uses sample values.

## Instruments

- The selectors retain their own readouts. ABS intervention lights the whole ABS tile.
- The right strip uses the Enhanced high-beam and wiper signals. FAN and A/C show dashes
  when their values are unavailable.
- Gain/loss can use a session-optimal sector before the first timed lap. Predictions use
  the matching reference.
- The car name remains visible in the garage. The ignition check starts on entry. A reset
  can also repeat the check when the simulator reports a reset or refill and engine crank
  close together.
- The panel requests 60 Hz. Speed and RPM sample at 30 Hz in the car and 20 Hz in PIT.
  Tyre readings sample at 2 Hz. Pressures are in bar.

[Back to the pack](../README.md) · [Generator](../scripts/make_lamborghini_temerario_gt3.py)
