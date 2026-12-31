[All dashboards](../README.md#catalogue) / iRacing cockpit replica · Enhanced required for all features

# Lamborghini Temerario GT3

[Download for Enhanced · 60 Hz](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.2.0/lamborghini-temerario-gt3-iracing.fxdash.json)

RACE1 combines engine readings with a full-width timing strip. QUALI moves balance, lap and compound to the right and gives more room to timing.

PIT activates only with the limiter switch.

| RACE1 | QUALI |
| :---: | :---: |
| ![Lamborghini Temerario GT3 · RACE1](images/lamborghini-temerario-gt3-iracing.png) | ![Lamborghini Temerario GT3 · QUALI](images/temerario-quali.png) |

### Pit limiter

![Lamborghini Temerario GT3 · Pit limiter](images/temerario-pit.png)

*FX Pro renders with sample readings.*

## Pit limiter

PIT appears only while the limiter is on. Switching it off restores the current page,
even in the pit lane. The centre window shows RPM, speed and limit. Its background turns
magenta at 0.2 km/h above the limit, using the unrounded difference.

## Instruments

- The first plugin page follows the iRacing selector. The second keeps **QUALI** on screen.
- ABS intervention lights the whole ABS tile. The right strip uses the Enhanced high-beam
  and wiper signals. FAN and A/C show dashes when their readings are unavailable.
- Gain/loss can use a session-optimal sector before the first timed lap. Predictions use
  the matching reference. Tyre pressures use bar.
- The ignition check can repeat after a reset when the reset or refill and the engine
  crank occur close together. This layout keeps the cockpit controls without an extra BB alert.

The optional side lamps show white at rest, blue or red at high RPM and magenta in PIT.
ABS and TC warnings take priority.

---

[Install](../README.md#install-or-update) · [Compatibility](compatibility.md) · [Generator](../scripts/make_lamborghini_temerario_gt3.py) · [iRacing rev lights](https://github.com/skuldgerry/fx-unleashed-enhanced#iracing-gt3-rev-lights)
