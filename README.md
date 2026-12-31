<p align="center">
  <a href="https://github.com/skuldgerry/fx-unleashed-enhanced"><img src="https://raw.githubusercontent.com/skuldgerry/fx-unleashed-enhanced/v0.8.12/assets/brand/lockup-enhanced.png" alt="FX Unleashed Enhanced" width="460"></a>
</p>

<h1 align="center">iRacing dashboards for the Simagic FX Pro</h1>

<p align="center">
  11 GT3 dashboards and one all-round GT display for the 800 × 480 screen.<br>
  Get the full set with Enhanced, or choose the 30 Hz pack for official FX Unleashed.
</p>

<p align="center">
  <a href="https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.2.0/all-dashes-1.2.0.zip"><strong>Download all 12 dashboards · 1.2.0</strong></a>
  &nbsp; · &nbsp;
  <a href="https://github.com/skuldgerry/fx-unleashed-enhanced/releases/download/v0.8.12/FXUnleashed-v0.8.12.zip"><strong>Download Enhanced 0.8.12</strong></a>
</p>

<p align="center">
  <a href="https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.2.0/fx-unleashed-0.8.1-dashes-30hz-1.2.0.zip">7 dashboards for official FX Unleashed 0.8.1 · 30 Hz</a>
</p>

<p align="center">
  <a href="#install-or-update">Install</a> &nbsp; · &nbsp;
  <a href="#catalogue">Car guides and downloads</a> &nbsp; · &nbsp;
  <a href="#compatibility">Compatibility</a> &nbsp; · &nbsp;
  <a href="#iracing-rev-lights">iRacing rev lights</a>
</p>

## Dashboards

| [Lamborghini Temerario GT3](docs/temerario-gt3.md) · RACE1 | [Lamborghini Huracán GT3 EVO](docs/huracan-gt3.md) · Night |
| :---: | :---: |
| [![Temerario with fuel and timing strip](docs/images/lamborghini-temerario-gt3-iracing.png)](docs/temerario-gt3.md) | [![Huracán night display with tyre pressures and lap delta](docs/images/lamborghini-huracan-gt3-iracing.png)](docs/huracan-gt3.md) |
| [BMW M4 GT3](docs/m4-gt3.md) | [Ferrari 296 GT3](docs/296-gt3.md) · RACE 1 |
| [![BMW M4 with tyre pressures in bar and fuel in litres](docs/images/bmw-m4-gt3-iracing.png)](docs/m4-gt3.md) | [![Ferrari 296 with tyre pressures on the left and temperatures on the right](docs/images/ferrari-296-gt3-iracing.png)](docs/296-gt3.md) |
| [Porsche 911 GT3 R (992)](docs/911-gt3-r.md) · RACE 2 | [Ford Mustang GT3](docs/mustang-gt3.md) · RACE 2 |
| [![Porsche 911 with the fuel and timing panels](docs/images/porsche-911-gt3-r-iracing.png)](docs/911-gt3-r.md) | [![Mustang with fuel range and the oval gear display](docs/images/ford-mustang-gt3-iracing.png)](docs/mustang-gt3.md) |

Select a dashboard to see its other modes. All images show the FX Pro layout with sample readings.

## Install or update

