#!/usr/bin/env python3
"""Lamborghini Temerario GT3. All coordinates are on the 790 x 460 active canvas.

Edit the instruments here, the formula bodies in bindings/tem and the authored faces
in faces/tem. The generator embeds both in one portable dashboard.
"""
from gt3 import Panel, when


d = Panel('tem', 'lamborghini-temerario-gt3-iracing', 'iRacing - Lamborghini Temerario GT3',
          'Temerario GT3 · iRacing follows RACE1 and QUALI. Manual QUALI retained. PIT only with the '
          'limiter. Metric units, bar.',
          pages=['iRacing', 'QUALI'], wide=True)

draw = d.draw

abs_active = when('absActive')
race = when(['page:0', 'ncalc:!(isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],0)=1)'], preview=True)
quali = when(['page:0', 'ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],0)=1'])
manual = when('page:1')
in_car = when('ncalc:true', preview=True)
beam = when('temerarioHighBeam')
wiper = when('temerarioWiper')
pit = when('pitLimiter')
pit_beam = when(['pitLimiter', 'temerarioHighBeam'])
pit_wiper = when(['pitLimiter', 'temerarioWiper'])
pit_abs = when(['pitLimiter', 'absActive'])

# Selector housings and the full ABS warning
draw('box', 'TCLAT key', (3, 4, 81, 88), Color='#515355', Fill='#141516', Border=2, Radius=5)
draw('rect', 'TCLAT divider', (11, 37, 65, 1), Color='#95979A')
draw('image', 'TCLAT face', (5, 6, 77, 31), Image='key-tclat-81-33', MaxColors=5)
draw('value', 'TCLAT', (7, 39, 73, 50), ColorBind='tcActive',
     ColorStops=[{'Value': 0.0, 'Color': '#FFFFFF'}, {'Value': 1.0, 'Color': '#EFAB25'}], Font=110,
     Align='center', Background='#141516', Bind='tcLevel', Samples=['88'], PreviewText='4')
draw('box', 'ABS frame', (86, 4, 88, 88), Color='#515355', Fill='#141516', Border=2, Radius=5)
draw('rect', 'ABS warning', (88, 6, 84, 84), Color='#EFAB25', **abs_active)
draw('rect', 'ABS shade 0', (88, 6, 84, 10), Color='#414346', ColorBind='absActive',
     ColorStops=[{'Value': 0.0, 'Color': '#414346'}, {'Value': 1.0, 'Color': '#A36012'}])
draw('rect', 'ABS shade 1', (88, 16, 84, 10), Color='#2B2D2F', ColorBind='absActive',
     ColorStops=[{'Value': 0.0, 'Color': '#2B2D2F'}, {'Value': 1.0, 'Color': '#C78218'}])
draw('rect', 'ABS shade 2', (88, 26, 84, 11), Color='#191B1D', ColorBind='absActive',
     ColorStops=[{'Value': 0.0, 'Color': '#191B1D'}, {'Value': 1.0, 'Color': '#DF991F'}])
draw('label', 'ABS label', (89, 5, 82, 32), Color='#E8EAEC', Text='ABS', Font=94, Align='center')
draw('rect', 'ABS divider', (94, 37, 72, 1), Color='#95979A', ColorBind='absActive',
     ColorStops=[{'Value': 0.0, 'Color': '#95979A'}, {'Value': 1.0, 'Color': '#FFDE88'}])
draw('value', 'ABS', (90, 39, 80, 50), Font=110, Align='center', Bind='absLevel', Samples=['88'],
     PreviewText='4')
draw('box', 'APS key', (615, 4, 84, 88), Color='#515355', Fill='#141516', Border=2, Radius=5)
draw('rect', 'APS divider', (623, 37, 68, 1), Color='#95979A')
draw('image', 'APS face', (617, 6, 80, 31), Image='key-aps-84-33', MaxColors=5)
draw('value', 'APS', (619, 39, 76, 50), Font=110, Align='center', Background='#141516',
     Bind='prop:DataCorePlugin.GameRawData.Telemetry.dcThrottleShape', Samples=['88'], PreviewText='1')
draw('box', 'TCGRIP key', (701, 4, 85, 88), Color='#515355', Fill='#141516', Border=2, Radius=5)
draw('rect', 'TCGRIP divider', (709, 37, 69, 1), Color='#95979A')
draw('image', 'TCGRIP face', (703, 6, 81, 31), Image='key-tcgrip-85-33', MaxColors=5)
draw('value', 'TCGRIP', (705, 39, 77, 50), ColorBind='tcActive',
     ColorStops=[{'Value': 0.0, 'Color': '#FFFFFF'}, {'Value': 1.0, 'Color': '#EFAB25'}], Font=110,
     Align='center', Background='#141516', Bind='tcLevel', Samples=['88'], PreviewText='4')

# Automatic RACE1 and QUALI, with a manual QUALI override
draw('gradient', 'Mode', (346, 5, 96, 40), Color='#515355', Border=2, Radius=5,
     Colors=['#3B3E41', '#242628', '#141516', '#0B0B0C'])
draw('label', 'Race mode label', (348, 7, 92, 36), Text='RACE1', Font=94, Align='center', **race)
draw('label', 'Qualifying mode label', (348, 7, 92, 36), Text='QUALI', Font=94, Align='center', **quali)
draw('label', 'Manual Qualifying mode label', (348, 7, 92, 36), Text='QUALI', Font=94, Align='center',
     **manual)
d.badge("Mode badge", 395, 48, 54, "lamborghini")

# Gear well, speed, RPM and pressures
draw('box', 'Centre well', (305, 108, 177, 260), Color='#515355', Fill='#141516', Border=2, Radius=6)
draw('image', 'Centre relief', (307, 110, 173, 256), Image='gear-well', MaxColors=7, Block=2)
draw('value', 'Speed', (359, 117, 69, 32), Font=101, Align='center', Background='#282A2C', Bind='speed',
     UpdateHz=30, Samples=['388'], PreviewText='182')
draw('value', 'Gear', (344, 157, 99, 160), Font=84, Align='center', Background='#18191A', Bind='gearText',
     Format='text', Empty='N', Samples=['8', 'N', 'R'], PreviewText='3')
draw('value', 'RPM', (330, 317, 127, 44), ColorBind='rpm',
     ColorStops=[{'Value': 0.0, 'Color': '#FFFFFF'}, {'Value': 7989.0, 'Color': '#FFFFFF'},
                 {'Value': 7990.0, 'Color': '#FF442F'}], Font=96, Align='center', Background='#18191A',
     Bind='rpm', UpdateHz=30, Samples=['18888'], PreviewText='6850')
