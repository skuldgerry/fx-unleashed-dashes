#!/usr/bin/env python3
"""McLaren 720S GT3 EVO for iRacing on the FX Pro. The active area is 790 x 460.

Instrument faces are in faces/720s. The formulas in bindings/720s are embedded at build time.
The driver only needs the exported JSON file.
"""
from gt3 import Panel, when


d = Panel('720s', 'mclaren-720s-gt3-iracing',
          'iRacing - McLaren 720S GT3 EVO',
          'RACE 1, RACE 2, QUALI and PIT. Automatic page selection with brake and tyre data and '
          'an amber bias alert.',
          native=True)
d.source_credit = 'iRacing version by Skuldgerry. Original LMU reference: Redadeg\'s SimHub dash "LMGT3 McLaren 720S GT3 Evo", https://lmu-dashboards.com'
draw = d.draw

mclaren = when('ncalc:isnull([GameRunning],false)', preview=True)
lap_counters = when(['ncalc:isnull([GameRunning],false)',
       'ncalc:!(isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],0)=2)'], preview=True)
delta = when(['ncalc:isnull([GameRunning],false)',
       'ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.LapDeltaToSessionOptimalLap_OK],false)',
       'ncalc:!(isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],0)=2)'], preview=True)
race_1_caption = when(['ncalc:isnull([GameRunning],false)',
       'ncalc:!(isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],0)=1)',
       'ncalc:!(isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],0)=2)'], preview=True)
race_2_caption = when(['ncalc:isnull([GameRunning],false)',
       'ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],0)=1',
       'ncalc:!(isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],0)=2)'])
quali_caption = when(['ncalc:isnull([GameRunning],false)',
       'ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],0)=2',
       'ncalc:!(isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],0)=1)'])
high_beam = when(['ncalc:isnull([GameRunning],false)',
       d.formula('high-beam-visible-2.js')])
pit_green = when('pitLimiter')
tc1_map_banner = when(d.formula('tc1-map-banner-visible.js'))
abs_map_banner = when(d.formula('abs-map-banner-visible.js'))
bb_banner = when(d.formula('bb-banner-visible.js'))

# Instrument header
draw('label', 'McLaren', (6, 4, 211, 45), Text='McLAREN', Font=98, Align='center', Color='#F3F4F4',
     **mclaren)
draw('image', '720S GT3 badge', (581, 20, 198, 16), Image='720s-gt3-badge', MaxColors=4, **mclaren)
draw('image', 'EVO badge', (736, 39, 44, 14), Image='evo-badge', MaxColors=3, **mclaren)
draw('image', 'Upper rules', (46, 59, 697, 23), Image='upper-rules', MaxColors=6, **mclaren)
draw('image', 'Lower rules', (46, 382, 697, 22), Image='lower-rules', MaxColors=6, **mclaren)
draw('image', 'Electronics strip', (227, 7, 339, 43), Image='electronics-strip', MaxColors=6, **mclaren)
draw('value', 'MAP', (215, 22, 62, 32), Color='#197FED', Font=60, Align='center', Background='#000000',
     Bind='prop:DataCorePlugin.GameRawData.Telemetry.dcThrottleShape', UpdateHz=10, Samples=['18'],
     PreviewText='1', **mclaren)
draw('value', 'TC1', (288, 22, 62, 32), Color='#F4F4F4', Font=60, Align='center', Background='#000000',
     Bind='tcLevel', UpdateHz=10, Samples=['18'], PreviewText='4', **mclaren)
draw('value', 'TC2', (363, 22, 62, 32), Color='#E5B8E5', Font=60, Align='center', Background='#000000',
     Bind='ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.dcTractionControl2],[TCLevel])', UpdateHz=10,
     Samples=['18'], PreviewText='4', **mclaren)
draw('value', 'ABS', (436, 22, 62, 32), Color='#EE252B', Font=60, Align='center', Background='#000000',
     Bind='absLevel', UpdateHz=10, Samples=['18'], PreviewText='4', **mclaren)

# Timing, lap count and electrical system
draw('image', 'Lap counters', (10, 80, 262, 169), Image='lap-counters', MaxColors=6, **lap_counters)
draw('value', 'Prediction', (15, 100, 250, 57), Color='#F4F4F4', Font=106, Align='center',
     Background='#000000', Bind=d.formula('prediction.ncalc'), Format='time:mm\\:ss\\:ff', UpdateHz=5,
     Empty='00:01:00', Samples=['88:88:88'], PreviewText='07:53:65', **lap_counters)
draw('value', 'Delta sign', (57, 179, 35, 48), Color='#29E42B',
     ColorBind='ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.LapDeltaToSessionOptimalLap],0)',
     ColorStops=[{'Value': -1.0, 'Color': '#29E42B'}, {'Value': -0.0001, 'Color': '#29E42B'},
                 {'Value': 0.0, 'Color': '#EE252B'}, {'Value': 1.0, 'Color': '#EE252B'}], Font=97,
     Align='center', Background='#000000', Bind=d.formula('delta-sign.ncalc'), Format='text', UpdateHz=10,
     Empty='', Samples=['+', '-'], PreviewText='-', **lap_counters)
