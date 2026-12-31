#!/usr/bin/env python3
"""Mercedes-AMG GT3 for iRacing on the FX Pro. The active area is 790 x 460.

Instrument faces are in faces/amg. The formulas in bindings/amg are embedded at build time.
The driver only needs the exported JSON file.
"""
from gt3 import Panel, when


d = Panel('amg', 'mercedes-amg-gt3-iracing',
          'iRacing - Mercedes-AMG GT3',
          'Tyre, brake and fluid views. Four clock options. Lap result and split hold, plus a '
          'red brake bias alert.',
          native=True, pages=['Lap time', 'Last lap', 'Predicted', 'Best lap'])
d.source_credit = 'iRacing version by Skuldgerry. Original LMU reference: Redadeg\'s SimHub dash "LMGT3 Mercedes AMG GT3", https://lmu-dashboards.com'
d.page_sets = [{'Name': 'Tyres', 'Pages': ['iRacing', 'Lap times', 'Brakes']},
               {'Name': 'Flags', 'Pages': ['Off', 'On']}]
draw = d.draw

shift_band = when(d.formula('shift-band-visible.ncalc'))
pit_background = when('pitLimiter')
over_limit_background = when(['pitLimiter', 'pitSpeeding'])
cold_coolant = when('ncalc:isnull([WaterTemperature],100)>0 and [WaterTemperature]<70')
t_water_caption = when('ncalc:not (isnull([WaterTemperature],100)>0 and [WaterTemperature]<70)', preview=True)
v_batt_caption = when('ncalc:isnull([GameRunning],false)', preview=True)
laptimediff_caption = when(['ncalc:isnull([GameRunning],false)',
       d.formula('laptimediff-caption-visible-2.js')], preview=True)
pressure_fl = when(['page2:0',
       'ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],2)<>1'], preview=True)
brake_fl = when('page2:2')
fuel_last_caption = when('page2:1')
lap_time_mask = when(['page2:1', 'page:0'])
last_lap_mask = when(['page2:1', 'page:1'])
predicted_mask = when(['page2:1', 'page:2'])
best_lap_mask = when(['page2:1', 'page:3'])
t_oil_caption = when(['page2:0',
       'ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],2)=1'])
auto_lap_time_mask = when(['page:0',
       'page2:0',
       'ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],2)=1'])
auto_last_lap_mask = when(['page:1',
       'page2:0',
       'ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],2)=1'])
auto_predicted_mask = when(['page:2',
       'page2:0',
       'ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],2)=1'])
auto_best_lap_mask = when(['page:3',
       'page2:0',
       'ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],2)=1'])
traction_active = when('tcActive')
bias_popup_background = when('ncalc:changed(2000, [BrakeBias])')
tc_popup_background = when('ncalc:changed(750, [TCLevel])')
abs_popup_background = when('ncalc:changed(750, [ABSLevel])')
high_beam = when(['ncalc:isnull([GameRunning],false)',
       'prop:DataCorePlugin.GameRawData.Telemetry.dcHeadlightFlash'])
wet_track = when(['ncalc:isnull([GameRunning],false)',
       'ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.TrackWetness],0)>=4'])
wiper_on = when(['ncalc:isnull([GameRunning],false)',
       d.formula('wiper-on-visible-2.ncalc')])
abs_off = when(['ncalc:isnull([GameRunning],false)',
       'ncalc:isnull([ABSLevel],1)=0'])
green_flag_left = when(['page3:1', 'ncalc:[Flag_Green]=1'])
blue_flag_left = when(['page3:1', 'ncalc:[Flag_Blue]=1'])
yellow_flag_left = when(['page3:1', 'ncalc:[Flag_Yellow]=1'])
laptimediff_positive = when(['ncalc:isnull([GameRunning],false)',
       d.formula('laptimediff-positive-visible-2.js')])
laptimediff_negative = when(['ncalc:isnull([GameRunning],false)',
       d.formula('laptimediff-negative-visible-2.js')])
last_lap_panel = when(d.formula('last-lap-panel-visible.js'))

# RPM bands
draw('bar', 'RPM band 1', (28, 41, 90, 23), Color='#207DEA', Fill='#000000', Bind='rpm', UpdateHz=30,
     Max=1000.0)
draw('bar', 'RPM band 2', (120, 41, 90, 23), Color='#207DEA', Fill='#000000', Bind='rpm', UpdateHz=30,
     Min=1000.0, Max=2000.0)
draw('bar', 'RPM band 3', (212, 41, 90, 23), Color='#207DEA', Fill='#000000', Bind='rpm', UpdateHz=30,
     Min=2000.0, Max=3000.0)
draw('bar', 'RPM band 4', (304, 41, 90, 23), Color='#207DEA', Fill='#000000', Bind='rpm', UpdateHz=30,
     Min=3000.0, Max=4000.0)
draw('bar', 'RPM band 5', (396, 41, 90, 23), Color='#207DEA', Fill='#000000', Bind='rpm', UpdateHz=30,
     Min=4000.0, Max=5000.0)
