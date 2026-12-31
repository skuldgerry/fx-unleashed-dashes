#!/usr/bin/env python3
"""Lamborghini Huracan GT3. All coordinates are on the 790 x 460 active canvas.

Edit the instruments here, the formula bodies in bindings/huracan and the authored faces
in faces/huracan. The generator embeds both in one portable dashboard.
"""
from gt3 import Panel, when


d = Panel('huracan', 'lamborghini-huracan-gt3-iracing', 'iRacing - Lamborghini Huracan GT3',
          'Huracán GT3 EVO · The in-car selector follows dcDashPage. Day / Night / Tyres / Gain-Loss. '
          'km/h, Celsius, psi and litres. Oil pressure at poil. Live tyre values depend on the '
          'simulator.',
          native=True)

draw = d.draw

day = when('ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],1)=0')
night = when(d.formula('night.ncalc'), preview=True)
tyres = when('ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],1)=2')
gain_loss = when('ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],1)=3')
loss_title = when(['ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],1)=3',
                   'ncalc:(isnull([DataCorePlugin.GameRawData.Telemetry.LapDeltaToSessionOptimalLap_OK],false)) '
                   'and '
                   '(isnull([DataCorePlugin.GameRawData.Telemetry.LapDeltaToSessionOptimalLap],0)>0)'])
tc_active = when('tcActive')
abs_active = when('absActive')
pit_main = when(['pitLimiter',
                 'ncalc:(isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],1)!=2) and '
                 '(isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],1)!=3)'])
pit_other = when(['pitLimiter',
                  'ncalc:(isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],1)=2) or '
                  '(isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],1)=3)'])

# Day
draw('image', 'Page 0 TC', (0, 0, 98, 92), Image='page-0-tc', **day)
draw('image', 'Page 0 header', (98, 0, 594, 92), Image='page-0-header', MaxColors=14, **day)
draw('image', 'Page 0 ABS', (692, 0, 98, 92), Image='page-0-abs', **day)
draw('image', 'Page 0 instruments', (0, 92, 790, 150), Image='page-0-instruments', MaxColors=14, **day)
draw('image', 'Page 0 timing', (0, 242, 790, 126), Image='page-0-timing', MaxColors=14, **day)
draw('image', 'Page 0 footer', (0, 368, 790, 92), Image='page-0-footer', MaxColors=14, **day)
draw('value', 'Day TC', (13, 21, 72, 60), Color='#0D0E11', Font=88, Align='center', Background='#E7E8E8',
     Bind='tcLevel', Samples=['88'], PreviewText='3', **day)
draw('value', 'Day ABS', (705, 21, 72, 60), Color='#0D0E11', Font=88, Align='center', Background='#E7E8E8',
     Bind='absLevel', Samples=['88'], PreviewText='3', **day)
draw('value', 'Day Gear', (326, 22, 138, 94), Color='#0D0E11', Font=19, Align='center', Background='#E7E8E8',
     Bind='gearText', Format='text', Empty='N', Samples=['8', 'N', 'R'], PreviewText='4', **day)
draw('value', 'Day Speed', (171, 141, 230, 88), Color='#0D0E11', Font=115, Align='center',
     Background='#57EA37', Bind='speed', UpdateHz=20, Samples=['388'], PreviewText='265', **day)
draw('value', 'Day RPM', (427, 143, 208, 88), Color='#0D0E11', Font=115, Align='center',
     Background='#E7E8E8', Bind='rpm', UpdateHz=20, Samples=['18888'], PreviewText='7810', **day)
draw('value', 'Day Last lap', (8, 265, 300, 91), Color='#0D0E11', Font=90, Align='center',
     Background='#E7E8E8', Bind=d.formula('day-last-lap.ncalc'), Format='time:mm\\:ss\\:ff',
     Empty='00:01:00', Samples=['88:88:88'], PreviewText='07:54:77', **day)
