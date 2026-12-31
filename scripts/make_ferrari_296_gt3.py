#!/usr/bin/env python3
"""Ferrari 296 GT3 for iRacing on the FX Pro. The active area is 790 x 460.

Instrument faces are in faces/296. The formulas in bindings/296 are embedded at build time.
The driver only needs the exported JSON file.
"""
from gt3 import Panel, when


d = Panel('296', 'ferrari-296-gt3-iracing',
          'iRacing - Ferrari 296 GT3',
          'RACE 1, QUALI and PIT. Tyre pressures in bar. Yellow brake bias ribbon and last-lap '
          'consumption in litres.',
          native=True, pages=['iRacing'])
d.source_credit = 'iRacing version by Skuldgerry. Original LMU reference: Redadeg\'s SimHub dash "LMGT3 Ferrari 296", https://lmu-dashboards.com'
draw = d.draw

race_mode_header = when(['page:0',
       'ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],0)<>1'], preview=True)
quali_mode_header = when('ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],0)=1')
road_speed_edge = when('ncalc:isnull([DataCorePlugin.GameRawData.Telemetry.dcDashPage],0)<>1', preview=True)
engine_braking_header = when('page:0', preview=True)
p_fl_cold_header = when(d.formula('p-fl-cold-header-visible.ncalc', corner='FrontLeft'))
p_fl_night_header = when(d.formula('p-fl-night-header-visible.ncalc', corner='FrontLeft'), preview=True)
t_fl_cold_header = when('ncalc:isnull(([TyreTemperatureFrontLeft]),0)>0 and ([TyreTemperatureFrontLeft])<65')
t_fl_night_header = when('ncalc:not (isnull(([TyreTemperatureFrontLeft]),0)>0 and ([TyreTemperatureFrontLeft])<65)', preview=True)
p_fr_cold_header = when(d.formula('p-fl-cold-header-visible.ncalc', corner='FrontRight'))
p_fr_night_header = when(d.formula('p-fl-night-header-visible.ncalc', corner='FrontRight'), preview=True)
t_fr_cold_header = when('ncalc:isnull(([TyreTemperatureFrontRight]),0)>0 and ([TyreTemperatureFrontRight])<65')
t_fr_night_header = when('ncalc:not (isnull(([TyreTemperatureFrontRight]),0)>0 and ([TyreTemperatureFrontRight])<65)', preview=True)
p_rl_cold_header = when(d.formula('p-fl-cold-header-visible.ncalc', corner='RearLeft'))
p_rl_night_header = when(d.formula('p-fl-night-header-visible.ncalc', corner='RearLeft'), preview=True)
t_rl_cold_header = when('ncalc:isnull(([TyreTemperatureRearLeft]),0)>0 and ([TyreTemperatureRearLeft])<65')
t_rl_night_header = when('ncalc:not (isnull(([TyreTemperatureRearLeft]),0)>0 and ([TyreTemperatureRearLeft])<65)', preview=True)
p_rr_cold_header = when(d.formula('p-fl-cold-header-visible.ncalc', corner='RearRight'))
p_rr_night_header = when(d.formula('p-fl-night-header-visible.ncalc', corner='RearRight'), preview=True)
t_rr_cold_header = when('ncalc:isnull(([TyreTemperatureRearRight]),0)>0 and ([TyreTemperatureRearRight])<65')
t_rr_night_header = when('ncalc:not (isnull(([TyreTemperatureRearRight]),0)>0 and ([TyreTemperatureRearRight])<65)', preview=True)
difference_gain_header = when(d.formula('difference-gain-header-visible.ncalc'), preview=True)
difference_initial_header = when('ncalc:not (isnull([DataCorePlugin.GameRawData.Telemetry.LapDeltaToSessionOptimalLap_OK],false))')
difference_loss_header = when(d.formula('difference-loss-header-visible.ncalc'))
pit_race_mask = when('pitLimiter')
balance_forward_accent = when(['brakeBiasForward', 'lastAdjustmentBias'])
balance_rearward_accent = when(['brakeBiasRearward', 'lastAdjustmentBias'])
traction_accent = when('lastAdjustmentTc')
antilock_accent = when('lastAdjustmentAbs')
green_flag_l = when('ncalc:[Flag_Green]=1')
blue_flag_l = when('ncalc:[Flag_Blue]=1')
yellow_flag_l = when('ncalc:[Flag_Yellow]=1')

# Screen selector and speed
draw('image', 'Race mode header', (10, 5, 144, 36), Image='race-mode-header', MaxColors=16, Block=2,
     **race_mode_header)
draw('image', 'QUALI mode header', (10, 5, 144, 36), Image='quali-mode-header', MaxColors=16, Block=2,
     **quali_mode_header)