draw('box', 'Tyres frame', (47, 106, 244, 174), Color='#515355', Fill='#101112', Border=1)
draw('image', 'Tyres label', (129, 115, 80, 19), Image='legend-tyres-27-d8dadc', MaxColors=3)
draw('rect', 'Tyres heading', (48, 144, 242, 1), Color='#515355')
draw('rect', 'Tyres rows', (48, 212, 242, 1), Color='#515355')
draw('rect', 'Tyres columns', (169, 145, 1, 134), Color='#515355')
draw('value', 'Tyres FrontLeft temp', (51, 146, 60, 32), Color='#22C0CB',
     ColorBind='ncalc:[TyreTemperatureFrontLeft]',
     ColorStops=[{'Value': 59.99, 'Color': '#22C0CB'}, {'Value': 60.0, 'Color': '#81D64A'}], Font=101,
     Background='#101112', Bind='ncalc:[TyreTemperatureFrontLeft]', UpdateHz=2, Samples=['188'],
     PreviewText='64')
draw('value', 'Tyres FrontLeft bar', (69, 179, 95, 32), Color='#22C0CB', Font=101, Align='center',
     Background='#101112', Bind=d.formula('pressure.ncalc', corner='FrontLeft'), Format='0.00', UpdateHz=2,
     Samples=['2.88'], PreviewText='1.82')
draw('value', 'Tyres FrontRight temp', (227, 146, 60, 32), Color='#22C0CB',
     ColorBind='ncalc:[TyreTemperatureFrontRight]',
     ColorStops=[{'Value': 59.99, 'Color': '#22C0CB'}, {'Value': 60.0, 'Color': '#81D64A'}], Font=101,
     Align='right', Background='#101112', Bind='ncalc:[TyreTemperatureFrontRight]', UpdateHz=2,
     Samples=['188'], PreviewText='65')
draw('value', 'Tyres FrontRight bar', (174, 179, 95, 32), Color='#22C0CB', Font=101, Align='center',
     Background='#101112', Bind=d.formula('pressure.ncalc', corner='FrontRight'), Format='0.00', UpdateHz=2,
     Samples=['2.88'], PreviewText='1.83')
draw('value', 'Tyres RearLeft temp', (51, 246, 60, 32), Color='#22C0CB',
     ColorBind='ncalc:[TyreTemperatureRearLeft]',
     ColorStops=[{'Value': 59.99, 'Color': '#22C0CB'}, {'Value': 60.0, 'Color': '#81D64A'}], Font=101,
     Background='#101112', Bind='ncalc:[TyreTemperatureRearLeft]', UpdateHz=2, Samples=['188'],
     PreviewText='57')
draw('value', 'Tyres RearLeft bar', (69, 213, 95, 32), Color='#22C0CB', Font=101, Align='center',
     Background='#101112', Bind=d.formula('pressure.ncalc', corner='RearLeft'), Format='0.00', UpdateHz=2,
     Samples=['2.88'], PreviewText='1.84')
draw('value', 'Tyres RearRight temp', (227, 246, 60, 32), Color='#22C0CB',
     ColorBind='ncalc:[TyreTemperatureRearRight]',
     ColorStops=[{'Value': 59.99, 'Color': '#22C0CB'}, {'Value': 60.0, 'Color': '#81D64A'}], Font=101,
     Align='right', Background='#101112', Bind='ncalc:[TyreTemperatureRearRight]', UpdateHz=2,
     Samples=['188'], PreviewText='56')
draw('value', 'Tyres RearRight bar', (174, 213, 95, 32), Color='#22C0CB', Font=101, Align='center',
     Background='#101112', Bind=d.formula('pressure.ncalc', corner='RearRight'), Format='0.00', UpdateHz=2,
     Samples=['2.88'], PreviewText='1.82')

# Fuel and engine readouts
draw('rect', 'Fuel frame', (47, 284, 244, 83), Color='#515355', **race)
draw('rect', 'Fuel inset', (48, 285, 242, 81), Color='#101112', **race)
draw('rect', 'Fuel rows', (48, 325, 242, 1), Color='#515355', **race)
draw('label', 'FUEL OLD label', (53, 289, 139, 32), Color='#D8DADC', Text='FUEL OLD', Font=94, **race)
draw('value', 'FUEL OLD', (194, 285, 91, 40), Font=22, Align='right', Background='#101112',
     Bind=d.formula('consumption.js', reading='root.previous'), Format='0.00', UpdateHz=5, Samples=['88.88'],
     PreviewText='2.87', **race)
draw('label', 'FUEL STN label', (53, 330, 139, 32), Color='#D8DADC', Text='FUEL STN', Font=94, **race)
draw('value', 'FUEL STN', (194, 326, 91, 40), Font=22, Align='right', Background='#101112',
     Bind=d.formula('consumption.js', reading='root.complete'), UpdateHz=5, Samples=['188'],
     PreviewText='15', **race)
draw('box', 'Qualification three-row frame', (496, 107, 166, 124), Color='#515355', Fill='#101112', Border=1,
     **quali)
draw('box', 'Manual Qualification three-row frame', (496, 107, 166, 124), Color='#515355', Fill='#101112',
     Border=1, **manual)
draw('box', 'Engine frame', (496, 107, 166, 165), Color='#515355', Fill='#101112', Border=1, **race)
draw('rect', 'Engine row 1', (497, 148, 164, 1), Color='#515355', **in_car)
draw('rect', 'Engine row 2', (497, 189, 164, 1), Color='#515355', **in_car)
draw('rect', 'Engine row 3', (497, 230, 164, 1), Color='#515355', **race)
draw('label', 'TMOT label', (499, 112, 69, 32), Color='#D8DADC', Text='TMOT', Font=94, **race)
draw('value', 'TMOT', (569, 108, 88, 40), Color='#22C0CB', ColorBind='waterTemp',
     ColorStops=[{'Value': 78.99, 'Color': '#22C0CB'}, {'Value': 79.0, 'Color': '#81D64A'}], Font=22,
     Align='right', Background='#101112', Bind='waterTemp', UpdateHz=2, Samples=['188'], PreviewText='78',
     **race)
