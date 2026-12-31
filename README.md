<p align="center">
  <a href="https://github.com/skuldgerry/fx-unleashed-enhanced"><img src="https://raw.githubusercontent.com/skuldgerry/fx-unleashed-enhanced/v0.8.12/assets/brand/lockup-enhanced.png" alt="FX Unleashed Enhanced" width="460"></a>
</p>

<h1 align="center">iRacing dashboards for the Simagic FX Pro</h1>

<p align="center">
  Five iRacing GT3 dashboards and one all-round GT layout for the 800 × 480 display.<br>
  Pair the pack with Enhanced for the full telemetry, per-car lights and 60 Hz update settings.
</p>

<p align="center">
  <a href="https://github.com/skuldgerry/fx-unleashed-enhanced/releases/download/v0.8.12/FXUnleashed-v0.8.12.zip"><strong>Download Enhanced 0.8.12</strong></a>
  &nbsp; · &nbsp;
  <a href="https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.1.0/all-dashes-1.1.0.zip"><strong>Download FX Pro dashes 1.1.0</strong></a>
</p>

<p align="center">
  <a href="#install-or-update">Install</a> &nbsp; · &nbsp;
  <a href="#catalogue">Car list and individual downloads</a> &nbsp; · &nbsp;
  <a href="#compatibility">Official plugin compatibility</a> &nbsp; · &nbsp;
  <a href="#iracing-rev-lights">iRacing rev lights</a>
</p>

## Dashboards

| [Lamborghini Temerario GT3 · RACE1](docs/temerario-gt3.md) | [Lamborghini Huracán GT3 EVO · Night](docs/huracan-gt3.md) |
| :---: | :---: |
| [![Temerario, race instruments with fuel and timing strip](docs/images/lamborghini-temerario-gt3-iracing.png)](docs/temerario-gt3.md) | [![Huracán, dark instrument page with tyre readings](docs/images/lamborghini-huracan-gt3-iracing.png)](docs/huracan-gt3.md) |
| **BMW M4 GT3** | **Ferrari 296 GT3** · Preview only |
| ![M4 race display with the bias field and tyre data](docs/images/bmw-m4-gt3-iracing.png) | ![Ferrari 296 Race 1 with the gear between tyre pressures and temperatures](docs/images/ferrari-296-gt3-iracing.png) |
| **Porsche 911 GT3 R (992)** · Preview only | **Ford Mustang GT3** · Preview only |
| ![Porsche 992 Race 2 with lap timing and brake bias](docs/images/porsche-911-gt3-r-iracing.png) | ![Mustang Race 2 with fuel, timing and the oval gear display](docs/images/ford-mustang-gt3-iracing.png) |