draw('rect', 'Road speed edge', (10, 43, 144, 72), Color='#373B44', **road_speed_edge)
draw('rect', 'Road speed reading', (11, 63, 142, 51), Color='#141519', **road_speed_edge)
draw('image', 'Road speed header', (11, 44, 142, 19), Image='road-speed-header', MaxColors=16, Block=2,
     **race_mode_header)
draw('value', 'Road speed', (13, 63, 138, 50), Color='#F4F5F5', Font=100, Align='right',
     Background='#141519', Bind='speed', UpdateHz=30, Empty='0', Samples=['388'], PreviewText='254',
     **road_speed_edge)

# Engine braking, balance and lap number
draw('rect', 'Engine braking edge', (163, 5, 73, 71), Color='#373B44')
draw('rect', 'Engine braking reading', (164, 34, 71, 41), Color='#141519')
draw('image', 'Engine braking header', (164, 6, 71, 28), Image='engine-braking-header', MaxColors=16,
     Block=2, **engine_braking_header)
draw('value', 'Engine braking', (166, 34, 67, 40), Color='#F4F5F5', Font=98, Align='center',
     Background='#141519', Bind='ncalc:3', UpdateHz=2, Samples=['18'], PreviewText='3')
draw('rect', 'Balance edge', (544, 3, 82, 73), Color='#536378')
draw('rect', 'Balance reading', (545, 33, 80, 42), Color='#434E61')
draw('image', 'Balance header', (545, 4, 80, 29), Image='balance-header', MaxColors=16, Block=2,
     **engine_braking_header)
draw('value', 'Balance', (547, 33, 76, 41), Color='#F4F5F5', Font=98, Align='center', Background='#434E61',
     Bind='brakeBias', Format='0.0', UpdateHz=20, Samples=['88.8'], PreviewText='50.9')
draw('rect', 'Lap counter edge', (629, 3, 86, 73), Color='#536378')
draw('rect', 'Lap counter reading', (630, 33, 84, 42), Color='#434E61')
draw('image', 'Lap counter header', (630, 4, 84, 29), Image='lap-counter-header', MaxColors=16, Block=2,
     **engine_braking_header)
draw('value', 'Lap counter', (632, 33, 80, 41), Color='#F4F5F5', Font=98, Align='center',
     Background='#434E61', Bind='prop:DataCorePlugin.GameRawData.Telemetry.Lap', UpdateHz=5, Empty='0',
     Samples=['888'], PreviewText='2')

# Tachometer and gear
draw('image', 'RPM marks', (257, 75, 277, 30), Image='rpm-marks', MaxColors=5, **engine_braking_header)
draw('rect', 'RPM upper rule', (260, 104, 245, 1), Color='#C6CED7')
draw('bar', 'RPM 1500', (261, 108, 15, 17), Color='#F4F5F5', Fill='#26292C', Bind='rpm', UpdateHz=30,
     Min=1499.0, Max=1500.0)
draw('bar', 'RPM 2000', (280, 108, 15, 17), Color='#F4F5F5', Fill='#26292C', Bind='rpm', UpdateHz=30,
     Min=1999.0, Max=2000.0)
draw('bar', 'RPM 2500', (299, 108, 15, 17), Color='#F4F5F5', Fill='#26292C', Bind='rpm', UpdateHz=30,
     Min=2499.0, Max=2500.0)
draw('bar', 'RPM 3000', (318, 108, 15, 17), Color='#F4F5F5', Fill='#26292C', Bind='rpm', UpdateHz=30,
     Min=2999.0, Max=3000.0)
draw('bar', 'RPM 3500', (337, 108, 15, 17), Color='#F4F5F5', Fill='#26292C', Bind='rpm', UpdateHz=30,
     Min=3499.0, Max=3500.0)
draw('bar', 'RPM 4000', (356, 108, 15, 17), Color='#F4F5F5', Fill='#26292C', Bind='rpm', UpdateHz=30,
     Min=3999.0, Max=4000.0)
draw('bar', 'RPM 4500', (375, 108, 15, 17), Color='#F4F5F5', Fill='#26292C', Bind='rpm', UpdateHz=30,
     Min=4499.0, Max=4500.0)
draw('bar', 'RPM 5000', (394, 108, 15, 17), Color='#F4F5F5', Fill='#26292C', Bind='rpm', UpdateHz=30,
     Min=4999.0, Max=5000.0)
draw('bar', 'RPM 5500', (413, 108, 15, 17), Color='#F4F5F5', Fill='#26292C', Bind='rpm', UpdateHz=30,
     Min=5499.0, Max=5500.0)
draw('bar', 'RPM 6000', (432, 108, 15, 17), Color='#F4F5F5', Fill='#26292C', Bind='rpm', UpdateHz=30,
     Min=5999.0, Max=6000.0)