draw('value', 'Day Difference', (462, 265, 320, 91), Color='#0D0E11', Font=90, Align='center',
     Background='#E7E8E8', Bind=d.formula('day-difference.js'), Format='text', Empty='40:00',
     Samples=['-88:88'], PreviewText='-00:03', UpdateHz=20, **day)
draw('value', 'Day Oil pressure', (8, 390, 141, 61), Color='#0D0E11', Font=73, Align='center',
     Background='#E7E8E8', Bind='ncalc:[OilPressure]', UpdateHz=10, Samples=['188'], PreviewText='76', **day)
draw('value', 'Day Oil', (165, 390, 141, 61), Color='#0D0E11', Font=73, Align='center', Background='#E7E8E8',
     Bind='oilTemp', UpdateHz=10, Samples=['188'], PreviewText='92', **day)
draw('value', 'Day Water', (322, 390, 141, 61), Color='#0D0E11', Font=73, Align='center',
     Background='#E7E8E8', Bind='waterTemp', UpdateHz=10, Samples=['188'], PreviewText='81', **day)
draw('value', 'Day Fuel lap', (479, 390, 122, 61), Color='#0D0E11', Font=69, Align='center',
     Background='#E7E8E8', Bind=d.formula('day-fuel-lap.js'), Format='0.0', Samples=['88.8'],
     PreviewText='13.8', **day)
draw('value', 'Day Fuel used', (615, 390, 169, 61), Color='#0D0E11', Font=69, Align='center',
     Background='#E7E8E8', Bind=d.formula('day-fuel-used.ncalc'), Format='0.00', UpdateHz=5,
     Samples=['188.88'], PreviewText='67.58', **day)

# Night (also the fallback when the selector is absent)
draw('image', 'Page 1 TC', (0, 0, 98, 92), Image='page-1-tc', **night)
draw('image', 'Page 1 header', (98, 0, 594, 92), Image='page-1-header', MaxColors=14, **night)
draw('image', 'Page 1 ABS', (692, 0, 98, 92), Image='page-1-abs', **night)
draw('image', 'Page 1 instruments', (0, 92, 790, 150), Image='page-1-instruments', MaxColors=14, **night)
draw('image', 'Page 1 timing', (0, 242, 790, 126), Image='page-1-timing', MaxColors=14, **night)
draw('image', 'Page 1 footer', (0, 368, 790, 92), Image='page-1-footer', MaxColors=14, **night)
draw('value', 'Night TC', (13, 21, 72, 60), Color='#ECEFEE', Font=88, Align='center', Background='#050606',
     Bind='tcLevel', Samples=['88'], PreviewText='3', **night)
draw('value', 'Night ABS', (705, 21, 72, 60), Color='#ECEFEE', Font=88, Align='center', Background='#050606',
     Bind='absLevel', Samples=['88'], PreviewText='3', **night)
draw('value', 'Night Gear', (326, 22, 138, 94), Color='#ECEFEE', Font=19, Align='center',
     Background='#050606', Bind='gearText', Format='text', Empty='N', Samples=['8', 'N', 'R'],
     PreviewText='4', **night)
draw('value', 'Night Speed', (171, 141, 230, 88), Color='#0D0E11', Font=115, Align='center',
     Background='#57EA37', Bind='speed', UpdateHz=20, Samples=['388'], PreviewText='265', **night)
draw('value', 'Night RPM', (427, 143, 208, 88), Color='#ECEFEE', Font=115, Align='center',
     Background='#050606', Bind='rpm', UpdateHz=20, Samples=['18888'], PreviewText='7810', **night)
draw('value', 'Night Last lap', (8, 265, 300, 91), Color='#ECEFEE', Font=90, Align='center',
     Background='#050606', Bind=d.formula('day-last-lap.ncalc'), Format='time:mm\\:ss\\:ff',
     Empty='00:01:00', Samples=['88:88:88'], PreviewText='07:54:77', **night)
