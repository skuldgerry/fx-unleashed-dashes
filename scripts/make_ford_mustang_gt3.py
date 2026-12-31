#!/usr/bin/env python3
"""Ford Mustang GT3 for iRacing on the FX Pro. The active area is 790 x 460.

Instrument faces are in faces/mustang. The formulas in bindings/mustang are embedded at build time.
The driver only needs the exported JSON file.
"""
from gt3 import Panel, when


d = Panel('mustang', 'ford-mustang-gt3-iracing',
          'iRacing - Ford Mustang GT3',
          'RACE, RACE 2, QUALI and PIT. Manual delta page, fuel estimate and red brake bias '
          'alert.',
          native=True, pages=['iRacing', 'Delta'])
d.source_credit = 'iRacing version by Skuldgerry. Original LMU reference: Redadeg\'s SimHub dash "LMGT3 Ford Mustang GT3", https://lmu-dashboards.com'
draw = d.draw

l_line_1 = when('ncalc:isnull([GameRunning],false)', preview=True)
r_line_1 = when(['ncalc:isnull([GameRunning],false)',
       'ncalc:!(isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],1)=2)'], preview=True)
laps_warning = when(['ncalc:isnull([GameRunning],false)',
       d.formula('laps-warning-visible-2.js'),
       'ncalc:!(isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],1)=2)'])
fuel_used = when(['ncalc:isnull([GameRunning],false)',
       d.formula('fuel-used-visible-2.js')], preview=True)
delta_sign = when(['ncalc:isnull([GameRunning],false)',
       'ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.LapDeltaToSessionOptimalLap_OK],false)',
       'ncalc:!(isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],1)=2)'], preview=True)
delta_plus_upper = when(['ncalc:isnull([GameRunning],false)',
       'ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.LapDeltaToSessionOptimalLap_OK],false)',
       'ncalc:!(isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],1)=2)',
       'ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.LapDeltaToSessionOptimalLap],0)>=0'])
quali_right_1 = when(['ncalc:isnull([GameRunning],false)',
       'ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],1)=2'])
quali_delta_sign = when(['ncalc:isnull([GameRunning],false)',
       'ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.LapDeltaToSessionOptimalLap_OK],false)',
       'ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],1)=2'])
quali_delta_plus_upper = when(['ncalc:isnull([GameRunning],false)',
       'ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.LapDeltaToSessionOptimalLap_OK],false)',
       'ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],1)=2',
       'ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.LapDeltaToSessionOptimalLap],0)>=0'])
quali_prediction = when(['ncalc:isnull([GameRunning],false)',
       d.formula('fuel-used-visible-2.js'),
       'ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],1)=2'])
race_oval = when(['ncalc:isnull([GameRunning],false)',
       'ncalc:!(isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],1)=0)',
       'ncalc:!(isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],1)=2)',
       d.formula('fuel-used-visible-2.js')], preview=True)
race_race_oval = when(['ncalc:isnull([GameRunning],false)',
       'ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],1)=0',
       d.formula('fuel-used-visible-2.js')])
quali_race_oval = when(['ncalc:isnull([GameRunning],false)',
       'ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],1)=2',
       d.formula('fuel-used-visible-2.js')])
pit_page = when('pitLimiter')
pit_speed_moving = when(['pitLimiter', d.formula('pit-speed-moving-visible-2.js')])
p_oil_caption = when(['page:0',
       d.formula('p-oil-caption-visible-2.ncalc')], preview=True)
p_oil = when(['page:0',
       d.formula('fuel-used-visible-2.js'),
       d.formula('p-oil-caption-visible-2.ncalc')], preview=True)
t_brake_caption = when(['page:0', d.formula('t-brake-caption-visible-2.ncalc')])
brake_frontleft = when(['page:0',
       d.formula('fuel-used-visible-2.js'),
       d.formula('t-brake-caption-visible-2.ncalc')])
p_tyre_caption = when('page:0', preview=True)
pressure_lf = when(['page:0', d.formula('fuel-used-visible-2.js')], preview=True)
manual_laptime = when(['page:1', d.formula('fuel-used-visible-2.js')])
pos_caption = when('page:1')
throttle_slot = when(['ncalc:isnull([GameRunning],false)',
       d.formula('throttle-slot-visible-2.ncalc')], preview=True)
tc_blank = when(d.formula('tc-blank-visible.js'))
tc_level_0 = when([d.formula('tc-blank-visible.js'), 'ncalc:isnull([TCLEVEL],-1)=0'])
tc_level_1 = when([d.formula('tc-blank-visible.js'), 'ncalc:isnull([TCLEVEL],-1)=1'])
tc_level_2 = when([d.formula('tc-blank-visible.js'), 'ncalc:isnull([TCLEVEL],-1)=2'])
tc_level_3 = when([d.formula('tc-blank-visible.js'), 'ncalc:isnull([TCLEVEL],-1)=3'])
tc_level_4 = when([d.formula('tc-blank-visible.js'), 'ncalc:isnull([TCLEVEL],-1)=4'])
tc_level_5 = when([d.formula('tc-blank-visible.js'), 'ncalc:isnull([TCLEVEL],-1)=5'])
tc_level_6 = when([d.formula('tc-blank-visible.js'), 'ncalc:isnull([TCLEVEL],-1)=6'])
tc_level_7 = when([d.formula('tc-blank-visible.js'), 'ncalc:isnull([TCLEVEL],-1)=7'])
tc_level_8 = when([d.formula('tc-blank-visible.js'), 'ncalc:isnull([TCLEVEL],-1)=8'])
tc_level_9 = when([d.formula('tc-blank-visible.js'), 'ncalc:isnull([TCLEVEL],-1)=9'])
tc_level_10 = when([d.formula('tc-blank-visible.js'),
       'ncalc:isnull([TCLEVEL],-1)=10'])
tc_level_11 = when([d.formula('tc-blank-visible.js'),
       'ncalc:isnull([TCLEVEL],-1)=11'])