draw('label', 'TINT label', (499, 153, 69, 32), Color='#D8DADC', Text='TINT', Font=94, **race)
draw('value', 'TINT', (569, 149, 88, 40), Color='#81D64A', Font=22, Align='right', Background='#101112',
     Bind='prop:DataCorePlugin.GameRawData.Telemetry.IntakeAirTemp', UpdateHz=2, Samples=['188'],
     PreviewText='30', **race)
draw('label', 'TOIL label', (499, 194, 69, 32), Color='#D8DADC', Text='TOIL', Font=94, **race)
draw('value', 'TOIL', (569, 190, 88, 40), Color='#22C0CB', ColorBind='oilTemp',
     ColorStops=[{'Value': 86.99, 'Color': '#22C0CB'}, {'Value': 87.0, 'Color': '#81D64A'}], Font=22,
     Align='right', Background='#101112', Bind='oilTemp', UpdateHz=2, Samples=['188'], PreviewText='80',
     **race)
draw('label', 'POIL label', (499, 235, 69, 32), Color='#D8DADC', Text='POIL', Font=94, **race)
draw('value', 'POIL', (569, 231, 88, 40), Color='#81D64A', Font=22, Align='right', Background='#101112',
     Bind='prop:DataCorePlugin.GameRawData.Telemetry.OilPress', Format='0.0', UpdateHz=10, Samples=['18.8'],
     PreviewText='4.4', **race)
draw('label', 'Qualifying BAL label', (499, 112, 69, 32), Color='#D8DADC', Text='BAL', Font=94, **quali)
draw('label', 'Manual Qualifying BAL label', (499, 112, 69, 32), Color='#D8DADC', Text='BAL', Font=94,
     **manual)
draw('value', 'Qualifying BAL', (569, 108, 88, 40), Font=22, Align='right', Background='#101112',
     Bind='brakeBias', Format='0.0', UpdateHz=10, Samples=['88.8'], PreviewText='58.1', **quali)
draw('value', 'Manual Qualifying BAL', (569, 108, 88, 40), Font=22, Align='right', Background='#101112',
     Bind='brakeBias', Format='0.0', UpdateHz=10, Samples=['88.8'], PreviewText='58.1', **manual)
draw('label', 'Qualifying LAP label', (499, 153, 69, 32), Color='#D8DADC', Text='LAP', Font=94, **quali)
draw('label', 'Manual Qualifying LAP label', (499, 153, 69, 32), Color='#D8DADC', Text='LAP', Font=94,
     **manual)
draw('value', 'Qualifying LAP', (569, 149, 88, 40), Font=22, Align='right', Background='#101112',
     Bind='ncalc:if(isnull([DataCorePlugin.GameRawData.Telemetry.Lap],0)>0,isnull([DataCorePlugin.GameRawData.Telemetry.Lap],0),0)',
     UpdateHz=10, Samples=['888'], PreviewText='5', **quali)
draw('value', 'Manual Qualifying LAP', (569, 149, 88, 40), Font=22, Align='right', Background='#101112',
     Bind='ncalc:if(isnull([DataCorePlugin.GameRawData.Telemetry.Lap],0)>0,isnull([DataCorePlugin.GameRawData.Telemetry.Lap],0),0)',
     UpdateHz=10, Samples=['888'], PreviewText='5', **manual)
draw('label', 'Qualifying TYRE label', (499, 194, 69, 32), Color='#D8DADC', Text='TYRE', Font=94, **quali)
draw('label', 'Manual Qualifying TYRE label', (499, 194, 69, 32), Color='#D8DADC', Text='TYRE', Font=94,
     **manual)
draw('value', 'Qualifying TYRE', (569, 190, 88, 40), Font=22, Align='right', Background='#101112',
     Bind=d.formula('qualifying-tyre.ncalc'), Format='text', UpdateHz=10, Samples=['WET'], PreviewText='DRY',
     **quali)
draw('value', 'Manual Qualifying TYRE', (569, 190, 88, 40), Font=22, Align='right', Background='#101112',
     Bind=d.formula('qualifying-tyre.ncalc'), Format='text', UpdateHz=10, Samples=['WET'], PreviewText='DRY',
     **manual)
draw('box', 'Telltales frame', (668, 109, 71, 160), Color='#515355', Fill='#101112', Border=1)

# Auxiliary controls
draw('box', 'Auxiliaries frame', (497, 293, 244, 73), Color='#515355', Fill='#101112', Border=1)
draw('image', 'Wiper idle', (516, 309, 36, 36), Image='wiper-idle', MaxColors=4, **in_car)
draw('image', 'FAN label', (604, 315, 44, 16), Image='legend-fan-23-d8dadc', MaxColors=3)
draw('rect', 'FAN inactive', (604, 347, 21, 6), Color='#D8DADC')
draw('rect', 'FAN inactive', (627, 347, 21, 6), Color='#D8DADC')
draw('image', 'A/C label', (685, 314, 40, 18), Image='legend-a-c-23-d8dadc', MaxColors=3)
draw('rect', 'A/C inactive', (683, 347, 21, 6), Color='#D8DADC')
draw('rect', 'A/C inactive', (706, 347, 21, 6), Color='#D8DADC')
draw('image', 'Beam 0', (685, 118, 36, 36), Image='beam-on', MaxColors=4, **beam)
draw('image', 'Wiper active', (516, 309, 36, 36), Image='wiper-on', MaxColors=4, **wiper)

# RACE1 timing strip and consumption
draw('box', 'Brake balance key', (2, 382, 77, 75), Color='#515355', Fill='#141516', Border=2, Radius=4,
     **race)
draw('image', 'Brake balance light', (4, 384, 73, 30), Image='plate-77-30', MaxColors=3, Block=3, **race)
draw('rect', 'Brake balance divider', (9, 414, 63, 1), Color='#95979A', **race)
draw('image', 'Brake balance label', (6, 391, 69, 14), Image='legend-brkbal-19-d8dadc', MaxColors=3, Block=2,
     **race)
draw('value', 'Brake balance', (5, 415, 71, 40), Font=22, Align='center', Background='#141516',
     Bind='brakeBias', Format='0.0', UpdateHz=10, Samples=['88.8'], PreviewText='58.1', **race)
draw('box', 'Compound key', (81, 382, 84, 75), Color='#515355', Fill='#141516', Border=2, Radius=4, **race)
draw('image', 'Compound light', (83, 384, 80, 13), Image='plate-84-13', MaxColors=3, Block=3, **race)
draw('value', 'Compound', (84, 398, 78, 40), Font=22, Align='center', Background='#141516',
     Bind=d.formula('qualifying-tyre.ncalc'), Format='text', UpdateHz=10, Samples=['WET'], PreviewText='DRY',
     **race)
