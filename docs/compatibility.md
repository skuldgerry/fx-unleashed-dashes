# Plugin compatibility

**[FX Unleashed Enhanced 0.8.12](https://github.com/skuldgerry/fx-unleashed-enhanced#install)** supports all 12 dashboards at up to 60 Hz.
Import the [full ZIP](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.2.0/all-dashes-1.2.0.zip) directly or select individual files from the
[car list](../README.md#catalogue).

**[Official FX Unleashed 0.8.1](https://github.com/fxunleashed/fx-unleashed/releases/tag/v0.8.1)** supports seven dashboards
at 30 Hz. Use the [30 Hz download](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.2.0/fx-unleashed-0.8.1-dashes-30hz-1.2.0.zip) for this version.

## Using the official plugin

1. Extract the 30 Hz ZIP. It contains seven `.fxdash.json` files.
2. Open **Dashes → Import a file…** in SimHub and select the files for your cars.
3. Assign each screen to its car. If you have another copy with the same ID, the importer
   can give the new file a suffix such as `-2`. Check the assignment after importing.

The M4 uses a shared font for TC, ABS and brake bias on the official plugin. The 30 Hz
version already includes the decimal point fix. On either plugin, the four-page
[Huracán requires picture memory](huracan-gt3.md#picture-memory).

## Car support

| Dashboard | Official 0.8.1 | What to expect |
| --- | --- | --- |
| [Audi R8 LMS GT3 EVO II](r8-gt3.md) | 30 Hz | Single-page display with a green limiter alert. |
| [BMW M4 GT3](m4-gt3.md) | 30 Hz | Shared adjustment font includes the BB decimal point. |
| [Chevrolet Corvette Z06 GT3.R](z06-gt3r.md) | 30 Hz | Race page with fixed metric labels. |
| [Ford Mustang GT3](mustang-gt3.md) | 30 Hz | Range uses current-session data. Enhanced can also use saved fuel history. |
| [Lamborghini Huracán GT3 EVO](huracan-gt3.md) | 30 Hz | Enable picture memory for all four pages. |
| [McLaren 720S GT3 EVO](720s-gt3.md) | 30 Hz | Race and qualifying pages follow the car’s selector. |
| [GT default](default-dash.md) | 30 Hz | Standard SimHub readings and adjustment popups. |
| [Aston Martin Vantage GT3 EVO](vantage-gt3.md) | Use Enhanced | Pit speed colour needs the difference between actual speed and the limit. |
| [Ferrari 296 GT3](296-gt3.md) | Use Enhanced | The limiter colours and the TC, ABS and directional bias ribbon need Enhanced. |
| [Lamborghini Temerario GT3](temerario-gt3.md) | Use Enhanced | PIT, signed delta, prediction, high beams and wiper signals need Enhanced. |
| [Mercedes-AMG GT3](amg-gt3.md) | Use Enhanced | The over-limit alert needs the live overspeed signal. |
| [Porsche 911 GT3 R (992)](911-gt3-r.md) | Use Enhanced | The PIT comparison, fallback lap prediction and headlight routing need Enhanced. |

The five dashboards marked **Use Enhanced** can open on 0.8.1 with missing signals.
Lowering the refresh rate cannot restore these features. The [iRacing light profiles](https://github.com/skuldgerry/fx-unleashed-enhanced#iracing-gt3-rev-lights)
belong to Enhanced and work independently of the selected dashboard.

## Updating or switching plugins

- **From pack 1.1.0 to 1.2.0 on Enhanced**, import the full ZIP. An unchanged installation
  keeps its six dashboards and adds the new six. Custom copies can appear separately.
- **Changing plugins**, back up your settings first. Both versions use `User.FXProRpmSync.dll`.
  Follow the [plugin installation guide](https://github.com/skuldgerry/fx-unleashed-enhanced#install) and assign the dashboards for that version.
- **[Profile 1.1.0](https://github.com/skuldgerry/fx-unleashed-dashes/releases/tag/profile-v1.1.0)** is an older settings backup.
  Restoring it replaces settings. For a dashboard update, use **Dashes → Import a file…**.

## What the rates mean

The rate is an update target. RPM and gear can change rapidly, while temperatures and fuel
generally change more slowly. Enhanced can schedule these fields separately. The official
renderer can fall behind at 60 Hz, so its pack uses 30 Hz. The screen also depends on the
game’s telemetry, the number of fields changing together and the USB link.

[Build and verification](build.md) · [Back to the catalogue](../README.md#catalogue)
