# Which plugin should I use?

For all six dashboards, use [Enhanced 0.8.12](https://github.com/skuldgerry/fx-unleashed-enhanced/releases/tag/v0.8.12)
with [pack 1.1.0](https://github.com/skuldgerry/fx-unleashed-dashes/releases/tag/dashes-v1.1.0).
You can also use five of the six with [official FX Unleashed 0.8.1](https://github.com/fxunleashed/fx-unleashed/releases/tag/v0.8.1)
at a lower update rate. The Temerario relies on Enhanced for several live readings.

## Using the official plugin

1. Download individual `.fxdash.json` files or extract the dash ZIP. The official
   [file importer](https://github.com/fxunleashed/fx-unleashed/blob/v0.8.1/Ui/DashShareUi.cs)
   accepts multiple JSON files together.
2. Keep the downloads intact. In a **copy** of each file, use a plain text editor to change
   `"FrameRate": 60` to `"FrameRate": 30`. The plugin can step down to 30 under sustained
   load. Setting the rate on the copy starts the dashboard at 30.
3. **BMW M4 only.** In the `Driver setting` popup, change the single `"ValueFont": 117` to
   `"ValueFont": 35`. Font 117 lacks a decimal point. The official renderer shares one font
   across TC, ABS and BB. Font 35 has the decimal point and uses smaller digits. The permanent
   brake bias box is unaffected. Enhanced honours a separate font for BB in the original file.
4. Save the copy as UTF-8. Use **Dashes → Import a file…** and assign the imported copy.
   Keep the original download for Enhanced, which can read the ZIP directly.

The four-page Huracán needs picture memory with either plugin. With picture memory disabled,
use the [one-page Huracán](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.0.0/lamborghini-huracan-gt3-iracing.fxdash.json).

## What the tests cover

We compiled both versions from their release tags and imported the six public files in isolated folders. We checked dashboard
IDs, element counts and the saved update rate. We then used each version's `fxdash gate` tool
for layout, text fit, simulated driving and overlays. The 30 Hz column uses copies with only
`FrameRate` changed. A second M4 copy with the shared font set to 35 also passed.

| Dashboard | Enhanced at 60 Hz | Official at 60 Hz | Official at 30 Hz |
| --- | :---: | :---: | :---: |
| Audi R8 LMS GT3 EVO II | Pass | Late updates | Pass |
| BMW M4 GT3 | Pass | Late updates | Pass |
| Corvette Z06 GT3.R | Pass | Late updates | Pass |
| GT default | Pass | Late updates | Pass |
| Huracán GT3 EVO, picture memory on | Pass | Late updates | Pass |
| Temerario GT3 | Pass | Missing signals and late updates | Timing passed, signals missing |

A pass means the dashboard met that version's simulation limits across the tested scenarios.
It does not guarantee a fixed LCD refresh rate. Actual updates depend on the input data, screen
changes and the link to the wheel. We ran the tests outside the live SimHub installation. See the [build guide](build.md) to reproduce them with the relevant tool.

### Why the Temerario needs Enhanced

| Display | Signals missing from official 0.8.1 |
| --- | --- |
| PIT limit and speed warning | `pitSpeedLimit`, `pitSpeedDelta` |
| Signed gain/loss and predicted lap | `temerarioDeltaSign`, `temerarioGainLoss`, `temerarioPredictedLap` |
| Headlight and wiper indicators | `temerarioHighBeam`, `temerarioWiper` |

Changing the update rate cannot supply these signals. [Enhanced](https://github.com/skuldgerry/fx-unleashed-enhanced#install)
also handles short flashes, start-up overlays and separate sampling rates for individual readings.

### Local iRacing builds

The [local dashboard catalogue](../README.md#local-iracing-builds) describes private adaptations.
Only the six public dashboards went through the import and timing tests above. Reviewing the other
layouts against the official binding list showed these differences.

| Car | What needs Enhanced |
| --- | --- |
| Ferrari 296 | The shared TC, ABS and BB alert, bias direction and PIT speed comparison |
| Mercedes-AMG | The live PIT overspeed signal |
| Porsche 911 GT3 R (992) | High-beam routing, PIT speed comparison and fallback lap prediction |
| Mustang | The optional fuel-history estimate before the first timed lap |
| McLaren 720S and Aston Martin | No missing built-in signals found. Full operation on the official plugin is unverified. |

The dedicated [iRacing rev lights and side effects](https://github.com/skuldgerry/fx-unleashed-enhanced#iracing-gt3-rev-lights)
are plugin features. They work with other dashboard files too.

[Back to the dashboard catalogue](../README.md#catalogue)
