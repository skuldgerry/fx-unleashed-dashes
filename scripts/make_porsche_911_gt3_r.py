#!/usr/bin/env python3
"""Porsche 911 GT3 R (992) for iRacing on the FX Pro. The active area is 790 x 460.

Instrument faces are in faces/911. The formulas in bindings/911 are embedded at build time.
The driver only needs the exported JSON file.
"""
from gt3 import Panel, when


d = Panel('911', 'porsche-911-gt3-r-iracing',
          'iRacing - Porsche 911 GT3 R (992)',
          'RACE 1, RACE 2 and a lap and delta view. Directional brake balance, fuel and tyre '
          'alerts. Pressures in psi.',
          native=True, pages=['iRacing', 'RACE 1', 'Lap + delta'])
d.source_credit = 'iRacing version by Skuldgerry. Original LMU reference: Redadeg\'s SimHub dash "LMGT3 Porsche 911 GT3 R - standard size DDU", https://lmu-dashboards.com'
d.page_sets = [{'Name': 'Fuel warning', 'Pages': ['On', 'Off']},
               {'Name': 'Tyre warning', 'Pages': ['On', 'Off']}]
draw = d.draw

manufacturer = when('ncalc:isnull([EngineIgnitionOn],1)>0', preview=True)
page_r2 = when(['page:0',
       'ncalc:!(isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],1)=0)',
       'ncalc:!(isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],1)=2)'], preview=True)
page_a1 = when(['page:0',
       'ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],1)=0'])
page_m1 = when('page:1')
wipers = when(d.formula('wipers-visible.ncalc'))
high_beams_l = when(['headlightFlashOnScreen', d.formula('high-beams-l-visible-2.js')])
fuel_labels_panel = dict(Visible=['page:0', 'ncalc:!(isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],1)=2)'])
laptime_title = when(['ncalc:isnull([EngineIgnitionOn],1)>0',
       'page:0',
       'ncalc:!(isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],1)=2)'], preview=True)
delta_gain = when([d.formula('delta-gain-visible-1.ncalc'),
       'page:0',
       'ncalc:!(isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],1)=2)'])
delta_initial = when(['ncalc:not (isnull([DataCorePlugin.GameRawData.Telemetry.LapDeltaToSessionOptimalLap_OK],false))',
       'page:0',
       'ncalc:!(isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],1)=2)'], preview=True)
delta_loss = when([d.formula('delta-loss-visible-1.ncalc'),
       'page:0',
       'ncalc:!(isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],1)=2)'])
r1_manual_laptime_title = when(['ncalc:isnull([EngineIgnitionOn],1)>0', 'page:1'])
r1_manual_delta_gain = when([d.formula('delta-gain-visible-1.ncalc'), 'page:1'])
r1_manual_delta_initial = when(['ncalc:not (isnull([DataCorePlugin.GameRawData.Telemetry.LapDeltaToSessionOptimalLap_OK],false))',
       'page:1'])
r1_manual_delta_loss = when([d.formula('delta-loss-visible-1.ncalc'), 'page:1'])
m1_captions = when(['page:1', 'ncalc:true'])
lap_view_laptime_header = when(['page:0',
       'ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],1)=2'])
manual_lap_view_laptime_header = when('page:2')
fuel_low_panel = when(['page2:0', d.formula('fuel-low-panel-visible-2.ncalc')])
flat_tyre_panel = when(['page3:0', d.formula('flat-tyre-panel-visible-2.ncalc')])
bb_highlight = when(d.formula('bb-highlight-visible.ncalc'))
bb_scale = when(d.formula('bb-scale-visible.ncalc'))
bb_front = when([d.formula('bb-scale-visible.ncalc'),
       'ncalc:(isnull([DataCorePlugin.GameRawData.Telemetry.dcBrakeBias],isnull([BrakeBias],50.0))-50.0)>=0.05'])
bb_back = when([d.formula('bb-scale-visible.ncalc'),
       'ncalc:(isnull([DataCorePlugin.GameRawData.Telemetry.dcBrakeBias],isnull([BrakeBias],50.0))-50.0)<=-0.05'])
yellow_flag_4 = when('ncalc:[Flag_Yellow]=1')
green_flag_4 = when('ncalc:[Flag_Green]=1')
blue_flag_4 = when('ncalc:[Flag_Blue]=1')
pit_base = when('pitLimiter')