tc_level_12 = when([d.formula('tc-blank-visible.js'),
       'ncalc:isnull([TCLEVEL],-1)=12'])
abs_blank = when(d.formula('abs-blank-visible.js'))
abs_level_0 = when([d.formula('abs-blank-visible.js'),
       'ncalc:isnull([ABSLEVEL],-1)=0'])
abs_level_1 = when([d.formula('abs-blank-visible.js'),
       'ncalc:isnull([ABSLEVEL],-1)=1'])
abs_level_2 = when([d.formula('abs-blank-visible.js'),
       'ncalc:isnull([ABSLEVEL],-1)=2'])
abs_level_3 = when([d.formula('abs-blank-visible.js'),
       'ncalc:isnull([ABSLEVEL],-1)=3'])
abs_level_4 = when([d.formula('abs-blank-visible.js'),
       'ncalc:isnull([ABSLEVEL],-1)=4'])
abs_level_5 = when([d.formula('abs-blank-visible.js'),
       'ncalc:isnull([ABSLEVEL],-1)=5'])
abs_level_6 = when([d.formula('abs-blank-visible.js'),
       'ncalc:isnull([ABSLEVEL],-1)=6'])
abs_level_7 = when([d.formula('abs-blank-visible.js'),
       'ncalc:isnull([ABSLEVEL],-1)=7'])
abs_level_8 = when([d.formula('abs-blank-visible.js'),
       'ncalc:isnull([ABSLEVEL],-1)=8'])
abs_level_9 = when([d.formula('abs-blank-visible.js'),
       'ncalc:isnull([ABSLEVEL],-1)=9'])
abs_level_10 = when([d.formula('abs-blank-visible.js'),
       'ncalc:isnull([ABSLEVEL],-1)=10'])
abs_level_11 = when([d.formula('abs-blank-visible.js'),
       'ncalc:isnull([ABSLEVEL],-1)=11'])
abs_level_12 = when([d.formula('abs-blank-visible.js'),
       'ncalc:isnull([ABSLEVEL],-1)=12'])
bb_blank = when(d.formula('bb-blank-visible.js'))
oil_oval = when([d.formula('oil-oval-visible-1.js'),
       'ncalc:!(isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],1)=0)',
       'ncalc:!(isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],1)=2)'])
race_oil_oval = when([d.formula('oil-oval-visible-1.js'),
       'ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],1)=0'])
quali_oil_oval = when([d.formula('oil-oval-visible-1.js'),
       'ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],1)=2'])
oil_gear_solid_backing = when(d.formula('oil-oval-visible-1.js'))
oil_caution_caption = when([d.formula('oil-oval-visible-1.js'),
       'page:0',
       d.formula('p-oil-caption-visible-2.ncalc')])
fuel_used_at_reset = when([d.formula('oil-oval-visible-1.js'),
       'ncalc:isnull([PitLimiterOn],false)=false'])

# Race fuel and timing
draw('rect', 'L line 1', (21, 63, 118, 2), Color='#19436E', **l_line_1)
draw('rect', 'L line 2', (21, 124, 118, 2), Color='#19436E', **l_line_1)
draw('rect', 'L line 3', (21, 184, 118, 2), Color='#19436E', **l_line_1)
draw('rect', 'R line 1', (652, 63, 118, 2), Color='#19436E', **r_line_1)
draw('rect', 'R line 2', (652, 124, 118, 2), Color='#19436E', **r_line_1)
draw('rect', 'R line 3', (652, 184, 118, 2), Color='#19436E', **r_line_1)
draw('image', 'Fuel Last Lap caption', (20, 10, 135, 16), Image='fuel-last-lap-caption', MaxColors=5,
     **l_line_1)
draw('image', 'Fuel +/- caption', (20, 71, 78, 16), Image='fuel-caption', MaxColors=5, **l_line_1)
draw('image', 'Fuel Lap caption', (20, 131, 87, 16), Image='fuel-lap-caption', MaxColors=5, **l_line_1)
draw('image', 'Fuel Used caption', (20, 192, 101, 16), Image='fuel-used-caption', MaxColors=5, **l_line_1)
draw('image', 'Last Lap caption', (681, 13, 88, 16), Image='last-lap-caption', MaxColors=5, **r_line_1)
draw('image', 'Delta caption', (713, 74, 56, 16), Image='delta-caption', MaxColors=5, **r_line_1)
draw('image', 'Predicted caption', (668, 134, 101, 16), Image='predicted-caption', MaxColors=5, **r_line_1)
draw('image', 'Laps Remain caption', (638, 195, 131, 16), Image='laps-remain-caption', MaxColors=5,
     **r_line_1)
draw('image', 'Laps warning', (638, 195, 131, 16), Image='laps-warning', MaxColors=5, **laps_warning)
draw('value', 'Fuel last lap', (3, 26, 145, 34), Color='#F4F4F4', Font=5, Align='right',
     Background='#000000', Bind=d.formula('fuel-last-lap.js'), Format='0.00', UpdateHz=30,
     Samples=['188.88'], PreviewText='14.64', **l_line_1)
draw('value', 'Fuel difference', (3, 87, 145, 34), Color='#F4F4F4',
     ColorBind=d.formula('fuel-difference-colour.js'),
     ColorStops=[{'Value': -1.0, 'Color': '#1EE614'}, {'Value': -0.0001, 'Color': '#1EE614'},
                 {'Value': 0.0, 'Color': '#EB201D'}, {'Value': 1.0, 'Color': '#EB201D'}], Font=5,
     Align='right', Background='#000000', Bind=d.formula('fuel-difference-colour.js'),
     Format='+0.00;-0.00;+0.00', UpdateHz=30, Samples=['+88.88'], PreviewText='+0.07', **l_line_1)
draw('value', 'Fuel lap', (3, 147, 145, 34), Color='#F4F4F4', Font=5, Align='right', Background='#000000',
     Bind=d.formula('fuel-lap.js'), Format='0.00', UpdateHz=30, Samples=['188.88'], PreviewText='11.23',
     **l_line_1)
