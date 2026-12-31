# Build the FX Pro dashboards

Use Windows, Python 3 and Pillow. Set `FXDASH_EXE` to the
[Enhanced 0.8.12 build of fxdash](https://github.com/skuldgerry/fx-unleashed-enhanced/tree/v0.8.12/tools/fxdash).
The command line needs the local SimHub assemblies. The offline checks leave SimHub
and the wheel untouched.

## Rebuild both packs

From the repository root in PowerShell, run the generators, then the packer.

```powershell
Get-ChildItem -LiteralPath scripts -Filter 'make_*.py' -File | Sort-Object Name | ForEach-Object {
    if ($_.Name -ne 'make_profile.py') {
        python $_.FullName
        if ($LASTEXITCODE) { throw "Generator failed for $($_.Name)" }
    }
}
python scripts/pack_dashes.py --gate
```

The packer writes `out/release/dashes-1.2.0/`. It checks each export against the plugin’s
file import rules, verifies the embedded images, source credits, page sets and expressions,
then compares the contents of both archives with their expected files.

| Output | Contents |
| --- | --- |
| `all-dashes-1.2.0.zip` | All 12 Enhanced dashboards with a 60 Hz target |
| `*.fxdash.json` | The same 12 dashboards for individual import |
| `fx-unleashed-0.8.1-dashes-30hz-1.2.0.zip` | Seven 30 Hz copies with the shared M4 font set to 35 |

Omit `--gate` to skip the longer Enhanced simulations. The packer still runs the file checks.

## Edit a dashboard

- Change positions, formatting and modes in the corresponding `scripts/make_*.py` generator.
  The car guides link to each generator. The active area is 790 × 460, with an offset of 10 × 20.
- `scripts/dashkit.py` handles layout, refresh rates and power screens. `scripts/gt3.py`
  combines the instrument artwork and formulas for dashboards with custom faces.
- `scripts/faces/` holds the instrument graphics. `scripts/bindings/` holds JavaScript and
  NCalc formulas. The generator embeds both in the dashboard. End users need only the JSON.
- Keep the `Source` field when updating an adaptation. Optional local brand images
  under `reference/logos/` belong in `out/local/`. Release files use text at startup.

## Check the exported ZIPs

Run each plugin’s `fxdash.exe` against its own exports. Set `FXDASH_OFFICIAL` to the
[0.8.1 build](https://github.com/fxunleashed/fx-unleashed/tree/v0.8.1/tools/fxdash) for the second command.
Use an empty output folder for each run.

```powershell
$release = 'out/release/dashes-1.2.0'
function Test-DashboardArchive($tool, $file, $dest) {
    Expand-Archive -LiteralPath (Join-Path $release $file) -DestinationPath $dest
    Get-ChildItem -LiteralPath $dest -Filter '*.fxdash.json' -File | ForEach-Object {
        $extra = @()
        if ($_.Name -like '*huracan*') { $extra = @('--ram') }
        $report = Join-Path $dest $_.BaseName
        & $tool gate $_.FullName --pad 10,20 --out $report @extra
        if ($LASTEXITCODE) { throw "Check failed for $($_.Name)" }
    }
}
Test-DashboardArchive $env:FXDASH_EXE 'all-dashes-1.2.0.zip' 'out/test-enhanced'
Test-DashboardArchive $env:FXDASH_OFFICIAL 'fx-unleashed-0.8.1-dashes-30hz-1.2.0.zip' 'out/test-official'
```

Check the sheet and report for each car. The simulations cover text fit, a lap, demo
driving and overlays. The four-page Huracán requires picture memory. Use the
[single-page alternative](huracan-gt3.md#picture-memory) when that feature is disabled.

For a release, verify a fresh import and an upgrade from the previous pack in an isolated
library. Check IDs, saved pages, duplicate handling, and the 30 Hz rate in the official
plugin. Compare new layouts with the in-car display before listing them as cockpit replicas.

[Catalogue](../README.md#catalogue) · [Compatibility](compatibility.md)
