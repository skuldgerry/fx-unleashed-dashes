[All dashboards](../README.md#catalogue) / iRacing manual layout

# Audi R8 LMS GT3 EVO II

[Download for Enhanced · 60 Hz](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.2.0/audi-r8-lms-gt3-iracing.fxdash.json) · [Official 0.8.1 · 30 Hz pack](https://github.com/skuldgerry/fx-unleashed-dashes/releases/download/dashes-v1.2.0/fx-unleashed-0.8.1-dashes-30hz-1.2.0.zip)

The Bosch DDU S2 Plus layout keeps four horizontal rows. The wider FX Pro screen leaves room for a speed warning alongside the RPM field.

Based on the [iRacing vehicle manual](https://s100.iracing.com/wp-content/uploads/2024/07/Audi-R8-LMS-EVO-II-GT3_Manual.pdf#page=7). Cockpit validation is pending.

| Race instruments | Pit limiter |
| :---: | :---: |
| ![Audi R8 LMS GT3 EVO II · Race instruments](images/audi-r8-lms-gt3-iracing.png) | ![Audi R8 LMS GT3 EVO II · Pit limiter](images/r8-gt3-pit.png) |

*FX Pro renders with sample readings.*

## Readings and controls

The upper row groups pressures, gear, TC, ABS and tyre temperatures. RPM, brake bias and
speed sit underneath. The bottom rows show lap timing, engine readings and fuel.

- **poil** shows oil pressure in place of gearbox oil temperature. **fuel** shows the amount
  remaining. **TC lon** uses the second traction control value when available.
- Pressure and temperature boxes keep their outline colours. The two ABS percentages stay at 100.
- The green **PIT** box shows speed with the limiter on. It stays green above the limit.
- TC, ABS, brake bias and throttle map adjustments appear over the gear and TC controls
  when their signals are available. These popups are FX Pro additions.

This layout has one instrument page. Day and night switching is unavailable.

---

[Install](../README.md#install-or-update) · [Compatibility](compatibility.md) · [Generator](../scripts/make_audi_r8_gt3.py)