# Automatic and manual pages
draw('label', 'Manufacturer', (155, 0, 480, 53), Text='PORSCHE', Font=110, Align='center', Color='#F1F4F7',
     **manufacturer)
draw('image', 'Page R2', (5, 72, 86, 33), Image='page-r2', MaxColors=4, Block=2, **page_r2)
draw('image', 'Page A1', (5, 72, 86, 33), Image='page-a1', MaxColors=4, Block=2, **page_a1)
draw('image', 'Page M1', (5, 72, 86, 33), Image='page-a1', MaxColors=4, Block=2, **page_m1)
draw('image', 'Headlamps', (108, 75, 31, 26), Image='headlamps', MaxColors=4, Block=2, **manufacturer)
draw('image', 'Wipers', (155, 78, 32, 20), Image='wipers', MaxColors=4, Block=2, **wipers)
draw('image', 'High beams L', (157, 19, 16, 16), Image='high-beams-l', Block=2, **high_beams_l)
draw('image', 'High beams R', (617, 19, 16, 16), Image='high-beams-l', Block=2, **high_beams_l)

# Speed and controls
draw('box', 'Speed rim', (302, 57, 184, 64), Color='#536260', Fill='#000000', Border=3, Radius=6)
draw('value', 'Speed', (307, 61, 174, 55), Color='#F4F5F5', Font=100, Align='center', Background='#000000',
     Bind='speed', UpdateHz=30, Empty='0', Samples=['388'], PreviewText='215')
draw('box', 'Lap counter rim', (507, 64, 114, 46), Color='#536260', Fill='#000000', Border=3, Radius=6)
draw('rect', 'Lap tab', (510, 67, 49, 40), Color='#536260')
draw('image', 'Lap title', (510, 69, 49, 36), Image='lap-title', MaxColors=4, Block=2, **manufacturer)
draw('value', 'Lap number', (561, 68, 54, 38), Color='#F4F5F5', Font=101, Align='center',
     Background='#000000', Bind='prop:DataCorePlugin.GameRawData.Telemetry.Lap', UpdateHz=10, Empty='0',
     Samples=['888'], PreviewText='2')
draw('box', 'Compound rim', (712, 56, 76, 62), Color='#1196BC', Fill='#000000', Border=3, Radius=6)
draw('value', 'Compound', (715, 60, 70, 53), Color='#F4F5F5', Font=101, Align='center', Background='#000000',
     Bind=d.formula('compound.ncalc'), Format='text', UpdateHz=2, Samples=['DRY', 'WET'], PreviewText='DRY')
draw('box', 'Box MAP', (0, 123, 96, 48), Color='#A9BA30', Fill='#000000', Border=3, Radius=5)
draw('image', 'Title MAP', (5, 130, 53, 34), Image='title-map', MaxColors=4, Block=2, **manufacturer)
draw('value', 'Level MAP', (59, 129, 32, 36), Color='#F4F5F5', Font=101, Align='center',
     Background='#000000', Bind='ncalc:if(isnull([EngineMap],-1)>0,[EngineMap],4)', UpdateHz=10,
     Samples=['12'], PreviewText='4')
draw('box', 'Box AC', (0, 172, 96, 48), Color='#1196BC', Fill='#000000', Border=3, Radius=5)
draw('image', 'Title AC', (5, 179, 53, 34), Image='title-ac', MaxColors=4, Block=2, **manufacturer)
draw('image', 'Reference AC', (59, 178, 32, 36), Image='reference-ac', MaxColors=4, Block=2, **manufacturer)
draw('box', 'Box THR', (0, 221, 96, 48), Color='#E59800', Fill='#000000', Border=3, Radius=5)
draw('image', 'Title THR', (5, 228, 53, 34), Image='title-thr', MaxColors=4, Block=2, **manufacturer)
draw('value', 'Level THR', (59, 227, 32, 36), Color='#F4F5F5', Font=101, Align='center',
     Background='#000000', Bind='prop:DataCorePlugin.GameRawData.Telemetry.dcThrottleShape', UpdateHz=10,
     Samples=['12'], PreviewText='3')
draw('box', 'Box FC1', (0, 270, 96, 48), Color='#C6C8CE', Fill='#000000', Border=3, Radius=5)
draw('image', 'Title FC1', (5, 277, 53, 34), Image='title-fc1', MaxColors=4, Block=2, **manufacturer)
draw('image', 'Reference FC1', (59, 276, 32, 36), Image='reference-fc1', MaxColors=4, Block=2,
     **manufacturer)
