# Lamborghini Temerario GT3

[Import the iRacing dash](../dashes/gt3-iracing/lamborghini-temerario-gt3-iracing.json) into the FX Unleashed
Dashes tab and assign it to the Lamborghini Temerario GT3. The simulator car ID is `lamborghinitemerariogt3`.
Use the plugin's page control to switch layouts. Both layouts keep the gear in the centre and the selectors at the top.

![RACE1 layout with sample readings](images/lamborghini-temerario-gt3-iracing.png)

| View | When it appears | What changes |
| --- | --- | --- |
| RACE1 | First page | Engine temperatures, oil pressure, fuel use, lap times and brake balance |
| QUALI | Second page | Larger last lap, gain/loss and predicted lap fields, with balance and fuel on the right |
| PIT | Pit lane or limiter active | Speed, pit limit and excess in km/h, gear, tyre data and selectors |
| Start | Ignition on | Two-second start screen. Ignition off blanks the dash. |

## Drawing and data

The visual reference is the [Temerario display gallery by Elsinnombre](https://www.overtake.gg/downloads/new-lamborghini-temerario-gt3-%E2%80%93-realistic-simhub-dashboard-iracing.90132/).
The generator draws the layout and fixed captions locally. It fits an 800 × 480 reference into 790 × 460 at a
10 × 20 offset. Numbers use the FX Pro fonts. The speed background in PIT is solid to limit redraw cost.
The optional crest comes from a local file. The repository includes no game textures, dashboard downloads or badges.
Fixed titles on a common background share a picture. Separate frames keep their own titles to preserve the dividers.
On Enhanced 0.8.11, `WideTiles` reduces the number of pictures needed to restore a complete page. The dash also
supports drawing without screen RAM, with less detail in the labels.

- The dash requests 60 updates per second. Gear and selector changes can appear on the next update. Speed and RPM
  sample at 30 Hz on track. The local Enhanced variant samples speed and excess together at 20 Hz in PIT.
  The public file reads the pit instruments together on the formula clock, typically 10 Hz. Actual throughput depends on
  telemetry, USB transfers and screen work.
- The observed car publishes one TC setting. TCLAT and TCGRIP show that selector. APS follows
  `dcThrottleShape`. ABS and TC activity change their selector colours when available.
- Pressures are converted from the SimHub unit to bar. Tyre data can remain unchanged between pit stops.
  Compound IDs 0 and 1 map to DRY and WET. Configure SimHub for metric speed, fuel and temperature.
- The pit limit comes from `WeekendInfo.TrackPitSpeedLimit`. A limit in mph is converted to km/h. A valid limit
  turns the speed field red when exceeded. The speed and excess refresh together. The warning colour follows
  speed even in the overlay demo. With no limit available the field is grey and the limit and excess show dashes.
  The local file requires Enhanced 0.8.11 with `pitSpeedLimit`, `pitSpeedExcess` and `pitSpeeding`. It compares
  unrounded speeds, including limits in mph, and displays the gap between the rounded readings in km/h.
- TINT expects `IntakeAirTemp`. It stays empty when unavailable. The observed data did not supply the three
  auxiliary settings in PIT. Their labels show placeholders. Lap and fuel predictions need enough recorded running.

## Regeneration

Use Python 3 with Pillow, the Windows Arial Bold and Bold Italic fonts, and the Enhanced build of `fxdash.exe`.
From the repository root in PowerShell, with `FXDASH_EXE` set to that executable, run

```powershell
python scripts/make_lamborghini_temerario_gt3.py
$file = "dashes/gt3-iracing/lamborghini-temerario-gt3-iracing.json"
& $env:FXDASH_EXE gate $file --pad 10,20 --out out/temerario-gate
& $env:FXDASH_EXE render $file docs/images/lamborghini-temerario-gt3-iracing.png --tiles --mode preview --page 0
```

Adding a personal `reference/logos/lamborghini.png` also generates a private variant in `out/local`.
Check that file separately with the same gate before installation. Only the text-start version belongs in Git.