draw('box', 'Last key', (167, 382, 141, 75), Color='#515355', Fill='#141516', Border=2, Radius=4, **race)
draw('image', 'Last light', (169, 384, 137, 30), Image='plate-141-30', MaxColors=3, Block=3, **race)
draw('rect', 'Last divider', (181, 414, 113, 1), Color='#95979A', **race)
draw('label', 'Last label', (170, 382, 135, 32), Color='#D8DADC', Text='LAP OLD', Font=94, Align='center',
     **race)
draw('value', 'Last', (170, 415, 135, 40), Font=22, Align='center', Background='#141516', Bind='lastLapTime',
     Format='time:mm\\:ss\\:ff', UpdateHz=10, Empty='00:01:00', Samples=['88:88:88'], PreviewText='07:57:02',
     **race)
draw('box', 'Delta key', (310, 382, 164, 75), Color='#515355', Fill='#141516', Border=2, Radius=4,
     ColorBind='temerarioDeltaSign',
     ColorStops=[{'Value': -1.0, 'Color': '#196817'}, {'Value': 0.0, 'Color': '#141516'},
                 {'Value': 1.0, 'Color': '#8C1D22'}], **race)
draw('rect', 'Delta light shade 0', (312, 384, 160, 5), Color='#464746', ColorBind='temerarioDeltaSign',
     ColorStops=[{'Value': -1.0, 'Color': '#092408'}, {'Value': 0.0, 'Color': '#464746'},
                 {'Value': 1.0, 'Color': '#340F13'}], **race)
draw('rect', 'Delta light shade 1', (312, 389, 160, 5), Color='#363839', ColorBind='temerarioDeltaSign',
     ColorStops=[{'Value': -1.0, 'Color': '#0B300A'}, {'Value': 0.0, 'Color': '#363839'},
                 {'Value': 1.0, 'Color': '#441215'}], **race)
draw('rect', 'Delta light shade 2', (312, 394, 160, 5), Color='#2A2C2C', ColorBind='temerarioDeltaSign',
     ColorStops=[{'Value': -1.0, 'Color': '#0F3C0F'}, {'Value': 0.0, 'Color': '#2A2C2C'},
                 {'Value': 1.0, 'Color': '#501316'}], **race)
draw('rect', 'Delta light shade 3', (312, 399, 160, 5), Color='#202224', ColorBind='temerarioDeltaSign',
     ColorStops=[{'Value': -1.0, 'Color': '#114811'}, {'Value': 0.0, 'Color': '#202224'},
                 {'Value': 1.0, 'Color': '#5F1719'}], **race)
draw('rect', 'Delta light shade 4', (312, 404, 160, 5), Color='#191B1C', ColorBind='temerarioDeltaSign',
     ColorStops=[{'Value': -1.0, 'Color': '#155315'}, {'Value': 0.0, 'Color': '#191B1C'},
                 {'Value': 1.0, 'Color': '#701A1D'}], **race)
draw('rect', 'Delta light shade 5', (312, 409, 160, 5), Color='#151617', ColorBind='temerarioDeltaSign',
     ColorStops=[{'Value': -1.0, 'Color': '#185F15'}, {'Value': 0.0, 'Color': '#151617'},
                 {'Value': 1.0, 'Color': '#801C20'}], **race)
draw('rect', 'Delta divider', (326, 414, 132, 1), Color='#95979A', **race)
draw('label', 'Delta label', (313, 382, 158, 32), Color='#D8DADC', Text='GAIN/LOSS', Font=94, Align='center',
     **race)
draw('value', 'Delta', (313, 415, 158, 40), Font=22, Align='center', Bind='temerarioGainLoss', Format='text',
     Empty='000:00', PositiveColor='#FF442F', NegativeColor='#81D64A',
     Samples=['-888:88', '888:88', '000:00'], PreviewText='-0.12', **race)
draw('box', 'Predicted key', (476, 382, 141, 75), Color='#515355', Fill='#141516', Border=2, Radius=4,
     **race)
draw('image', 'Predicted light', (478, 384, 137, 30), Image='plate-141-30', MaxColors=3, Block=3, **race)
draw('rect', 'Predicted divider', (490, 414, 113, 1), Color='#95979A', **race)
draw('label', 'Predicted label', (479, 382, 135, 32), Color='#D8DADC', Text='LAP PRED', Font=94,
     Align='center', **race)
draw('value', 'Predicted', (479, 415, 135, 40), Font=22, Align='center', Background='#141516',
     Bind='temerarioPredictedLap', Format='time:mm\\:ss\\:ff', UpdateHz=20, Empty='00:01:00',
     Samples=['88:88:88'], PreviewText='07:57:02', **race)
draw('box', 'Consumption key', (619, 382, 86, 75), Color='#946015', Fill='#EFAB25', Border=2, Radius=4,
     **race)
draw('image', 'Consumption light', (621, 384, 82, 30), Image='plate-86-30', MaxColors=3, Block=3, **race)
draw('rect', 'Consumption divider', (627, 414, 70, 1), Color='#FFDE88', **race)
draw('label', 'Consumption label', (622, 382, 80, 32), Color='#000000', Text='CONS', Font=94, Align='center',
     **race)
draw('value', 'Consumption', (622, 415, 80, 40), Color='#000000', Font=22, Align='center',
     Background='#EFAB25', Bind=d.formula('consumption.js', reading='used>0 && used<200?used:root.spent'),
     Format='0.0', UpdateHz=10, Samples=['88.8'], PreviewText='2.9', **race)
draw('box', 'Lap key', (707, 382, 81, 75), Color='#515355', Fill='#141516', Border=2, Radius=4, **race)
draw('image', 'Lap light', (709, 384, 77, 30), Image='plate-81-30', MaxColors=3, Block=3, **race)
draw('rect', 'Lap divider', (715, 414, 65, 1), Color='#95979A', **race)
draw('label', 'Lap label', (710, 382, 75, 32), Color='#D8DADC', Text='LAP', Font=94, Align='center', **race)
draw('value', 'Lap', (710, 415, 75, 40), Font=22, Align='center', Background='#141516',
     Bind='ncalc:if(isnull([DataCorePlugin.GameRawData.Telemetry.Lap],0)>0,isnull([DataCorePlugin.GameRawData.Telemetry.Lap],0),0)',
     UpdateHz=10, Samples=['888'], PreviewText='5', **race)