draw('value', 'Fuel used', (3, 208, 145, 34), Color='#F4F4F4', Font=5, Align='right', Background='#000000',
     Bind=d.formula('fuel-used.js'), Format='0.0', UpdateHz=4, Samples=['188.88'], PreviewText='25.9',
     **fuel_used)
draw('value', 'Last lap', (606, 27, 163, 34), Color='#F4F4F4', Font=60, Align='right', Background='#000000',
     Bind=d.formula('last-lap.ncalc'), Format='time:m\\:ss\\.ff', UpdateHz=10, Empty='0:01.00',
     Samples=['88:88.88'], PreviewText='7:50.77', **r_line_1)
draw('rect', 'Delta sign', (648, 103, 18, 4), Color='#1EE614',
     ColorBind='ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.LapDeltaToSessionOptimalLap],0)',
     ColorStops=[{'Value': -1.0, 'Color': '#1EE614'}, {'Value': -0.0001, 'Color': '#1EE614'},
                 {'Value': 0.0, 'Color': '#EB201D'}, {'Value': 1.0, 'Color': '#EB201D'}], **delta_sign)
draw('rect', 'Delta plus upper', (655, 96, 4, 7), Color='#1EE614',
     ColorBind='ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.LapDeltaToSessionOptimalLap],0)',
     ColorStops=[{'Value': -1.0, 'Color': '#1EE614'}, {'Value': -0.0001, 'Color': '#1EE614'},
                 {'Value': 0.0, 'Color': '#EB201D'}, {'Value': 1.0, 'Color': '#EB201D'}], **delta_plus_upper)
draw('rect', 'Delta plus lower', (655, 107, 4, 7), Color='#1EE614',
     ColorBind='ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.LapDeltaToSessionOptimalLap],0)',
     ColorStops=[{'Value': -1.0, 'Color': '#1EE614'}, {'Value': -0.0001, 'Color': '#1EE614'},
                 {'Value': 0.0, 'Color': '#EB201D'}, {'Value': 1.0, 'Color': '#EB201D'}], **delta_plus_upper)
draw('value', 'Delta seconds', (674, 88, 42, 34), Color='#1EE614',
     ColorBind='ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.LapDeltaToSessionOptimalLap],0)',
     ColorStops=[{'Value': -1.0, 'Color': '#1EE614'}, {'Value': -0.0001, 'Color': '#1EE614'},
                 {'Value': 0.0, 'Color': '#EB201D'}, {'Value': 1.0, 'Color': '#EB201D'}], Font=60,
     Align='right', Background='#000000', Bind=d.formula('delta-seconds.ncalc'), Format='time:ss',
     UpdateHz=10, Empty='00', Samples=['00', '11', '22', '88', '99'], PreviewText='00', **delta_sign)
draw('rect', 'Delta point', (718, 109, 6, 6), Color='#1EE614',
     ColorBind='ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.LapDeltaToSessionOptimalLap],0)',
     ColorStops=[{'Value': -1.0, 'Color': '#1EE614'}, {'Value': -0.0001, 'Color': '#1EE614'},
                 {'Value': 0.0, 'Color': '#EB201D'}, {'Value': 1.0, 'Color': '#EB201D'}], **delta_sign)
draw('value', 'Delta hundredths', (727, 88, 42, 34), Color='#1EE614',
     ColorBind='ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.LapDeltaToSessionOptimalLap],0)',
     ColorStops=[{'Value': -1.0, 'Color': '#1EE614'}, {'Value': -0.0001, 'Color': '#1EE614'},
                 {'Value': 0.0, 'Color': '#EB201D'}, {'Value': 1.0, 'Color': '#EB201D'}], Font=60,
     Align='right', Background='#000000', Bind=d.formula('delta-seconds.ncalc'), Format='time:ff',
     UpdateHz=10, Empty='00', Samples=['00', '11', '22', '88', '99'], PreviewText='25', **delta_sign)
draw('value', 'Prediction', (606, 148, 163, 34), Color='#F4F4F4', Font=60, Align='right',
     Background='#000000', Bind=d.formula('prediction.ncalc'), Format='time:m\\:ss\\.ff', UpdateHz=5,
     Empty='0:01.00', Samples=['88:88.88'], PreviewText='7:50.52', **r_line_1)
draw('value', 'Laps remain', (641, 211, 128, 34), Color='#F4F4F4',
     ColorBind=d.formula('laps-remain-colour.js'),
     ColorStops=[{'Value': -1.0, 'Color': '#F4F4F4'}, {'Value': -0.01, 'Color': '#F4F4F4'},
                 {'Value': 0.0, 'Color': '#EB201D'}, {'Value': 2.99999, 'Color': '#EB201D'},
                 {'Value': 3.0, 'Color': '#F4F4F4'}, {'Value': 100.0, 'Color': '#F4F4F4'}], Font=60,
     Align='right', Background='#000000', Bind=d.formula('laps-remain.js'), Format='0.0', UpdateHz=10,
     Samples=['888.8'], PreviewText='3.6', **r_line_1)

# Qualifying
draw('rect', 'Quali right 1', (630, 81, 140, 2), Color='#19436E', **quali_right_1)
draw('rect', 'Quali right 2', (630, 162, 140, 2), Color='#19436E', **quali_right_1)
draw('image', 'Quali Last Lap caption', (653, 16, 116, 19), Image='quali-last-lap-caption', MaxColors=5,
     **quali_right_1)
draw('image', 'Quali Delta caption', (697, 97, 72, 19), Image='quali-delta-caption', MaxColors=5,
     **quali_right_1)
draw('image', 'Quali Predicted caption', (637, 178, 132, 19), Image='quali-predicted-caption', MaxColors=5,
     **quali_right_1)
draw('value', 'Quali Last lap', (604, 36, 165, 43), Color='#F4F4F4', Font=67, Align='right',
     Background='#000000', Bind=d.formula('last-lap.ncalc'), Format='time:m\\:ss\\.ff', UpdateHz=10,
     Empty='0:01.00', Samples=['88:88.88'], PreviewText='7:50.77', **quali_right_1)
