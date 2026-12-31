[All dashboards](../README.md#catalogue) / iRacing cockpit replica · Enhanced required for all features

# Mercedes-AMG GT3

[Download for Enhanced · 60 Hz](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.2.0/mercedes-amg-gt3-iracing.fxdash.json)

The DDU S2 keeps the gear in the centre and the split above it. Use the car’s selector for tyres or fluids and the plugin’s page controls for extra views.

| Tyres | Fluids and lap time |
| :---: | :---: |
| ![Mercedes-AMG GT3 · Tyres](images/mercedes-amg-gt3-iracing.png) | ![Mercedes-AMG GT3 · Fluids and lap time](images/amg-gt3-fluid.png) |
| **Pit speed** | **Completed lap** |
| ![Mercedes-AMG GT3 · Pit speed](images/amg-gt3-pit.png) | ![Mercedes-AMG GT3 · Completed lap](images/amg-gt3-lap.png) |
| **Brake bias** | **Brake data when available** |
| ![Mercedes-AMG GT3 · Brake bias](images/amg-gt3-bb.png) | ![Mercedes-AMG GT3 · Brake data when available](images/amg-gt3-brakes.png) |

*FX Pro renders with sample readings.*

## Choose the left panel

| Tyres selector | Display |
| --- | --- |
| iRacing | Follows the cockpit between tyre data and oil, gearbox and lap readings |
| Lap times | Last-lap fuel use and the selected timer |
| Brakes | Brake and tyre temperatures, where available |

The main page control selects current lap, last lap, prediction or best lap in the timer views.
The **Flags** selector enables coloured edge strips. A missing gearbox or brake temperature
appears as a dash.

## Timing and alerts

The split uses session best first, then session optimal when that reference is valid.
The last valid lap briefly takes the place of the split. TC and ABS changes use the
right-hand panel. The extra red **BIAS** message uses the same space.

PIT puts the speed warning across the top. Enhanced supplies the overspeed signal.
Select **Car + profile sides** under ABS to keep the usual side alert alongside the
cyan and magenta top row.

Original LMU reference by [Redadeg](https://lmu-dashboards.com). iRacing adaptation by Skuldgerry.

---

[Install](../README.md#install-or-update) · [Compatibility](compatibility.md) · [Generator](../scripts/make_mercedes_amg_gt3.py) · [iRacing rev lights](https://github.com/skuldgerry/fx-unleashed-enhanced#iracing-gt3-rev-lights)