These are FX Pro renders with sample data. The [six downloads](#catalogue) include the Audi,
Corvette and GT default. The Ferrari, Porsche and Mustang shown here are local builds.

## Install or update

1. Use the FX Pro in **Unleashed mode**. Follow the [Enhanced installation guide](https://github.com/skuldgerry/fx-unleashed-enhanced#install)
   if you need the plugin. Enhanced and the official plugin use the same DLL name. Install one at a time.
2. In Enhanced, save a copy of your setup under **About → Backup**. Then choose **Dashes → Import a file…**
   and select the [complete ZIP](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.1.0/all-dashes-1.1.0.zip)
   or individual `.fxdash.json` files. [Official plugin users](#compatibility) should extract the ZIP first.
3. Assign the dashboard to the matching car in **iRacing**. If the ID already exists, the importer
   can keep the earlier dashboard and add a suffix such as `-2` to the new one. Check which copy is assigned.
4. To match the shift bar to the car, [enable iRacing rev lights in the plugin](https://github.com/skuldgerry/fx-unleashed-enhanced#iracing-gt3-rev-lights).
   The dash ZIP leaves your LED settings alone.

## Catalogue

**1:1 is the design target** for the replicas. We compare the layout, display modes, timing,
warnings and control changes with the iRacing cockpit on track. The FX Pro has its own fonts and lamp positions. Live readings depend on the telemetry iRacing sends to SimHub. A dash (–)
marks unavailable readings where possible. Substitutions and extra controls are listed below.

**BB** means brake bias. Where the car already shows a temporary **TC** or **ABS** adjustment,
an extra BB message can use the same position and shape in a different colour. The Porsche
keeps its own indicator. Both Lamborghinis keep the cockpit layout without an extra BB popup.

### Available in the pack

| Dashboard | Fidelity | What you see on the FX Pro | Download |
| --- | --- | --- | --- |
| [Lamborghini Temerario GT3](docs/temerario-gt3.md) | Cockpit replica | RACE1 and QUALI follow the selector. PIT needs the limiter switch. The whole ABS tile lights up. High beams, wipers and live delta use Enhanced. | [JSON](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.1.0/lamborghini-temerario-gt3-iracing.fxdash.json) |
| [Lamborghini Huracán GT3 EVO](docs/huracan-gt3.md) | Cockpit replica | Day, Night, Tyres and Gain/Loss. Fuel use runs from line to line. Oil pressure (`poil`) fills the gearbox temperature slot. | [JSON](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.1.0/lamborghini-huracan-gt3-iracing.fxdash.json) |
| BMW M4 GT3 | Cockpit replica + BB | Orange BB in the TC/ABS popup, a last-lap card, fuel in litres and pressures in bar. | [JSON](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.1.0/bmw-m4-gt3-iracing.fxdash.json) |
| [Audi R8 LMS GT3 EVO II](https://s100.iracing.com/wp-content/uploads/2024/07/Audi-R8-LMS-EVO-II-GT3_Manual.pdf#page=7) | Manual-based | One page with pressures, temperatures and brake bias. Oil pressure replaces gearbox temperature. Added TC, ABS, BB and throttle popups. | [JSON](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.1.0/audi-r8-lms-gt3-iracing.fxdash.json) |
| [Chevrolet Corvette Z06 GT3.R](https://s100.iracing.com/wp-content/uploads/2024/06/Chevrolet-Corvette-Z06-GT3_manual_V2.pdf#page=7) | Manual-based | Race page with fixed captions for controls that lack live data. Added TC, ABS and BB popups. | [JSON](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.1.0/corvette-z06-gt3r-iracing.fxdash.json) |
| GT default | General purpose | Timing, fuel estimates, tyre temperatures and coloured setting popups including BB. Works across cars and games. | [JSON](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.1.0/gt-default.fxdash.json) |

The two manual-based layouts still need a cockpit comparison. The five iRacing dashboards show
the model in the garage and start their checks on ignition. Joining while moving skips the
sequence. The GT default opens straight into its instruments.

### Local iRacing builds

These adaptations started from [Redadeg’s LMU dashboards](https://lmu-dashboards.com).
They stay out of the public pack. The previews use our instrument artwork and sample readings.
The first five cars in this group have Enhanced rev lights that work with any dashboard.

| Car | Fidelity | Cockpit behaviour and additions |
| --- | --- | --- |
| Porsche 911 GT3 R (992) | Cockpit replica | RACE 1, RACE 2 and a lap/delta view. Native BB direction and offset. Missing water pressure shows a dash. |
| Ferrari 296 GT3 | Cockpit replica + BB | RACE 1, QUALI and PIT. A yellow BB ribbon shares the adjustment area with TC and ABS. |
| Ford Mustang GT3 | Cockpit replica + BB | RACE, RACE 2 and QUALI. Red BB alert and estimated laps remaining. Missing brake temperatures show a dash. |
| McLaren 720S GT3 EVO | Cockpit replica + BB | RACE 1, RACE 2, QUALI and PIT. Amber BB alert. Missing brake temperatures show a dash. |
| Mercedes-AMG GT3 | Cockpit replica + BB | Tyre and fluid views, lap time and delta. The red BB message follows the control display. |
| Aston Martin Vantage GT3 EVO | Adaptation | Converted for iRacing. A cockpit comparison is still pending. |

## Compatibility

**Enhanced 0.8.12** supports the full pack. All six dashboards passed its offline screen checks
with a 60 Hz target. **Official FX Unleashed 0.8.1** imported all six individual files. It ignores
some Enhanced settings, including separate update rates for individual readings.

| Dashboard | Official 0.8.1 | Enhanced 0.8.12 |
| --- | --- | --- |
| R8, Z06 and GT default | Core readings work. Use 30 Hz for steadier updates. | Full support |
| Huracán | All four pages need picture memory. Use 30 Hz. | Full support with picture memory |
| M4 | The main BB field works. The temporary popup font lacks a decimal point. [30 Hz and font fix](docs/compatibility.md#using-the-official-plugin) | Full support with a decimal BB popup |
| Temerario | Partial display only. Missing the signed delta, lap prediction, high beams, wipers and PIT speed comparison. | **Required for the complete replica** |

**Picture memory off?** Use the [single-page Huracán from 1.0.0](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.0.0/lamborghini-huracan-gt3-iracing.fxdash.json).
The other five dashboards passed Enhanced's simulations with memory on and off.

[Compatibility tests and 30 Hz setup](docs/compatibility.md) · [Build and test the pack](docs/build.md)

## iRacing rev lights

The **Enhanced plugin** drives the FX Pro LEDs. Choosing a dashboard does not select a light
profile. The eight iRacing GT3 patterns work with any dashboard, including the GT default.

| Shift pattern recorded in iRacing | Cars |
| --- | --- |
| **6/6 forward gears** | BMW M4, Huracán, Mercedes-AMG, Porsche 911 GT3 R (992) |
| **5/6 forward gears** | Ferrari 296, Mustang, Temerario, McLaren 720S |

The counts refer to commands recorded on track. All eight profiles support sixth gear. The final
shift pattern still needs a sixth-gear check on the second group. See the [15-lamp diagram,
PIT options and setup](https://github.com/skuldgerry/fx-unleashed-enhanced#iracing-gt3-rev-lights)
and [per-car ABS lights](https://github.com/skuldgerry/fx-unleashed-enhanced#abs-lights-by-car).

## Earlier profile

[Profile 1.1.0](https://github.com/skuldgerry/fx-unleashed-dashes/releases/tag/profile-v1.1.0)
is a separate settings backup for an earlier plugin. It includes the older five dashboards.
Importing it **replaces your settings**. If you want that preset, back up your setup first, import
the profile in **About → Backup**, restart SimHub and then import the current dashboards above.

## Credits and licence

By [Skuldgerry](https://github.com/skuldgerry). The original
[FX Unleashed](https://github.com/fxunleashed/fx-unleashed) by ziadkadry99 and contributors provides
the plugin and dash format. The GT default layout takes inspiration from the
[Lovely Dashboard](https://github.com/Lovely-Sim-Racing) by Lovely Sim Racing.

The dashboards and generators are available under the [MIT licence](LICENSE). The copies from
FX Unleashed in `docs/reference/` and `templates/example-gt.json` keep their GPL-3.0 licence.

This is an independent project. Simagic, FX Pro, iRacing and vehicle names belong to their owners
and identify the supported products. The public pack contains original layouts and artwork.