draw('rect', 'Quali Delta sign', (635, 136, 21, 5), Color='#1EE614',
     ColorBind='ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.LapDeltaToSessionOptimalLap],0)',
     ColorStops=[{'Value': -1.0, 'Color': '#1EE614'}, {'Value': -0.0001, 'Color': '#1EE614'},
                 {'Value': 0.0, 'Color': '#EB201D'}, {'Value': 1.0, 'Color': '#EB201D'}], **quali_delta_sign)
draw('rect', 'Quali Delta plus upper', (643, 128, 5, 8), Color='#1EE614',
     ColorBind='ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.LapDeltaToSessionOptimalLap],0)',
     ColorStops=[{'Value': -1.0, 'Color': '#1EE614'}, {'Value': -0.0001, 'Color': '#1EE614'},
                 {'Value': 0.0, 'Color': '#EB201D'}, {'Value': 1.0, 'Color': '#EB201D'}],
     **quali_delta_plus_upper)
draw('rect', 'Quali Delta plus lower', (643, 141, 5, 8), Color='#1EE614',
     ColorBind='ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.LapDeltaToSessionOptimalLap],0)',
     ColorStops=[{'Value': -1.0, 'Color': '#1EE614'}, {'Value': -0.0001, 'Color': '#1EE614'},
                 {'Value': 0.0, 'Color': '#EB201D'}, {'Value': 1.0, 'Color': '#EB201D'}],
     **quali_delta_plus_upper)
draw('value', 'Quali Delta seconds', (664, 117, 46, 43), Color='#1EE614',
     ColorBind='ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.LapDeltaToSessionOptimalLap],0)',
     ColorStops=[{'Value': -1.0, 'Color': '#1EE614'}, {'Value': -0.0001, 'Color': '#1EE614'},
                 {'Value': 0.0, 'Color': '#EB201D'}, {'Value': 1.0, 'Color': '#EB201D'}], Font=67,
     Align='right', Background='#000000', Bind=d.formula('delta-seconds.ncalc'), Format='time:ss',
     UpdateHz=10, Empty='00', Samples=['00', '11', '22', '88', '99'], PreviewText='00', **quali_delta_sign)
draw('rect', 'Quali Delta point', (713, 144, 7, 7), Color='#1EE614',
     ColorBind='ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.LapDeltaToSessionOptimalLap],0)',
     ColorStops=[{'Value': -1.0, 'Color': '#1EE614'}, {'Value': -0.0001, 'Color': '#1EE614'},
                 {'Value': 0.0, 'Color': '#EB201D'}, {'Value': 1.0, 'Color': '#EB201D'}], **quali_delta_sign)
draw('value', 'Quali Delta hundredths', (723, 117, 46, 43), Color='#1EE614',
     ColorBind='ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.LapDeltaToSessionOptimalLap],0)',
     ColorStops=[{'Value': -1.0, 'Color': '#1EE614'}, {'Value': -0.0001, 'Color': '#1EE614'},
                 {'Value': 0.0, 'Color': '#EB201D'}, {'Value': 1.0, 'Color': '#EB201D'}], Font=67,
     Align='right', Background='#000000', Bind=d.formula('delta-seconds.ncalc'), Format='time:ff',
     UpdateHz=10, Empty='00', Samples=['00', '11', '22', '88', '99'], PreviewText='25', **quali_delta_sign)
draw('value', 'Quali Prediction', (604, 198, 165, 43), Color='#F4F4F4', Font=67, Align='right',
     Background='#000000', Bind=d.formula('prediction.ncalc'), Format='time:m\\:ss\\.ff', UpdateHz=5,
     Empty='0:01.00', Samples=['88:88.88'], PreviewText='7:50.44', **quali_prediction)

# Gear and balance
draw('value', 'Speed', (315, 0, 160, 39), Color='#F4F4F4', Font=6, Align='center', Background='#000000',
     Bind='speed', UpdateHz=30, Samples=['388'], PreviewText='264', **l_line_1)
draw('image', 'Race oval', (188, 39, 414, 168), Image='race-oval', MaxColors=6, Block=2, **race_oval)
draw('image', 'RACE Race oval', (188, 39, 414, 168), Image='race-race-oval', MaxColors=6, Block=2,
     **race_race_oval)
draw('image', 'QUALI Race oval', (188, 39, 414, 168), Image='quali-race-oval', MaxColors=6, Block=2,
     **quali_race_oval)
draw('rect', 'Gear solid backing', (318, 61, 154, 128), Color='#123B77', **fuel_used)
draw('value', 'Gear', (318, 61, 154, 128), Color='#F4F4F4', Font=11, Align='center', Background='#123B77',
     Bind='gearText', Format='text', Empty='N', Samples=['N', 'R', '6'], PreviewText='5', **fuel_used)
draw('image', 'Bias caption', (295, 212, 74, 24), Image='bias-caption', MaxColors=5, **l_line_1)
draw('value', 'Bias', (388, 207, 138, 40), Color='#F4F4F4', Font=59, Background='#000000',
     Bind='ncalc:round([DataCorePlugin.GameRawData.Telemetry.dcBrakeBias],1)', Format='0.0', UpdateHz=10,
     Samples=['88.8'], PreviewText='53.5', **fuel_used)

# Pit limiter
draw('rect', 'Pit page', (0, 0, 790, 248), Color='#000000', **pit_page)
draw('image', 'Pit Speed caption', (11, 57, 108, 18), Image='pit-speed-caption', MaxColors=5, **pit_page)
draw('image', 'Pit Speed moving', (11, 57, 108, 18), Image='pit-speed-moving', MaxColors=5,
     **pit_speed_moving)