draw('box', 'Box TC-LA', (97, 329, 97, 49), Color='#B7101C', Fill='#000000', Border=3, Radius=6)
draw('image', 'Title TC-LA', (101, 335, 59, 37), Image='title-tc-la', MaxColors=4, Block=2, **manufacturer)
draw('value', 'Level TC-LA', (161, 335, 29, 37), Color='#F4F5F5', Font=107, Align='center',
     Background='#000000', Bind='tcLevel', Samples=['12'], PreviewText='3')
draw('box', 'Box TC-LO', (198, 329, 98, 49), Color='#66AF19', Fill='#000000', Border=3, Radius=6)
draw('image', 'Title TC-LO', (202, 335, 59, 37), Image='title-tc-lo', MaxColors=4, Block=2, **manufacturer)
draw('value', 'Level TC-LO', (262, 335, 29, 37), Color='#F4F5F5', Font=107, Align='center',
     Background='#000000', Bind='tcLevel', Samples=['12'], PreviewText='3')
draw('box', 'Box ABS', (149, 385, 98, 49), Color='#046DE8', Fill='#000000', Border=3, Radius=6)
draw('image', 'Title ABS', (153, 391, 59, 37), Image='title-abs', MaxColors=4, Block=2, **manufacturer)
draw('value', 'Level ABS', (213, 391, 29, 37), Color='#F4F5F5', Font=107, Align='center',
     Background='#000000', Bind='absLevel', Samples=['12'], PreviewText='3')
draw('box', 'Gear rim', (302, 122, 184, 196), Color='#536260', Fill='#000000', Border=3, Radius=6)

# Tyre status
draw('value', 'Gear', (308, 135, 172, 170), Color='#F4F5F5', Font=103, Align='center', Background='#000000',
     Bind='gearText', Format='text', Empty='N', Samples=['N', 'R', '6'], PreviewText='4')
draw('box', 'Tyres rim', (302, 319, 184, 140), Color='#E59800', Fill='#000000', Border=3, Radius=6)
draw('rect', 'Tyres horizontal', (305, 388, 178, 3), Color='#536260')
draw('rect', 'Tyres vertical', (393, 351, 3, 105), Color='#536260')
draw('box', 'Tyre cap', (361, 320, 66, 29), Color='#E59800', Fill='#E59800', Border=1, Radius=3)
draw('image', 'Tyre title', (362, 321, 64, 26), Image='tyre-title', MaxColors=4, Block=2, **manufacturer)
draw('value', 'Tyre temp FrontLeft', (307, 322, 42, 30), Color='#D6DCDB', Font=107, Align='center',
     Background='#000000', Bind='ncalc:[TyreTemperatureFrontLeft]', UpdateHz=2, Samples=['120'],
     PreviewText='46')
draw('value', 'Tyre psi FrontLeft', (309, 352, 81, 33), Color='#F4F5F5', Font=101, Align='center',
     Background='#000000', Bind=d.formula('tyre-psi-corner.ncalc', corner='FrontLeft'), Format='0.0',
     UpdateHz=2, Samples=['38.8'], PreviewText='23.0')
draw('value', 'Tyre temp FrontRight', (438, 322, 42, 30), Color='#D6DCDB', Font=107, Align='center',
     Background='#000000', Bind='ncalc:[TyreTemperatureFrontRight]', UpdateHz=2, Samples=['120'],
     PreviewText='46')
draw('value', 'Tyre psi FrontRight', (397, 352, 81, 33), Color='#F4F5F5', Font=101, Align='center',
     Background='#000000', Bind=d.formula('tyre-psi-corner.ncalc', corner='FrontRight'), Format='0.0',
     UpdateHz=2, Samples=['38.8'], PreviewText='23.0')
draw('value', 'Tyre temp RearLeft', (307, 426, 42, 30), Color='#D6DCDB', Font=107, Align='center',
     Background='#000000', Bind='ncalc:[TyreTemperatureRearLeft]', UpdateHz=2, Samples=['120'],
     PreviewText='46')
draw('value', 'Tyre psi RearLeft', (309, 392, 81, 33), Color='#F4F5F5', Font=101, Align='center',
     Background='#000000', Bind=d.formula('tyre-psi-corner.ncalc', corner='RearLeft'), Format='0.0',
     UpdateHz=2, Samples=['38.8'], PreviewText='23.0')