draw('value', 'Delta', (92, 179, 123, 48), Color='#29E42B',
     ColorBind='ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.LapDeltaToSessionOptimalLap],0)',
     ColorStops=[{'Value': -1.0, 'Color': '#29E42B'}, {'Value': -0.0001, 'Color': '#29E42B'},
                 {'Value': 0.0, 'Color': '#EE252B'}, {'Value': 1.0, 'Color': '#EE252B'}], Font=97,
     Align='center', Background='#000000', Bind=d.formula('delta.ncalc'), Format='time:ss\\:ff', UpdateHz=10,
     Empty='00:00', Samples=['88:88'], PreviewText='00:47', **delta)
draw('value', 'Last lap', (2, 252, 174, 36), Color='#F4F4F4', Font=60, Align='center', Background='#000000',
     Bind=d.formula('last-lap.ncalc'), Format='time:mm\\:ss\\:ff', UpdateHz=10, Empty='00:01:00',
     Samples=['88:88:88'], PreviewText='07:53:65', **lap_counters)
draw('value', 'Laps', (180, 252, 82, 36), Color='#F4F4F4', Font=60, Align='right', Background='#000000',
     Bind=d.formula('laps.js'), UpdateHz=10, Empty='0', Samples=['888'], PreviewText='2', **lap_counters)
draw('image', 'Lower readings', (25, 305, 242, 40), Image='lower-readings', MaxColors=6, **lap_counters)
draw('value', 'Coolant', (12, 346, 119, 40), Color='#197FED', ColorBind='waterTemp',
     ColorStops=[{'Value': 0.0, 'Color': '#197FED'}, {'Value': 79.999, 'Color': '#197FED'},
                 {'Value': 80.0, 'Color': '#F4F4F4'}, {'Value': 140.0, 'Color': '#F4F4F4'}], Font=98,
     Align='center', Background='#000000', Bind='waterTemp', UpdateHz=4, Samples=['188'], PreviewText='81',
     **lap_counters)
draw('value', 'Battery', (136, 346, 137, 40), Color='#F4F4F4', Font=98, Align='center', Background='#000000',
     Bind='prop:DataCorePlugin.GameRawData.Telemetry.Voltage', Format='0.0', UpdateHz=2, Samples=['88.8'],
     PreviewText='13.8', **lap_counters)

# Race 1
draw('image', 'RACE 1 caption', (6, 434, 87, 20), Image='race-1-caption', MaxColors=3, **race_1_caption)
draw('value', 'RPM', (300, 87, 192, 42), Color='#F4F4F4', Font=8, Align='center', Background='#000000',
     Bind='rpm', UpdateHz=30, Samples=['8888'], PreviewText='7046', **mclaren)
draw('value', 'Gear', (294, 131, 202, 203), Color='#F79F0C', Font=30, Align='center', Background='#000000',
     Bind='gearText', Format='text', Empty='N', Samples=['N', 'R', '6'], PreviewText='5', **mclaren)
draw('value', 'Speed', (300, 335, 190, 43), Color='#F4F4F4', Font=8, Align='center', Background='#000000',
     Bind='speed', UpdateHz=30, Samples=['388'], PreviewText='268', **mclaren)
draw('image', 'TYRE DATA caption', (556, 80, 143, 20), Image='tyre-data-caption', MaxColors=3,
     **race_1_caption)
draw('value', 'Pressure LF', (497, 110, 92, 32), Color='#197FED',
     ColorBind=d.formula('pressure-corner-colour.ncalc', corner='FrontLeft', wheel='LF'),
     ColorStops=[{'Value': 0.0, 'Color': '#197FED'}, {'Value': 166.999, 'Color': '#197FED'},
                 {'Value': 167.0, 'Color': '#F4F4F4'}, {'Value': 400.0, 'Color': '#F4F4F4'}], Font=60,
     Align='center', Background='#000000',
     Bind=d.formula('pressure-corner.ncalc', corner='FrontLeft', wheel='LF'), Format='0.0', UpdateHz=4,
     Samples=['38.8'], PreviewText='24.3', **race_1_caption)
draw('value', 'Temperature LF', (497, 142, 92, 32), Color='#197FED',
     ColorBind=d.formula('temperature-corner-colour.ncalc', corner='FrontLeft', wheel='LF'),
     ColorStops=[{'Value': -50.0, 'Color': '#197FED'}, {'Value': 49.999, 'Color': '#197FED'},
                 {'Value': 50.0, 'Color': '#F4F4F4'}, {'Value': 200.0, 'Color': '#F4F4F4'}], Font=60,
     Align='center', Background='#000000',
     Bind=d.formula('temperature-corner-colour.ncalc', corner='FrontLeft', wheel='LF'), UpdateHz=4,
     Samples=['188'], PreviewText='72', **race_1_caption)
draw('rect', 'Tyre block LF', (591, 114, 25, 48), Color='#197FED',
     ColorBind=d.formula('pressure-corner-colour.ncalc', corner='FrontLeft', wheel='LF'),
     ColorStops=[{'Value': 0.0, 'Color': '#197FED'}, {'Value': 166.999, 'Color': '#197FED'},
                 {'Value': 167.0, 'Color': '#2B840A'}, {'Value': 400.0, 'Color': '#2B840A'}],
     **race_1_caption)