draw('value', 'Pit speed', (6, 78, 169, 86), Color='#F4F4F4', ColorBind='speed',
     ColorStops=[{'Value': 0.0, 'Color': '#F4F4F4'}, {'Value': 1.6, 'Color': '#F4F4F4'},
                 {'Value': 1.61, 'Color': '#1EE614'}, {'Value': 400.0, 'Color': '#1EE614'}], Font=90,
     Align='right', Background='#000000', Bind='speed', UpdateHz=30, Samples=['288'], PreviewText='60',
     **pit_page)
draw('rect', 'Pit speed rule', (20, 166, 141, 2), Color='#19436E', **pit_page)
draw('image', 'Pit fuel caption', (19, 176, 140, 22), Image='pit-fuel-caption', MaxColors=5, **pit_page)
draw('value', 'Pit fuel used', (10, 199, 151, 43), Color='#F4F4F4', Font=59, Align='center',
     Background='#000000', Bind=d.formula('fuel-used.js'), Format='0.0', UpdateHz=4, Samples=['188.8'],
     PreviewText='0.5', **pit_page)
draw('image', 'rpm caption', (713, 77, 54, 21), Image='rpm-caption', MaxColors=5, **pit_page)
draw('value', 'Pit rpm', (605, 96, 164, 50), Color='#F4F4F4', Font=6, Align='right', Background='#000000',
     Bind='rpm', UpdateHz=30, Samples=['8888'], PreviewText='4231', **pit_page)
draw('image', 'Pit static', (188, 39, 414, 168), Image='pit-static', MaxColors=6, Block=2, **pit_page)
draw('value', 'Pit gear', (318, 61, 154, 128), Color='#000000', ColorBind='gear',
     ColorStops=[{'Value': -1.0, 'Color': '#EB201D'}, {'Value': 0.0, 'Color': '#EB201D'},
                 {'Value': 0.5, 'Color': '#000000'}, {'Value': 6.0, 'Color': '#000000'}], Font=11,
     Align='center', Background='#F4F4F4', Bind='gearText', Format='text', Empty='N',
     Samples=['N', 'R', '6'], PreviewText='5', **pit_page)
draw('image', 'Pit moving', (188, 39, 414, 168), Image='pit-moving', MaxColors=6, Block=2,
     **pit_speed_moving)
draw('value', 'Pit gear moving', (318, 61, 154, 128), Color='#000000', Font=11, Align='center',
     Background='#1EE614', Bind='gearText', Format='text', Empty='N', Samples=['N', 'R', '6'],
     PreviewText='5', **pit_speed_moving)
draw('rect', 'Lower separator', (16, 249, 757, 2), Color='#19436E', **l_line_1)

# Fluid readings
draw('image', 'p_oil caption', (19, 260, 65, 20), Image='p-oil-caption', MaxColors=3, Block=2,
     **p_oil_caption)
draw('value', 'p_oil', (115, 257, 144, 29), Color='#F4F4F4', Font=5, Align='right', Background='#000000',
     Bind=d.formula('p-oil.ncalc'), Format='0.00', UpdateHz=5, Samples=['188.88'], PreviewText='79.38',
     **p_oil)
draw('image', 't_oil caption', (19, 290, 59, 20), Image='t-oil-caption', MaxColors=3, Block=2,
     **p_oil_caption)
draw('value', 't_oil', (115, 287, 144, 29), Color='#F4F4F4', Font=5, Align='right', Background='#000000',
     Bind='oilTemp', UpdateHz=5, Samples=['188.88'], PreviewText='96', **p_oil)
draw('image', 't_water caption', (19, 320, 99, 20), Image='t-water-caption', MaxColors=3, Block=2,
     **p_oil_caption)
draw('value', 't_water', (115, 317, 144, 29), Color='#F4F4F4', Font=5, Align='right', Background='#000000',
     Bind='waterTemp', UpdateHz=5, Samples=['188.88'], PreviewText='83', **p_oil)
draw('image', 'p_fuel caption', (19, 350, 82, 20), Image='p-fuel-caption', MaxColors=3, Block=2,
     **p_oil_caption)
draw('value', 'p_fuel', (115, 347, 144, 29), Color='#F4F4F4', Font=5, Align='right', Background='#000000',
     Bind=d.formula('p-fuel.ncalc'), Format='0.00', UpdateHz=5, Samples=['188.88'], PreviewText='94.08',
     **p_oil_caption)

# Brakes and tyres
draw('image', 't_Brake caption', (88, 263, 105, 19), Image='t-brake-caption', MaxColors=3, Block=2,
     **t_brake_caption)
draw('rect', 'Brake rule', (26, 332, 233, 2), Color='#606368', **t_brake_caption)
draw('rect', 'Brake split', (141, 286, 2, 88), Color='#606368', **t_brake_caption)
draw('value', 'Brake FrontLeft', (28, 290, 110, 40), Color='#126FB4', Font=59, Align='center',
     Background='#000000',
     Bind="ncalc:if(isnull([BrakeTemperatureFrontLeft],0)>0,[BrakeTemperatureFrontLeft],'-')", UpdateHz=4,
     Samples=['8888'], PreviewText='-', **brake_frontleft)
draw('value', 'Brake FrontRight', (147, 290, 110, 40), Color='#126FB4', Font=59, Align='center',
     Background='#000000',
     Bind="ncalc:if(isnull([BrakeTemperatureFrontRight],0)>0,[BrakeTemperatureFrontRight],'-')", UpdateHz=4,
     Samples=['8888'], PreviewText='-', **brake_frontleft)
draw('value', 'Brake RearLeft', (28, 337, 110, 40), Color='#126FB4', Font=59, Align='center',
     Background='#000000',
     Bind="ncalc:if(isnull([BrakeTemperatureRearLeft],0)>0,[BrakeTemperatureRearLeft],'-')", UpdateHz=4,
     Samples=['8888'], PreviewText='-', **t_brake_caption)
draw('value', 'Brake RearRight', (147, 337, 110, 40), Color='#126FB4', Font=59, Align='center',
     Background='#000000',
     Bind="ncalc:if(isnull([BrakeTemperatureRearRight],0)>0,[BrakeTemperatureRearRight],'-')", UpdateHz=4,
     Samples=['8888'], PreviewText='-', **t_brake_caption)