draw('value', 'Tyre temp RearRight', (438, 426, 42, 30), Color='#D6DCDB', Font=107, Align='center',
     Background='#000000', Bind='ncalc:[TyreTemperatureRearRight]', UpdateHz=2, Samples=['120'],
     PreviewText='46')
draw('value', 'Tyre psi RearRight', (397, 392, 81, 33), Color='#F4F5F5', Font=101, Align='center',
     Background='#000000', Bind=d.formula('tyre-psi-corner.ncalc', corner='RearRight'), Format='0.0',
     UpdateHz=2, Samples=['38.8'], PreviewText='23.0')
draw('box', 'Fuel rim', (97, 123, 204, 195), Color='#536260', Fill='#000000', Border=3, Radius=6)
draw('box', 'Timing rim', (487, 123, 223, 195), Color='#536260', Fill='#000000', Border=3, Radius=6)

# Driving times and delta
draw('rect', 'Fuel labels panel', (100, 126, 104, 189), Color='#536260', **fuel_labels_panel)
draw('rect', 'Time title band', (489, 126, 218, 27), Color='#536260', **fuel_labels_panel)
draw('image', 'Laptime title', (491, 126, 215, 27), Image='laptime-title', MaxColors=2, Block=3,
     **laptime_title)
draw('value', 'Last lap', (492, 158, 213, 66), Color='#F4F5F5', Font=126, Align='center',
     Background='#000000', Bind='lastLapTime', Format='time:mm\\:ss\\.ff', UpdateHz=5, Empty='00:01.00',
     Samples=['88:88.88'], PreviewText='07:57.02', **fuel_labels_panel)
draw('rect', 'Time middle band', (489, 226, 218, 28), Color='#536260', **fuel_labels_panel)
draw('rect', 'Split separator', (588, 245, 4, 70), Color='#536260', **fuel_labels_panel)
draw('image', 'Delta title', (491, 226, 96, 28), Image='delta-title', MaxColors=2, Block=3, **laptime_title)
draw('image', 'Prediction title', (592, 226, 114, 28), Image='prediction-title', MaxColors=2, Block=3,
     **laptime_title)
draw('rect', 'Delta gain', (490, 254, 98, 61), Color='#11950B', **delta_gain)
draw('value', 'Time Diff gain', (492, 262, 94, 44), Color='#F4F5F5', Font=101, Align='center',
     Background='#11950B', Bind=d.formula('time-diff-gain.ncalc'), Format='00.000', UpdateHz=5,
     Empty='40.000', Samples=['88.888'], PreviewText='00.354', **delta_gain)
draw('rect', 'Delta initial', (490, 254, 98, 61), Color='#000000', **delta_initial)
draw('value', 'Time Diff initial', (492, 262, 94, 44), Color='#F4F5F5', Font=101, Align='center',
     Background='#000000', Bind=d.formula('time-diff-gain.ncalc'), Format='00.000', UpdateHz=5,
     Empty='40.000', Samples=['88.888'], PreviewText='00.354', **delta_initial)
draw('rect', 'Delta loss', (490, 254, 98, 61), Color='#C51019', **delta_loss)
draw('value', 'Time Diff loss', (492, 262, 94, 44), Color='#F4F5F5', Font=101, Align='center',
     Background='#C51019', Bind=d.formula('time-diff-gain.ncalc'), Format='00.000', UpdateHz=5,
     Empty='40.000', Samples=['88.888'], PreviewText='00.354', **delta_loss)
draw('value', 'Prediction', (593, 261, 113, 47), Color='#F4F5F5', Font=101, Align='center',
     Background='#000000', Bind='predictedLapOrBest', Format='time:mm\\:ss\\.ff', UpdateHz=5,
     Empty='00:01.00', Samples=['88:88.88'], PreviewText='07:57.37', **fuel_labels_panel)

# Manual RACE 1 timing
draw('rect', 'R1 manual Fuel labels panel', (100, 126, 104, 189), Color='#536260', **page_m1)
draw('rect', 'R1 manual Time title band', (489, 126, 218, 27), Color='#536260', **page_m1)
draw('image', 'R1 manual Laptime title', (491, 126, 215, 27), Image='laptime-title', MaxColors=2, Block=3,
     **r1_manual_laptime_title)
