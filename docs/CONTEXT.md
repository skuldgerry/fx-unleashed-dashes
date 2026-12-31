# FX Pro dashboard development

[Driver guide](../README.md) · [Build and test](build.md) · [Compatibility](compatibility.md) · [Open comparisons](PLAN.md)

The pack targets the Simagic FX Pro in Unleashed mode. The 11 GT3 layouts use iRacing
telemetry. [GT default](default-dash.md) uses shared SimHub properties across games.

## Dashboard assignments

| Car | iRacing car ID | Dashboard ID | Reference |
| --- | --- | --- | --- |
| [Aston Martin Vantage GT3 EVO](vantage-gt3.md) | `amvantageevogt3` | `aston-martin-vantage-gt3-iracing` | Manual |
| [Audi R8 LMS GT3 EVO II](r8-gt3.md) | `audir8lmsevo2gt3` | `audi-r8-lms-gt3-iracing` | Manual |
| [BMW M4 GT3](m4-gt3.md) | `bmwm4gt3` | `bmw-m4-gt3-iracing` | Cockpit |
| [Chevrolet Corvette Z06 GT3.R](z06-gt3r.md) | `chevyvettez06rgt3` | `corvette-z06-gt3r-iracing` | Manual |
| [Ferrari 296 GT3](296-gt3.md) | `ferrari296gt3` | `ferrari-296-gt3-iracing` | Cockpit |
| [Ford Mustang GT3](mustang-gt3.md) | `fordmustanggt3` | `ford-mustang-gt3-iracing` | Cockpit |
| [Lamborghini Huracán GT3 EVO](huracan-gt3.md) | `lamborghinievogt3` | `lamborghini-huracan-gt3-iracing` | Cockpit |
| [Lamborghini Temerario GT3](temerario-gt3.md) | `lamborghinitemerariogt3` | `lamborghini-temerario-gt3-iracing` | Cockpit |
| [McLaren 720S GT3 EVO](720s-gt3.md) | `mclaren720sgt3` | `mclaren-720s-gt3-iracing` | Cockpit |
| [Mercedes-AMG GT3](amg-gt3.md) | `mercedesamgevogt3` | `mercedes-amg-gt3-iracing` | Cockpit |
| [Porsche 911 GT3 R (992)](911-gt3-r.md) | `porsche992rgt3` | `porsche-911-gt3-r-iracing` | Cockpit |

The iRacing IDs come from the plugin’s car data. Select the `iRacing` page when a dashboard
offers both automatic and manual modes. The plugin also supports additional page sets for
the AMG and 911. The generic fallback ID is `gt-default`.

## Layout and telemetry

The 800 × 480 display has a 790 × 460 working area at (10, 20). Keep fast readings on
solid backgrounds. Check overlays with and without picture memory, especially on exit
from the pit limiter. The four-page Huracán requires picture memory.

The original Mercedes conversion used the LMU-only property `GameRawData.CurrentPlayer.mPitState`
to control gear visibility. In iRacing that property returns null. SimHub’s NCalc can propagate
null through comparisons and negation, hiding a live value even when its gear binding is valid.
Use `isnull` with a suitable fallback for optional readings. Confirm the condition and the
value separately with `scripts/probe-binds.ps1` or the plugin’s formula tester.

The current generators combine instrument graphics and iRacing expressions in a single JSON
per car. The scripts for legacy LMU conversions produce different dashboard IDs. Use the
[generators and release packer](build.md) for the current layouts. Keep source captures,
third-party dashboards, manuals and optional logos out of the release archives.

## Lights

[Enhanced 0.8.12](https://github.com/skuldgerry/fx-unleashed-enhanced#iracing-gt3-rev-lights) controls the iRacing shift bar and optional ABS, PIT and
headlight effects. They belong to the light preset. The dashboard can use a separate
on-screen indicator. The 911 suppresses its duplicate headlight flash when Enhanced
routes that signal to the side LEDs.

For earlier investigations see the [shift light measurements](rev-lights-plan.md) and
[plugin history](PLUGIN-FORK.md).