draw('value', 'Night Difference', (462, 265, 320, 91), Color='#ECEFEE', Font=90, Align='center',
     Background='#050606', Bind=d.formula('day-difference.js'), Format='text', Empty='40:00',
     Samples=['-88:88'], PreviewText='-00:03', UpdateHz=20, **night)
draw('value', 'Night Oil pressure', (8, 390, 141, 61), Color='#ECEFEE', Font=73, Align='center',
     Background='#050606', Bind='ncalc:[OilPressure]', UpdateHz=10, Samples=['188'], PreviewText='76',
     **night)
draw('value', 'Night Oil', (165, 390, 141, 61), Color='#ECEFEE', Font=73, Align='center',
     Background='#050606', Bind='oilTemp', UpdateHz=10, Samples=['188'], PreviewText='92', **night)
draw('value', 'Night Water', (322, 390, 141, 61), Color='#ECEFEE', Font=73, Align='center',
     Background='#050606', Bind='waterTemp', UpdateHz=10, Samples=['188'], PreviewText='81', **night)
draw('value', 'Night Fuel lap', (479, 390, 122, 61), Color='#ECEFEE', Font=69, Align='center',
     Background='#050606', Bind=d.formula('day-fuel-lap.js'), Format='0.0', Samples=['88.8'],
     PreviewText='13.8', **night)
draw('value', 'Night Fuel used', (615, 390, 169, 61), Color='#ECEFEE', Font=69, Align='center',
     Background='#050606', Bind=d.formula('day-fuel-used.ncalc'), Format='0.00', UpdateHz=5,
     Samples=['188.88'], PreviewText='67.58', **night)

# Tyre pressures and temperatures
draw('image', 'Page 2 TC', (0, 0, 98, 92), Image='page-2-tc', **tyres)
draw('image', 'Page 2 header', (98, 0, 594, 92), Image='page-2-header', MaxColors=14, **tyres)
draw('image', 'Page 2 ABS', (692, 0, 98, 92), Image='page-2-abs', **tyres)
draw('image', 'Page 2 instruments', (0, 92, 790, 150), Image='page-2-instruments', MaxColors=14, **tyres)
draw('image', 'Page 2 timing', (0, 242, 790, 126), Image='page-2-timing', MaxColors=14, **tyres)
draw('image', 'Page 2 footer', (0, 368, 790, 92), Image='page-2-footer', MaxColors=14, **tyres)
draw('value', 'Tyres TC', (13, 21, 72, 60), Color='#ECEFEE', Font=88, Align='center', Background='#050606',
     Bind='tcLevel', Samples=['88'], PreviewText='3', **tyres)
draw('value', 'Tyres THR', (507, 21, 72, 60), Color='#ECEFEE', Font=88, Align='center', Background='#050606',
     Bind='prop:DataCorePlugin.GameRawData.Telemetry.dcThrottleShape', Samples=['88'], PreviewText='3',
     **tyres)
draw('value', 'Tyres ABS', (705, 21, 72, 60), Color='#ECEFEE', Font=88, Align='center', Background='#050606',
     Bind='absLevel', Samples=['88'], PreviewText='3', **tyres)
draw('value', 'Tyres RPM', (305, 21, 180, 66), Color='#23DFE3', Font=93, Align='center',
     Background='#050606', Bind='rpm', UpdateHz=20, Samples=['18888'], PreviewText='7810', **tyres)
draw('value', 'Tyres Last lap', (10, 113, 216, 60), Color='#ECEFEE', Font=97, Align='center',
     Background='#050606', Bind=d.formula('day-last-lap.ncalc'), Format='time:mm\\:ss\\:ff',
     Empty='00:01:00', Samples=['88:88:88'], PreviewText='07:54:77', **tyres)