draw('bar', 'RPM 6500', (451, 108, 15, 17), Color='#F4F5F5', Fill='#26292C', Bind='rpm', UpdateHz=30,
     Min=6499.0, Max=6500.0)
draw('bar', 'RPM 7000', (470, 108, 15, 17), Color='#F4F5F5', Fill='#26292C', Bind='rpm', Min=6999.0,
     Max=7000.0)
draw('bar', 'RPM 7500', (489, 108, 15, 17), Color='#FF2A19', Fill='#26292C', Bind='rpm', Min=7499.0,
     Max=7500.0)
draw('rect', 'RPM lower rule', (268, 129, 239, 1), Color='#CCD3DA')
draw('rect', 'Shift edge', (317, 137, 148, 149), Color='#373B44')
draw('rect', 'Shift reading', (318, 165, 146, 120), Color='#141519')
draw('image', 'Shift header', (318, 138, 146, 27), Image='shift-header', MaxColors=16, Block=2,
     **engine_braking_header)
draw('value', 'Gear', (328, 165, 126, 119), Color='#F4F5F5', Font=117, Align='center', Background='#141519',
     Bind='gearText', Format='text', Empty='N', Samples=['N', 'R', '8'], PreviewText='5')

# Tyre pressures and temperatures
draw('rect', 'P FL edge', (12, 119, 109, 84), Color='#373B44',
     ColorBind=d.formula('p-corner-edge-colour.ncalc', corner='FrontLeft'),
     ColorStops=[{'Value': 0.0, 'Color': '#373B44'}, {'Value': 1.0, 'Color': '#257DAC'}])
draw('rect', 'P FL reading', (13, 152, 107, 50), Color='#141519',
     ColorBind=d.formula('p-corner-edge-colour.ncalc', corner='FrontLeft'),
     ColorStops=[{'Value': 0.0, 'Color': '#141519'}, {'Value': 1.0, 'Color': '#145483'}])
draw('image', 'P FL cold header', (13, 120, 107, 32), Image='p-fl-cold-header', MaxColors=16, Block=2,
     **p_fl_cold_header)
draw('image', 'P FL night header', (13, 120, 107, 32), Image='p-fl-night-header', MaxColors=16, Block=2,
     **p_fl_night_header)
draw('value', 'P FL', (15, 152, 103, 49), Color='#F4F5F5', Font=97, Align='center',
     Bind=d.formula('p-corner.js', corner='FrontLeft', wheel='LF'), Format='0.00', UpdateHz=2,
     Samples=['8.88'], PreviewText='1.59')
draw('rect', 'T FL edge', (551, 119, 109, 84), Color='#373B44',
     ColorBind='ncalc:if(isnull(([TyreTemperatureFrontLeft]),0)>0 and ([TyreTemperatureFrontLeft])<65,1,0)',
     ColorStops=[{'Value': 0.0, 'Color': '#373B44'}, {'Value': 1.0, 'Color': '#257DAC'}])
draw('rect', 'T FL reading', (552, 152, 107, 50), Color='#141519',
     ColorBind='ncalc:if(isnull(([TyreTemperatureFrontLeft]),0)>0 and ([TyreTemperatureFrontLeft])<65,1,0)',
     ColorStops=[{'Value': 0.0, 'Color': '#141519'}, {'Value': 1.0, 'Color': '#145483'}])
draw('image', 'T FL cold header', (552, 120, 107, 32), Image='t-fl-cold-header', MaxColors=16, Block=2,
     **t_fl_cold_header)
draw('image', 'T FL night header', (552, 120, 107, 32), Image='t-fl-night-header', MaxColors=16, Block=2,
     **t_fl_night_header)
draw('value', 'T FL', (554, 152, 103, 49), Color='#F4F5F5', Font=97, Align='center',
     Bind="ncalc:if(isnull(([TyreTemperatureFrontLeft]),0)>0,([TyreTemperatureFrontLeft]),'-')", UpdateHz=2,
     Samples=['188'], PreviewText='81')
draw('rect', 'P FR edge', (129, 119, 109, 84), Color='#373B44',
     ColorBind=d.formula('p-corner-edge-colour.ncalc', corner='FrontRight'),
     ColorStops=[{'Value': 0.0, 'Color': '#373B44'}, {'Value': 1.0, 'Color': '#257DAC'}])
draw('rect', 'P FR reading', (130, 152, 107, 50), Color='#141519',
     ColorBind=d.formula('p-corner-edge-colour.ncalc', corner='FrontRight'),
     ColorStops=[{'Value': 0.0, 'Color': '#141519'}, {'Value': 1.0, 'Color': '#145483'}])
draw('image', 'P FR cold header', (130, 120, 107, 32), Image='p-fr-cold-header', MaxColors=16, Block=2,
     **p_fr_cold_header)
