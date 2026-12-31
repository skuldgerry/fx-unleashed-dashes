# Lamborghini Huracán GT3 EVO

Assign `lamborghini-huracan-gt3-iracing` to the Huracán in iRacing. The dashboard follows the
car's display selector (`dcDashPage`). Night is the fallback when the selector is unavailable.

| Day · 0 | Night · 1 |
| --- | --- |
| ![Day page](images/huracan-day.png) | ![Night page](images/lamborghini-huracan-gt3-iracing.png) |
| **Tyres · 2** | **Gain/Loss · 3** |
| ![Tyre page](images/huracan-tyres.png) | ![Gain and loss page](images/huracan-gain.png) |

These are renders with sample values. The gear stays visible when the limiter is active.
The warning covers the timing row on the race pages and moves to the footer on the other two.
The TC and ABS boxes respond to their respective intervention signals when available.

- **Fuel lap** measures consumption in litres between line crossings. A reset, refill or
  incomplete first lap can interrupt the measurement. The value waits for a lap result.
- **Lap time** rounds to hundredths. The difference uses the session optimal reference.
- **poil** shows oil pressure. Tyre pressures use psi and temperatures use Celsius.
- The panel updates at up to 60 Hz. Speed, RPM and the numerical difference sample at 20 Hz
  so gear and intervention changes have more time on the screen link.

## Picture memory

Use this version with the FX Pro's picture memory enabled. The four pages reuse full-colour
instrument faces. Redrawing those faces as individual commands exceeded the link budget in
the simulation without picture memory. For that setup the
[single-page 1.0.0 file](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.0.0/lamborghini-huracan-gt3-iracing.fxdash.json)
passed the same test without picture memory.

[Back to the pack](../README.md) · [Generator](../scripts/make_lamborghini_huracan_gt3.py)