draw('value', 'Pressure RF', (680, 110, 92, 32), Color='#197FED',
     ColorBind=d.formula('pressure-corner-colour.ncalc', corner='FrontRight', wheel='RF'),
     ColorStops=[{'Value': 0.0, 'Color': '#197FED'}, {'Value': 166.999, 'Color': '#197FED'},
                 {'Value': 167.0, 'Color': '#F4F4F4'}, {'Value': 400.0, 'Color': '#F4F4F4'}], Font=60,
     Align='center', Background='#000000',
     Bind=d.formula('pressure-corner.ncalc', corner='FrontRight', wheel='RF'), Format='0.0', UpdateHz=4,
     Samples=['38.8'], PreviewText='24.3', **race_1_caption)
draw('value', 'Temperature RF', (680, 142, 92, 32), Color='#197FED',
     ColorBind=d.formula('temperature-corner-colour.ncalc', corner='FrontRight', wheel='RF'),
     ColorStops=[{'Value': -50.0, 'Color': '#197FED'}, {'Value': 49.999, 'Color': '#197FED'},
                 {'Value': 50.0, 'Color': '#F4F4F4'}, {'Value': 200.0, 'Color': '#F4F4F4'}], Font=60,
     Align='center', Background='#000000',
     Bind=d.formula('temperature-corner-colour.ncalc', corner='FrontRight', wheel='RF'), UpdateHz=4,
     Samples=['188'], PreviewText='72', **race_1_caption)
draw('rect', 'Tyre block RF', (642, 114, 25, 48), Color='#197FED',
     ColorBind=d.formula('pressure-corner-colour.ncalc', corner='FrontRight', wheel='RF'),
     ColorStops=[{'Value': 0.0, 'Color': '#197FED'}, {'Value': 166.999, 'Color': '#197FED'},
                 {'Value': 167.0, 'Color': '#2B840A'}, {'Value': 400.0, 'Color': '#2B840A'}],
     **race_1_caption)
draw('value', 'Pressure LR', (497, 189, 92, 32), Color='#197FED',
     ColorBind=d.formula('pressure-corner-colour.ncalc', corner='RearLeft', wheel='LR'),
     ColorStops=[{'Value': 0.0, 'Color': '#197FED'}, {'Value': 166.999, 'Color': '#197FED'},
                 {'Value': 167.0, 'Color': '#F4F4F4'}, {'Value': 400.0, 'Color': '#F4F4F4'}], Font=60,
     Align='center', Background='#000000',
     Bind=d.formula('pressure-corner.ncalc', corner='RearLeft', wheel='LR'), Format='0.0', UpdateHz=4,
     Samples=['38.8'], PreviewText='24.3', **race_1_caption)
draw('value', 'Temperature LR', (497, 221, 92, 32), Color='#197FED',
     ColorBind=d.formula('temperature-corner-colour.ncalc', corner='RearLeft', wheel='LR'),
     ColorStops=[{'Value': -50.0, 'Color': '#197FED'}, {'Value': 49.999, 'Color': '#197FED'},
                 {'Value': 50.0, 'Color': '#F4F4F4'}, {'Value': 200.0, 'Color': '#F4F4F4'}], Font=60,
     Align='center', Background='#000000',
     Bind=d.formula('temperature-corner-colour.ncalc', corner='RearLeft', wheel='LR'), UpdateHz=4,
     Samples=['188'], PreviewText='72', **race_1_caption)
draw('rect', 'Tyre block LR', (591, 193, 25, 48), Color='#197FED',
     ColorBind=d.formula('pressure-corner-colour.ncalc', corner='RearLeft', wheel='LR'),
     ColorStops=[{'Value': 0.0, 'Color': '#197FED'}, {'Value': 166.999, 'Color': '#197FED'},
                 {'Value': 167.0, 'Color': '#2B840A'}, {'Value': 400.0, 'Color': '#2B840A'}],
     **race_1_caption)
draw('value', 'Pressure RR', (680, 189, 92, 32), Color='#197FED',
     ColorBind=d.formula('pressure-corner-colour.ncalc', corner='RearRight', wheel='RR'),
     ColorStops=[{'Value': 0.0, 'Color': '#197FED'}, {'Value': 166.999, 'Color': '#197FED'},
                 {'Value': 167.0, 'Color': '#F4F4F4'}, {'Value': 400.0, 'Color': '#F4F4F4'}], Font=60,
     Align='center', Background='#000000',
     Bind=d.formula('pressure-corner.ncalc', corner='RearRight', wheel='RR'), Format='0.0', UpdateHz=4,
     Samples=['38.8'], PreviewText='24.3', **race_1_caption)
draw('value', 'Temperature RR', (680, 221, 92, 32), Color='#197FED',
     ColorBind=d.formula('temperature-corner-colour.ncalc', corner='RearRight', wheel='RR'),
     ColorStops=[{'Value': -50.0, 'Color': '#197FED'}, {'Value': 49.999, 'Color': '#197FED'},
                 {'Value': 50.0, 'Color': '#F4F4F4'}, {'Value': 200.0, 'Color': '#F4F4F4'}], Font=60,
     Align='center', Background='#000000',
     Bind=d.formula('temperature-corner-colour.ncalc', corner='RearRight', wheel='RR'), UpdateHz=4,
     Samples=['188'], PreviewText='72', **race_1_caption)