# QUALI timing on both automatic and manual pages
draw('box', 'Qualifying LAP OLD key', (3, 382, 259, 75), Color='#515355', Fill='#141516', Border=2, Radius=4,
     **quali)
draw('box', 'Manual Qualifying LAP OLD key', (3, 382, 259, 75), Color='#515355', Fill='#141516', Border=2,
     Radius=4, **manual)
draw('image', 'Qualifying LAP OLD light', (5, 384, 255, 30), Image='plate-259-30', MaxColors=3, Block=3,
     **quali)
draw('image', 'Manual Qualifying LAP OLD light', (5, 384, 255, 30), Image='plate-259-30', MaxColors=3,
     Block=3, **manual)
draw('rect', 'Qualifying LAP OLD divider', (28, 414, 209, 1), Color='#95979A', **quali)
draw('rect', 'Manual Qualifying LAP OLD divider', (28, 414, 209, 1), Color='#95979A', **manual)
draw('label', 'Qualifying LAP OLD label', (6, 382, 253, 32), Color='#D8DADC', Text='LAP OLD', Font=94,
     Align='center', **quali)
draw('label', 'Manual Qualifying LAP OLD label', (6, 382, 253, 32), Color='#D8DADC', Text='LAP OLD', Font=94,
     Align='center', **manual)
draw('value', 'Qualifying LAP OLD', (6, 415, 253, 40), Font=116, Align='center', Background='#141516',
     Bind='lastLapTime', Format='time:mm\\:ss\\:ff', UpdateHz=10, Empty='00:01:00', Samples=['88:88:88'],
     PreviewText='07:57:02', **quali)
draw('value', 'Manual Qualifying LAP OLD', (6, 415, 253, 40), Font=116, Align='center', Background='#141516',
     Bind='lastLapTime', Format='time:mm\\:ss\\:ff', UpdateHz=10, Empty='00:01:00', Samples=['88:88:88'],
     PreviewText='07:57:02', **manual)
draw('box', 'Qualifying GAIN/LOSS key', (265, 382, 259, 75), Color='#515355', Fill='#141516', Border=2,
     Radius=4, ColorBind='temerarioDeltaSign',
     ColorStops=[{'Value': -1.0, 'Color': '#196817'}, {'Value': 0.0, 'Color': '#141516'},
                 {'Value': 1.0, 'Color': '#8C1D22'}], **quali)
draw('box', 'Manual Qualifying GAIN/LOSS key', (265, 382, 259, 75), Color='#515355', Fill='#141516',
     Border=2, Radius=4, ColorBind='temerarioDeltaSign',
     ColorStops=[{'Value': -1.0, 'Color': '#196817'}, {'Value': 0.0, 'Color': '#141516'},
                 {'Value': 1.0, 'Color': '#8C1D22'}], **manual)
draw('rect', 'Qualifying GAIN/LOSS light shade 0', (267, 384, 255, 5), Color='#464746',
     ColorBind='temerarioDeltaSign',
     ColorStops=[{'Value': -1.0, 'Color': '#092408'}, {'Value': 0.0, 'Color': '#464746'},
                 {'Value': 1.0, 'Color': '#340F13'}], **quali)
draw('rect', 'Qualifying GAIN/LOSS light shade 1', (267, 389, 255, 5), Color='#363839',
     ColorBind='temerarioDeltaSign',
     ColorStops=[{'Value': -1.0, 'Color': '#0B300A'}, {'Value': 0.0, 'Color': '#363839'},
                 {'Value': 1.0, 'Color': '#441215'}], **quali)
draw('rect', 'Qualifying GAIN/LOSS light shade 2', (267, 394, 255, 5), Color='#2A2C2C',
     ColorBind='temerarioDeltaSign',
     ColorStops=[{'Value': -1.0, 'Color': '#0F3C0F'}, {'Value': 0.0, 'Color': '#2A2C2C'},
                 {'Value': 1.0, 'Color': '#501316'}], **quali)
draw('rect', 'Qualifying GAIN/LOSS light shade 3', (267, 399, 255, 5), Color='#202224',
     ColorBind='temerarioDeltaSign',
     ColorStops=[{'Value': -1.0, 'Color': '#114811'}, {'Value': 0.0, 'Color': '#202224'},
                 {'Value': 1.0, 'Color': '#5F1719'}], **quali)
draw('rect', 'Qualifying GAIN/LOSS light shade 4', (267, 404, 255, 5), Color='#191B1C',
     ColorBind='temerarioDeltaSign',
     ColorStops=[{'Value': -1.0, 'Color': '#155315'}, {'Value': 0.0, 'Color': '#191B1C'},
                 {'Value': 1.0, 'Color': '#701A1D'}], **quali)
draw('rect', 'Qualifying GAIN/LOSS light shade 5', (267, 409, 255, 5), Color='#151617',
     ColorBind='temerarioDeltaSign',
     ColorStops=[{'Value': -1.0, 'Color': '#185F15'}, {'Value': 0.0, 'Color': '#151617'},
                 {'Value': 1.0, 'Color': '#801C20'}], **quali)
draw('rect', 'Manual Qualifying GAIN/LOSS light shade 0', (267, 384, 255, 5), Color='#464746',
     ColorBind='temerarioDeltaSign',
     ColorStops=[{'Value': -1.0, 'Color': '#092408'}, {'Value': 0.0, 'Color': '#464746'},
                 {'Value': 1.0, 'Color': '#340F13'}], **manual)
draw('rect', 'Manual Qualifying GAIN/LOSS light shade 1', (267, 389, 255, 5), Color='#363839',
     ColorBind='temerarioDeltaSign',
     ColorStops=[{'Value': -1.0, 'Color': '#0B300A'}, {'Value': 0.0, 'Color': '#363839'},
                 {'Value': 1.0, 'Color': '#441215'}], **manual)
draw('rect', 'Manual Qualifying GAIN/LOSS light shade 2', (267, 394, 255, 5), Color='#2A2C2C',
     ColorBind='temerarioDeltaSign',
     ColorStops=[{'Value': -1.0, 'Color': '#0F3C0F'}, {'Value': 0.0, 'Color': '#2A2C2C'},
                 {'Value': 1.0, 'Color': '#501316'}], **manual)