1. Set the FX Pro to **Unleashed mode**. Use [Enhanced 0.8.12](https://github.com/skuldgerry/fx-unleashed-enhanced#install) for the full pack.
   If you already use official FX Unleashed 0.8.1, [check the car list](#compatibility) first.
2. In SimHub, open **Dashes → Import a file…**. With Enhanced, select the [full ZIP](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.2.0/all-dashes-1.2.0.zip)
   or an individual JSON below. With the official plugin, **extract the [30 Hz ZIP](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.2.0/fx-unleashed-0.8.1-dashes-30hz-1.2.0.zip)**
   and select the JSON files inside.
3. Assign the dashboard to its car in iRacing. Set **GT default** as the fallback for other cars.

**Upgrading from 1.1.0?** Import the full ZIP once. Enhanced keeps the six unchanged dashboards
and adds six more. If you edited an existing dashboard, check which copy is assigned to the car.
Importing dashboards leaves your LED preset and other settings in place.

## Catalogue

### iRacing cockpit replicas

These eight layouts target a 1:1 match with the in-car display. The FX Pro uses its own fonts,
and each reading depends on the telemetry iRacing sends to SimHub. Open a car guide for its
modes, units and substitutions.

**BB** is brake bias. On five cars, the extra BB message appears where TC and ABS adjustments
normally appear. Its colour distinguishes it from the car's own alerts. The 911 keeps its
directional scale. Both Lamborghinis keep the original controls.

| Car guide | Main displays | Brake bias | 60 Hz |
| --- | --- | --- | --- |
| [BMW M4 GT3](docs/m4-gt3.md) | Tyres, pit limiter and last lap. Litres and bar. | Orange popup | [JSON](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.2.0/bmw-m4-gt3-iracing.fxdash.json) |
| [Ferrari 296 GT3](docs/296-gt3.md) | RACE 1, QUALI and PIT. Fuel use and predicted lap. | Yellow ribbon | [JSON](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.2.0/ferrari-296-gt3-iracing.fxdash.json) |
| [Ford Mustang GT3](docs/mustang-gt3.md) | RACE, RACE 2, QUALI, PIT and a manual delta view. | Red popup | [JSON](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.2.0/ford-mustang-gt3-iracing.fxdash.json) |
| [Lamborghini Huracán GT3 EVO](docs/huracan-gt3.md) | Day, Night, Tyres and Gain/Loss. Requires picture memory. | No extra popup | [JSON](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.2.0/lamborghini-huracan-gt3-iracing.fxdash.json) |
| [Lamborghini Temerario GT3](docs/temerario-gt3.md) | RACE1, QUALI and PIT. Full ABS tile, high beams and wiper. | No extra popup | [JSON](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.2.0/lamborghini-temerario-gt3-iracing.fxdash.json) |
| [McLaren 720S GT3 EVO](docs/720s-gt3.md) | RACE 1, RACE 2, QUALI and PIT. Tyre and brake views. | Amber banner | [JSON](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.2.0/mclaren-720s-gt3-iracing.fxdash.json) |
| [Mercedes-AMG GT3](docs/amg-gt3.md) | Tyres, fluids, lap times and brakes. Split and lap result. | Red popup | [JSON](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.2.0/mercedes-amg-gt3-iracing.fxdash.json) |
| [Porsche 911 GT3 R (992)](docs/911-gt3-r.md) | RACE 1, RACE 2, lap and delta, PIT and switchable warnings. | Factory-style offset and arrows | [JSON](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.2.0/porsche-911-gt3-r-iracing.fxdash.json) |

### Based on the iRacing manuals

These layouts follow the published instruments. Their page changes and warning thresholds
still need an in-car comparison.

| Car guide | Main displays | 60 Hz |
| --- | --- | --- |
| [Aston Martin Vantage GT3 EVO](docs/vantage-gt3.md) | Race instruments, five-second lap result and pit speed colours. | [JSON](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.2.0/aston-martin-vantage-gt3-iracing.fxdash.json) |
| [Audi R8 LMS GT3 EVO II](docs/r8-gt3.md) | Single page with oil pressure, fuel use and pit speed. | [JSON](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.2.0/audi-r8-lms-gt3-iracing.fxdash.json) |
| [Chevrolet Corvette Z06 GT3.R](docs/z06-gt3r.md) | Race page with tyre pressures, core temperatures and a limiter overlay. | [JSON](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.2.0/corvette-z06-gt3r-iracing.fxdash.json) |

### General GT layout

[GT default](docs/default-dash.md) works across games. It puts tyres on the left, gear and speed in the centre,
and timing and fuel on the right. [Download JSON](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.2.0/gt-default.fxdash.json).

## Compatibility

| Plugin | Download | Supported dashboards |
| --- | --- | --- |
| [Enhanced 0.8.12](https://github.com/skuldgerry/fx-unleashed-enhanced#install) | [12 at up to 60 Hz](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.2.0/all-dashes-1.2.0.zip) | All 11 iRacing GT3 cars and GT default |
| [Official FX Unleashed 0.8.1](https://github.com/fxunleashed/fx-unleashed) | [7 at 30 Hz](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.2.0/fx-unleashed-0.8.1-dashes-30hz-1.2.0.zip) | R8, M4, Z06, Mustang, Huracán, 720S and GT default |

**Use Enhanced for the Vantage, 296, Temerario, AMG and 911.** The official plugin lacks
signals these dashboards use for PIT, timing or control alerts. The Mustang works on both.
Enhanced also uses saved fuel history to estimate range before a timed lap.

**Huracán** requires picture memory on either plugin. With picture memory disabled,
use the [single-page version](docs/huracan-gt3.md#picture-memory).

[Per-car compatibility and setup](docs/compatibility.md) · [Build and test the pack](docs/build.md)

## iRacing rev lights

[Enhanced drives the FX Pro's 15 shift lights](https://github.com/skuldgerry/fx-unleashed-enhanced#iracing-gt3-rev-lights) independently of the dashboard.
It includes iRacing patterns for the M4, 296, Mustang, Huracán, Temerario, 720S, AMG and 911.
Turn on **Use the car's real rev lights when known** in the lights editor.
For limiter effects, enable **Use each car's own limiter lights from the game's data**.

[Shift patterns and gear coverage](https://github.com/skuldgerry/fx-unleashed-enhanced#iracing-gt3-rev-lights) · [ABS and side lights](https://github.com/skuldgerry/fx-unleashed-enhanced#abs-lights-by-car)

## Credits and licence

Dashboards and generators by [Skuldgerry](https://github.com/skuldgerry).
[FX Unleashed](https://github.com/fxunleashed/fx-unleashed) by ziadkadry99 and contributors provides the original plugin and dashboard format.
The 296, Mustang, 720S, AMG and 911 builds grew out of [Redadeg’s LMU dashboards](https://lmu-dashboards.com).
The iRacing layouts use new instrument artwork and telemetry logic. The Vantage follows the
[iRacing manual](docs/vantage-gt3.md). [Lovely Dashboard](https://github.com/Lovely-Sim-Racing)
by Lovely Sim Racing inspired GT default.

The project's original work uses the [MIT licence](LICENSE). The FX Unleashed files in
`docs/reference/` and `templates/example-gt.json` retain their [GPL terms](docs/reference/NOTICE.md).
This independent project uses product and vehicle names to identify compatible hardware and cars.