draw('bar', 'RPM band 6', (488, 41, 90, 23), Color='#207DEA', Fill='#000000', Bind='rpm', UpdateHz=30,
     Min=5000.0, Max=6000.0)
draw('bar', 'RPM band 7', (580, 41, 90, 23), Color='#207DEA', Fill='#000000', Bind='rpm', UpdateHz=30,
     Min=6000.0, Max=7000.0)
draw('bar', 'RPM band 8', (672, 41, 90, 23), Color='#207DEA', Fill='#000000', Bind='rpm', Min=7000.0,
     Max=8000.0)
draw('rect', 'Shift band', (11, 4, 768, 68), Color='#EC2027', **shift_band)
draw('label', 'Scale 0 label', (13, 6, 28, 32), Text='0', Font=94, Align='center')
draw('rect', 'Tick 0', (26, 41, 2, 23), Color='#E8EAEC')
draw('rect', 'Shift tick 0', (26, 41, 2, 23), **shift_band)
draw('label', 'Scale 1 label', (105, 6, 28, 32), Text='1', Font=94, Align='center')
draw('rect', 'Tick 1', (118, 41, 2, 23), Color='#E8EAEC')
draw('rect', 'Shift tick 1', (118, 41, 2, 23), **shift_band)
draw('label', 'Scale 2 label', (197, 6, 28, 32), Text='2', Font=94, Align='center')
draw('rect', 'Tick 2', (210, 41, 2, 23), Color='#E8EAEC')
draw('rect', 'Shift tick 2', (210, 41, 2, 23), **shift_band)
draw('label', 'Scale 3 label', (289, 6, 28, 32), Text='3', Font=94, Align='center')
draw('rect', 'Tick 3', (302, 41, 2, 23), Color='#E8EAEC')
draw('rect', 'Shift tick 3', (302, 41, 2, 23), **shift_band)
draw('label', 'Scale 4 label', (381, 6, 28, 32), Text='4', Font=94, Align='center')
draw('rect', 'Tick 4', (394, 41, 2, 23), Color='#E8EAEC')
draw('rect', 'Shift tick 4', (394, 41, 2, 23), **shift_band)
draw('label', 'Scale 5 label', (473, 6, 28, 32), Text='5', Font=94, Align='center')
draw('rect', 'Tick 5', (486, 41, 2, 23), Color='#E8EAEC')
draw('rect', 'Shift tick 5', (486, 41, 2, 23), **shift_band)
draw('label', 'Scale 6 label', (565, 6, 28, 32), Text='6', Font=94, Align='center')
draw('rect', 'Tick 6', (578, 41, 2, 23), Color='#E8EAEC')
draw('rect', 'Shift tick 6', (578, 41, 2, 23), **shift_band)
draw('label', 'Scale 7 label', (657, 6, 28, 32), Text='7', Font=94, Align='center')
draw('rect', 'Tick 7', (670, 41, 2, 23), Color='#E8EAEC')
draw('rect', 'Shift tick 7', (670, 41, 2, 23), **shift_band)
draw('label', 'Scale 8 label', (749, 6, 28, 32), Text='8', Font=94, Align='center')
draw('rect', 'Tick 8', (762, 41, 2, 23), Color='#E8EAEC')
draw('rect', 'Shift tick 8', (762, 41, 2, 23), **shift_band)

# Pit limiter and speed warning
draw('rect', 'Pit background', (11, 3, 768, 70), Color='#207DEA', **pit_background)
draw('box', 'Pit inset', (16, 8, 758, 60), Border=2, **pit_background)
draw('image', 'Pit warning', (63, 19, 426, 37), Image='pit-warning', MaxColors=3, Block=3, **pit_background)
draw('value', 'Pit speed', (531, 11, 106, 54), Font=106, Align='right', Background='#207DEA', Bind='speed',
     UpdateHz=20, Samples=['388'], PreviewText='60', **pit_background)
draw('image', 'Pit unit', (650, 22, 100, 31), Image='pit-unit', MaxColors=3, Block=3, **pit_background)
draw('rect', 'Over limit background', (11, 3, 768, 70), Color='#EC2027', **over_limit_background)
draw('box', 'Over limit inset', (16, 8, 758, 60), Border=2, **over_limit_background)
draw('image', 'Over limit warning', (76, 19, 399, 37), Image='over-limit-warning', MaxColors=3, Block=3,
     **over_limit_background)
draw('value', 'Over limit speed', (531, 11, 106, 54), Font=106, Align='right', Background='#EC2027',
     Bind='speed', UpdateHz=20, Samples=['388'], PreviewText='60', **over_limit_background)
draw('image', 'Over limit unit', (650, 22, 100, 31), Image='pit-unit', MaxColors=3, Block=3,
     **over_limit_background)

# Water, voltage, delta and speed
draw('rect', 'Cold coolant', (14, 84, 118, 94), Color='#207DEA', **cold_coolant)
draw('image', 'T Water caption', (26, 86, 93, 18), Image='t-water-caption', MaxColors=3, Block=2,
     **t_water_caption)