draw('value', 'Tyres Difference', (564, 113, 216, 60), Color='#ECEFEE', Font=97, Align='center',
     Background='#050606', Bind=d.formula('day-difference.js'), Format='text', Empty='40:00',
     Samples=['-88:88'], PreviewText='-00:03', UpdateHz=20, **tyres)
draw('value', 'Tyres Speed', (306, 100, 178, 46), Color='#0D0E11', Font=96, Align='center',
     Background='#57EA37', Bind='speed', UpdateHz=20, Samples=['388'], PreviewText='268', **tyres)
draw('value', 'Tyres Gear', (309, 173, 172, 192), Color='#ECEFEE', Font=77, Align='center',
     Background='#050606', Bind='gearText', Format='text', Empty='N', Samples=['8', 'N', 'R'],
     PreviewText='4', **tyres)
draw('value', 'Tyres Pressure LF', (14, 202, 131, 64), Color='#0D0E11', Font=69, Align='center',
     Background='#57EA37', Bind=d.formula('pressure.ncalc', corner='FrontLeft', wheel='LF'), Format='0.00',
     UpdateHz=5, Samples=['88.88'], PreviewText='25.75', **tyres)
draw('value', 'Tyres Temperature LF', (169, 224, 95, 48), Color='#0D0E11', Font=44, Align='center',
     Background='#57EA37', Bind=d.formula('temperature.ncalc', corner='FrontLeft', wheel='LF'), UpdateHz=5,
     Samples=['188'], PreviewText='44', **tyres)
draw('value', 'Tyres Pressure RF', (645, 202, 131, 64), Color='#0D0E11', Font=69, Align='center',
     Background='#57EA37', Bind=d.formula('pressure.ncalc', corner='FrontRight', wheel='RF'), Format='0.00',
     UpdateHz=5, Samples=['88.88'], PreviewText='25.75', **tyres)
draw('value', 'Tyres Temperature RF', (525, 224, 95, 48), Color='#0D0E11', Font=44, Align='center',
     Background='#57EA37', Bind=d.formula('temperature.ncalc', corner='FrontRight', wheel='RF'), UpdateHz=5,
     Samples=['188'], PreviewText='44', **tyres)
draw('value', 'Tyres Pressure LR', (14, 294, 131, 64), Color='#0D0E11', Font=69, Align='center',
     Background='#57EA37', Bind=d.formula('pressure.ncalc', corner='RearLeft', wheel='LR'), Format='0.00',
     UpdateHz=5, Samples=['88.88'], PreviewText='25.75', **tyres)
draw('value', 'Tyres Temperature LR', (169, 290, 95, 48), Color='#0D0E11', Font=44, Align='center',
     Background='#57EA37', Bind=d.formula('temperature.ncalc', corner='RearLeft', wheel='LR'), UpdateHz=5,
     Samples=['188'], PreviewText='44', **tyres)
draw('value', 'Tyres Pressure RR', (645, 294, 131, 64), Color='#0D0E11', Font=69, Align='center',
     Background='#57EA37', Bind=d.formula('pressure.ncalc', corner='RearRight', wheel='RR'), Format='0.00',
     UpdateHz=5, Samples=['88.88'], PreviewText='25.75', **tyres)
draw('value', 'Tyres Temperature RR', (525, 290, 95, 48), Color='#0D0E11', Font=44, Align='center',
     Background='#57EA37', Bind=d.formula('temperature.ncalc', corner='RearRight', wheel='RR'), UpdateHz=5,
     Samples=['188'], PreviewText='44', **tyres)
draw('value', 'Tyres Oil pressure', (8, 390, 141, 61), Color='#ECEFEE', Font=73, Align='center',
     Background='#050606', Bind='ncalc:[OilPressure]', UpdateHz=10, Samples=['188'], PreviewText='76',
     **tyres)
draw('value', 'Tyres Oil', (165, 390, 141, 61), Color='#ECEFEE', Font=73, Align='center',
     Background='#050606', Bind='oilTemp', UpdateHz=10, Samples=['188'], PreviewText='92', **tyres)
