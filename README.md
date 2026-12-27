# FX Unleashed dashes

My dashes for the **Simagic FX Pro**'s screen, for the [FX Unleashed](https://github.com/fxunleashed/fx-unleashed)
SimHub plugin (or [FX Unleashed Enhanced](https://github.com/skuldgerry/fx-unleashed-enhanced)) in Unleashed mode, and my
plugin profile.

- **iRacing GT3 replicas**: what each car shows on its own display, one dash per car.
- **A default dash** for every other car and game, laid out after the Lovely Dashboard's main screen.
- **My profile**: my plugin setup (lights, alerts, a dash per car) as one file to import.

> An independent project, not affiliated with Simagic, FX Unleashed, Lovely Sim Racing or iRacing. Simagic, FX Pro,
> iRacing and the car makers' names are trademarks of their owners, used only to say what the dashes are for.

## The dashes

| | |
|---|---|
| ![BMW M4 GT3](docs/images/bmw-m4-gt3-iracing.png) | ![Chevrolet Corvette Z06 GT3.R](docs/images/corvette-z06-gt3r-iracing.png) |
| **BMW M4 GT3** | **Chevrolet Corvette Z06 GT3.R** |
| ![Lamborghini Huracán GT3 EVO](docs/images/lamborghini-huracan-gt3-iracing.png) | ![Audi R8 LMS GT3 EVO II](docs/images/audi-r8-lms-gt3-iracing.png) |
| **Lamborghini Huracán GT3 EVO** | **Audi R8 LMS GT3 EVO II** |
| ![Default dash](docs/images/gt-default.png) | ![Lamborghini Temerario GT3](docs/images/lamborghini-temerario-gt3-iracing.png) |
| **Default dash** for any game and car | [**Lamborghini Temerario GT3**](docs/temerario-gt3.md) |

The single-page GT3 dashes add these cues to the cars' own displays.

- **Setting changes**: changing TC, ABS, brake bias (and the throttle map where the car has one) shows the new value large
  for 2 seconds.
- **Start-up**: the car's name while the ignition is off and for 2 seconds after it comes on.
- **Pit limiter**: a clear warning with the speed. The Corvette uses the empty space below the lap times.

The [Temerario](docs/temerario-gt3.md) keeps the selectors in place. Switch between RACE1 and QUALI with the page
control. The PIT screen opens automatically in the pit lane or with the limiter on.

### Refresh rate

All six dashboards request 60 updates per second. With Enhanced 0.8.10 and later, gear, warning visibility and control
changes can respond every tick. Speed and RPM use 30 Hz on BMW and Lamborghini and 20 Hz on the others. The lap timer,
delta, tyre and fluid readouts use 10 Hz. The screen only redraws changed fields. Actual rates depend on the
telemetry source, wheel and plugin settings. Other plugin versions can ignore the optional `UpdateHz` property.

Set `FXDASH_EXE` to the matching Enhanced build of `fxdash.exe` when regenerating and checking these dashes.
Run `fxdash gate <file.json> --pad 10,20` for the full check with and without the wheel's RAM drive.

## Install

See **[Releases](https://github.com/skuldgerry/fx-unleashed-dashes/releases)** for packaged versions. New dashes on
this branch can also be imported directly from `dashes/`.

- **Dashes**: download one `.fxdash.json`, or the pack with all of them. In the plugin's **Dashes** tab press
  **Import a file…** and pick them, or drop them onto the tab (FX Unleashed Enhanced 0.7.61 takes the pack as it is;
  otherwise unzip it first). Then pick a dash for a car there.
- **My profile**: download `skuldgerry.fxsettings.zip` and import it with **About > Backup > Import settings…** (FX
  Unleashed Enhanced 0.7.61 or later); it is applied the next time SimHub starts. It brings the light preset `skuldgerry`
  (based on Neon Tokyo) with its alerts, buttons and encoders in colours of their own, the headlight flash and voice
  button alerts, and all the dashes above, each iRacing GT3 on its own dash. It **replaces your current settings**: export
  yours from the same card first if you want to go back.

## Credits

- [FX Unleashed](https://github.com/fxunleashed/fx-unleashed) by ziadkadry99 (GPL-3.0): the plugin and the dash format;
  `docs/reference/` and `templates/example-gt.json` are copied from it.
- The default dash's layout follows the [Lovely Dashboard](https://github.com/Lovely-Sim-Racing) by Lovely Sim Racing;
  no part of it is used.

## License

[MIT](LICENSE). The copies from FX Unleashed (`docs/reference/`, `templates/example-gt.json`) stay under its GPL-3.0.

By [skuldgerry](https://github.com/skuldgerry).
