[All dashboards](../README.md#catalogue) / Multi-game dashboard

# GT default

[Download for Enhanced · 60 Hz](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.2.0/gt-default.fxdash.json) · [Official 0.8.1 · 30 Hz pack](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.2.0/fx-unleashed-0.8.1-dashes-30hz-1.2.0.zip)

Set GT default as the fallback for cars without a dedicated layout. It uses standard SimHub readings and works across games.

| Driving | Pit limiter |
| :---: | :---: |
| ![GT default · Driving](images/gt-default.png) | ![GT default · Pit limiter](images/default-dash-pit.png) |

*FX Pro renders with sample readings.*

## What it shows

Tyre pressures and temperatures sit on the left. The centre shows the session delta,
gear, RPM and speed. Timing, position, fuel use and range sit on the right. The pit
limiter replaces the delta at the top.

TC, TC2, ABS, brake bias and engine map changes temporarily show the new value over the gear.
The available controls depend on the game and car. This layout opens directly on the
instruments, including in games without an ignition signal.

[Lovely Dashboard](https://github.com/Lovely-Sim-Racing) by Lovely Sim Racing inspired the
layout. GT default uses the wheel’s own shapes and text and runs without the Lovely plugin.
Older installations may list it as `lovely-default`.

---

[Install](../README.md#install-or-update) · [Compatibility](compatibility.md) · [Generator](../scripts/make_gt_default.py)
