#!/usr/bin/env python3
"""BMW M4 GT3. All coordinates are on the 790 x 460 active canvas.

Edit the instruments here, the formula bodies in bindings/m4 and the authored faces
in faces/m4. The generator embeds both in one portable dashboard.
"""
from gt3 import Panel, when


d = Panel('m4', 'bmw-m4-gt3-iracing', 'iRacing - BMW M4 GT3',
          'BMW M4 GT3. DDU 10. km/h, litres, Celsius, bar. Live pressure availability depends on the '
          'sim. TGEAR shows a dash without a gearbox temperature. ALS, MAP, AC and FAN follow the '
          'reference.',
          native=True)

draw = d.draw

live_pressure = when(d.formula('live-pressure.ncalc'), preview=True)
cold_pressure = when(d.formula('cold-pressure.ncalc'))
running = when('ncalc:isnull([EngineIgnitionOn],1)>0', preview=True)
beam = when(d.formula('beam.js'))
pit = when('pitLimiter')
lap_result = when(d.formula('lap-result.js'))

# Live pressure or cold setup, in bar
draw('box', 'Tyres rim', (6, 2, 242, 196), Color='#9A999C', Fill='#000000', Border=2)
draw('image', 'Tyres caption', (9, 5, 236, 30), Image='tyres-caption', MaxColors=4, Block=2, **live_pressure)
draw('image', 'Cold pressure caption', (9, 5, 236, 30), Image='cold-pressure-caption', MaxColors=4, Block=2,
     **cold_pressure)
draw('rect', 'Tyres separator', (8, 35, 238, 2), Color='#9A999C')
draw('value', 'Pressure FL', (14, 52, 108, 52), Color='#5DCD28', Font=110, Align='center',
     Background='#000000', Bind=d.formula('pressure.js', corner='FrontLeft', wheel='LF'), Format='0.00',
     UpdateHz=3, Samples=['8.88'], PreviewText='1.59')
draw('value', 'Pressure FR', (129, 52, 108, 52), Color='#5DCD28', Font=110, Align='center',
     Background='#000000', Bind=d.formula('pressure.js', corner='FrontRight', wheel='RF'), Format='0.00',
     UpdateHz=3, Samples=['8.88'], PreviewText='1.59')
draw('value', 'Pressure RL', (14, 127, 108, 52), Color='#5DCD28', Font=110, Align='center',
     Background='#000000', Bind=d.formula('pressure.js', corner='RearLeft', wheel='LR'), Format='0.00',
     UpdateHz=3, Samples=['8.88'], PreviewText='1.59')
draw('value', 'Pressure RR', (129, 127, 108, 52), Color='#5DCD28', Font=110, Align='center',
     Background='#000000', Bind=d.formula('pressure.js', corner='RearRight', wheel='RR'), Format='0.00',
     UpdateHz=3, Samples=['8.88'], PreviewText='1.59')

# Last lap and remaining fuel in litres
draw('box', 'Lap fuel rim', (4, 205, 174, 79), Color='#9A999C', Fill='#000000', Border=2)
draw('image', 'Lap fuel caption', (7, 208, 168, 23), Image='lap-fuel-caption', MaxColors=4, Block=2,
     **running)
draw('value', 'Lap fuel', (8, 231, 166, 51), Color='#F1F1F2', Font=110, Align='center', Background='#000000',
     Bind=d.formula('lap-fuel.js'), Format='0.00', UpdateHz=30, Empty='0.00', Samples=['18.88'],
     PreviewText='0.00')
draw('box', 'Fuel left rim', (4, 289, 174, 79), Color='#9A999C', Fill='#000000', Border=2)
draw('image', 'Fuel left caption', (7, 292, 168, 23), Image='fuel-left-caption', MaxColors=4, Block=2,
     **running)
draw('value', 'Fuel left', (8, 315, 166, 51), Color='#F1F1F2', Font=110, Align='center',
     Background='#000000', Bind='prop:DataCorePlugin.GameRawData.Telemetry.FuelLevel', Format='0.00',
     UpdateHz=4, Samples=['188.88'], PreviewText='98.00')