draw('rect', 'T Water upper L', (12, 95, 8, 2), Color='#E8EAEC')
draw('rect', 'T Water upper R', (126, 95, 8, 2), Color='#E8EAEC')
draw('rect', 'T Water left', (12, 97, 2, 81), Color='#E8EAEC')
draw('rect', 'T Water right', (132, 97, 2, 81), Color='#E8EAEC')
draw('rect', 'T Water base', (12, 178, 122, 2), Color='#E8EAEC')
draw('image', 'Cold coolant caption', (26, 86, 93, 18), Image='t-water-caption', MaxColors=3, Block=2,
     **cold_coolant)
draw('rect', 'Cold coolant upper', (12, 82, 122, 2), Color='#E8EAEC', **cold_coolant)
draw('rect', 'Cold coolant left', (12, 84, 2, 13), Color='#E8EAEC', **cold_coolant)
draw('rect', 'Cold coolant right', (132, 84, 2, 13), Color='#E8EAEC', **cold_coolant)
draw('value', 'Coolant', (16, 112, 114, 64), Font=89, Align='center', Bind='waterTemp', UpdateHz=2,
     Samples=['188'], PreviewText='84')
draw('image', 'V Batt caption', (168, 86, 74, 18), Image='v-batt-caption', MaxColors=3, Block=2,
     **v_batt_caption)
draw('rect', 'V Batt upper L', (144, 95, 18, 2), Color='#E8EAEC')
draw('rect', 'V Batt upper R', (248, 95, 18, 2), Color='#E8EAEC')
draw('rect', 'V Batt left', (144, 97, 2, 81), Color='#E8EAEC')
draw('rect', 'V Batt right', (264, 97, 2, 81), Color='#E8EAEC')
draw('rect', 'V Batt base', (144, 178, 122, 2), Color='#E8EAEC')
draw('value', 'Battery', (147, 112, 116, 64), Font=89, Align='center', Background='#000000',
     Bind='prop:DataCorePlugin.GameRawData.Telemetry.Voltage', Format='0.0', UpdateHz=5, Samples=['18.8'],
     PreviewText='14.2')
draw('image', 'LaptimeDiff caption', (317, 78, 138, 23), Image='laptimediff-caption', MaxColors=3, Block=2,
     **laptimediff_caption)
draw('rect', 'LaptimeDiff upper L', (276, 90, 35, 2), Color='#E8EAEC',
     ColorBind=d.formula('laptimediff-upper-l-colour.js'),
     ColorStops=[{'Value': -1.0, 'Color': '#4DE656'}, {'Value': 0.0, 'Color': '#E8EAEC'},
                 {'Value': 1.0, 'Color': '#FF3025'}])
draw('rect', 'LaptimeDiff upper R', (461, 90, 35, 2), Color='#E8EAEC',
     ColorBind=d.formula('laptimediff-upper-l-colour.js'),
     ColorStops=[{'Value': -1.0, 'Color': '#4DE656'}, {'Value': 0.0, 'Color': '#E8EAEC'},
                 {'Value': 1.0, 'Color': '#FF3025'}])
draw('rect', 'LaptimeDiff left', (276, 92, 2, 86), Color='#E8EAEC',
     ColorBind=d.formula('laptimediff-upper-l-colour.js'),
     ColorStops=[{'Value': -1.0, 'Color': '#4DE656'}, {'Value': 0.0, 'Color': '#E8EAEC'},
                 {'Value': 1.0, 'Color': '#FF3025'}])
draw('rect', 'LaptimeDiff right', (494, 92, 2, 86), Color='#E8EAEC',
     ColorBind=d.formula('laptimediff-upper-l-colour.js'),
     ColorStops=[{'Value': -1.0, 'Color': '#4DE656'}, {'Value': 0.0, 'Color': '#E8EAEC'},
                 {'Value': 1.0, 'Color': '#FF3025'}])
draw('rect', 'LaptimeDiff base', (276, 178, 220, 2), Color='#E8EAEC',
     ColorBind=d.formula('laptimediff-upper-l-colour.js'),
     ColorStops=[{'Value': -1.0, 'Color': '#4DE656'}, {'Value': 0.0, 'Color': '#E8EAEC'},
                 {'Value': 1.0, 'Color': '#FF3025'}])
draw('value', 'Laptime delta', (280, 110, 212, 64), ColorBind=d.formula('laptimediff-upper-l-colour.js'),
     ColorStops=[{'Value': -1.0, 'Color': '#4DE656'}, {'Value': 0.0, 'Color': '#FFFFFF'},
                 {'Value': 1.0, 'Color': '#FF3025'}], Font=114, Align='center', Background='#000000',
     Bind=d.formula('laptime-delta.js'), Format='text', UpdateHz=10, Empty='', Samples=['+88.88'],
     PreviewText='-0.18')
draw('image', 'Speed caption', (604, 83, 75, 23), Image='speed-caption', MaxColors=3, Block=2,
     **v_batt_caption)