draw('value', 'Tyres Water', (322, 390, 141, 61), Color='#ECEFEE', Font=73, Align='center',
     Background='#050606', Bind='waterTemp', UpdateHz=10, Samples=['188'], PreviewText='81', **tyres)
draw('value', 'Tyres Fuel used', (480, 390, 301, 61), Color='#ECEFEE', Font=73, Align='center',
     Background='#050606', Bind=d.formula('day-fuel-used.ncalc'), Format='0.00', UpdateHz=5,
     Samples=['188.88'], PreviewText='67.58', **tyres)

# Gain and loss with a live trace
draw('image', 'Page 3 TC', (0, 0, 98, 92), Image='page-3-tc', **gain_loss)
draw('image', 'Page 3 header', (98, 0, 594, 92), Image='page-3-header', MaxColors=14, **gain_loss)
draw('image', 'Page 3 ABS', (692, 0, 98, 92), Image='page-3-abs', **gain_loss)
draw('image', 'Page 3 instruments', (0, 92, 790, 150), Image='page-3-instruments', MaxColors=14, **gain_loss)
draw('image', 'Page 3 timing', (0, 242, 790, 126), Image='page-3-timing', MaxColors=14, **gain_loss)
draw('image', 'Page 3 footer', (0, 368, 790, 92), Image='page-3-footer', MaxColors=14, **gain_loss)
draw('value', 'Gain TC', (13, 21, 72, 60), Color='#ECEFEE', Font=88, Align='center', Background='#050606',
     Bind='tcLevel', Samples=['88'], PreviewText='3', **gain_loss)
draw('value', 'Gain ABS', (705, 21, 72, 60), Color='#ECEFEE', Font=88, Align='center', Background='#050606',
     Bind='absLevel', Samples=['88'], PreviewText='3', **gain_loss)
draw('value', 'Gain RPM', (305, 21, 180, 66), Color='#ECEFEE', Font=88, Align='center', Background='#050606',
     Bind='rpm', UpdateHz=20, Samples=['18888'], PreviewText='7810', **gain_loss)
draw('value', 'Gain Last lap', (8, 112, 261, 64), Color='#ECEFEE', Font=88, Align='center',
     Background='#050606', Bind=d.formula('day-last-lap.ncalc'), Format='time:mm\\:ss\\:ff',
     Empty='00:01:00', Samples=['88:88:88'], PreviewText='07:54:77', **gain_loss)
draw('value', 'Gain Difference', (521, 112, 261, 64), Color='#ECEFEE', Font=88, Align='center',
     Background='#050606', Bind=d.formula('day-difference.js'), Format='text', Empty='40:00',
     Samples=['-88:88'], PreviewText='-00:03', UpdateHz=20, **gain_loss)
draw('value', 'Gain Speed', (286, 112, 218, 64), Color='#ECEFEE', Font=88, Align='center',
     Background='#050606', Bind='speed', UpdateHz=20, Samples=['388'], PreviewText='263', **gain_loss)
draw('value', 'Gain Gear', (284, 207, 222, 154), Color='#ECEFEE', Font=95, Align='center',
     Background='#050606', Bind='gearText', Format='text', Empty='N', Samples=['8', 'N', 'R'],
     PreviewText='4', **gain_loss)
draw('value', 'Gain Pressure LF', (136, 202, 131, 64), Color='#0D0E11', Font=69, Align='center',
     Background='#57EA37', Bind=d.formula('pressure.ncalc', corner='FrontLeft', wheel='LF'), Format='0.00',
     UpdateHz=5, Samples=['88.88'], PreviewText='25.75', **gain_loss)