# Temperatures
draw('box', 'Engine rim', (4, 375, 76, 80), Color='#9A999C', Fill='#000000', Border=2)
draw('image', 'Engine caption', (7, 378, 70, 22), Image='engine-caption', MaxColors=4, Block=2, **running)
draw('value', 'Engine', (7, 402, 70, 49), Color='#F1F1F2', Font=44, Align='center', Background='#000000',
     Bind='waterTemp', UpdateHz=2, Samples=['188'], PreviewText='78')
draw('box', 'Oil rim', (84, 375, 76, 80), Color='#9A999C', Fill='#000000', Border=2)
draw('image', 'Oil caption', (87, 378, 70, 22), Image='oil-caption', MaxColors=4, Block=2, **running)
draw('value', 'Oil', (87, 402, 70, 49), Color='#F1F1F2', Font=44, Align='center', Background='#000000',
     Bind='oilTemp', UpdateHz=2, Samples=['188'], PreviewText='85')
draw('box', 'Transmission rim', (164, 375, 76, 80), Color='#9A999C', Fill='#000000', Border=2)
draw('image', 'Transmission caption', (167, 378, 70, 22), Image='transmission-caption', MaxColors=4, Block=2,
     **running)
draw('value', 'Transmission', (167, 402, 70, 49), Color='#F1F1F2', Font=44, Align='center',
     Background='#000000', Bind='prop:DataCorePlugin.GameRawData.Telemetry.GearboxOilTemp', UpdateHz=2,
     Samples=['188'], PreviewText='-')

# Gear, speed and switches
draw('image', 'Gear caption', (315, 4, 154, 28), Image='gear-caption', MaxColors=4, Block=2, **running)
draw('value', 'Gear', (312, 34, 155, 128), Color='#5DCD28', Font=11, Align='center', Background='#000000',
     Bind='gearText', Format='text', Empty='N', Samples=['N', 'R', '6'], PreviewText='4')
draw('value', 'Speed', (252, 162, 286, 128), Color='#F1F1F2', Font=95, Align='center', Background='#000000',
     Bind='speed', UpdateHz=30, Samples=['388'], PreviewText='257')
draw('image', 'AC', (214, 328, 76, 37), Image='ac', MaxColors=4, Block=2, **running)
draw('image', 'BEAM', (214, 289, 76, 37), Image='beam', MaxColors=4, Block=2, **beam)
draw('image', 'Fan', (294, 328, 94, 37), Image='fan', MaxColors=4, Block=2, **running)
draw('box', 'ALS rim', (468, 2, 77, 84), Color='#9A999C', Fill='#DEDEDF', Border=2)
draw('image', 'ALS header', (470, 4, 73, 26), Image='als-header', MaxColors=4, Block=2, **running)
draw('image', 'ALS setting', (470, 31, 73, 51), Image='als-setting', MaxColors=4, Block=2, **running)

# Map, traction control and ABS
draw('box', 'MAP rim', (547, 2, 77, 84), Color='#9A999C', Fill='#D32227', Border=2)
draw('image', 'MAP caption', (550, 5, 71, 24), Image='map-caption', MaxColors=4, Block=2, **running)
draw('image', 'MAP setting', (551, 31, 69, 51), Image='map-setting', MaxColors=4, Block=2, **running)
draw('box', 'TC rim', (626, 2, 77, 84), Color='#9A999C', Fill='#253CCF', Border=2)
draw('image', 'TC caption', (629, 5, 71, 24), Image='tc-caption', MaxColors=4, Block=2, **running)
draw('value', 'TC', (630, 30, 69, 52), Color='#F1F1F2', Font=110, Align='center', Background='#253CCF',
     Bind='tcLevel', Samples=['18'], PreviewText='4')