draw('image', 'P FR night header', (130, 120, 107, 32), Image='p-fr-night-header', MaxColors=16, Block=2,
     **p_fr_night_header)
draw('value', 'P FR', (132, 152, 103, 49), Color='#F4F5F5', Font=97, Align='center',
     Bind=d.formula('p-corner.js', corner='FrontRight', wheel='RF'), Format='0.00', UpdateHz=2,
     Samples=['8.88'], PreviewText='1.59')
draw('rect', 'T FR edge', (668, 119, 109, 84), Color='#373B44',
     ColorBind='ncalc:if(isnull(([TyreTemperatureFrontRight]),0)>0 and ([TyreTemperatureFrontRight])<65,1,0)',
     ColorStops=[{'Value': 0.0, 'Color': '#373B44'}, {'Value': 1.0, 'Color': '#257DAC'}])
draw('rect', 'T FR reading', (669, 152, 107, 50), Color='#141519',
     ColorBind='ncalc:if(isnull(([TyreTemperatureFrontRight]),0)>0 and ([TyreTemperatureFrontRight])<65,1,0)',
     ColorStops=[{'Value': 0.0, 'Color': '#141519'}, {'Value': 1.0, 'Color': '#145483'}])
draw('image', 'T FR cold header', (669, 120, 107, 32), Image='t-fr-cold-header', MaxColors=16, Block=2,
     **t_fr_cold_header)
draw('image', 'T FR night header', (669, 120, 107, 32), Image='t-fr-night-header', MaxColors=16, Block=2,
     **t_fr_night_header)
draw('value', 'T FR', (671, 152, 103, 49), Color='#F4F5F5', Font=97, Align='center',
     Bind="ncalc:if(isnull(([TyreTemperatureFrontRight]),0)>0,([TyreTemperatureFrontRight]),'-')",
     UpdateHz=2, Samples=['188'], PreviewText='81')
draw('rect', 'P RL edge', (12, 207, 109, 84), Color='#373B44',
     ColorBind=d.formula('p-corner-edge-colour.ncalc', corner='RearLeft'),
     ColorStops=[{'Value': 0.0, 'Color': '#373B44'}, {'Value': 1.0, 'Color': '#257DAC'}])
draw('rect', 'P RL reading', (13, 240, 107, 50), Color='#141519',
     ColorBind=d.formula('p-corner-edge-colour.ncalc', corner='RearLeft'),
     ColorStops=[{'Value': 0.0, 'Color': '#141519'}, {'Value': 1.0, 'Color': '#145483'}])
draw('image', 'P RL cold header', (13, 208, 107, 32), Image='p-rl-cold-header', MaxColors=16, Block=2,
     **p_rl_cold_header)
draw('image', 'P RL night header', (13, 208, 107, 32), Image='p-rl-night-header', MaxColors=16, Block=2,
     **p_rl_night_header)
draw('value', 'P RL', (15, 240, 103, 49), Color='#F4F5F5', Font=97, Align='center',
     Bind=d.formula('p-corner.js', corner='RearLeft', wheel='LR'), Format='0.00', UpdateHz=2,
     Samples=['8.88'], PreviewText='1.59')
draw('rect', 'T RL edge', (551, 207, 109, 84), Color='#373B44',
     ColorBind='ncalc:if(isnull(([TyreTemperatureRearLeft]),0)>0 and ([TyreTemperatureRearLeft])<65,1,0)',
     ColorStops=[{'Value': 0.0, 'Color': '#373B44'}, {'Value': 1.0, 'Color': '#257DAC'}])
draw('rect', 'T RL reading', (552, 240, 107, 50), Color='#141519',
     ColorBind='ncalc:if(isnull(([TyreTemperatureRearLeft]),0)>0 and ([TyreTemperatureRearLeft])<65,1,0)',
     ColorStops=[{'Value': 0.0, 'Color': '#141519'}, {'Value': 1.0, 'Color': '#145483'}])
draw('image', 'T RL cold header', (552, 208, 107, 32), Image='t-rl-cold-header', MaxColors=16, Block=2,
     **t_rl_cold_header)
draw('image', 'T RL night header', (552, 208, 107, 32), Image='t-rl-night-header', MaxColors=16, Block=2,
     **t_rl_night_header)
draw('value', 'T RL', (554, 240, 103, 49), Color='#F4F5F5', Font=97, Align='center',
     Bind="ncalc:if(isnull(([TyreTemperatureRearLeft]),0)>0,([TyreTemperatureRearLeft]),'-')", UpdateHz=2,
     Samples=['188'], PreviewText='81')
draw('rect', 'P RR edge', (129, 207, 109, 84), Color='#373B44',
     ColorBind=d.formula('p-corner-edge-colour.ncalc', corner='RearRight'),
     ColorStops=[{'Value': 0.0, 'Color': '#373B44'}, {'Value': 1.0, 'Color': '#257DAC'}])