draw('image', 'p_Tyre caption', (354, 263, 85, 19), Image='p-tyre-caption', MaxColors=3, Block=2,
     **p_tyre_caption)
draw('image', 't_Tyre caption', (611, 263, 81, 19), Image='t-tyre-caption', MaxColors=3, Block=2,
     **p_tyre_caption)
draw('rect', 'Pressure rule', (280, 332, 229, 2), Color='#606368', **p_tyre_caption)
draw('rect', 'Pressure split', (394, 286, 2, 88), Color='#606368', **p_tyre_caption)
draw('rect', 'Temperature rule', (541, 332, 224, 2), Color='#606368', **p_tyre_caption)
draw('rect', 'Temperature split', (647, 286, 2, 88), Color='#606368', **p_tyre_caption)
draw('value', 'Pressure LF', (275, 290, 112, 40), Color='#126FB4',
     ColorBind=d.formula('pressure-corner-colour.ncalc', corner='FrontLeft', wheel='LF'),
     ColorStops=[{'Value': 0.0, 'Color': '#126FB4'}, {'Value': 168.999, 'Color': '#126FB4'},
                 {'Value': 169.0, 'Color': '#F4F4F4'}, {'Value': 400.0, 'Color': '#F4F4F4'}], Font=67,
     Align='center', Background='#000000',
     Bind=d.formula('pressure-corner.ncalc', corner='FrontLeft', wheel='LF'), Format='0.0', UpdateHz=4,
     Samples=['38.8'], PreviewText='25.7', **pressure_lf)
draw('value', 'Temperature LF', (541, 290, 98, 40), Color='#126FB4',
     ColorBind=d.formula('temperature-corner-colour.ncalc', corner='FrontLeft', wheel='LF'),
     ColorStops=[{'Value': -50.0, 'Color': '#126FB4'}, {'Value': 49.999, 'Color': '#126FB4'},
                 {'Value': 50.0, 'Color': '#F4F4F4'}, {'Value': 200.0, 'Color': '#F4F4F4'}], Font=59,
     Align='center', Background='#000000',
     Bind=d.formula('temperature-corner-colour.ncalc', corner='FrontLeft', wheel='LF'), UpdateHz=4,
     Samples=['188'], PreviewText='72', **pressure_lf)
draw('value', 'Pressure RF', (397, 290, 112, 40), Color='#126FB4',
     ColorBind=d.formula('pressure-corner-colour.ncalc', corner='FrontRight', wheel='RF'),
     ColorStops=[{'Value': 0.0, 'Color': '#126FB4'}, {'Value': 168.999, 'Color': '#126FB4'},
                 {'Value': 169.0, 'Color': '#F4F4F4'}, {'Value': 400.0, 'Color': '#F4F4F4'}], Font=67,
     Align='center', Background='#000000',
     Bind=d.formula('pressure-corner.ncalc', corner='FrontRight', wheel='RF'), Format='0.0', UpdateHz=4,
     Samples=['38.8'], PreviewText='25.7', **pressure_lf)
draw('value', 'Temperature RF', (649, 290, 98, 40), Color='#126FB4',
     ColorBind=d.formula('temperature-corner-colour.ncalc', corner='FrontRight', wheel='RF'),
     ColorStops=[{'Value': -50.0, 'Color': '#126FB4'}, {'Value': 49.999, 'Color': '#126FB4'},
                 {'Value': 50.0, 'Color': '#F4F4F4'}, {'Value': 200.0, 'Color': '#F4F4F4'}], Font=59,
     Align='center', Background='#000000',
     Bind=d.formula('temperature-corner-colour.ncalc', corner='FrontRight', wheel='RF'), UpdateHz=4,
     Samples=['188'], PreviewText='72', **p_tyre_caption)
draw('value', 'Pressure LR', (275, 337, 112, 40), Color='#126FB4',
     ColorBind=d.formula('pressure-corner-colour.ncalc', corner='RearLeft', wheel='LR'),
     ColorStops=[{'Value': 0.0, 'Color': '#126FB4'}, {'Value': 168.999, 'Color': '#126FB4'},
                 {'Value': 169.0, 'Color': '#F4F4F4'}, {'Value': 400.0, 'Color': '#F4F4F4'}], Font=67,
     Align='center', Background='#000000',
     Bind=d.formula('pressure-corner.ncalc', corner='RearLeft', wheel='LR'), Format='0.0', UpdateHz=4,
     Samples=['38.8'], PreviewText='25.7', **p_tyre_caption)
draw('value', 'Temperature LR', (541, 337, 98, 40), Color='#126FB4',
     ColorBind=d.formula('temperature-corner-colour.ncalc', corner='RearLeft', wheel='LR'),
     ColorStops=[{'Value': -50.0, 'Color': '#126FB4'}, {'Value': 49.999, 'Color': '#126FB4'},
                 {'Value': 50.0, 'Color': '#F4F4F4'}, {'Value': 200.0, 'Color': '#F4F4F4'}], Font=59,
     Align='center', Background='#000000',
     Bind=d.formula('temperature-corner-colour.ncalc', corner='RearLeft', wheel='LR'), UpdateHz=4,
     Samples=['188'], PreviewText='72', **p_tyre_caption)
draw('value', 'Pressure RR', (397, 337, 112, 40), Color='#126FB4',
     ColorBind=d.formula('pressure-corner-colour.ncalc', corner='RearRight', wheel='RR'),
     ColorStops=[{'Value': 0.0, 'Color': '#126FB4'}, {'Value': 168.999, 'Color': '#126FB4'},
                 {'Value': 169.0, 'Color': '#F4F4F4'}, {'Value': 400.0, 'Color': '#F4F4F4'}], Font=67,
     Align='center', Background='#000000',
     Bind=d.formula('pressure-corner.ncalc', corner='RearRight', wheel='RR'), Format='0.0', UpdateHz=4,
     Samples=['38.8'], PreviewText='25.7', **p_tyre_caption)