draw('rect', 'Tyre block RR', (642, 193, 25, 48), Color='#197FED',
     ColorBind=d.formula('pressure-corner-colour.ncalc', corner='RearRight', wheel='RR'),
     ColorStops=[{'Value': 0.0, 'Color': '#197FED'}, {'Value': 166.999, 'Color': '#197FED'},
                 {'Value': 167.0, 'Color': '#2B840A'}, {'Value': 400.0, 'Color': '#2B840A'}],
     **race_1_caption)
draw('image', 'Fuel captions', (527, 256, 213, 100), Image='fuel-captions', MaxColors=6, **race_1_caption)
draw('value', 'Fuel used', (498, 296, 119, 40), Color='#F4F4F4', Font=98, Align='right',
     Background='#000000', Bind=d.formula('fuel-used.js'), Format='0.0', UpdateHz=4, Samples=['188.8'],
     PreviewText='14.1', **race_1_caption)
draw('value', 'Fuel level', (618, 296, 124, 40), Color='#F4F4F4', Font=98, Align='right',
     Background='#000000', Bind='prop:DataCorePlugin.GameRawData.Telemetry.FuelLevel', Format='0.0',
     UpdateHz=4, Samples=['188.8'], PreviewText='39.6', **race_1_caption)
draw('value', 'Last lap fuel', (541, 356, 187, 40), Color='#F4F4F4', Font=98, Align='center',
     Background='#000000', Bind=d.formula('last-lap-fuel.js'), Format='0.000', UpdateHz=30, Empty='0.000',
     Samples=['88.888'], PreviewText='14.740', **race_1_caption)

# Race 2
draw('image', 'RACE 2 caption', (6, 434, 87, 20), Image='race-2-caption', MaxColors=5, **race_2_caption)
draw('image', 'Brake temperature title', (495, 80, 277, 20), Image='brake-temperature-title', MaxColors=5,
     **race_2_caption)
draw('image', 'Brake balance title', (520, 255, 225, 20), Image='brake-balance-title', MaxColors=5,
     **race_2_caption)
draw('value', 'Brake balance', (499, 276, 268, 58), Color='#F4F4F4', Font=106, Align='center',
     Background='#000000', Bind='brakeBias', Format='0.0', UpdateHz=10, Samples=['88.8'], PreviewText='54.0',
     **race_2_caption)
draw('rect', 'Brake block FL', (591, 114, 25, 48), Color='#197FED', **race_2_caption)
draw('value', 'Brake temperature FL', (497, 118, 92, 40), Color='#197FED', Font=60, Align='center',
     Background='#000000',
     Bind="ncalc:if(isnull([BrakeTemperatureFrontLeft],0)>0,[BrakeTemperatureFrontLeft],'-')", UpdateHz=4,
     Samples=['8888'], PreviewText='-', **race_2_caption)
draw('rect', 'Brake block FR', (642, 114, 25, 48), Color='#197FED', **race_2_caption)
draw('value', 'Brake temperature FR', (680, 118, 92, 40), Color='#197FED', Font=60, Align='center',
     Background='#000000',
     Bind="ncalc:if(isnull([BrakeTemperatureFrontRight],0)>0,[BrakeTemperatureFrontRight],'-')", UpdateHz=4,
     Samples=['8888'], PreviewText='-', **race_2_caption)
draw('rect', 'Brake block RL', (591, 193, 25, 48), Color='#197FED', **race_2_caption)
draw('value', 'Brake temperature RL', (497, 197, 92, 40), Color='#197FED', Font=60, Align='center',
     Background='#000000',
     Bind="ncalc:if(isnull([BrakeTemperatureRearLeft],0)>0,[BrakeTemperatureRearLeft],'-')", UpdateHz=4,
     Samples=['8888'], PreviewText='-', **race_2_caption)
draw('rect', 'Brake block RR', (642, 193, 25, 48), Color='#197FED', **race_2_caption)
draw('value', 'Brake temperature RR', (680, 197, 92, 40), Color='#197FED', Font=60, Align='center',
     Background='#000000',
     Bind="ncalc:if(isnull([BrakeTemperatureRearRight],0)>0,[BrakeTemperatureRearRight],'-')", UpdateHz=4,
     Samples=['8888'], PreviewText='-', **race_2_caption)

# Qualifying
draw('image', 'QUALI caption', (6, 434, 86, 20), Image='quali-caption', MaxColors=5, **quali_caption)
draw('image', 'Quali last title', (37, 235, 199, 20), Image='quali-last-title', MaxColors=5, **quali_caption)
draw('image', 'Quali prediction title', (509, 122, 262, 20), Image='quali-prediction-title', MaxColors=5,
     **quali_caption)
draw('value', 'Quali prediction', (510, 144, 260, 55), Color='#F4F4F4', Font=106, Align='center',
     Background='#000000', Bind=d.formula('prediction.ncalc'), Format='time:mm\\:ss\\:ff', UpdateHz=5,
     Empty='00:01:00', Samples=['88:88:88'], PreviewText='07:53:65', **quali_caption)