draw('value', 'R1 manual Last lap', (492, 158, 213, 66), Color='#F4F5F5', Font=126, Align='center',
     Background='#000000', Bind='lastLapTime', Format='time:mm\\:ss\\.ff', UpdateHz=5, Empty='00:01.00',
     Samples=['88:88.88'], PreviewText='07:57.02', **page_m1)
draw('rect', 'R1 manual Time middle band', (489, 226, 218, 28), Color='#536260', **page_m1)
draw('rect', 'R1 manual Split separator', (588, 245, 4, 70), Color='#536260', **page_m1)
draw('image', 'R1 manual Delta title', (491, 226, 96, 28), Image='delta-title', MaxColors=2, Block=3,
     **r1_manual_laptime_title)
draw('image', 'R1 manual Prediction title', (592, 226, 114, 28), Image='prediction-title', MaxColors=2,
     Block=3, **r1_manual_laptime_title)
draw('rect', 'R1 manual Delta gain', (490, 254, 98, 61), Color='#11950B', **r1_manual_delta_gain)
draw('value', 'R1 manual Time Diff gain', (492, 262, 94, 44), Color='#F4F5F5', Font=101, Align='center',
     Background='#11950B', Bind=d.formula('time-diff-gain.ncalc'), Format='00.000', UpdateHz=5,
     Empty='40.000', Samples=['88.888'], PreviewText='00.354', **r1_manual_delta_gain)
draw('rect', 'R1 manual Delta initial', (490, 254, 98, 61), Color='#000000', **r1_manual_delta_initial)
draw('value', 'R1 manual Time Diff initial', (492, 262, 94, 44), Color='#F4F5F5', Font=101, Align='center',
     Background='#000000', Bind=d.formula('time-diff-gain.ncalc'), Format='00.000', UpdateHz=5,
     Empty='40.000', Samples=['88.888'], PreviewText='00.354', **r1_manual_delta_initial)
draw('rect', 'R1 manual Delta loss', (490, 254, 98, 61), Color='#C51019', **r1_manual_delta_loss)
draw('value', 'R1 manual Time Diff loss', (492, 262, 94, 44), Color='#F4F5F5', Font=101, Align='center',
     Background='#C51019', Bind=d.formula('time-diff-gain.ncalc'), Format='00.000', UpdateHz=5,
     Empty='40.000', Samples=['88.888'], PreviewText='00.354', **r1_manual_delta_loss)
draw('value', 'R1 manual Prediction', (593, 261, 113, 47), Color='#F4F5F5', Font=101, Align='center',
     Background='#000000', Bind='predictedLapOrBest', Format='time:mm\\:ss\\.ff', UpdateHz=5,
     Empty='00:01.00', Samples=['88:88.88'], PreviewText='08:02.65', **page_m1)

# Fuel and water readings
draw('value', 'R2 Fuel used', (208, 128, 85, 44), Color='#F4F5F5', Font=71, Align='right',
     Background='#000000', Bind=d.formula('r2-fuel-used.js'), Format='0.0', UpdateHz=2, Samples=['888.8'],
     PreviewText='15.0', **page_r2)
draw('value', 'R2 Fuel p. Lap', (208, 175, 85, 44), Color='#F4F5F5', Font=71, Align='right',
     Background='#000000', Bind=d.formula('r2-fuel-p-lap.js'), Format='0.00', UpdateHz=10, Empty='0.00',
     Samples=['88.88'], PreviewText='13.28', **page_r2)
draw('value', 'R2 Fuel Press', (208, 222, 85, 44), Color='#F4F5F5', Font=71, Align='right',
     Background='#000000', Bind='prop:DataCorePlugin.GameRawData.Telemetry.FuelPress', Format='0.00',
     UpdateHz=2, Samples=['88.88'], PreviewText='5.70', **page_r2)
draw('value', 'R2 Fuel level', (208, 269, 85, 44), Color='#F4F5F5', Font=71, Align='right',
     Background='#000000', Bind='prop:DataCorePlugin.GameRawData.Telemetry.FuelLevel', Format='0.0',
     UpdateHz=2, Samples=['888.8'], PreviewText='35.0', **page_r2)
draw('image', 'R2 captions', (101, 128, 101, 187), Image='r2-captions', MaxColors=2, Block=3, **page_r2)
draw('value', 'A1 Oil temp', (208, 128, 85, 44), Color='#F4F5F5', Font=71, Align='right',
     Background='#000000', Bind='oilTemp', UpdateHz=2, Samples=['888'], PreviewText='100', **page_a1)