draw('value', 'Temperature RR', (649, 337, 98, 40), Color='#126FB4',
     ColorBind=d.formula('temperature-corner-colour.ncalc', corner='RearRight', wheel='RR'),
     ColorStops=[{'Value': -50.0, 'Color': '#126FB4'}, {'Value': 49.999, 'Color': '#126FB4'},
                 {'Value': 50.0, 'Color': '#F4F4F4'}, {'Value': 200.0, 'Color': '#F4F4F4'}], Font=59,
     Align='center', Background='#000000',
     Bind=d.formula('temperature-corner-colour.ncalc', corner='RearRight', wheel='RR'), UpdateHz=4,
     Samples=['188'], PreviewText='72', **p_tyre_caption)

# Manual timing view
draw('image', 'Manual Laptime', (56, 263, 137, 25), Image='manual-laptime', MaxColors=3, Block=2,
     **manual_laptime)
draw('image', 'Pos. caption', (679, 263, 68, 25), Image='pos-caption', MaxColors=3, Block=2, **pos_caption)
draw('value', 'Position', (667, 303, 95, 51), Color='#F4F4F4', Font=59, Align='center', Background='#000000',
     Bind=d.formula('position.ncalc'), Samples=['888'], PreviewText='1', **pos_caption)
draw('value', 'Current lap', (6, 303, 245, 52), Color='#F4F4F4', Font=97, Align='center',
     Background='#000000', Bind='currentLapTime', Format='time:m\\:ss\\.ff', UpdateHz=10, Empty='0:00.00',
     Samples=['88:88.88'], PreviewText='7:50.76', **manual_laptime)
draw('deltabar', 'Manual Delta', (274, 288, 351, 65), Bind=d.formula('manual-delta.ncalc'),
     PositiveColor='#FF272A', NegativeColor='#19E05B',
     SegmentX=[274, 299, 324, 349, 374, 399, 424, 449, 474, 499, 524, 549, 574, 599], SegmentWidth=19,
     SegmentColor='#1A1A1A', **manual_laptime)

# Controls
draw('image', 'Throttle slot', (37, 385, 89, 69), Image='throttle-slot', MaxColors=5, **throttle_slot)
draw('value', 'Throttle setting', (41, 407, 81, 43), Color='#F4F4F4', Font=6, Align='center',
     Background='#000000', Bind='prop:DataCorePlugin.GameRawData.Telemetry.dcThrottleShape', UpdateHz=10,
     Samples=['88'], PreviewText='6', **throttle_slot)
draw('image', 'PAS slot', (130, 385, 89, 69), Image='pas-slot', MaxColors=5, **throttle_slot)
draw('image', 'PAS reference', (157, 414, 35, 29), Image='pas-reference', MaxColors=5, **throttle_slot)
draw('image', 'TC 1 slot', (256, 385, 89, 69), Image='tc-1-slot', MaxColors=5, **l_line_1)
draw('value', 'TC 1 setting', (260, 407, 81, 43), Color='#F4F4F4', Font=6, Align='center',
     Background='#000000', Bind='tcLevel', UpdateHz=10, Samples=['88'], PreviewText='4', **l_line_1)
draw('image', 'TC 2 slot', (349, 385, 89, 69), Image='tc-2-slot', MaxColors=5, **l_line_1)
draw('value', 'TC 2 setting', (353, 407, 81, 43), Color='#F4F4F4', Font=6, Align='center',
     Background='#000000',
     Bind='ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.dcTractionControl2],[TCLevel])', UpdateHz=10,
     Samples=['88'], PreviewText='4', **l_line_1)
draw('image', 'ABS slot', (442, 385, 89, 69), Image='abs-slot', MaxColors=5, **l_line_1)
draw('value', 'ABS setting', (446, 407, 81, 43), Color='#F4F4F4', Font=6, Align='center',
     Background='#000000', Bind='absLevel', UpdateHz=10, Samples=['88'], PreviewText='4', **l_line_1)
draw('image', 'TC slot', (569, 385, 89, 69), Image='tc-slot', MaxColors=5, **throttle_slot)
draw('image', 'TC reference', (596, 414, 35, 29), Image='tc-reference', MaxColors=5, **throttle_slot)
draw('image', 'Lap slot', (662, 385, 89, 69), Image='lap-slot', MaxColors=5, **l_line_1)
draw('value', 'Lap setting', (666, 407, 81, 43), Color='#F4F4F4', Font=59, Align='center',
     Background='#000000', Bind=d.formula('lap-setting.js'), UpdateHz=10, Samples=['88'], PreviewText='2',
     **l_line_1)
draw('image', 'AC slot', (662, 385, 89, 69), Image='ac-slot', MaxColors=5, **pit_page)
draw('image', 'AC reference', (689, 414, 35, 29), Image='ac-reference', MaxColors=5, **pit_page)