draw('rect', 'Speed upper L', (506, 95, 92, 2), Color='#E8EAEC')
draw('rect', 'Speed upper R', (686, 95, 92, 2), Color='#E8EAEC')
draw('rect', 'Speed left', (506, 97, 2, 81), Color='#E8EAEC')
draw('rect', 'Speed right', (776, 97, 2, 81), Color='#E8EAEC')
draw('rect', 'Speed base', (506, 178, 272, 2), Color='#E8EAEC')
draw('value', 'Road speed', (588, 110, 108, 66), Font=106, Align='center', Background='#000000',
     Bind='speed', UpdateHz=30, Empty='0', Samples=['388'], PreviewText='186')

# Pressure and brake views
draw('value', 'Pressure FL', (14, 186, 120, 48), Font=33, Align='center', Background='#000000',
     Bind=d.formula('pressure-corner.ncalc', corner='FrontLeft'), Format='text', UpdateHz=2,
     Samples=['38.8', '1.88', '188'], PreviewText='23.5', **pressure_fl)
draw('value', 'Pressure tyre FL', (14, 234, 120, 48), Font=33, Align='center', Background='#000000',
     Bind='ncalc:[TyreTemperatureFrontLeft]', UpdateHz=2, Samples=['188'], PreviewText='89', **pressure_fl)
draw('value', 'Pressure FR', (146, 186, 120, 48), Font=33, Align='center', Background='#000000',
     Bind=d.formula('pressure-corner.ncalc', corner='FrontRight'), Format='text', UpdateHz=2,
     Samples=['38.8', '1.88', '188'], PreviewText='23.5', **pressure_fl)
draw('value', 'Pressure tyre FR', (146, 234, 120, 48), Font=33, Align='center', Background='#000000',
     Bind='ncalc:[TyreTemperatureFrontRight]', UpdateHz=2, Samples=['188'], PreviewText='89', **pressure_fl)
draw('value', 'Pressure RL', (14, 330, 120, 48), Font=33, Align='center', Background='#000000',
     Bind=d.formula('pressure-corner.ncalc', corner='RearLeft'), Format='text', UpdateHz=2,
     Samples=['38.8', '1.88', '188'], PreviewText='23.5', **pressure_fl)
draw('value', 'Pressure tyre RL', (14, 282, 120, 48), Font=33, Align='center', Background='#000000',
     Bind='ncalc:[TyreTemperatureRearLeft]', UpdateHz=2, Samples=['188'], PreviewText='89', **pressure_fl)
draw('value', 'Pressure RR', (146, 330, 120, 48), Font=33, Align='center', Background='#000000',
     Bind=d.formula('pressure-corner.ncalc', corner='RearRight'), Format='text', UpdateHz=2,
     Samples=['38.8', '1.88', '188'], PreviewText='23.5', **pressure_fl)
draw('value', 'Pressure tyre RR', (146, 282, 120, 48), Font=33, Align='center', Background='#000000',
     Bind='ncalc:[TyreTemperatureRearRight]', UpdateHz=2, Samples=['188'], PreviewText='89', **pressure_fl)
draw('value', 'Brake FL', (14, 186, 120, 48), Font=33, Align='center', Background='#000000',
     Bind="ncalc:if(isnull([BrakeTemperatureFrontLeft],0)>0,[BrakeTemperatureFrontLeft],'-')", UpdateHz=2,
     Samples=['888'], PreviewText='425', **brake_fl)
draw('value', 'Brake tyre FL', (14, 234, 120, 48), Font=33, Align='center', Background='#000000',
     Bind='ncalc:[TyreTemperatureFrontLeft]', UpdateHz=2, Samples=['188'], PreviewText='89', **brake_fl)
draw('value', 'Brake FR', (146, 186, 120, 48), Font=33, Align='center', Background='#000000',
     Bind="ncalc:if(isnull([BrakeTemperatureFrontRight],0)>0,[BrakeTemperatureFrontRight],'-')", UpdateHz=2,
     Samples=['888'], PreviewText='425', **brake_fl)
draw('value', 'Brake tyre FR', (146, 234, 120, 48), Font=33, Align='center', Background='#000000',
     Bind='ncalc:[TyreTemperatureFrontRight]', UpdateHz=2, Samples=['188'], PreviewText='89', **brake_fl)
draw('value', 'Brake RL', (14, 330, 120, 48), Font=33, Align='center', Background='#000000',
     Bind="ncalc:if(isnull([BrakeTemperatureRearLeft],0)>0,[BrakeTemperatureRearLeft],'-')", UpdateHz=2,
     Samples=['888'], PreviewText='425', **brake_fl)
draw('value', 'Brake tyre RL', (14, 282, 120, 48), Font=33, Align='center', Background='#000000',
     Bind='ncalc:[TyreTemperatureRearLeft]', UpdateHz=2, Samples=['188'], PreviewText='89', **brake_fl)
