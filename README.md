# FX Unleashed dashes

Five iRacing GT3 dashboards and a GT default for the **Simagic FX Pro** in Unleashed mode.
Use [FX Unleashed Enhanced 0.8.12](https://github.com/skuldgerry/fx-unleashed-enhanced/releases/tag/v0.8.12)
for the full set of bindings. All six request 60 updates per second. Actual redraws depend on the
telemetry, the link and how much of the screen changes.

**[Download the six dashboards](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.1.0/all-dashes-1.1.0.zip)**
· [Individual files](https://github.com/skuldgerry/fx-unleashed-dashes/releases/tag/dashes-v1.1.0)
· [Build and test](docs/build.md)

## Install or update

1. Export a backup in **About → Backup** if you want to keep a copy of your current setup.
2. In **Dashes → Import a file…**, select the ZIP or one or more `.fxdash.json` files.
3. Select the new dashboard for each car. If an earlier dashboard has the same ID, the plugin keeps
   that version and gives the new file a suffix such as `-2`. Check the assignment after importing.

The **four-page Huracán needs picture memory** for its panel artwork. If you have it switched off,
use the [single-page Huracán from 1.0.0](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.0.0/lamborghini-huracan-gt3-iracing.fxdash.json).
The other five dashboards passed the wheel simulations with picture memory on and off.

## Dashboards

| | |
| --- | --- |
| [![Lamborghini Temerario RACE1](docs/images/lamborghini-temerario-gt3-iracing.png)](docs/temerario-gt3.md) | [![Lamborghini Huracán Night](docs/images/lamborghini-huracan-gt3-iracing.png)](docs/huracan-gt3.md) |
| [**Lamborghini Temerario GT3**](docs/temerario-gt3.md) follows RACE1 and QUALI. The limiter selects PIT. | [**Lamborghini Huracán GT3 EVO**](docs/huracan-gt3.md) follows Day, Night, Tyres and Gain/Loss. |
| ![BMW M4 GT3](docs/images/bmw-m4-gt3-iracing.png) | ![Default dash](docs/images/gt-default.png) |
| **BMW M4 GT3** shows fuel in litres, tyre pressure in bar and a last-lap card. TC, ABS and brake bias share one popup. | **GT default** works across cars and games, with timing, tyre temperatures and fuel estimates. |
| ![Audi R8 LMS GT3 EVO II](docs/images/audi-r8-lms-gt3-iracing.png) | ![Chevrolet Corvette Z06 GT3.R](docs/images/corvette-z06-gt3r-iracing.png) |
| **Audi R8 LMS GT3 EVO II** uses a single display based on the iRacing manual. | **Chevrolet Corvette Z06 GT3.R** uses the manual's Race layout with fixed captions for controls that lack telemetry. |

Previews use sample values. The R8 and Z06 still need an in-car comparison. The GT3 dashboards show
the car name in the garage and start their checks when you join the track with the ignition on.
Starting while moving leaves the instruments visible. The GT default skips this sequence.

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