draw('value', 'Quali last lap', (7, 257, 260, 55), Color='#F4F4F4', Font=106, Align='center',
     Background='#000000', Bind=d.formula('last-lap.ncalc'), Format='time:mm\\:ss\\:ff', UpdateHz=10,
     Empty='00:01:00', Samples=['88:88:88'], PreviewText='07:53:65', **quali_caption)
draw('value', 'Quali pressure FL', (565, 199, 76, 36), Color='#197FED',
     ColorBind=d.formula('pressure-corner-colour.ncalc', corner='FrontLeft', wheel='LF'),
     ColorStops=[{'Value': 0.0, 'Color': '#197FED'}, {'Value': 166.999, 'Color': '#197FED'},
                 {'Value': 167.0, 'Color': '#F4F4F4'}, {'Value': 400.0, 'Color': '#F4F4F4'}], Font=60,
     Align='center', Background='#000000',
     Bind=d.formula('pressure-corner.ncalc', corner='FrontLeft', wheel='LF'), Format='0.0', UpdateHz=4,
     Samples=['38.8'], PreviewText='24.3', **quali_caption)
draw('image', 'Quali FL', (531, 209, 31, 17), Image='quali-fl', MaxColors=5, **quali_caption)
draw('value', 'Quali pressure FR', (659, 199, 76, 36), Color='#197FED',
     ColorBind=d.formula('pressure-corner-colour.ncalc', corner='FrontRight', wheel='RF'),
     ColorStops=[{'Value': 0.0, 'Color': '#197FED'}, {'Value': 166.999, 'Color': '#197FED'},
                 {'Value': 167.0, 'Color': '#F4F4F4'}, {'Value': 400.0, 'Color': '#F4F4F4'}], Font=60,
     Align='center', Background='#000000',
     Bind=d.formula('pressure-corner.ncalc', corner='FrontRight', wheel='RF'), Format='0.0', UpdateHz=4,
     Samples=['38.8'], PreviewText='24.3', **quali_caption)
draw('image', 'Quali FR', (738, 209, 31, 17), Image='quali-fr', MaxColors=5, **quali_caption)
draw('value', 'Quali pressure RL', (565, 241, 76, 36), Color='#197FED',
     ColorBind=d.formula('pressure-corner-colour.ncalc', corner='RearLeft', wheel='LR'),
     ColorStops=[{'Value': 0.0, 'Color': '#197FED'}, {'Value': 166.999, 'Color': '#197FED'},
                 {'Value': 167.0, 'Color': '#F4F4F4'}, {'Value': 400.0, 'Color': '#F4F4F4'}], Font=60,
     Align='center', Background='#000000',
     Bind=d.formula('pressure-corner.ncalc', corner='RearLeft', wheel='LR'), Format='0.0', UpdateHz=4,
     Samples=['38.8'], PreviewText='24.3', **quali_caption)
draw('image', 'Quali RL', (531, 251, 31, 17), Image='quali-rl', MaxColors=5, **quali_caption)
draw('value', 'Quali pressure RR', (659, 241, 76, 36), Color='#197FED',
     ColorBind=d.formula('pressure-corner-colour.ncalc', corner='RearRight', wheel='RR'),
     ColorStops=[{'Value': 0.0, 'Color': '#197FED'}, {'Value': 166.999, 'Color': '#197FED'},
                 {'Value': 167.0, 'Color': '#F4F4F4'}, {'Value': 400.0, 'Color': '#F4F4F4'}], Font=60,
     Align='center', Background='#000000',
     Bind=d.formula('pressure-corner.ncalc', corner='RearRight', wheel='RR'), Format='0.0', UpdateHz=4,
     Samples=['38.8'], PreviewText='24.3', **quali_caption)
draw('image', 'Quali RR', (738, 251, 31, 17), Image='quali-rr', MaxColors=5, **quali_caption)
draw('rect', 'Quali ruler 0', (6, 135, 133, 2), Color='#325227', **quali_caption)
draw('rect', 'Quali base 0', (6, 169, 133, 2), Color='#223A1C', **quali_caption)
draw('rect', 'Delta gain 1', (121, 142, 16, 23), Color='#142C10',
     ColorBind=d.formula('delta-gain-1-colour.ncalc'),
     ColorStops=[{'Value': -10.0, 'Color': '#28CE26'},
                 {'Value': -0.07142857142857142, 'Color': '#28CE26'},
                 {'Value': -0.07132857142857142, 'Color': '#142C10'},
                 {'Value': 10.0, 'Color': '#142C10'}], **quali_caption)
draw('rect', 'Delta gain 2', (102, 142, 16, 23), Color='#142C10',
     ColorBind=d.formula('delta-gain-1-colour.ncalc'),
     ColorStops=[{'Value': -10.0, 'Color': '#28CE26'},
                 {'Value': -0.21428571428571427, 'Color': '#28CE26'},
                 {'Value': -0.21418571428571428, 'Color': '#142C10'},
                 {'Value': 10.0, 'Color': '#142C10'}], **quali_caption)
