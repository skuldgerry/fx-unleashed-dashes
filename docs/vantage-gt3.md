[All dashboards](../README.md#catalogue) / iRacing manual layout · Enhanced required for all features

# Aston Martin Vantage GT3 EVO

[Download for Enhanced · 60 Hz](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.2.0/aston-martin-vantage-gt3-iracing.fxdash.json)

The Vantage uses one page. Crossing the line changes three instruments for five seconds. The limiter switches the gear dial and speed panel to pit guidance.

Based on the [iRacing vehicle manual](https://s100.iracing.com/wp-content/uploads/2026/01/Aston-Martin-GT3-Evo-V1.pdf#page=7). Cockpit validation is pending.

| Race | Lap result |
| :---: | :---: |
| ![Aston Martin Vantage GT3 EVO · Race](images/aston-martin-vantage-gt3-iracing.png) | ![Aston Martin Vantage GT3 EVO · Lap result](images/vantage-gt3-result.png) |
| **At the limit** | **Above the limit** |
| ![Aston Martin Vantage GT3 EVO · At the limit](images/vantage-gt3-pit.png) | ![Aston Martin Vantage GT3 EVO · Above the limit](images/vantage-gt3-above.png) |

*FX Pro renders with sample readings.*

## Race instruments

The left side shows fuel used since pit exit, last-lap consumption, speed, completed laps and
water and oil temperatures. The right side shows the last lap, brake bias, session-best delta
and tyre pressures. Speed is in km/h, fuel in litres and pressures in psi.

**TC PRO** mirrors TC SLIP. GREEN stays at 6 and A/C at 0. RED and PAS depend on throttle and
power steering data. The wiper dial follows the switch. The FCY caption uses the yellow flag
signal available in SimHub. It cannot distinguish every local yellow from a full-course caution.

## Colour guide

- **Lap result** holds the time and difference for five seconds. The difference needs a
  previous best. PIT takes priority.
- **Pit limiter** enlarges the speed readout. The pit panel is green from 0.5 km/h below
  the limit to 0.2 km/h above it, orange beyond that, and white at lower speeds or without a limit.
- **Pressure bands** use approximate thresholds. Red is below 23.2 psi, amber is below 25 psi
  and green starts at 25 psi. The reading can fall back to cold pressure. These bands describe
  the display and do not establish an optimum tyre setup.

The manual describes the colours without exact thresholds. The temperature panels have a
fixed green background. This version covers the display only. The Vantage uses the plugin’s
standard light settings.

The original LMU conversion used [Redadeg’s dashboard](https://lmu-dashboards.com). This iRacing layout was built from the vehicle manual.

---

[Install](../README.md#install-or-update) · [Compatibility](compatibility.md) · [Generator](../scripts/make_aston_martin_vantage_gt3.py)