draw('box', 'ABS rim', (705, 2, 77, 84), Color='#9A999C', Fill='#3B9E41', Border=2)
draw('image', 'ABS caption', (708, 5, 71, 24), Image='abs-caption', MaxColors=4, Block=2, **running)
draw('value', 'ABS', (709, 30, 69, 52), Color='#F1F1F2', Font=110, Align='center', Background='#3B9E41',
     Bind='absLevel', Samples=['18'], PreviewText='3')

# Delta sign, gain or loss and timing
draw('box', 'Gain rim', (564, 93, 220, 85), Color='#9A999C', Fill='#000000', Border=2)
draw('image', 'Gain caption', (567, 96, 214, 25), Image='gain-caption', MaxColors=4, Block=2, **running)
draw('value', 'Delta sign', (570, 122, 41, 52), Color='#F1F1F2', Font=110, Align='center',
     Background='#000000', Bind=d.formula('delta-sign.ncalc'), Format='text', UpdateHz=10, Empty='',
     Samples=['-', '+'], PreviewText='-')
draw('value', 'Gain loss', (615, 122, 158, 52), Color='#F1F1F2', Font=110, Align='right',
     Background='#000000', Bind=d.formula('gain-loss.ncalc'), Format='time:ss\\:ff', UpdateHz=10,
     Empty='00:00', Samples=['40:00'], PreviewText='00:32')
draw('box', 'Last lap rim', (565, 183, 219, 88), Color='#9A999C', Fill='#000000', Border=2)
draw('image', 'Last lap caption', (568, 186, 213, 25), Image='last-lap-caption', MaxColors=4, Block=2,
     **running)
draw('value', 'Last lap', (571, 213, 207, 54), Color='#F1F1F2', Font=110, Align='center',
     Background='#000000',
     Bind='ncalc:round(isnull([DataCorePlugin.GameRawData.Telemetry.LapLastLapTime],0)*100,0)/100.0',
     Format='time:mm\\:ss\\:ff', UpdateHz=4, Empty='00:01:00', Samples=['88:88:88'], PreviewText='08:15:32')
draw('box', 'Best lap rim', (566, 276, 219, 88), Color='#9A999C', Fill='#000000', Border=2)
draw('image', 'Best lap caption', (569, 279, 213, 25), Image='best-lap-caption', MaxColors=4, Block=2,
     **running)
draw('value', 'Best lap', (571, 306, 207, 54), Color='#F1F1F2', Font=110, Align='center',
     Background='#000000',
     Bind='ncalc:round(isnull([DataCorePlugin.GameRawData.Telemetry.LapBestLapTime],0)*100,0)/100.0',
     Format='time:mm\\:ss\\:ff', UpdateHz=4, Empty='00:01:00', Samples=['88:88:88'], PreviewText='08:15:32')

# Compound, brake balance and lap counter
draw('box', 'Compound rim', (282, 372, 197, 86), Color='#9A999C', Fill='#000000', Border=2)
draw('image', 'Compound caption', (285, 375, 191, 23), Image='compound-caption', MaxColors=4, Block=2,
     **running)
draw('image', 'Compound prefix', (296, 401, 106, 50), Image='compound-prefix', MaxColors=4, Block=2,
     **running)
draw('value', 'Compound', (409, 400, 56, 52), Color='#F1F1F2', Font=110, Align='center',
     Background='#000000',
     Bind='ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.PlayerTireCompound],0)+1', UpdateHz=2,
     Samples=['8'], PreviewText='1')
draw('box', 'Bias rim', (487, 372, 125, 86), Color='#9A999C', Fill='#000000', Border=2)
draw('image', 'Bias caption', (490, 375, 119, 23), Image='bias-caption', MaxColors=4, Block=2, **running)
draw('value', 'Bias', (492, 400, 115, 52), Color='#F1F1F2', Font=110, Align='center', Background='#000000',
     Bind='ncalc:truncate([DataCorePlugin.GameRawData.Telemetry.dcBrakeBias]*10)/10.0', Format='0.0',
     UpdateHz=15, Samples=['88.8'], PreviewText='51.2')