draw('value', 'Brake RR', (146, 330, 120, 48), Font=33, Align='center', Background='#000000',
     Bind="ncalc:if(isnull([BrakeTemperatureRearRight],0)>0,[BrakeTemperatureRearRight],'-')", UpdateHz=2,
     Samples=['888'], PreviewText='425', **brake_fl)
draw('value', 'Brake tyre RR', (146, 282, 120, 48), Font=33, Align='center', Background='#000000',
     Bind='ncalc:[TyreTemperatureRearRight]', UpdateHz=2, Samples=['188'], PreviewText='89', **brake_fl)

# Fuel and timer view
draw('image', 'Fuel Last caption', (84, 192, 110, 18), Image='fuel-last-caption', MaxColors=3, Block=2,
     **fuel_last_caption)
draw('rect', 'Fuel Last upper L', (12, 201, 66, 2), Color='#E8EAEC', **fuel_last_caption)
draw('rect', 'Fuel Last upper R', (200, 201, 66, 2), Color='#E8EAEC', **fuel_last_caption)
draw('rect', 'Fuel Last left', (12, 203, 2, 73), Color='#E8EAEC', **fuel_last_caption)
draw('rect', 'Fuel Last right', (264, 203, 2, 73), Color='#E8EAEC', **fuel_last_caption)
draw('rect', 'Fuel Last base', (12, 276, 254, 2), Color='#E8EAEC', **fuel_last_caption)
draw('value', 'Last lap fuel', (16, 216, 246, 56), Font=105, Align='center', Background='#000000',
     Bind='fuelLastLap', Format='0.00', UpdateHz=5, Samples=['88.88'], PreviewText='2.94',
     **fuel_last_caption)
draw('box', 'Timer frame', (12, 297, 254, 80), Color='#E8EAEC', Border=2, **fuel_last_caption)
draw('rect', 'Lap Time mask', (53, 294, 172, 8), Color='#000000', **lap_time_mask)
draw('label', 'Lap Time label', (50, 279, 178, 32), Text='Lap Time', Font=94, Align='center',
     **lap_time_mask)
draw('value', 'Lap Time time', (16, 317, 246, 50), Font=110, Align='center', Background='#000000',
     Bind='currentLapTime', Format='laptime', UpdateHz=10, Samples=['88:88.888'], PreviewText='1:44.328',
     **lap_time_mask)
draw('rect', 'Last Lap mask', (53, 294, 172, 8), Color='#000000', **last_lap_mask)
draw('label', 'Last Lap label', (50, 279, 178, 32), Text='Last Lap', Font=94, Align='center',
     **last_lap_mask)
draw('value', 'Last Lap time', (16, 317, 246, 50), Font=110, Align='center', Background='#000000',
     Bind='lastLapTime', Format='laptime', UpdateHz=10, Samples=['88:88.888'], PreviewText='1:44.328',
     **last_lap_mask)
draw('rect', 'Predicted mask', (53, 294, 172, 8), Color='#000000', **predicted_mask)
draw('label', 'Predicted label', (50, 279, 178, 32), Text='Predicted', Font=94, Align='center',
     **predicted_mask)
draw('value', 'Predicted time', (16, 317, 246, 50), Font=110, Align='center', Background='#000000',
     Bind='predictedLap', Format='laptime', UpdateHz=10, Samples=['88:88.888'], PreviewText='1:44.328',
     **predicted_mask)
draw('rect', 'Best Lap mask', (53, 294, 172, 8), Color='#000000', **best_lap_mask)
draw('label', 'Best Lap label', (50, 279, 178, 32), Text='Best Lap', Font=94, Align='center',
     **best_lap_mask)
draw('value', 'Best Lap time', (16, 317, 246, 50), Font=110, Align='center', Background='#000000',
     Bind='bestLapTime', Format='laptime', UpdateHz=10, Samples=['88:88.888'], PreviewText='1:44.328',
     **best_lap_mask)

# Automatic fluid and timer view
draw('image', 'T Oil caption', (45, 192, 55, 18), Image='t-oil-caption', MaxColors=3, Block=2,
     **t_oil_caption)
draw('rect', 'T Oil upper L', (12, 201, 27, 2), Color='#E8EAEC', **t_oil_caption)
draw('rect', 'T Oil upper R', (107, 201, 27, 2), Color='#E8EAEC', **t_oil_caption)
draw('rect', 'T Oil left', (12, 203, 2, 73), Color='#E8EAEC', **t_oil_caption)
draw('rect', 'T Oil right', (132, 203, 2, 73), Color='#E8EAEC', **t_oil_caption)
draw('rect', 'T Oil base', (12, 276, 122, 2), Color='#E8EAEC', **t_oil_caption)
draw('value', 'T Oil value', (16, 211, 114, 64), Font=89, Align='center', Bind='oilTemp', UpdateHz=2,
     Samples=['188'], PreviewText='84', **t_oil_caption)
draw('image', 'T Gear caption', (165, 192, 80, 18), Image='t-gear-caption', MaxColors=3, Block=2,
     **t_oil_caption)