draw('rect', 'Manual Qualifying GAIN/LOSS light shade 3', (267, 399, 255, 5), Color='#202224',
     ColorBind='temerarioDeltaSign',
     ColorStops=[{'Value': -1.0, 'Color': '#114811'}, {'Value': 0.0, 'Color': '#202224'},
                 {'Value': 1.0, 'Color': '#5F1719'}], **manual)
draw('rect', 'Manual Qualifying GAIN/LOSS light shade 4', (267, 404, 255, 5), Color='#191B1C',
     ColorBind='temerarioDeltaSign',
     ColorStops=[{'Value': -1.0, 'Color': '#155315'}, {'Value': 0.0, 'Color': '#191B1C'},
                 {'Value': 1.0, 'Color': '#701A1D'}], **manual)
draw('rect', 'Manual Qualifying GAIN/LOSS light shade 5', (267, 409, 255, 5), Color='#151617',
     ColorBind='temerarioDeltaSign',
     ColorStops=[{'Value': -1.0, 'Color': '#185F15'}, {'Value': 0.0, 'Color': '#151617'},
                 {'Value': 1.0, 'Color': '#801C20'}], **manual)
draw('rect', 'Qualifying GAIN/LOSS divider', (290, 414, 209, 1), Color='#95979A', **quali)
draw('rect', 'Manual Qualifying GAIN/LOSS divider', (290, 414, 209, 1), Color='#95979A', **manual)
draw('label', 'Qualifying GAIN/LOSS label', (268, 382, 253, 32), Color='#D8DADC', Text='GAIN/LOSS', Font=94,
     Align='center', **quali)
draw('label', 'Manual Qualifying GAIN/LOSS label', (268, 382, 253, 32), Color='#D8DADC', Text='GAIN/LOSS',
     Font=94, Align='center', **manual)
draw('value', 'Qualifying GAIN/LOSS', (268, 415, 253, 40), Font=98, Align='center', Bind='temerarioGainLoss',
     Format='text', Empty='000:00', PositiveColor='#FF442F', NegativeColor='#81D64A',
     Samples=['-888:88', '888:88', '000:00'], PreviewText='-0.123', **quali)
draw('value', 'Manual Qualifying GAIN/LOSS', (268, 415, 253, 40), Font=98, Align='center',
     Bind='temerarioGainLoss', Format='text', Empty='000:00', PositiveColor='#FF442F',
     NegativeColor='#81D64A', Samples=['-888:88', '888:88', '000:00'], PreviewText='-0.123', **manual)
draw('box', 'Qualifying LAP PRED key', (527, 382, 259, 75), Color='#515355', Fill='#141516', Border=2,
     Radius=4, **quali)
draw('box', 'Manual Qualifying LAP PRED key', (527, 382, 259, 75), Color='#515355', Fill='#141516', Border=2,
     Radius=4, **manual)
draw('image', 'Qualifying LAP PRED light', (529, 384, 255, 30), Image='plate-259-30', MaxColors=3, Block=3,
     **quali)
draw('image', 'Manual Qualifying LAP PRED light', (529, 384, 255, 30), Image='plate-259-30', MaxColors=3,
     Block=3, **manual)
draw('rect', 'Qualifying LAP PRED divider', (552, 414, 209, 1), Color='#95979A', **quali)
draw('rect', 'Manual Qualifying LAP PRED divider', (552, 414, 209, 1), Color='#95979A', **manual)
draw('label', 'Qualifying LAP PRED label', (530, 382, 253, 32), Color='#D8DADC', Text='LAP PRED', Font=94,
     Align='center', **quali)
draw('label', 'Manual Qualifying LAP PRED label', (530, 382, 253, 32), Color='#D8DADC', Text='LAP PRED',
     Font=94, Align='center', **manual)
draw('value', 'Qualifying LAP PRED', (530, 415, 253, 40), Font=116, Align='center', Background='#141516',
     Bind='temerarioPredictedLap', Format='time:mm\\:ss\\:ff', UpdateHz=20, Empty='00:01:00',
     Samples=['88:88:88'], PreviewText='07:57:02', **quali)
draw('value', 'Manual Qualifying LAP PRED', (530, 415, 253, 40), Font=116, Align='center',
     Background='#141516', Bind='temerarioPredictedLap', Format='time:mm\\:ss\\:ff', UpdateHz=20,
     Empty='00:01:00', Samples=['88:88:88'], PreviewText='07:57:02', **manual)

# Limiter page, independent of pit lane entry
draw('rect', 'Pit background', (0, 0, 790, 460), Color='#000000', **pit)
draw('gradient', 'Pit flag', (636, 9, 132, 45), Color='#582039', Border=1, Radius=5,
     Colors=['#200F19', '#AC205C'], **pit)
draw('label', 'Pit label', (638, 10, 128, 44), Text='PIT', Font=96, Align='center', **pit)
draw('rect', 'Pit consumption frame', (47, 95, 122, 98), Color='#515355', **pit)
draw('rect', 'Pit consumption inset', (48, 96, 120, 96), Color='#101112', **pit)
draw('image', 'Pit use label', (68, 106, 79, 18), Image='legend-fcons-26-d8dadc', MaxColors=3, Block=2,
     **pit)
draw('rect', 'Consumption line', (48, 136, 120, 1), Color='#515355', **pit)
draw('value', 'Pit consumption', (49, 138, 118, 52), Font=110, Align='center', Background='#101112',
     Bind=d.formula('consumption.js', reading='used>0 && used<200?used:root.spent'), Format='0.0',
     UpdateHz=10, Samples=['88.8'], PreviewText='0.0', **pit)
draw('rect', 'Pit tyres frame', (47, 196, 244, 174), Color='#515355', **pit)
draw('rect', 'Pit tyres inset', (48, 197, 242, 172), Color='#101112', **pit)
draw('image', 'Pit tyres label', (129, 205, 80, 19), Image='legend-tyres-27-d8dadc', MaxColors=3, Block=2,
     **pit)
draw('rect', 'Pit tyres heading', (48, 234, 242, 1), Color='#515355', **pit)
draw('rect', 'Pit tyres rows', (48, 302, 242, 1), Color='#515355', **pit)
draw('rect', 'Pit tyres columns', (169, 235, 1, 134), Color='#515355', **pit)
draw('value', 'Pit tyres FrontLeft temp', (51, 236, 60, 32), Color='#22C0CB',
     ColorBind='ncalc:[TyreTemperatureFrontLeft]',
     ColorStops=[{'Value': 59.99, 'Color': '#22C0CB'}, {'Value': 60.0, 'Color': '#81D64A'}], Font=101,
     Background='#101112', Bind='ncalc:[TyreTemperatureFrontLeft]', UpdateHz=2, Samples=['188'],
     PreviewText='34', **pit)
