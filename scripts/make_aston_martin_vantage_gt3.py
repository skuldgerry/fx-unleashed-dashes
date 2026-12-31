#!/usr/bin/env python3
"""Aston Martin Vantage GT3 EVO. iRacing manual, pages 7 and 8.

The display uses one race page. A completed lap changes three instruments for
five seconds. The limiter always has priority over the lap result.
"""
from gt3 import Panel, when
from dashkit import TEL, WHITE, BLACK

d = Panel("aston", "aston-martin-vantage-gt3-iracing", "iRacing - Aston Martin Vantage GT3 EVO",
          "Vantage GT3 EVO. Race instruments, last-lap result and pit speed guidance. "
          "km/h, litres and psi. Based on the iRacing manual. Pressure colours are approximate.",
          native=True)
d.source_credit = "Aston Martin Vantage GT3 EVO for iRacing by Skuldgerry. Layout reference: iRacing user manual, pp. 7–8."
draw = d.draw
pit = when("pitLimiter")
result = when(d.formula("result.js"))
running = when("ncalc:isnull([EngineIgnitionOn],1)>0", preview=True)
gold = "#C6CE23"
purple = "#273CDD"
light = "#F3F4EF"


def face(title, key, box, **props):
    draw("image", title, box, Image=key, MaxColors=5, Block=2, **(props or running))


def stops(*values):
    return [dict(Value=v, Color=c) for v, c in values]


def number(title, key, x, y, preview, *, fmt="0", sample="888", w=104, font=97, h=46,
           colour=WHITE, hz=5, **kwargs):
    d.value(title, key, fmt, [sample], preview, x, y, w, h=h, font=font, color=colour,
            UpdateHz=hz, **kwargs)


def caption(key, x, y):
    face(key.title() + " caption", key, (x, y, 104, 25))


def gear(title, top, **props):
    number(title, "gearText", 354, top, "4", fmt="text", sample="N", w=82, h=119,
           font=117, hz=60, empty="", **props)


# Single instrument page
face("Gear dial", "instrument", (225, 22, 340, 314))
gear("Gear", 93, colour=BLACK)
number("Session", d.formula("session.js"), 284, 0, "- RACE -", fmt="text", sample="- PRACTICE -",
       w=222, h=32, font=94, hz=1, Background=BLACK)
d.label("Pit status", "PIT", 119, 1, 96, color="#414549")
d.label("Caution", "FCY", 575, 1, 96, color="#414549",
        ColorBind="ncalc:isnull([Flag_Yellow],0)", ColorStops=stops((0, "#414549"), (1, "#FFE500")))
for side, x in (("left", 5), ("right", 573)):
    for i, y in enumerate((116, 212)):
        face(side.title() + " divider " + str(i + 1), "rule-" + side, (x, y, 212, 9))

number("Fuel used", d.formula("fuel-used.js"), 5, 37, "7.4", fmt="0.0", sample="188.8", font=101, h=36)
number("Last lap fuel", d.formula("fuel-lap.js"), 113, 37, "3.74", fmt="0.00", sample="18.88", font=101, h=36)
caption("used", 5, 84)
caption("lap", 113, 84)
number("Speed", "speed", 5, 130, "182", hz=30)
number("Completed laps", "completedLaps", 113, 130, "2")
caption("speed", 5, 181)
caption("count", 113, 181)
for name, key, x, preview in (("Water", "water", 5, "87"), ("Oil", "oil", 113, "99")):
    draw("rect", name + " panel", (x, 222, 104, 77), Color="#006F37")
    number(name + " temperature", key + "Temp", x, 238, preview, Background="#006F37")
    caption(key, x, 303)

last = "ncalc:if(isnull([" + TEL + "LapLastLapTime],0)>0,round([" + TEL + "LapLastLapTime]*100,0)/100.0,null)"
number("Last lap", last, 573, 33, "01:46.80", fmt="time:mm\\:ss\\.ff", sample="88:88.88", w=212,
       font=124, h=56)
caption("last", 681, 87)
number("Brake bias", "brakeBias", 573, 133, "57.1", fmt="0.0", sample="88.8")
number("Session delta", d.formula("delta.js"), 681, 133, "-0.29", fmt="text", sample="+88.88",
       font=101, h=36, hz=10)