draw('rect', 'P RR reading', (130, 240, 107, 50), Color='#141519',
     ColorBind=d.formula('p-corner-edge-colour.ncalc', corner='RearRight'),
     ColorStops=[{'Value': 0.0, 'Color': '#141519'}, {'Value': 1.0, 'Color': '#145483'}])
draw('image', 'P RR cold header', (130, 208, 107, 32), Image='p-rr-cold-header', MaxColors=16, Block=2,
     **p_rr_cold_header)
draw('image', 'P RR night header', (130, 208, 107, 32), Image='p-rr-night-header', MaxColors=16, Block=2,
     **p_rr_night_header)
draw('value', 'P RR', (132, 240, 103, 49), Color='#F4F5F5', Font=97, Align='center',
     Bind=d.formula('p-corner.js', corner='RearRight', wheel='RR'), Format='0.00', UpdateHz=2,
     Samples=['8.88'], PreviewText='1.59')
draw('rect', 'T RR edge', (668, 207, 109, 84), Color='#373B44',
     ColorBind='ncalc:if(isnull(([TyreTemperatureRearRight]),0)>0 and ([TyreTemperatureRearRight])<65,1,0)',
     ColorStops=[{'Value': 0.0, 'Color': '#373B44'}, {'Value': 1.0, 'Color': '#257DAC'}])
draw('rect', 'T RR reading', (669, 240, 107, 50), Color='#141519',
     ColorBind='ncalc:if(isnull(([TyreTemperatureRearRight]),0)>0 and ([TyreTemperatureRearRight])<65,1,0)',
     ColorStops=[{'Value': 0.0, 'Color': '#141519'}, {'Value': 1.0, 'Color': '#145483'}])
draw('image', 'T RR cold header', (669, 208, 107, 32), Image='t-rr-cold-header', MaxColors=16, Block=2,
     **t_rr_cold_header)
draw('image', 'T RR night header', (669, 208, 107, 32), Image='t-rr-night-header', MaxColors=16, Block=2,
     **t_rr_night_header)
draw('value', 'T RR', (671, 240, 103, 49), Color='#F4F5F5', Font=97, Align='center',
     Bind="ncalc:if(isnull(([TyreTemperatureRearRight]),0)>0,([TyreTemperatureRearRight]),'-')", UpdateHz=2,
     Samples=['188'], PreviewText='81')

# Driver settings and fuel
draw('rect', 'PED edge', (4, 298, 74, 78), Color='#373B44')
draw('rect', 'PED reading', (5, 327, 72, 48), Color='#141519')
draw('image', 'PED header', (5, 299, 72, 28), Image='ped-header', MaxColors=16, Block=2,
     **engine_braking_header)
draw('value', 'PED', (7, 327, 68, 47), Color='#F4F5F5', Font=97, Align='center', Background='#141519',
     Bind='prop:DataCorePlugin.GameRawData.Telemetry.dcThrottleShape', UpdateHz=20, Samples=['18'],
     PreviewText='1')
draw('rect', 'ENG edge', (80, 298, 74, 78), Color='#373B44')
draw('rect', 'ENG reading', (81, 327, 72, 48), Color='#141519')
draw('image', 'ENG header', (81, 299, 72, 28), Image='eng-header', MaxColors=16, Block=2,
     **engine_braking_header)
draw('value', 'ENG', (83, 327, 68, 47), Color='#F4F5F5', Font=97, Align='center', Background='#141519',
     Bind='ncalc:if(isnull([EngineMap],-1)>0,[EngineMap],1)', UpdateHz=20, Samples=['18'], PreviewText='1')
draw('rect', 'ABS edge', (156, 298, 74, 78), Color='#373B44')
draw('rect', 'ABS reading', (157, 327, 72, 48), Color='#141519')
draw('image', 'ABS header', (157, 299, 72, 28), Image='abs-header', MaxColors=16, Block=2,
     **engine_braking_header)
draw('value', 'ABS', (159, 327, 68, 47), Color='#F4F5F5', Font=97, Align='center', Background='#141519',
     Bind='absLevel', UpdateHz=20, Samples=['18'], PreviewText='4')
draw('rect', 'TC3 edge', (548, 298, 74, 78), Color='#373B44')
draw('rect', 'TC3 reading', (549, 327, 72, 48), Color='#141519')
draw('image', 'TC3 header', (549, 299, 72, 28), Image='tc3-header', MaxColors=16, Block=2,
     **engine_braking_header)
draw('value', 'TC3', (551, 327, 68, 47), Color='#F4F5F5', Font=97, Align='center', Background='#141519',
     Bind='ncalc:0', UpdateHz=20, Empty='0', Samples=['18'], PreviewText='0')