# TC adjustment
draw('rect', 'TC blank', (263, 205, 264, 181), Color='#000000', **tc_blank)
draw('image', 'TC banner', (263, 205, 264, 181), Image='tc-banner', MaxColors=7, Block=2, **tc_blank)
draw('image', 'TC level 0', (335, 261, 120, 68), Image='tc-level-0', MaxColors=4, Block=2, **tc_level_0)
draw('image', 'TC level 1', (335, 261, 120, 68), Image='tc-level-1', MaxColors=4, Block=2, **tc_level_1)
draw('image', 'TC level 2', (335, 261, 120, 68), Image='tc-level-2', MaxColors=4, Block=2, **tc_level_2)
draw('image', 'TC level 3', (335, 261, 120, 68), Image='tc-level-3', MaxColors=4, Block=2, **tc_level_3)
draw('image', 'TC level 4', (335, 261, 120, 68), Image='tc-level-4', MaxColors=4, Block=2, **tc_level_4)
draw('image', 'TC level 5', (335, 261, 120, 68), Image='tc-level-5', MaxColors=4, Block=2, **tc_level_5)
draw('image', 'TC level 6', (335, 261, 120, 68), Image='tc-level-6', MaxColors=4, Block=2, **tc_level_6)
draw('image', 'TC level 7', (335, 261, 120, 68), Image='tc-level-7', MaxColors=4, Block=2, **tc_level_7)
draw('image', 'TC level 8', (335, 261, 120, 68), Image='tc-level-8', MaxColors=4, Block=2, **tc_level_8)
draw('image', 'TC level 9', (335, 261, 120, 68), Image='tc-level-9', MaxColors=4, Block=2, **tc_level_9)
draw('image', 'TC level 10', (335, 261, 120, 68), Image='tc-level-10', MaxColors=4, Block=2, **tc_level_10)
draw('image', 'TC level 11', (335, 261, 120, 68), Image='tc-level-11', MaxColors=4, Block=2, **tc_level_11)
draw('image', 'TC level 12', (335, 261, 120, 68), Image='tc-level-12', MaxColors=4, Block=2, **tc_level_12)

# ABS adjustment
draw('rect', 'ABS blank', (263, 205, 264, 181), Color='#000000', **abs_blank)
draw('image', 'ABS banner', (263, 205, 264, 181), Image='abs-banner', MaxColors=7, Block=2, **abs_blank)
draw('image', 'ABS level 0', (335, 261, 120, 68), Image='abs-level-0', MaxColors=4, Block=2, **abs_level_0)
draw('image', 'ABS level 1', (335, 261, 120, 68), Image='abs-level-1', MaxColors=4, Block=2, **abs_level_1)
draw('image', 'ABS level 2', (335, 261, 120, 68), Image='abs-level-2', MaxColors=4, Block=2, **abs_level_2)
draw('image', 'ABS level 3', (335, 261, 120, 68), Image='abs-level-3', MaxColors=4, Block=2, **abs_level_3)
draw('image', 'ABS level 4', (335, 261, 120, 68), Image='abs-level-4', MaxColors=4, Block=2, **abs_level_4)
draw('image', 'ABS level 5', (335, 261, 120, 68), Image='abs-level-5', MaxColors=4, Block=2, **abs_level_5)
draw('image', 'ABS level 6', (335, 261, 120, 68), Image='abs-level-6', MaxColors=4, Block=2, **abs_level_6)
draw('image', 'ABS level 7', (335, 261, 120, 68), Image='abs-level-7', MaxColors=4, Block=2, **abs_level_7)
draw('image', 'ABS level 8', (335, 261, 120, 68), Image='abs-level-8', MaxColors=4, Block=2, **abs_level_8)
draw('image', 'ABS level 9', (335, 261, 120, 68), Image='abs-level-9', MaxColors=4, Block=2, **abs_level_9)
draw('image', 'ABS level 10', (335, 261, 120, 68), Image='abs-level-10', MaxColors=4, Block=2,
     **abs_level_10)
draw('image', 'ABS level 11', (335, 261, 120, 68), Image='abs-level-11', MaxColors=4, Block=2,
     **abs_level_11)
draw('image', 'ABS level 12', (335, 261, 120, 68), Image='abs-level-12', MaxColors=4, Block=2,
     **abs_level_12)

# Brake bias adjustment
draw('rect', 'BB blank', (263, 205, 264, 181), Color='#000000', **bb_blank)
draw('image', 'BB banner', (263, 205, 264, 181), Image='bb-banner', MaxColors=7, Block=2, **bb_blank)
draw('value', 'BB reading', (272, 255, 246, 80), Font=115, Align='center', Background='#CF141B',
     Bind='prop:DataCorePlugin.GameRawData.Telemetry.dcBrakeBias', Format='0.00', Empty='',
     Samples=['88.88'], PreviewText='54.25', **bb_blank)

# Oil and fuel warnings
draw('image', 'Oil oval', (188, 39, 414, 168), Image='oil-oval', MaxColors=6, Block=2, **oil_oval)
draw('image', 'RACE Oil oval', (188, 39, 414, 168), Image='race-oil-oval', MaxColors=6, Block=2,
     **race_oil_oval)
draw('image', 'QUALI Oil oval', (188, 39, 414, 168), Image='quali-oil-oval', MaxColors=6, Block=2,
     **quali_oil_oval)
draw('rect', 'Oil gear solid backing', (318, 61, 154, 128), Color='#EB201D', **oil_gear_solid_backing)
draw('value', 'Oil gear', (318, 61, 154, 128), Color='#000000', Font=11, Align='center',
     Background='#EB201D', Bind='gearText', Format='text', Empty='N', Samples=['N', 'R', '6'],
     PreviewText='5', **oil_gear_solid_backing)
draw('rect', 'Oil blank', (114, 207, 531, 140), Color='#000000', **oil_gear_solid_backing)
draw('image', 'Low oil warning', (162, 211, 466, 122), Image='low-oil-warning', MaxColors=6, Block=2,
     **oil_gear_solid_backing)
draw('value', 'Oil warning reading', (258, 272, 274, 54), Color='#F4F4F4', Font=8, Align='center',
     Background='#EB201D', Bind='ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.OilPress],0)*14.7',
     Format='0.00', UpdateHz=10, Samples=['18.88'], PreviewText='0.00', **oil_gear_solid_backing)
draw('image', 'Oil caution caption', (19, 260, 65, 20), Image='oil-caution-caption', MaxColors=5,
     **oil_caution_caption)
draw('value', 'Fuel used at reset', (3, 208, 145, 34), Color='#F4F4F4', Font=5, Align='right',
     Background='#000000', Bind=d.formula('fuel-used.js'), Format='0.0', UpdateHz=4, Samples=['188.88'],
     PreviewText='17.1', **fuel_used_at_reset)

# Standby and ignition masks have priority over alerts.
d.power('FORD', 'MUSTANG GT3')
d.save()
