# Build and verify the dashboard pack

Use Python 3 with Pillow on Windows. Set `FXDASH_EXE` to the matching
[Enhanced 0.8.12 build of fxdash](https://github.com/skuldgerry/fx-unleashed-enhanced/tree/v0.8.12/tools/fxdash).
The command line needs the local SimHub assemblies. The checks run offline.

From the repository root in PowerShell, regenerate the six dashboards and build the pack.

```powershell
python scripts/make_gt_default.py
python scripts/make_audi_r8_gt3.py
python scripts/make_bmw_m4_gt3.py
python scripts/make_corvette_z06_gt3r.py
python scripts/make_lamborghini_huracan_gt3.py
python scripts/make_lamborghini_temerario_gt3.py
python scripts/pack_dashes.py --gate
```

The packer writes individual `.fxdash.json` files and a flat ZIP to
`out/release/dashes-1.1.0/`. It uses the plugin's local packaging command to enforce the same
size and script checks as file import. It verifies the ZIP against each export. Running without
`--gate` skips the longer screen simulations. Both forms leave SimHub and the wheel alone.

## Edit a panel

- `scripts/dashkit.py` handles layout primitives, text widths, update rates and power screens.
- The M4, Huracán and Temerario generators use `scripts/gt3.py` to combine geometry and native
  instruments with small PNG faces from `scripts/faces/`. The images contain original captions,
  icons and panel shapes. The live digits use the wheel's fonts.
- Formula sources live in `scripts/bindings/`. The generators substitute the wheel position,
  selected reading and ignition timing, then embed the expressions in the JSON file.
  A formula can render successfully and still fail the plugin's import rules. Run the packer
  before sharing any changes.
- The public output contains text-only power screens. Optional badges under `reference/logos/`
  are used only by the local copies under `out/local/`.

## Release checks

The extended check covers layout, text bands, a simulated lap, the wheel demo and overlays.
Inspect the contact sheets under `out/checks/`. The 800 × 480 display uses a 10 × 20 offset.
The Huracán runs with `--ram` because its four pages rely on picture memory.

| Dashboard | Peak B/s with picture memory | Peak B/s without picture memory |
| --- | ---: | ---: |
| Audi R8 LMS | 5,910 | 3,660 |
| BMW M4 | 4,174 | 2,228 |
| Corvette Z06 | 6,265 | 12,226 |
| GT default | 6,695 | 5,139 |
| Huracán | 4,865 | Use the [1.0.0 layout](huracan-gt3.md#picture-memory) |
| Temerario | 17,073 | 15,398 |

These figures come from the 300-second wheel demo with picture memory and the 120-second lap
without it. The scenarios differ, so use each column to check its own link budget.
The 1.0.0 Huracán peaked at 3,125 B/s in the 120-second lap.

Before publishing, check a clean import and an upgrade from the previous pack in a separate
test folder. Confirm dashboard IDs, page selectors, covers on startup and signal priority in PIT.
Do a cockpit comparison for new cars before describing them as verified on track.