draw('rect', 'T Gear upper L', (144, 201, 15, 2), Color='#E8EAEC', **t_oil_caption)
draw('rect', 'T Gear upper R', (251, 201, 15, 2), Color='#E8EAEC', **t_oil_caption)
draw('rect', 'T Gear left', (144, 203, 2, 73), Color='#E8EAEC', **t_oil_caption)
draw('rect', 'T Gear right', (264, 203, 2, 73), Color='#E8EAEC', **t_oil_caption)
draw('rect', 'T Gear base', (144, 276, 122, 2), Color='#E8EAEC', **t_oil_caption)
draw('value', 'T Gear value', (148, 211, 114, 64), Font=89, Align='center',
     Bind=d.formula('t-gear-value.ncalc'), UpdateHz=2, Samples=['188'], PreviewText='-', **t_oil_caption)
draw('box', 'Auto Timer frame', (12, 297, 254, 80), Color='#E8EAEC', Border=2, **t_oil_caption)
draw('rect', 'Auto Lap Time mask', (53, 294, 172, 8), Color='#000000', **auto_lap_time_mask)
draw('label', 'Auto Lap Time label', (50, 279, 178, 32), Text='Lap Time', Font=94, Align='center',
     **auto_lap_time_mask)
draw('value', 'Auto Lap Time time', (16, 317, 246, 50), Font=110, Align='center', Background='#000000',
     Bind='currentLapTime', Format='laptime', UpdateHz=10, Samples=['88:88.888'], PreviewText='1:44.328',
     **auto_lap_time_mask)
draw('rect', 'Auto Last Lap mask', (53, 294, 172, 8), Color='#000000', **auto_last_lap_mask)
draw('label', 'Auto Last Lap label', (50, 279, 178, 32), Text='Last Lap', Font=94, Align='center',
     **auto_last_lap_mask)
draw('value', 'Auto Last Lap time', (16, 317, 246, 50), Font=110, Align='center', Background='#000000',
     Bind='lastLapTime', Format='laptime', UpdateHz=10, Samples=['88:88.888'], PreviewText='1:44.328',
     **auto_last_lap_mask)
draw('rect', 'Auto Predicted mask', (53, 294, 172, 8), Color='#000000', **auto_predicted_mask)
draw('label', 'Auto Predicted label', (50, 279, 178, 32), Text='Predicted', Font=94, Align='center',
     **auto_predicted_mask)
draw('value', 'Auto Predicted time', (16, 317, 246, 50), Font=110, Align='center', Background='#000000',
     Bind='predictedLap', Format='laptime', UpdateHz=10, Samples=['88:88.888'], PreviewText='1:44.328',
     **auto_predicted_mask)
draw('rect', 'Auto Best Lap mask', (53, 294, 172, 8), Color='#000000', **auto_best_lap_mask)
draw('label', 'Auto Best Lap label', (50, 279, 178, 32), Text='Best Lap', Font=94, Align='center',
     **auto_best_lap_mask)
draw('value', 'Auto Best Lap time', (16, 317, 246, 50), Font=110, Align='center', Background='#000000',
     Bind='bestLapTime', Format='laptime', UpdateHz=10, Samples=['88:88.888'], PreviewText='1:44.328',
     **auto_best_lap_mask)

# Gear and driver controls
draw('image', 'Gear caption', (357, 184, 58, 18), Image='gear-caption', MaxColors=3, Block=2,
     **v_batt_caption)
draw('rect', 'Gear upper L', (301, 193, 50, 2), Color='#E8EAEC')
draw('rect', 'Gear upper R', (422, 193, 50, 2), Color='#E8EAEC')
draw('rect', 'Gear left', (301, 195, 2, 180), Color='#E8EAEC')
draw('rect', 'Gear right', (470, 195, 2, 180), Color='#E8EAEC')
draw('rect', 'Gear base', (301, 375, 171, 2), Color='#E8EAEC')
draw('value', 'Gear', (332, 207, 109, 168), Font=66, Align='center', Background='#000000', Bind='gearText',
     Format='text', Empty='N', Samples=['N', 'R', '8'], PreviewText='4')
draw('image', 'ABS caption', (520, 186, 55, 19), Image='abs-caption', MaxColors=3, Block=2, **v_batt_caption)
draw('rect', 'ABS upper L', (506, 196, 8, 2), Color='#EBF233')
draw('rect', 'ABS upper R', (582, 196, 8, 2), Color='#EBF233')
draw('rect', 'ABS left', (506, 198, 2, 75), Color='#EBF233')
draw('rect', 'ABS right', (588, 198, 2, 75), Color='#EBF233')
draw('rect', 'ABS base', (506, 273, 84, 2), Color='#EBF233')
draw('value', 'ABS level', (510, 213, 76, 56), Font=88, Align='center', Background='#000000',
     Bind='absLevel', Samples=['18'], PreviewText='7')