draw('value', 'A1 Oil Press', (208, 175, 85, 44), Color='#F4F5F5', Font=71, Align='right',
     Background='#000000', Bind='prop:DataCorePlugin.GameRawData.Telemetry.OilPress', Format='0.00',
     UpdateHz=2, Samples=['88.88'], PreviewText='5.20', **page_a1)
draw('value', 'A1 Water temp', (208, 222, 85, 44), Color='#F4F5F5', Font=71, Align='right',
     Background='#000000', Bind='waterTemp', UpdateHz=2, Samples=['888'], PreviewText='78', **page_a1)
draw('value', 'A1 Water press', (208, 269, 85, 44), Color='#F4F5F5', Font=71, Align='right',
     Background='#000000', Bind=d.formula('a1-water-press.ncalc'), Format='0.00', UpdateHz=2,
     Samples=['888.8'], PreviewText='-', **page_a1)
draw('image', 'A1 captions', (101, 128, 101, 187), Image='a1-captions', MaxColors=2, Block=3, **page_a1)
draw('value', 'M1 Oil temp', (208, 128, 85, 44), Color='#F4F5F5', Font=71, Align='right',
     Background='#000000', Bind='oilTemp', UpdateHz=2, Samples=['888'], PreviewText='100', **page_m1)
draw('value', 'M1 Oil Press', (208, 175, 85, 44), Color='#F4F5F5', Font=71, Align='right',
     Background='#000000', Bind='prop:DataCorePlugin.GameRawData.Telemetry.OilPress', Format='0.00',
     UpdateHz=2, Samples=['88.88'], PreviewText='5.20', **page_m1)
draw('value', 'M1 Water temp', (208, 222, 85, 44), Color='#F4F5F5', Font=71, Align='right',
     Background='#000000', Bind='waterTemp', UpdateHz=2, Samples=['888'], PreviewText='78', **page_m1)
draw('value', 'M1 Water press', (208, 269, 85, 44), Color='#F4F5F5', Font=71, Align='right',
     Background='#000000', Bind=d.formula('a1-water-press.ncalc'), Format='0.00', UpdateHz=2,
     Samples=['888.8'], PreviewText='-', **page_m1)
draw('image', 'M1 captions', (101, 128, 101, 187), Image='a1-captions', MaxColors=2, Block=3, **m1_captions)

# Lap and delta page
draw('image', 'Lap view Laptime header', (100, 126, 198, 54), Image='lap-view-laptime-header', MaxColors=2,
     Block=3, **lap_view_laptime_header)
draw('image', 'Lap view Time Diff header', (490, 126, 217, 52), Image='lap-view-time-diff-header',
     MaxColors=2, Block=3, **lap_view_laptime_header)
draw('value', 'Lap view time', (102, 182, 194, 131), Color='#F4F5F5', Font=126, Align='center',
     Background='#000000', Bind='lastLapTime', Format='time:m\\:ss\\.ff', UpdateHz=5, Empty='0:01.00',
     Samples=['88:88.88'], PreviewText='7:57.02', **lap_view_laptime_header)
draw('value', 'Lap view difference', (491, 180, 215, 71), Color='#F4F5F5', Font=126, Align='center',
     Background='#000000', Bind=d.formula('time-diff-gain.ncalc'), Format='00.000', UpdateHz=10,
     Empty='40.000', Samples=['88.888'], PreviewText='40.000', **lap_view_laptime_header)
draw('rect', 'Lap view scale rim', (490, 252, 217, 63), Color='#536260', **lap_view_laptime_header)
draw('deltabar', 'Lap view scale', (490, 255, 218, 59), Bind=d.formula('lap-view-scale.ncalc'),
     PositiveColor='#23BC24', NegativeColor='#E11312', Segments=10, Pitch=11.0, SegmentWidth=9,
     SegmentColor='#1A2226', **lap_view_laptime_header)
draw('image', 'Manual Lap view Laptime header', (100, 126, 198, 54), Image='lap-view-laptime-header',
     MaxColors=2, Block=3, **manual_lap_view_laptime_header)
draw('image', 'Manual Lap view Time Diff header', (490, 126, 217, 52), Image='lap-view-time-diff-header',
     MaxColors=2, Block=3, **manual_lap_view_laptime_header)
draw('value', 'Manual Lap view time', (102, 182, 194, 131), Color='#F4F5F5', Font=126, Align='center',
     Background='#000000', Bind='lastLapTime', Format='time:m\\:ss\\.ff', UpdateHz=5, Empty='0:01.00',
     Samples=['88:88.88'], PreviewText='7:57.02', **manual_lap_view_laptime_header)