draw('value', 'Pit tyres FrontLeft bar', (69, 269, 95, 32), Color='#22C0CB', Font=101, Align='center',
     Background='#101112', Bind=d.formula('pressure.ncalc', corner='FrontLeft'), Format='0.00', UpdateHz=2,
     Samples=['2.88'], PreviewText='1.59', **pit)
draw('value', 'Pit tyres FrontRight temp', (227, 236, 60, 32), Color='#22C0CB',
     ColorBind='ncalc:[TyreTemperatureFrontRight]',
     ColorStops=[{'Value': 59.99, 'Color': '#22C0CB'}, {'Value': 60.0, 'Color': '#81D64A'}], Font=101,
     Align='right', Background='#101112', Bind='ncalc:[TyreTemperatureFrontRight]', UpdateHz=2,
     Samples=['188'], PreviewText='34', **pit)
draw('value', 'Pit tyres FrontRight bar', (174, 269, 95, 32), Color='#22C0CB', Font=101, Align='center',
     Background='#101112', Bind=d.formula('pressure.ncalc', corner='FrontRight'), Format='0.00', UpdateHz=2,
     Samples=['2.88'], PreviewText='1.59', **pit)
draw('value', 'Pit tyres RearLeft temp', (51, 336, 60, 32), Color='#22C0CB',
     ColorBind='ncalc:[TyreTemperatureRearLeft]',
     ColorStops=[{'Value': 59.99, 'Color': '#22C0CB'}, {'Value': 60.0, 'Color': '#81D64A'}], Font=101,
     Background='#101112', Bind='ncalc:[TyreTemperatureRearLeft]', UpdateHz=2, Samples=['188'],
     PreviewText='34', **pit)
draw('value', 'Pit tyres RearLeft bar', (69, 303, 95, 32), Color='#22C0CB', Font=101, Align='center',
     Background='#101112', Bind=d.formula('pressure.ncalc', corner='RearLeft'), Format='0.00', UpdateHz=2,
     Samples=['2.88'], PreviewText='1.59', **pit)
draw('value', 'Pit tyres RearRight temp', (227, 336, 60, 32), Color='#22C0CB',
     ColorBind='ncalc:[TyreTemperatureRearRight]',
     ColorStops=[{'Value': 59.99, 'Color': '#22C0CB'}, {'Value': 60.0, 'Color': '#81D64A'}], Font=101,
     Align='right', Background='#101112', Bind='ncalc:[TyreTemperatureRearRight]', UpdateHz=2,
     Samples=['188'], PreviewText='34', **pit)
draw('value', 'Pit tyres RearRight bar', (174, 303, 95, 32), Color='#22C0CB', Font=101, Align='center',
     Background='#101112', Bind=d.formula('pressure.ncalc', corner='RearRight'), Format='0.00', UpdateHz=2,
     Samples=['2.88'], PreviewText='1.59', **pit)

# Speed, limit, RPM and gear
draw('rect', 'Pit speed frame', (305, 50, 177, 155), Color='#515355', **pit)
draw('rect', 'Pit speed shade 0', (306, 51, 175, 33), Color='#27292C', ColorBind='pitSpeedDelta',
     ColorStops=[{'Value': 0.19999, 'Color': '#193E18'}, {'Value': 0.2, 'Color': '#60133B'}], **pit)
draw('rect', 'Pit speed shade 1', (306, 84, 175, 76), Color='#27292C', ColorBind='pitSpeedDelta',
     ColorStops=[{'Value': 0.19999, 'Color': '#205E21'}, {'Value': 0.2, 'Color': '#861956'}], **pit)
draw('rect', 'Pit speed shade 2', (306, 160, 175, 44), Color='#27292C', ColorBind='pitSpeedDelta',
     ColorStops=[{'Value': 0.19999, 'Color': '#236522'}, {'Value': 0.2, 'Color': '#961B62'}], **pit)
draw('rect', 'Pit speed panel 3', (306, 51, 3, 153), Color='#27292C', ColorBind='pitSpeedDelta',
     ColorStops=[{'Value': 0.19999, 'Color': '#173F17'}, {'Value': 0.2, 'Color': '#541035'}], **pit)
draw('rect', 'Pit speed panel 4', (478, 51, 3, 153), Color='#27292C', ColorBind='pitSpeedDelta',
     ColorStops=[{'Value': 0.19999, 'Color': '#173F17'}, {'Value': 0.2, 'Color': '#541035'}], **pit)
draw('rect', 'Pit speed panel 5', (309, 51, 3, 153), Color='#27292C', ColorBind='pitSpeedDelta',
     ColorStops=[{'Value': 0.19999, 'Color': '#1C501C'}, {'Value': 0.2, 'Color': '#631342'}], **pit)
draw('rect', 'Pit speed panel 6', (475, 51, 3, 153), Color='#27292C', ColorBind='pitSpeedDelta',
     ColorStops=[{'Value': 0.19999, 'Color': '#1C501C'}, {'Value': 0.2, 'Color': '#631342'}], **pit)
draw('value', 'Pit speed', (316, 84, 155, 76), Font=122, Align='center', Bind='speed', UpdateHz=20,
     Empty='0', Samples=['388'], PreviewText='0', **pit)
draw('value', 'Pit limit', (316, 160, 155, 44), Font=96, Align='center', Bind='pitSpeedLimit', UpdateHz=10,
     Samples=['188'], PreviewText='60', **pit)
draw('value', 'Pit RPM', (316, 51, 155, 33), Font=101, Align='center', Bind='rpm', UpdateHz=20,
     Samples=['18888'], PreviewText='5556', **pit)
draw('box', 'Pit gear well', (305, 210, 177, 157), Color='#515355', Fill='#141516', Border=2, Radius=6,
     **pit)
draw('gradient', 'Pit gear light', (308, 212, 171, 16), Colors=['#434647', '#303234', '#242526', '#141516'],
     **pit)
draw('gradient', 'Pit gear base', (308, 360, 171, 5), Colors=['#141516', '#08090A'], **pit)
draw('value', 'Pit gear', (315, 229, 157, 119), Font=117, Align='center', Background='#141516',
     Bind='gearText', Format='text', Empty='N', Samples=['8', 'N', 'R'], PreviewText='N', **pit)