draw('rect', 'Traction active', (602, 211, 80, 62), Color='#0EE0DF', **traction_active)
draw('image', 'TC caption', (624, 186, 35, 19), Image='tc-caption', MaxColors=3, Block=2, **v_batt_caption)
draw('rect', 'TC upper L', (600, 196, 18, 2), Color='#0EE0DF')
draw('rect', 'TC upper R', (666, 196, 18, 2), Color='#0EE0DF')
draw('rect', 'TC left', (600, 198, 2, 75), Color='#0EE0DF')
draw('rect', 'TC right', (682, 198, 2, 75), Color='#0EE0DF')
draw('rect', 'TC base', (600, 273, 84, 2), Color='#0EE0DF')
draw('value', 'TC level', (604, 213, 76, 56), ColorBind='tcActive',
     ColorStops=[{'Value': 0.0, 'Color': '#FFFFFF'}, {'Value': 1.0, 'Color': '#000000'}], Font=88,
     Align='center', Bind='tcLevel', Samples=['18'], PreviewText='8')
draw('image', 'MAP caption', (707, 186, 58, 19), Image='map-caption', MaxColors=3, Block=2, **v_batt_caption)
draw('rect', 'MAP upper L', (694, 196, 7, 2), Color='#FF950A')
draw('rect', 'MAP upper R', (771, 196, 7, 2), Color='#FF950A')
draw('rect', 'MAP left', (694, 198, 2, 75), Color='#FF950A')
draw('rect', 'MAP right', (776, 198, 2, 75), Color='#FF950A')
draw('rect', 'MAP base', (694, 273, 84, 2), Color='#FF950A')
draw('value', 'MAP level', (698, 213, 76, 56), Font=88, Align='center', Background='#000000',
     Bind='ncalc:if(isnull([EngineMap],-1)>=0,[EngineMap],3)', Samples=['18'], PreviewText='3')
draw('image', 'Fuel caption', (616, 285, 51, 18), Image='fuel-caption', MaxColors=3, Block=2,
     **v_batt_caption)
draw('rect', 'Fuel upper L', (506, 294, 104, 2), Color='#E8EAEC')
draw('rect', 'Fuel upper R', (674, 294, 104, 2), Color='#E8EAEC')
draw('rect', 'Fuel left', (506, 296, 2, 79), Color='#E8EAEC')
draw('rect', 'Fuel right', (776, 296, 2, 79), Color='#E8EAEC')
draw('rect', 'Fuel base', (506, 375, 272, 2), Color='#E8EAEC')
draw('value', 'Fuel', (515, 309, 254, 64), Font=89, Align='center', Background='#000000', Bind='fuel',
     Format='0.0', UpdateHz=5, Samples=['188.8'], PreviewText='102.6')

# Bias, TC and ABS changes
draw('rect', 'BIAS popup background', (504, 181, 276, 198), Color='#000000', **bias_popup_background)
draw('rect', 'BIAS popup panel', (506, 182, 272, 195), Color='#CF141B', **bias_popup_background)
draw('box', 'BIAS popup rule', (510, 191, 264, 182), Border=2, **bias_popup_background)
draw('rect', 'BIAS popup cap', (599, 188, 86, 8), Color='#CF141B', **bias_popup_background)
draw('image', 'BIAS popup title', (617, 185, 50, 15), Image='bias-popup-title', MaxColors=3, Block=3,
     **bias_popup_background)
draw('value', 'BIAS popup value', (517, 239, 250, 96), Font=112, Align='center', Background='#CF141B',
     Bind='prop:DataCorePlugin.GameRawData.Telemetry.dcBrakeBias', Format='0.00', Empty='',
     Samples=['58.75'], PreviewText='58.75', **bias_popup_background)
draw('rect', 'TC popup background', (504, 181, 276, 198), Color='#000000', **tc_popup_background)
draw('rect', 'TC popup panel', (506, 182, 272, 195), Color='#0EE0DF', **tc_popup_background)
draw('box', 'TC popup rule', (510, 191, 264, 182), Color='#0A0B0B', Border=2, **tc_popup_background)
draw('rect', 'TC popup cap', (599, 188, 86, 8), Color='#0EE0DF', **tc_popup_background)
draw('image', 'TC popup title', (628, 185, 28, 15), Image='tc-popup-title', MaxColors=3, Block=3,
     **tc_popup_background)
draw('rect', 'TC popup R box', (506, 182, 22, 25), Color='#0A0B0B', **tc_popup_background)
draw('image', 'TC popup R', (508, 186, 17, 17), Image='tc-popup-r', MaxColors=3, Block=2,
     **tc_popup_background)
draw('value', 'TC popup value', (517, 203, 250, 168), Color='#0A0B0B', Font=103, Align='center',
     Background='#0EE0DF', Bind='tcLevel', Empty='', Samples=['18'], PreviewText='18', **tc_popup_background)