draw('box', 'Lap rim', (619, 372, 80, 86), Color='#9A999C', Fill='#000000', Border=2)
draw('image', 'Lap caption', (622, 375, 74, 23), Image='lap-caption', MaxColors=4, Block=2, **running)
draw('value', 'Lap', (623, 400, 71, 52), Color='#F1F1F2', Font=110, Align='right', Background='#000000',
     Bind='prop:DataCorePlugin.GameRawData.Telemetry.Lap', UpdateHz=4, Empty='0', Samples=['88'],
     PreviewText='1')
draw('box', 'Minutes rim', (703, 372, 82, 86), Color='#9A999C', Fill='#000000', Border=2)
draw('image', 'Minutes caption', (706, 375, 76, 23), Image='minutes-caption', MaxColors=4, Block=2,
     **running)
draw('value', 'Minutes', (707, 399, 73, 53), Color='#F1F1F2', Font=44, Align='right', Background='#000000',
     Bind=d.formula('minutes.js'), UpdateHz=4, Empty='0', Samples=['188'], PreviewText='5')

# Speed limiter
draw('box', 'PSL edge', (469, 92, 77, 46), Color='#9A999C', Fill='#CA21BC', Border=2, **pit)
draw('image', 'PSL indicator', (472, 95, 71, 40), Image='psl-indicator', MaxColors=4, Block=2, **pit)
draw('rect', 'Limiter panel', (241, 292, 324, 165), Color='#5DCD28', **pit)
draw('image', 'Limiter heading', (247, 295, 312, 29), Image='limiter-heading', MaxColors=4, Block=2, **pit)
draw('value', 'Limiter speed', (246, 327, 314, 128), Color='#060708', Font=95, Align='center',
     Background='#5DCD28', Bind='speed', UpdateHz=30, Samples=['188'], PreviewText='60', **pit)

# Last lap card
draw('rect', 'Lap result panel', (564, 93, 220, 180), Color='#B01BAD', **lap_result)
draw('image', 'Result time heading', (568, 95, 212, 31), Image='result-time-heading', MaxColors=4, Block=2,
     **lap_result)
draw('value', 'Result time', (568, 128, 212, 52), Color='#F1F1F2', Font=110, Align='center',
     Background='#B01BAD',
     Bind='ncalc:round(isnull([DataCorePlugin.GameRawData.Telemetry.LapLastLapTime],0)*100,0)/100.0',
     Format='time:mm\\:ss\\:ff', UpdateHz=5, Empty='00:01:00', Samples=['88:88:88'], PreviewText='07:52:38',
     **lap_result)
draw('image', 'Result fuel heading', (568, 180, 212, 31), Image='result-fuel-heading', MaxColors=4, Block=2,
     **lap_result)
draw('value', 'Result fuel', (568, 213, 212, 53), Color='#F1F1F2', Font=110, Align='center',
     Background='#B01BAD', Bind=d.formula('lap-fuel.js'), Format='0.00', UpdateHz=10, Empty='0.00',
     Samples=['88.88'], PreviewText='13.48', **lap_result)

# One popup shared by the three selectors
draw('popup', 'Driver setting', (4, 37, 249, 167), Color='#F1F1F2', Font=2,
     Watch=[{'Bind': 'absLevel', 'Label': 'ABS', 'Color': '#3B9E41', 'Format': '0'},
            {'Bind': 'tcLevel', 'Label': 'TC', 'Color': '#253CCF', 'Format': '0'},
            {'Bind': 'ncalc:truncate([DataCorePlugin.GameRawData.Telemetry.dcBrakeBias]*10)/10.0',
             'Label': 'BRKB',
             'Color': '#C15700',
             'Format': '0.0',
             'ValueFont': 35}], Duration=1.0, ValueFont=117)

# Keep the power masks above every data field and popup.
d.startup("BMW", "M4 GT3", logo="bmw", car="m4")
d.save()