draw('rect', 'Delta gain 3', (83, 142, 16, 23), Color='#142C10',
     ColorBind=d.formula('delta-gain-1-colour.ncalc'),
     ColorStops=[{'Value': -10.0, 'Color': '#28CE26'},
                 {'Value': -0.35714285714285715, 'Color': '#28CE26'},
                 {'Value': -0.35704285714285716, 'Color': '#142C10'},
                 {'Value': 10.0, 'Color': '#142C10'}], **quali_caption)
draw('rect', 'Delta gain 4', (64, 142, 16, 23), Color='#142C10',
     ColorBind=d.formula('delta-gain-1-colour.ncalc'),
     ColorStops=[{'Value': -10.0, 'Color': '#28CE26'}, {'Value': -0.5, 'Color': '#28CE26'},
                 {'Value': -0.4999, 'Color': '#142C10'}, {'Value': 10.0, 'Color': '#142C10'}],
     **quali_caption)
draw('rect', 'Delta gain 5', (45, 142, 16, 23), Color='#142C10',
     ColorBind=d.formula('delta-gain-1-colour.ncalc'),
     ColorStops=[{'Value': -10.0, 'Color': '#28CE26'},
                 {'Value': -0.6428571428571429, 'Color': '#28CE26'},
                 {'Value': -0.6427571428571429, 'Color': '#142C10'},
                 {'Value': 10.0, 'Color': '#142C10'}], **quali_caption)
draw('rect', 'Delta gain 6', (26, 142, 16, 23), Color='#142C10',
     ColorBind=d.formula('delta-gain-1-colour.ncalc'),
     ColorStops=[{'Value': -10.0, 'Color': '#28CE26'},
                 {'Value': -0.7857142857142857, 'Color': '#28CE26'},
                 {'Value': -0.7856142857142857, 'Color': '#142C10'},
                 {'Value': 10.0, 'Color': '#142C10'}], **quali_caption)
draw('rect', 'Delta gain 7', (7, 142, 16, 23), Color='#142C10',
     ColorBind=d.formula('delta-gain-1-colour.ncalc'),
     ColorStops=[{'Value': -10.0, 'Color': '#28CE26'},
                 {'Value': -0.9285714285714286, 'Color': '#28CE26'},
                 {'Value': -0.9284714285714286, 'Color': '#142C10'},
                 {'Value': 10.0, 'Color': '#142C10'}], **quali_caption)
draw('rect', 'Tick 0 0', (6, 121, 2, 14), Color='#335D2B', **quali_caption)
draw('rect', 'Tick 0 1', (33, 121, 2, 14), Color='#335D2B', **quali_caption)
draw('rect', 'Tick 0 2', (59, 121, 2, 14), Color='#335D2B', **quali_caption)
draw('rect', 'Tick 0 3', (86, 121, 2, 14), Color='#335D2B', **quali_caption)
draw('rect', 'Tick 0 4', (112, 121, 2, 14), Color='#335D2B', **quali_caption)
draw('rect', 'Tick 0 5', (139, 121, 2, 14), Color='#335D2B', **quali_caption)
draw('rect', 'Quali ruler 1', (139, 135, 133, 2), Color='#562324', **quali_caption)
draw('rect', 'Quali base 1', (139, 169, 133, 2), Color='#431E1B', **quali_caption)
draw('rect', 'Delta loss 1', (140, 142, 16, 23), Color='#2C1011',
     ColorBind=d.formula('delta-gain-1-colour.ncalc'),
     ColorStops=[{'Value': -10.0, 'Color': '#2C1011'},
                 {'Value': 0.07132857142857142, 'Color': '#2C1011'},
                 {'Value': 0.07142857142857142, 'Color': '#E21D1E'},
                 {'Value': 10.0, 'Color': '#E21D1E'}], **quali_caption)
draw('rect', 'Delta loss 2', (159, 142, 16, 23), Color='#2C1011',
     ColorBind=d.formula('delta-gain-1-colour.ncalc'),
     ColorStops=[{'Value': -10.0, 'Color': '#2C1011'},
                 {'Value': 0.21418571428571428, 'Color': '#2C1011'},
                 {'Value': 0.21428571428571427, 'Color': '#E21D1E'},
                 {'Value': 10.0, 'Color': '#E21D1E'}], **quali_caption)
draw('rect', 'Delta loss 3', (178, 142, 16, 23), Color='#2C1011',
     ColorBind=d.formula('delta-gain-1-colour.ncalc'),
     ColorStops=[{'Value': -10.0, 'Color': '#2C1011'},
                 {'Value': 0.35704285714285716, 'Color': '#2C1011'},
                 {'Value': 0.35714285714285715, 'Color': '#E21D1E'},
                 {'Value': 10.0, 'Color': '#E21D1E'}], **quali_caption)
draw('rect', 'Delta loss 4', (197, 142, 16, 23), Color='#2C1011',
     ColorBind=d.formula('delta-gain-1-colour.ncalc'),
     ColorStops=[{'Value': -10.0, 'Color': '#2C1011'}, {'Value': 0.4999, 'Color': '#2C1011'},
                 {'Value': 0.5, 'Color': '#E21D1E'}, {'Value': 10.0, 'Color': '#E21D1E'}], **quali_caption)