draw('rect', 'TC2 edge', (627, 298, 74, 78), Color='#373B44')
draw('rect', 'TC2 reading', (628, 327, 72, 48), Color='#141519')
draw('image', 'TC2 header', (628, 299, 72, 28), Image='tc2-header', MaxColors=16, Block=2,
     **engine_braking_header)
draw('value', 'TC2', (630, 327, 68, 47), Color='#F4F5F5', Font=97, Align='center', Background='#141519',
     Bind='tcLevel', UpdateHz=20, Samples=['18'], PreviewText='4')
draw('rect', 'TC1 edge', (706, 298, 74, 78), Color='#373B44')
draw('rect', 'TC1 reading', (707, 327, 72, 48), Color='#141519')
draw('image', 'TC1 header', (707, 299, 72, 28), Image='tc1-header', MaxColors=16, Block=2,
     **engine_braking_header)
draw('value', 'TC1', (709, 327, 68, 47), Color='#F4F5F5', Font=97, Align='center', Background='#141519',
     Bind='tcLevel', UpdateHz=20, Samples=['18'], PreviewText='4')
draw('rect', 'Stint fuel edge', (253, 296, 88, 81), Color='#D89942', **road_speed_edge)
draw('rect', 'Stint fuel reading', (254, 331, 86, 45), Color='#F1C85E', **road_speed_edge)
draw('image', 'Stint fuel header', (254, 297, 86, 34), Image='stint-fuel-header', MaxColors=16, Block=2,
     **race_mode_header)
draw('value', 'Stint fuel', (256, 331, 82, 44), Color='#101113', Font=98, Align='right',
     Background='#F1C85E', Bind=d.formula('stint-fuel.js'), Format='0.0', UpdateHz=2, Samples=['88.8'],
     PreviewText='9.6', **road_speed_edge)
draw('rect', 'Last lap fuel edge', (346, 296, 88, 81), Color='#D89942', **road_speed_edge)
draw('rect', 'Last lap fuel reading', (347, 331, 86, 45), Color='#F1C85E', **road_speed_edge)
draw('image', 'Last lap fuel header', (347, 297, 86, 34), Image='last-lap-fuel-header', MaxColors=16,
     Block=2, **race_mode_header)
draw('value', 'Last lap fuel', (349, 331, 82, 44), Color='#101113', Font=123, Align='center',
     Background='#F1C85E', Bind=d.formula('last-lap-fuel.js'), Format='0.00', UpdateHz=10, Empty='0.00',
     Samples=['88.88'], PreviewText='13.86', **road_speed_edge)
draw('rect', 'Predicted fuel edge', (439, 296, 88, 81), Color='#21863B', **road_speed_edge)
draw('rect', 'Predicted fuel reading', (440, 331, 86, 45), Color='#197130', **road_speed_edge)
draw('image', 'Predicted fuel header', (440, 297, 86, 34), Image='predicted-fuel-header', MaxColors=16,
     Block=2, **race_mode_header)
draw('value', 'Predicted fuel', (442, 331, 82, 44), Color='#F4F5F5', Font=123, Align='center',
     Background='#197130', Bind='prop:DataCorePlugin.Computed.Fuel_LitersPerLap', Format='0.00', UpdateHz=2,
     Samples=['88.88'], PreviewText='13.94', **road_speed_edge)

# Lap timing
draw('rect', 'Previous lap edge', (4, 381, 236, 78), Color='#373B44')
draw('rect', 'Previous lap reading', (5, 401, 234, 57), Color='#141519')
draw('image', 'Previous lap header', (5, 382, 234, 19), Image='previous-lap-header', MaxColors=16, Block=2,
     **engine_braking_header)
draw('value', 'Previous lap', (7, 401, 230, 56), Color='#F4F5F5', Font=105, Align='center',
     Background='#141519',
     Bind='ncalc:round(isnull([DataCorePlugin.GameRawData.Telemetry.LapLastLapTime],0)*100,0)/100.0',
     Format='time:mm\\:ss\\:ff', UpdateHz=5, Empty='00:01:00', Samples=['88:88:88'], PreviewText='07:52:11')
draw('rect', 'Prediction edge', (545, 381, 240, 78), Color='#373B44')
draw('rect', 'Prediction reading', (546, 401, 238, 57), Color='#141519')
draw('image', 'Prediction header', (546, 382, 238, 19), Image='prediction-header', MaxColors=16, Block=2,
     **engine_braking_header)
draw('value', 'Prediction', (548, 401, 234, 56), Color='#F4F5F5', Font=105, Align='center',
     Background='#141519', Bind=d.formula('prediction.js'), Format='time:mm\\:ss\\:ff', UpdateHz=5,
     Empty='00:01:00', Samples=['88:88:88'], PreviewText='07:51:90')