caption("bias", 573, 181)
caption("delta", 681, 181)

# Display bands in psi. iRacing does not publish the exact colour thresholds.
bands = stops((0, "#303338"), (0.01, "#AC1718"), (23.19, "#AC1718"),
              (23.2, "#B46208"), (24.99, "#B46208"), (25, "#007136"))
for i, (wheel, corner, reading, colour) in enumerate((
        ("LF", "FrontLeft", "24.5", "#B46208"), ("RF", "FrontRight", "25.1", "#007136"),
        ("LR", "RearLeft", "24.7", "#B46208"), ("RR", "RearRight", "25.3", "#007136"))):
    x, y = 573 + (i % 2) * 107, 222 + (i // 2) * 55
    pressure = d.formula("pressure.js", wheel=wheel, corner=corner)
    draw("rect", wheel + " pressure band", (x, y, 105, 54), Color=colour, ColorBind=pressure,
         ColorStops=bands)
    number(wheel + " pressure", pressure, x, y + 4, reading, fmt="0.0", sample="88.8", w=105)

# Rotary controls
switch = "prop:" + TEL
for i, (key, title, bind, reading, colour) in enumerate((
        ("tc", "TC slip", "tcLevel", "3", BLACK),
        ("red", "Throttle", switch + "dcThrottleShape", "4", BLACK),
        ("wiper", "Wiper", "ncalc:if(isnull([" + TEL + "dcToggleWindshieldWipers],false),1,0)", "0", WHITE),
        ("ac", "Air conditioning", "ncalc:0", "0", BLACK),
        ("pas", "Power steering", switch + "dcPowerSteering", "3", WHITE),
        ("green", "Wastegate", "ncalc:6", "6", WHITE),
        ("abs", "ABS", "absLevel", "3", WHITE),
        ("pro", "TC Pro", "tcLevel", "3", BLACK))):
    x = 6 + 98 * i
    face(title + " dial", "control-" + key, (x, 348, 92, 112))
    number(title, bind, x + 26, 372, reading, sample="18", font=101, h=36, w=40, colour=colour, hz=10)

# Lap result
draw("rect", "Lap result left", (4, 125, 214, 86), Color=purple, **result)
draw("rect", "Lap result right", (572, 125, 214, 86), Color=purple, **result)
draw("ellipse", "Lap result dial", (271, 63, 248, 232), Color=purple, **result)
gear("Result gear", 83, Background=purple, **result)
d.label("Lap result", "LAP TIME", 296, 211, 198, font=94, Background=purple, **result)
number("Last lap change", d.formula("lap-delta.js"), 10, 128, "-0.21", fmt="text", sample="-88.88",
       w=202, font=97, Background=purple, **result)
number("Lap result time", last, 577, 128, "01:46.80", fmt="time:mm\\:ss\\.ff", sample="88:88.88",
       w=204, font=97, Background=purple, **result)
for title, x in (("LAP DELTA", 5), ("LAP TIME", 573)):
    d.label(title, title, x, 176, 212, Background=purple, **result)

# Limiter only. Without a speed limit from SimHub, the instruments stay white.
guidance = stops((-0.51, WHITE), (-0.5, "#26C457"), (0.2, "#26C457"), (0.21, "#FF8517"))
paint = dict(Color=WHITE, ColorBind="pitSpeedDelta", ColorStops=guidance, **pit)
draw("rect", "PIT speed panel", (4, 125, 214, 86), **paint)
draw("ellipse", "PIT outer ring", (228, 25, 334, 308), Border=6, **paint)
draw("ellipse", "PIT centre", (271, 63, 248, 232), **paint)
d.label("PIT", "PIT", 119, 1, 96, color=WHITE, ColorBind="pitSpeedDelta", ColorStops=guidance, **pit)
number("PIT speed", "speed", 13, 128, "60", w=196, font=99, h=64, colour=BLACK, hz=30, **pit)
gear("PIT gear", 71, colour=BLACK, **pit)
for y, line in ((191, "PIT LIMIT"), (222, "ACTIVE")):
    d.label("PIT " + line, line, 304, y, 182, color=BLACK, **pit)

d.startup("ASTON MARTIN", "VANTAGE GT3 EVO", car="aston")
d.save()