draw('rect', 'Delta loss 5', (216, 142, 16, 23), Color='#2C1011',
     ColorBind=d.formula('delta-gain-1-colour.ncalc'),
     ColorStops=[{'Value': -10.0, 'Color': '#2C1011'},
                 {'Value': 0.6427571428571429, 'Color': '#2C1011'},
                 {'Value': 0.6428571428571429, 'Color': '#E21D1E'},
                 {'Value': 10.0, 'Color': '#E21D1E'}], **quali_caption)
draw('rect', 'Delta loss 6', (235, 142, 16, 23), Color='#2C1011',
     ColorBind=d.formula('delta-gain-1-colour.ncalc'),
     ColorStops=[{'Value': -10.0, 'Color': '#2C1011'},
                 {'Value': 0.7856142857142857, 'Color': '#2C1011'},
                 {'Value': 0.7857142857142857, 'Color': '#E21D1E'},
                 {'Value': 10.0, 'Color': '#E21D1E'}], **quali_caption)
draw('rect', 'Delta loss 7', (254, 142, 16, 23), Color='#2C1011',
     ColorBind=d.formula('delta-gain-1-colour.ncalc'),
     ColorStops=[{'Value': -10.0, 'Color': '#2C1011'},
                 {'Value': 0.9284714285714286, 'Color': '#2C1011'},
                 {'Value': 0.9285714285714286, 'Color': '#E21D1E'},
                 {'Value': 10.0, 'Color': '#E21D1E'}], **quali_caption)
draw('rect', 'Tick 1 0', (139, 121, 2, 14), Color='#335D2B', **quali_caption)
draw('rect', 'Tick 1 1', (166, 121, 2, 14), Color='#651F20', **quali_caption)
draw('rect', 'Tick 1 2', (192, 121, 2, 14), Color='#651F20', **quali_caption)
draw('rect', 'Tick 1 3', (219, 121, 2, 14), Color='#651F20', **quali_caption)
draw('rect', 'Tick 1 4', (245, 121, 2, 14), Color='#651F20', **quali_caption)
draw('rect', 'Tick 1 5', (272, 121, 2, 14), Color='#651F20', **quali_caption)
draw('image', 'Scale -1', (0, 106, 19, 14), Image='scale-1', MaxColors=5, **quali_caption)
draw('image', 'Scale 0', (132, 106, 14, 14), Image='scale-0', MaxColors=5, **quali_caption)
draw('image', 'Scale 1', (266, 106, 13, 14), Image='scale-1-97', MaxColors=5, **quali_caption)

# Headlights
draw('image', 'Dipped beam', (729, 414, 49, 35), Image='dipped-beam', MaxColors=4, Block=2, **mclaren)
draw('image', 'High beam', (678, 416, 46, 33), Image='high-beam', MaxColors=3, **high_beam)

# Pit limiter
draw('rect', 'Pit green', (0, 0, 790, 460), Color='#2B840A', **pit_green)
draw('label', 'Pit McLaren', (6, 4, 211, 45), Text='McLAREN', Font=98, Align='center', Color='#F3F4F4',
     **pit_green)
draw('image', 'Pit 720S GT3 badge', (581, 20, 198, 16), Image='pit-720s-gt3-badge', MaxColors=4, **pit_green)
draw('value', 'Pit speed', (215, 0, 362, 128), Color='#F4F4F4', Font=95, Align='center',
     Background='#2B840A', Bind='speed', Format='0.00', UpdateHz=30, Samples=['288.88'], PreviewText='60.00',
     **pit_green)
draw('image', 'Drop start', (35, 55, 146, 89), Image='drop-start', MaxColors=6, **pit_green)
draw('image', 'FUEL USED caption', (615, 81, 137, 19), Image='fuel-used-caption', MaxColors=3, **pit_green)
draw('value', 'Pit fuel used', (594, 111, 148, 40), Color='#F4F4F4', Font=98, Align='right',
     Background='#2B840A', Bind=d.formula('fuel-used.js'), Format='0.0', UpdateHz=4, Samples=['188.8'],
     PreviewText='0.5', **pit_green)
draw('value', 'Pit pressure LF', (305, 145, 82, 32), Color='#197FED',
     ColorBind=d.formula('pressure-corner-colour.ncalc', corner='FrontLeft', wheel='LF'),
     ColorStops=[{'Value': 0.0, 'Color': '#197FED'}, {'Value': 166.999, 'Color': '#197FED'},
                 {'Value': 167.0, 'Color': '#F4F4F4'}, {'Value': 400.0, 'Color': '#F4F4F4'}], Font=60,
     Align='center', Background='#2B840A',
     Bind=d.formula('pressure-corner.ncalc', corner='FrontLeft', wheel='LF'), Format='0.0', UpdateHz=4,
     Samples=['38.8'], PreviewText='24.3', **pit_green)