draw('rect', 'ABS popup background', (504, 181, 276, 198), Color='#000000', **abs_popup_background)
draw('rect', 'ABS popup panel', (506, 182, 272, 195), Color='#EBF233', **abs_popup_background)
draw('box', 'ABS popup rule', (510, 191, 264, 182), Color='#0A0B0B', Border=2, **abs_popup_background)
draw('rect', 'ABS popup cap', (599, 188, 86, 8), Color='#EBF233', **abs_popup_background)
draw('image', 'ABS popup title', (620, 185, 44, 15), Image='abs-popup-title', MaxColors=3, Block=3,
     **abs_popup_background)
draw('rect', 'ABS popup R box', (506, 182, 22, 25), Color='#0A0B0B', **abs_popup_background)
draw('image', 'ABS popup R', (508, 186, 17, 17), Image='abs-popup-r', MaxColors=3, Block=2,
     **abs_popup_background)
draw('value', 'ABS popup value', (517, 203, 250, 168), Color='#0A0B0B', Font=103, Align='center',
     Background='#EBF233', Bind='absLevel', Empty='', Samples=['18'], PreviewText='18',
     **abs_popup_background)

# Status lamps and flags
draw('box', 'Status strip', (15, 388, 760, 62), Color='#E8EAEC', Border=2)
draw('label', 'Display type', (34, 401, 178, 38), Text='DDU S2', Font=94, Align='center', Color='#C6CED7',
     **v_batt_caption)
draw('image', 'Beam idle', (374, 399, 47, 41), Image='beam-idle', MaxColors=4, Block=2, **v_batt_caption)
draw('label', 'Car model', (590, 401, 158, 38), Text='AMG GT3', Font=94, Align='center', Color='#C6CED7',
     **v_batt_caption)
draw('image', 'Rain idle', (302, 402, 36, 36), Image='rain-idle', MaxColors=4, Block=2, **v_batt_caption)
draw('image', 'Rain light idle', (454, 401, 48, 37), Image='rain-light-idle', MaxColors=4, Block=2,
     **v_batt_caption)
draw('image', 'Wiper idle', (229, 406, 40, 26), Image='wiper-idle', MaxColors=4, Block=2, **v_batt_caption)
draw('image', 'ABS idle', (532, 401, 40, 36), Image='abs-idle', MaxColors=4, Block=2, **v_batt_caption)
draw('image', 'High beam', (374, 398, 47, 41), Image='high-beam', MaxColors=4, Block=2, **high_beam)
draw('image', 'Wet track', (302, 402, 36, 36), Image='wet-track', MaxColors=4, Block=2, **wet_track)
draw('image', 'Rain light', (454, 401, 48, 37), Image='rain-light', MaxColors=4, Block=2, **wet_track)
draw('image', 'Wiper on', (229, 406, 40, 26), Image='wiper-on', MaxColors=4, Block=2, **wiper_on)
draw('image', 'ABS off', (532, 401, 40, 36), Image='abs-off', MaxColors=4, Block=2, **abs_off)
draw('rect', 'Green flag left', (0, 0, 8, 460), Color='#00CC57', **green_flag_left)
draw('rect', 'Green flag right', (782, 0, 8, 460), Color='#00CC57', **green_flag_left)
draw('rect', 'Blue flag left', (0, 0, 8, 460), Color='#1973FF', **blue_flag_left)
draw('rect', 'Blue flag right', (782, 0, 8, 460), Color='#1973FF', **blue_flag_left)
draw('rect', 'Yellow flag left', (0, 0, 8, 460), Color='#FFDE10', **yellow_flag_left)
draw('rect', 'Yellow flag right', (782, 0, 8, 460), Color='#FFDE10', **yellow_flag_left)

# Split sign and last lap
draw('image', 'LaptimeDiff positive', (317, 78, 138, 23), Image='laptimediff-positive', MaxColors=3, Block=2,
     **laptimediff_positive)
draw('image', 'LaptimeDiff negative', (317, 78, 138, 23), Image='laptimediff-negative', MaxColors=3, Block=2,
     **laptimediff_negative)
draw('rect', 'Last lap panel', (278, 78, 216, 100), Color='#000000', **last_lap_panel)
draw('rect', 'Last lap upper rule', (276, 90, 220, 2), Color='#E8EAEC', **last_lap_panel)
draw('rect', 'Result LaptimeDiff left', (276, 92, 2, 86), Color='#E8EAEC', **last_lap_panel)
draw('rect', 'Result LaptimeDiff right', (494, 92, 2, 86), Color='#E8EAEC', **last_lap_panel)
draw('rect', 'Result LaptimeDiff base', (276, 178, 220, 2), Color='#E8EAEC', **last_lap_panel)
draw('value', 'Official last lap', (280, 111, 212, 48), Font=33, Align='center', Background='#000000',
     Bind='ncalc:round(isnull([DataCorePlugin.GameRawData.Telemetry.LapLastLapTime],0)*100,0)/100.0',
     Format='time:mm\\:ss\\:ff', UpdateHz=10, Empty='', Samples=['88:88:88', '07:53:39'],
     PreviewText='07:53:39', **last_lap_panel)

# Standby and ignition masks have priority over alerts.
d.power('MERCEDES-AMG', 'GT3 EVO')
d.save()