# Auxiliary controls and selectors in PIT
draw('rect', 'Pit Telltales frame', (668, 109, 71, 160), Color='#515355', **pit)
draw('rect', 'Pit Telltales inset', (669, 110, 69, 158), Color='#101112', **pit)
draw('rect', 'Pit Auxiliaries frame', (497, 293, 244, 73), Color='#515355', **pit)
draw('rect', 'Pit Auxiliaries inset', (498, 294, 242, 71), Color='#101112', **pit)
draw('image', 'Pit Wiper idle', (516, 309, 36, 36), Image='wiper-idle', MaxColors=4, **pit)
draw('image', 'Pit FAN label', (604, 315, 44, 16), Image='legend-fan-23-d8dadc', MaxColors=3, Block=2, **pit)
draw('rect', 'Pit FAN inactive', (604, 347, 21, 6), Color='#D8DADC', **pit)
draw('rect', 'Pit FAN inactive', (627, 347, 21, 6), Color='#D8DADC', **pit)
draw('image', 'Pit A/C label', (685, 314, 40, 18), Image='legend-a-c-23-d8dadc', MaxColors=3, Block=2, **pit)
draw('rect', 'Pit A/C inactive', (683, 347, 21, 6), Color='#D8DADC', **pit)
draw('rect', 'Pit A/C inactive', (706, 347, 21, 6), Color='#D8DADC', **pit)
draw('image', 'Pit Beam 0', (685, 118, 36, 36), Image='beam-on', MaxColors=4, **pit_beam)
draw('image', 'Pit Wiper active', (516, 309, 36, 36), Image='wiper-on', MaxColors=4, **pit_wiper)
draw('box', 'Pit TCLAT key', (3, 382, 75, 75), Color='#515355', Fill='#141516', Border=2, Radius=5, **pit)
draw('rect', 'Pit TCLAT divider', (10, 411, 61, 1), Color='#95979A', **pit)
draw('image', 'Pit TCLAT face', (5, 384, 71, 27), Image='key-tclat-75-29', MaxColors=2, Block=2, **pit)
draw('value', 'Pit TCLAT', (7, 413, 67, 41), ColorBind='tcActive',
     ColorStops=[{'Value': 0.0, 'Color': '#FFFFFF'}, {'Value': 1.0, 'Color': '#EFAB25'}], Font=22,
     Align='center', Background='#141516', Bind='tcLevel', Samples=['88'], PreviewText='4', **pit)
draw('box', 'Pit ABS key', (80, 382, 76, 75), Color='#515355', Fill='#141516', Border=2, Radius=5, **pit)
draw('rect', 'Pit ABS divider', (87, 411, 62, 1), Color='#95979A', **pit)
draw('image', 'Pit ABS face', (82, 384, 72, 27), Image='key-abs-76-29', MaxColors=2, Block=2, **pit)
draw('box', 'Pit ABS warning key', (80, 382, 76, 75), Color='#946015', Fill='#EFAB25', Border=2, Radius=5,
     **pit_abs)
draw('rect', 'Pit ABS warning divider', (87, 411, 62, 1), Color='#FFDE88', **pit_abs)
draw('image', 'Pit ABS warning face', (82, 384, 72, 27), Image='key-abs-76-29-on', MaxColors=2, Block=2,
     **pit_abs)
draw('value', 'Pit ABS', (84, 413, 68, 41), Font=22, Align='center', Bind='absLevel', Samples=['88'],
     PreviewText='4', **pit)
draw('box', 'Pit APS key', (632, 382, 76, 75), Color='#515355', Fill='#141516', Border=2, Radius=5, **pit)
draw('rect', 'Pit APS divider', (639, 411, 62, 1), Color='#95979A', **pit)
draw('image', 'Pit APS face', (634, 384, 72, 27), Image='key-aps-76-29', MaxColors=2, Block=2, **pit)
draw('value', 'Pit APS', (636, 413, 68, 41), Font=22, Align='center', Background='#141516',
     Bind='prop:DataCorePlugin.GameRawData.Telemetry.dcThrottleShape', Samples=['88'], PreviewText='1',
     **pit)
draw('box', 'Pit TCGRIP key', (710, 382, 77, 75), Color='#515355', Fill='#141516', Border=2, Radius=5, **pit)
draw('rect', 'Pit TCGRIP divider', (717, 411, 63, 1), Color='#95979A', **pit)
draw('image', 'Pit TCGRIP face', (712, 384, 73, 27), Image='key-tcgrip-77-29', MaxColors=2, Block=2, **pit)
draw('value', 'Pit TCGRIP', (714, 413, 69, 41), ColorBind='tcActive',
     ColorStops=[{'Value': 0.0, 'Color': '#FFFFFF'}, {'Value': 1.0, 'Color': '#EFAB25'}], Font=22,
     Align='center', Background='#141516', Bind='tcLevel', Samples=['88'], PreviewText='4', **pit)
draw('box', 'Pit ID key', (286, 382, 74, 75), Color='#515355', Fill='#141516', Border=2, Radius=5, **pit)
draw('image', 'Pit ID face', (288, 384, 70, 12), Image='key-74-14', MaxColors=2, Block=2, **pit)
draw('value', 'Pit set', (288, 404, 70, 32), Font=101, Align='center', Background='#141516',
     Bind='prop:DataCorePlugin.GameRawData.Telemetry.PlayerTireCompound', Format="'ID '0", UpdateHz=10,
     Samples=['ID 0'], PreviewText='ID 0', **pit)
d.badge("Pit badge", 395, 389, 57, "lamborghini", **pit)
draw('box', 'Pit compound key', (431, 382, 74, 75), Color='#515355', Fill='#141516', Border=2, Radius=5,
     **pit)
draw('image', 'Pit compound face', (433, 384, 70, 12), Image='key-74-14', MaxColors=2, Block=2, **pit)
draw('value', 'Pit compound', (433, 404, 70, 32), Font=101, Align='center', Background='#141516',
     Bind=d.formula('qualifying-tyre.ncalc'), Format='text', UpdateHz=10, Samples=['WET'], PreviewText='DRY',
     **pit)

# Keep the power masks above every data field and popup.
d.startup("LAMBORGHINI", "TEMERARIO GT3", logo="lamborghini", car="tem")
d.save()
