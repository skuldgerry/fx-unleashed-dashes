[All dashboards](../README.md#catalogue) / iRacing cockpit replica

# BMW M4 GT3

[Download for Enhanced · 60 Hz](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.2.0/bmw-m4-gt3-iracing.fxdash.json) · [Official 0.8.1 · 30 Hz pack](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.2.0/fx-unleashed-0.8.1-dashes-30hz-1.2.0.zip)

The tyre panel doubles as the adjustment window. The timing panel switches to the completed lap at the line.

| Race | Speed limiter |
| :---: | :---: |
| ![BMW M4 GT3 · Race](images/bmw-m4-gt3-iracing.png) | ![BMW M4 GT3 · Speed limiter](images/m4-gt3-pit.png) |
| **Brake bias** | **Last lap** |
| ![BMW M4 GT3 · Brake bias](images/m4-gt3-bb.png) | ![BMW M4 GT3 · Last lap](images/m4-gt3-lap.png) |

*FX Pro renders with sample readings.*

## Instruments

- Fuel is in **litres**. Tyre pressures are in **bar**. The pressure heading can switch to
  the cold setup when live data is unavailable. TGEAR shows a dash without a gearbox reading.
- The upper-left panel briefly replaces pressures with the selected value. TC is blue,
  ABS is green and the extra **BRKB** message is orange. The lower bias field remains visible.
- The last-lap panel shows time and fuel use for five seconds after a timed lap.
  **PSL** and the speed warning follow the pit limiter.
- ALS, MAP, A/C and FAN include fixed reference markings. The blue high-beam indicator
  responds to the headlight signal.

## Choosing the plugin

Enhanced uses a dedicated font for fractional brake bias. The 30 Hz download uses a shared
font with a decimal point for all three adjustments. In Enhanced, the optional M4 PIT effect
adds a red and magenta pair on the right.

---

[Install](../README.md#install-or-update) · [Compatibility](compatibility.md) · [Generator](../scripts/make_bmw_m4_gt3.py) · [iRacing rev lights](https://github.com/skuldgerry/fx-unleashed-enhanced#iracing-gt3-rev-lights)