draw('rect', 'Differential edge', (254, 381, 274, 78), Color='#373B44',
     ColorBind=d.formula('differential-edge-colour.ncalc'),
     ColorStops=[{'Value': -1.0, 'Color': '#21863B'}, {'Value': 0.0, 'Color': '#373B44'},
                 {'Value': 1.0, 'Color': '#DA352E'}])
draw('rect', 'Differential reading', (255, 401, 272, 57), Color='#141519',
     ColorBind=d.formula('differential-edge-colour.ncalc'),
     ColorStops=[{'Value': -1.0, 'Color': '#197130'}, {'Value': 0.0, 'Color': '#141519'},
                 {'Value': 1.0, 'Color': '#BC2C27'}])
draw('image', 'Difference gain header', (255, 382, 272, 19), Image='difference-gain-header', MaxColors=16,
     Block=2, **difference_gain_header)
draw('image', 'Difference initial header', (255, 382, 272, 19), Image='difference-initial-header',
     MaxColors=16, Block=2, **difference_initial_header)
draw('image', 'Difference loss header', (255, 382, 272, 19), Image='difference-loss-header', MaxColors=16,
     Block=2, **difference_loss_header)
draw('value', 'Difference', (259, 401, 264, 56), Color='#F4F5F5', Font=105, Align='center',
     Bind=d.formula('difference.ncalc'), Format='time:m\\:ss\\:ff', UpdateHz=10, Empty='6:40:00',
     Samples=['8:88:88'], PreviewText='0:00:21')

# Limiter display
draw('rect', 'Pit race mask', (7, 3, 150, 114), Color='#000000', **pit_race_mask)
draw('image', 'Pit mode header', (628, 3, 152, 73), Image='pit-mode-header', MaxColors=16, Block=2,
     **pit_race_mask)
draw('rect', 'Pit shift edge', (317, 137, 148, 149), Color='#ABABA7', **pit_race_mask)
draw('rect', 'Pit shift reading', (318, 165, 146, 120), Color='#F2F1EE', **pit_race_mask)
draw('image', 'Pit shift header', (318, 138, 146, 27), Image='pit-shift-header', MaxColors=16, Block=2,
     **pit_race_mask)
draw('value', 'Pit gear', (328, 165, 126, 119), Color='#101113', Font=117, Align='center',
     Background='#F2F1EE', Bind='gearText', Format='text', Empty='N', Samples=['N', 'R', '8'],
     PreviewText='1', **pit_race_mask)
draw('rect', 'Pit temperature mask', (544, 118, 242, 176), Color='#000000', **pit_race_mask)
draw('rect', 'Pit speed frame', (551, 119, 226, 172), Color='#373B44', ColorBind='pitSpeedDelta',
     ColorStops=[{'Value': -0.20001, 'Color': '#373B44'}, {'Value': -0.2, 'Color': '#21863B'},
                 {'Value': 0.2, 'Color': '#21863B'}, {'Value': 0.20001, 'Color': '#DA352E'}],
     **pit_race_mask)
draw('rect', 'Pit speed reading', (552, 162, 224, 128), Color='#141519', ColorBind='pitSpeedDelta',
     ColorStops=[{'Value': -0.20001, 'Color': '#141519'}, {'Value': -0.2, 'Color': '#197130'},
                 {'Value': 0.2, 'Color': '#197130'}, {'Value': 0.20001, 'Color': '#BC2C27'}],
     **pit_race_mask)
draw('rect', 'Pit speed cap 0', (552, 120, 224, 3), Color='#5F6C86', ColorBind='pitSpeedDelta',
     ColorStops=[{'Value': -0.20001, 'Color': '#5F6C86'}, {'Value': -0.2, 'Color': '#082611'},
                 {'Value': 0.2, 'Color': '#082611'}, {'Value': 0.20001, 'Color': '#380C0A'}],
     **pit_race_mask)
draw('rect', 'Pit speed cap 1', (552, 123, 224, 4), Color='#4E586E', ColorBind='pitSpeedDelta',
     ColorStops=[{'Value': -0.20001, 'Color': '#4E586E'}, {'Value': -0.2, 'Color': '#0B3517'},
                 {'Value': 0.2, 'Color': '#0B3517'}, {'Value': 0.20001, 'Color': '#531210'}],
     **pit_race_mask)
draw('rect', 'Pit speed cap 2', (552, 127, 224, 7), Color='#3C4354', ColorBind='pitSpeedDelta',
     ColorStops=[{'Value': -0.20001, 'Color': '#3C4354'}, {'Value': -0.2, 'Color': '#0E451D'},
                 {'Value': 0.2, 'Color': '#0E451D'}, {'Value': 0.20001, 'Color': '#701916'}],
     **pit_race_mask)
