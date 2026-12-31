[All dashboards](../README.md#catalogue) / iRacing cockpit replica

# Ford Mustang GT3

[Download for Enhanced · 60 Hz](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.2.0/ford-mustang-gt3-iracing.fxdash.json) · [Official 0.8.1 · 30 Hz pack](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.2.0/fx-unleashed-0.8.1-dashes-30hz-1.2.0.zip)

RACE and RACE 2 share the central gear display. The lower left switches between brake and engine data. QUALI gives the timing figures more space.

| RACE | RACE 2 |
| :---: | :---: |
| ![Ford Mustang GT3 · RACE](images/mustang-gt3-race.png) | ![Ford Mustang GT3 · RACE 2](images/ford-mustang-gt3-iracing.png) |
| **QUALI** | **PIT** |
| ![Ford Mustang GT3 · QUALI](images/mustang-gt3-quali.png) | ![Ford Mustang GT3 · PIT](images/mustang-gt3-pit.png) |
| **Manual delta view** | **Brake bias** |
| ![Ford Mustang GT3 · Manual delta view](images/mustang-gt3-delta.png) | ![Ford Mustang GT3 · Brake bias](images/mustang-gt3-bb.png) |

*FX Pro renders with sample readings.*

## Race and qualifying

Leave the plugin on **iRacing** to follow the car. Select **Delta** in the plugin to replace
the lower instrument row with lap time, a delta bar and position. A dash in a brake field
means the simulator has no valid temperature for that corner. Tyre pressures use psi.

**Laps Remain** estimates range from fuel use and lap duration. Enhanced can also use saved
consumption for this car and track before the first timed lap. On official 0.8.1 the estimate
uses the current session. Treat the first laps as an estimate while the fuel rate settles.

## Controls and PIT

The red **BB** card gives the new percentage in the TC and ABS adjustment area.
With the limiter active, speed and RPM flank the gear. The oval changes from white
at rest to green in motion. In Enhanced, the optional ABS pattern combines a magenta
top row with amber lamps at the bottom of both sides.

Original LMU reference by [Redadeg](https://lmu-dashboards.com). iRacing adaptation by Skuldgerry.

---

[Install](../README.md#install-or-update) · [Compatibility](compatibility.md) · [Generator](../scripts/make_ford_mustang_gt3.py) · [iRacing rev lights](https://github.com/skuldgerry/fx-unleashed-enhanced#iracing-gt3-rev-lights)