draw('value', 'Gain Pressure RF', (523, 202, 131, 64), Color='#0D0E11', Font=69, Align='center',
     Background='#57EA37', Bind=d.formula('pressure.ncalc', corner='FrontRight', wheel='RF'), Format='0.00',
     UpdateHz=5, Samples=['88.88'], PreviewText='25.75', **gain_loss)
draw('value', 'Gain Pressure LR', (136, 294, 131, 64), Color='#0D0E11', Font=69, Align='center',
     Background='#57EA37', Bind=d.formula('pressure.ncalc', corner='RearLeft', wheel='LR'), Format='0.00',
     UpdateHz=5, Samples=['88.88'], PreviewText='25.75', **gain_loss)
draw('value', 'Gain Pressure RR', (523, 294, 131, 64), Color='#0D0E11', Font=69, Align='center',
     Background='#57EA37', Bind=d.formula('pressure.ncalc', corner='RearRight', wheel='RR'), Format='0.00',
     UpdateHz=5, Samples=['88.88'], PreviewText='25.75', **gain_loss)
draw('image', 'Loss title', (324, 369, 142, 23), Image='loss-title', MaxColors=6, **loss_title)
draw('bar', 'Gain trace', (5, 418, 780, 31), Color='#3539D1', Fill='#050606',
     ColorBind=d.formula('gain-trace.ncalc'),
     ColorStops=[{'Value': -1.0, 'Color': '#3539D1'}, {'Value': -1e-05, 'Color': '#3539D1'},
                 {'Value': 0.0, 'Color': '#F13A32'}, {'Value': 1.0, 'Color': '#F13A32'}],
     Bind=d.formula('gain-trace.ncalc'), Min=-1.0, Max=1.0, **gain_loss)
draw('rect', 'Scale tick -4', (82, 418, 2, 31), Color='#C1C3C2', **gain_loss)
draw('rect', 'Scale tick -3', (160, 418, 2, 31), Color='#C1C3C2', **gain_loss)
draw('rect', 'Scale tick -2', (238, 418, 2, 31), Color='#C1C3C2', **gain_loss)
draw('rect', 'Scale tick -1', (316, 418, 2, 31), Color='#C1C3C2', **gain_loss)
draw('rect', 'Scale tick 0', (394, 418, 2, 31), Color='#C1C3C2', **gain_loss)
draw('rect', 'Scale tick 1', (472, 418, 2, 31), Color='#C1C3C2', **gain_loss)
draw('rect', 'Scale tick 2', (550, 418, 2, 31), Color='#C1C3C2', **gain_loss)
draw('rect', 'Scale tick 3', (628, 418, 2, 31), Color='#C1C3C2', **gain_loss)
draw('rect', 'Scale tick 4', (706, 418, 2, 31), Color='#C1C3C2', **gain_loss)

# Intervention indicators above every page
draw('image', 'TC active', (3, 3, 92, 86), Image='tc-active', MaxColors=6, **tc_active)
draw('image', 'ABS active', (695, 3, 92, 86), Image='abs-active', MaxColors=6, **abs_active)

# Keep the gear visible on auxiliary pages by moving the limiter to the footer
draw('rect', 'Pit guard Difference', (468, 348, 308, 8), Color='#050606',
     ColorBind='ncalc:if(isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],1)=0,0,1)',
     ColorStops=[{'Value': 0.0, 'Color': '#E7E8E8'}, {'Value': 1.0, 'Color': '#050606'}], **pit_main)
draw('image', 'Pit limiter on', (3, 242, 784, 106), Image='pit-limiter-on', MaxColors=6, **pit_main)
draw('rect', 'Mask gain trace', (3, 369, 784, 89), Color='#303ABB', **pit_other)
draw('image', 'Pit limiter auxiliary', (3, 369, 784, 89), Image='pit-limiter-auxiliary', MaxColors=6,
     **pit_other)

# Keep the power masks above every data field and popup.
d.startup("LAMBORGHINI", "HURACAN GT3 EVO", logo="lamborghini", car="huracan")
d.save()