draw('value', 'Manual Lap view difference', (491, 180, 215, 71), Color='#F4F5F5', Font=126, Align='center',
     Background='#000000', Bind=d.formula('time-diff-gain.ncalc'), Format='00.000', UpdateHz=10,
     Empty='40.000', Samples=['88.888'], PreviewText='40.000', **manual_lap_view_laptime_header)
draw('rect', 'Manual Lap view scale rim', (490, 252, 217, 63), Color='#536260',
     **manual_lap_view_laptime_header)
draw('deltabar', 'Manual Lap view scale', (490, 255, 218, 59), Bind=d.formula('lap-view-scale.ncalc'),
     PositiveColor='#23BC24', NegativeColor='#E11312', Segments=10, Pitch=11.0, SegmentWidth=9,
     SegmentColor='#1A2226', **manual_lap_view_laptime_header)
draw('image', 'Right status', (718, 128, 64, 188), Image='right-status', MaxColors=3, Block=3,
     **manufacturer)

# Fuel and tyre alerts
draw('box', 'Fuel Low panel', (487, 123, 223, 195), Fill='#B70912', Color='#FF7777', Border=2, Radius=6,
     **fuel_low_panel)
draw('image', 'Fuel Low warning icon', (560, 139, 76, 68), Image='fuel-low-warning-icon', MaxColors=4,
     Block=2, **fuel_low_panel)
draw('label', 'Fuel Low warning', (493, 218, 211, 39), Text='ALARM', Align='center', Font=101,
     **fuel_low_panel)
draw('label', 'Fuel Low message', (493, 264, 211, 38), Text='FUEL LOW', Align='center', Font=94,
     **fuel_low_panel)
draw('box', 'Flat Tyre panel', (97, 123, 204, 195), Fill='#B70912', Color='#FF7777', Border=2, Radius=6,
     **flat_tyre_panel)
draw('image', 'Flat Tyre warning icon', (161, 139, 76, 68), Image='fuel-low-warning-icon', MaxColors=4,
     Block=2, **flat_tyre_panel)
draw('label', 'Flat Tyre warning', (103, 218, 192, 39), Text='ALARM', Align='center', Font=101,
     **flat_tyre_panel)
draw('label', 'Flat Tyre message', (103, 264, 192, 38), Text='FLAT TYRE', Align='center', Font=94,
     **flat_tyre_panel)

# Brake balance offset and direction
draw('box', 'BB rim', (500, 359, 199, 46), Color='#536260', Fill='#000000', Border=3, Radius=6)
draw('rect', 'BB tab', (503, 362, 107, 40), Color='#536260')
draw('image', 'Brake Bias title', (503, 362, 107, 40), Image='brake-bias-title', MaxColors=4, Block=2,
     **manufacturer)
draw('rect', 'BB highlight', (610, 362, 86, 40), Color='#726CA3', **bb_highlight)
draw('value', 'BB offset', (611, 364, 84, 36), Color='#F4F5F5', Font=101, Align='center',
     Bind=d.formula('bb-offset.ncalc'), Format='0.00;-0.00;0.00',
     Samples=['-0.99', '-8.88', '8.88', '10.00', '-10.00'], PreviewText='0.53')
draw('image', 'BB scale', (712, 124, 76, 333), Image='bb-scale', MaxColors=5, Block=3, **bb_scale)
draw('image', 'BB FRONT', (729, 150, 43, 70), Image='bb-front', MaxColors=4, Block=2, **bb_front)
draw('image', 'BB BACK', (729, 362, 43, 70), Image='bb-back', MaxColors=4, Block=2, **bb_back)
draw('bar', 'BB positive', (718, 230, 64, 60), Color='#1D8A07', Fill='#171C20',
     Bind=d.formula('bb-offset.ncalc'), Max=4.0, Orientation='vertical', **bb_scale)
draw('bar', 'BB negative', (718, 290, 64, 60), Color='#1D8A07', Fill='#171C20',
     Bind=d.formula('bb-negative.ncalc'), Max=4.0, Orientation='vertical', Reverse=True, **bb_scale)