draw('image', 'Pit left', (273, 150, 32, 60), Image='pit-left', MaxColors=6, **pit_green)
draw('value', 'Pit pressure RF', (397, 145, 82, 32), Color='#197FED',
     ColorBind=d.formula('pressure-corner-colour.ncalc', corner='FrontRight', wheel='RF'),
     ColorStops=[{'Value': 0.0, 'Color': '#197FED'}, {'Value': 166.999, 'Color': '#197FED'},
                 {'Value': 167.0, 'Color': '#F4F4F4'}, {'Value': 400.0, 'Color': '#F4F4F4'}], Font=60,
     Align='center', Background='#2B840A',
     Bind=d.formula('pressure-corner.ncalc', corner='FrontRight', wheel='RF'), Format='0.0', UpdateHz=4,
     Samples=['38.8'], PreviewText='24.3', **pit_green)
draw('image', 'Pit right', (481, 150, 32, 60), Image='pit-right', MaxColors=6, **pit_green)
draw('value', 'Pit pressure LR', (305, 186, 82, 32), Color='#197FED',
     ColorBind=d.formula('pressure-corner-colour.ncalc', corner='RearLeft', wheel='LR'),
     ColorStops=[{'Value': 0.0, 'Color': '#197FED'}, {'Value': 166.999, 'Color': '#197FED'},
                 {'Value': 167.0, 'Color': '#F4F4F4'}, {'Value': 400.0, 'Color': '#F4F4F4'}], Font=60,
     Align='center', Background='#2B840A',
     Bind=d.formula('pressure-corner.ncalc', corner='RearLeft', wheel='LR'), Format='0.0', UpdateHz=4,
     Samples=['38.8'], PreviewText='24.3', **pit_green)
draw('value', 'Pit pressure RR', (397, 186, 82, 32), Color='#197FED',
     ColorBind=d.formula('pressure-corner-colour.ncalc', corner='RearRight', wheel='RR'),
     ColorStops=[{'Value': 0.0, 'Color': '#197FED'}, {'Value': 166.999, 'Color': '#197FED'},
                 {'Value': 167.0, 'Color': '#F4F4F4'}, {'Value': 400.0, 'Color': '#F4F4F4'}], Font=60,
     Align='center', Background='#2B840A',
     Bind=d.formula('pressure-corner.ncalc', corner='RearRight', wheel='RR'), Format='0.0', UpdateHz=4,
     Samples=['38.8'], PreviewText='24.3', **pit_green)
draw('image', 'Pit timing', (23, 262, 739, 20), Image='pit-timing', MaxColors=6, **pit_green)
draw('value', 'Pit bias', (24, 287, 236, 64), Color='#F4F4F4', Font=68, Align='center', Background='#2B840A',
     Bind='brakeBias', Format='0.0', UpdateHz=15, Samples=['88.8'], PreviewText='54.2', **pit_green)
draw('value', 'Pit gear', (294, 231, 202, 203), Color='#F4F4F4', Font=30, Align='center',
     Background='#2B840A', Bind='gearText', Format='text', Empty='N', Samples=['N', 'R', '6'],
     PreviewText='1', **pit_green)
draw('value', 'Pit lane clock', (546, 287, 232, 64), Color='#F4F4F4', Font=68, Align='center',
     Background='#2B840A', Bind=d.formula('pit-lane-clock.js'), Format='time:m\\:ss\\:f', UpdateHz=10,
     Empty='0:01:0', Samples=['8:88:8'], PreviewText='0:01:0', **pit_green)
draw('image', 'COOLANT TEMP caption', (566, 349, 197, 20), Image='coolant-temp-caption', MaxColors=3,
     **pit_green)
draw('value', 'Pit coolant', (564, 376, 193, 44), Color='#197FED', ColorBind='waterTemp',
     ColorStops=[{'Value': 0.0, 'Color': '#197FED'}, {'Value': 79.999, 'Color': '#197FED'},
                 {'Value': 80.0, 'Color': '#F4F4F4'}, {'Value': 140.0, 'Color': '#F4F4F4'}], Font=96,
     Align='center', Background='#2B840A', Bind='waterTemp', UpdateHz=4, Samples=['188'], PreviewText='78',
     **pit_green)

# Control changes
draw('image', 'TC1 MAP banner', (499, 113, 273, 60), Image='tc1-map-banner', MaxColors=14, **tc1_map_banner)
draw('value', 'TC1 MAP level', (685, 127, 56, 32), Color='#F4F4F4', Font=60, Align='center',
     Background='#1B641E', Bind='tcLevel', Samples=['18'], PreviewText='4', **tc1_map_banner)
draw('image', 'ABS MAP banner', (499, 118, 273, 111), Image='abs-map-banner', MaxColors=14, **abs_map_banner)
draw('value', 'ABS MAP level', (685, 157, 56, 32), Color='#F4F4F4', Font=60, Align='center',
     Background='#1B641E', Bind='absLevel', Samples=['18'], PreviewText='4', **abs_map_banner)
draw('image', 'BB banner', (499, 113, 273, 60), Image='bb-banner', MaxColors=14, **bb_banner)
draw('value', 'BB reading', (663, 127, 100, 32), Color='#F4F4F4', Font=60, Align='center',
     Background='#A55203', Bind='prop:DataCorePlugin.GameRawData.Telemetry.dcBrakeBias', Format='0.0',
     Samples=['88.8'], PreviewText='54.2', **bb_banner)

# Standby and ignition masks have priority over alerts.
d.power('McLAREN', '720S GT3 EVO', stop_speed=4)
d.save()