draw('rect', 'Pit speed cap 3', (552, 134, 224, 10), Color='#2A2F3B', ColorBind='pitSpeedDelta',
     ColorStops=[{'Value': -0.20001, 'Color': '#2A2F3B'}, {'Value': -0.2, 'Color': '#115523'},
                 {'Value': 0.2, 'Color': '#115523'}, {'Value': 0.20001, 'Color': '#8C201D'}],
     **pit_race_mask)
draw('rect', 'Pit speed cap 4', (552, 144, 224, 17), Color='#1B1E26', ColorBind='pitSpeedDelta',
     ColorStops=[{'Value': -0.20001, 'Color': '#1B1E26'}, {'Value': -0.2, 'Color': '#146228'},
                 {'Value': 0.2, 'Color': '#146228'}, {'Value': 0.20001, 'Color': '#A42522'}],
     **pit_race_mask)
draw('rect', 'Pit speed rule', (552, 161, 224, 1), Color='#61697B', ColorBind='pitSpeedDelta',
     ColorStops=[{'Value': -0.20001, 'Color': '#61697B'}, {'Value': -0.2, 'Color': '#4E9D50'},
                 {'Value': 0.2, 'Color': '#4E9D50'}, {'Value': 0.20001, 'Color': '#CE6A65'}],
     **pit_race_mask)
draw('label', 'Pit speed legend label', (555, 120, 218, 41), Color='#F4F5F5', Text='SPEED', Font=98,
     Align='center', **pit_race_mask)
draw('value', 'Pit speed', (565, 174, 194, 96), Color='#F4F5F5', Font=112, Align='right', Bind='speed',
     Empty='0', Samples=['388'], PreviewText='60', **pit_race_mask)

# Most recent control change
draw('rect', 'Balance forward accent', (1, 378, 788, 82), Color='#BA8509', **balance_forward_accent)
draw('rect', 'Balance forward shadow', (2, 379, 786, 80), Color='#FFE338', **balance_forward_accent)
draw('value', 'Balance forward ribbon', (8, 379, 774, 80), Color='#101214', Font=115, Align='center',
     Background='#FFE338', Bind='brakeBias', Format="'BB FRONT '0.0'%'", Empty='',
     Samples=['BB FRONT 58.8%'], PreviewText='BB FRONT 58.8%', **balance_forward_accent)
draw('rect', 'Balance rearward accent', (1, 378, 788, 82), Color='#BA8509', **balance_rearward_accent)
draw('rect', 'Balance rearward shadow', (2, 379, 786, 80), Color='#FFE338', **balance_rearward_accent)
draw('value', 'Balance rearward ribbon', (8, 379, 774, 80), Color='#101214', Font=115, Align='center',
     Background='#FFE338', Bind='brakeBias', Format="'BB REAR '0.0'%'", Empty='', Samples=['BB REAR 58.8%'],
     PreviewText='BB REAR 58.8%', **balance_rearward_accent)
draw('rect', 'Traction accent', (1, 378, 788, 82), Color='#1E843A', **traction_accent)
draw('rect', 'Traction shadow', (2, 379, 786, 80), Color='#197130', **traction_accent)
draw('value', 'Traction ribbon', (8, 379, 774, 80), Color='#F4F5F5', Font=115, Align='center',
     Background='#197130', Bind='tcLevel', Format="'TC1 Position '0", Empty='', Samples=['TC1 Position 18'],
     PreviewText='TC1 Position 18', **traction_accent)
draw('rect', 'Antilock accent', (1, 378, 788, 82), Color='#1E843A', **antilock_accent)
draw('rect', 'Antilock shadow', (2, 379, 786, 80), Color='#197130', **antilock_accent)
draw('value', 'Antilock ribbon', (8, 379, 774, 80), Color='#F4F5F5', Font=115, Align='center',
     Background='#197130', Bind='absLevel', Format="'ABS Position '0", Empty='', Samples=['ABS Position 18'],
     PreviewText='ABS Position 18', **antilock_accent)

# Track flags
draw('rect', 'Green flag L', (0, 1, 4, 375), Color='#00CC57', **green_flag_l)
draw('rect', 'Green flag R', (786, 1, 4, 375), Color='#00CC57', **green_flag_l)
draw('rect', 'Blue flag L', (0, 1, 4, 375), Color='#1973FF', **blue_flag_l)
draw('rect', 'Blue flag R', (786, 1, 4, 375), Color='#1973FF', **blue_flag_l)
draw('rect', 'Yellow flag L', (0, 1, 4, 375), Color='#FFDE10', **yellow_flag_l)
draw('rect', 'Yellow flag R', (786, 1, 4, 375), Color='#FFDE10', **yellow_flag_l)

# Standby and ignition masks have priority over alerts.
d.power('FERRARI', '296 GT3')
d.save()