draw('rect', 'Scale tick -4', (716, 230, 68, 1), Color='#536260', **bb_scale)
draw('rect', 'Scale tick -3', (716, 245, 68, 1), Color='#536260', **bb_scale)
draw('rect', 'Scale tick -2', (716, 260, 68, 1), Color='#536260', **bb_scale)
draw('rect', 'Scale tick -1', (716, 275, 68, 1), Color='#536260', **bb_scale)
draw('rect', 'Scale tick 0', (716, 290, 68, 1), Color='#536260', **bb_scale)
draw('rect', 'Scale tick 1', (716, 305, 68, 1), Color='#536260', **bb_scale)
draw('rect', 'Scale tick 2', (716, 320, 68, 1), Color='#536260', **bb_scale)
draw('rect', 'Scale tick 3', (716, 335, 68, 1), Color='#536260', **bb_scale)
draw('rect', 'Scale tick 4', (716, 350, 68, 1), Color='#536260', **bb_scale)

# Driver settings and flags
draw('popup', 'Driver setting', (490, 126, 217, 189), Color='#F4F5F5', Radius=3, Font=126,
     Watch=[{'Bind': 'absLevel', 'Label': 'ABS', 'Color': '#0A61BE', 'Format': '0'},
            {'Bind': 'tcLevel', 'Label': 'TC LA', 'Color': '#0A61BE', 'Format': '0'}],
     Duration=0.3333333333333333, ValueFont=126)
draw('rect', 'Yellow flag 4', (4, 7, 130, 38), Color='#FFE109', **yellow_flag_4)
draw('rect', 'Yellow flag 656', (656, 7, 130, 38), Color='#FFE109', **yellow_flag_4)
draw('rect', 'Green flag 4', (4, 7, 130, 38), Color='#22DB38', **green_flag_4)
draw('rect', 'Green flag 656', (656, 7, 130, 38), Color='#22DB38', **green_flag_4)
draw('rect', 'Blue flag 4', (4, 7, 130, 38), Color='#1979FF', **blue_flag_4)
draw('rect', 'Blue flag 656', (656, 7, 130, 38), Color='#1979FF', **blue_flag_4)

# Limiter band
draw('box', 'PIT base', (97, 122, 613, 196), Color='#11950B', Fill='#11950B', Border=1, Radius=5,
     ColorBind='pitSpeedDelta',
     ColorStops=[{'Value': -1.0, 'Color': '#11950B'}, {'Value': 0.49999, 'Color': '#11950B'},
                 {'Value': 0.5, 'Color': '#F9B026'}, {'Value': 1.49999, 'Color': '#F9B026'},
                 {'Value': 1.5, 'Color': '#DA3027'}], **pit_base)
draw('rect', 'PIT upper mask', (306, 61, 176, 56), Color='#000000', **pit_base)
draw('value', 'PIT RPM', (309, 62, 170, 54), Color='#F4F5F5', Font=100, Align='center', Background='#000000',
     Bind='rpm', UpdateHz=10, Empty='0', Samples=['8888'], PreviewText='4894', **pit_base)
draw('value', 'PIT gear', (308, 135, 172, 170), Color='#080A0C', Font=103, Align='center', Bind='gearText',
     Format='text', Empty='N', Samples=['N', 'R', '6'], PreviewText='1', **pit_base)
draw('label', 'PIT speed label', (120, 126, 153, 34), Color='#080A0C', Text='Speed', Font=101,
     Align='center', **pit_base)
draw('value', 'PIT speed', (119, 158, 150, 78), Color='#080A0C', Font=36, Align='right', Bind='speed',
     UpdateHz=20, Empty='0', Samples=['188'], PreviewText='60', **pit_base)
draw('box', 'PIT limit rim', (123, 245, 155, 62), Color='#536260', Border=2, Radius=5, **pit_base)
draw('label', 'PIT limit label', (126, 252, 62, 47), Color='#080A0C', Text='Limit', Font=101, Align='center',
     **pit_base)
draw('value', 'PIT limit', (191, 248, 81, 55), Color='#080A0C', Font=100, Align='right',
     Bind='pitSpeedLimit', UpdateHz=5, Samples=['188'], PreviewText='60', **pit_base)
draw('image', 'PIT arc left', (12, 16, 134, 24), Image='pit-arc-left', Block=3, **pit_base)
draw('image', 'PIT arc right', (644, 16, 134, 24), Image='pit-arc-right', Block=3, **pit_base)

# Standby and ignition masks have priority over alerts.
d.power('PORSCHE', '911 GT3 R (992)', stop_speed=4)
d.save()
