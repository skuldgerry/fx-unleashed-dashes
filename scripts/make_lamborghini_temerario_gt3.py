#!/usr/bin/env python3
"""Build a native FX Pro dash for iRacing's Lamborghini Temerario GT3.

RACE1 and QUALI share the driving instruments. The pit display and ignition sequence
are automatic. See docs/temerario-gt3.md for measured bindings and reference notes.
"""
from base64 import b64encode
from io import BytesIO

from PIL import Image, ImageFont, ImageDraw

from dashkit import BLACK, WHITE, Dash

PANEL, EDGE, MUTED = "#101113", "#4C4D50", "#D5D5D5"
ICE, GREEN, AMBER, RED = "#70E1D2", "#9EDD5A", "#FFB641", "#FF4545"
CORE = "#18191B"
d = Dash("gt3-iracing", "lamborghini-temerario-gt3-iracing", "iRacing - Lamborghini Temerario GT3",
         "Temerario GT3. RACE1 and QUALI, automatic pit view and 60 Hz gear and warning checks. "
         "Pressure in bar, speed in km/h, temperatures in C. Tyre data can be stale between stops.")
d.pages = ["RACE1", "QUALI"]
d.wide_tiles = True
caption_groups = {}
race, quali = {"Visible": "page:0"}, {"Visible": "page:1"}

RAW = "DataCorePlugin.GameRawData.Telemetry."
PIT = "ncalc:isnull([PitLimiterOn],0)>0 or isnull([IsInPitLane],0)>0"
LIMIT_RAW = "isnull([DataCorePlugin.GameRawData.SessionData.WeekendInfo.TrackPitSpeedLimit],'0 kph')"
LIMIT = (f"if(replace({LIMIT_RAW},' mph','')!={LIMIT_RAW},"
         f"round(replace({LIMIT_RAW},' mph','')*1.609344,0),round(replace({LIMIT_RAW},' kph',''),0))")
PIT_LIMIT = f"ncalc:if(({LIMIT})>0,{LIMIT},'-')"
PIT_SPEED = f"ncalc:if(({LIMIT})>0,if(isnull([SpeedKmh],0)>({LIMIT}),2,1),0)"
COMPOUND = f"isnull([{RAW}PlayerTireCompound],-1)"
TYRE = f"ncalc:if({COMPOUND}=0,'DRY',if({COMPOUND}=1,'WET','-'))"
POS = "ncalc:if(isnull([Position],0)>0,[Position],'-')"


def pressure_bar(corner):
    p = f"isnull([TyrePressure{corner}],0)"
    k = "isnull([TyrePressureUnit],'')"
    return (f"ncalc:if({p}>0,if({k}='Psi',{p}*0.06894757,"
            f"if({k}='Kpa' or {k}='kPa',{p}/100,if({k}='Bar' or {k}='bar',{p},'-'))),'-')")


def stops(key, *points):
    return dict(ColorBind=key, ColorStops=[dict(Value=n, Color=c) for n, c in points])


def panel(name, x, y, w, h, fill=PANEL, **when):
    if when.get("Visible"):
        # Two solid rectangles restore a panel in two screen commands.
        d.add(Type="rect",Name=name+" frame",X=x,Y=y,W=w,H=h,Color=EDGE,**when)
        d.add(Type="rect",Name=name+" panel",X=x+1,Y=y+1,W=w-2,H=h-2,Color=fill,**when)
    else:
        d.add(Type="box", Name=name+" frame", X=x, Y=y, W=w, H=h, Fill=fill, Color=EDGE, Border=1, **when)


def text(name, caption, x, y, w, h=32, font=94, color=MUTED, group=None, **when):
    # A caption is fixed ink. Draw its glyphs once at build time instead of squeezing
    # a limited device font into a narrow selector. Live values stay native text.
    if name == "Pit":
        d.label(name,caption,x,y,w,h=h,font=font,color=color,**when)
        return
    px = 17 if font == 107 else (23 if h >= 38 else 20)
    if caption in ("QUALI","RACE1"):
        px = 24
    if caption == "SQUADRA CORSE":
        px = 18
    while px >= 12:
        face = ImageFont.truetype("arialbi.ttf" if caption == "SQUADRA CORSE" else "arialbd.ttf",px)
        a,b,c,f = face.getbbox(caption)
        if c-a <= w-3 and f-b <= h-2:
            break
        px -= 1
    assert px >= 12, caption
    width,height = c-a, f-b
    canvas = Image.new("RGBA",(width,height),(0,0,0,0))
    ImageDraw.Draw(canvas).text((-a,-b),caption,fill=color,font=face)
    # Each group lives inside one flat panel. Keep separate pictures across borders:
    # compressing different backgrounds into a strip can tint the thin dividers.
    x += (w-width)//2
    y += (h-height)//2
    if group:
        caption_groups.setdefault(group,[]).append((canvas,x,y,when))
        return
    tag = "caption-"+caption.replace("/","-").replace(" ","-")+"-"+str(px)+"-"+color.lstrip("#")
    put_caption(name,tag,canvas,x,y,when)


def put_caption(name,tag,canvas,x,y,when):
    buf = BytesIO()
    canvas.save(buf,"PNG",optimize=True)
    d.images[tag] = b64encode(buf.getvalue()).decode("ascii")
    d.add(Type="image",Name=name+" label",X=x,Y=y,W=canvas.width,H=canvas.height,
          Image=tag,Block=2 if when.get("Visible") else 1,MaxColors=2 if when.get("Visible") else 3,**when)


def finish_captions(group):
    items = caption_groups.pop(group)
    when = items[0][3]
    assert all(flags == when for _,_,_,flags in items)
    left = min(x for _,x,_,_ in items)
    top = min(y for _,_,y,_ in items)
    width = max(x + part.width for part,x,_,_ in items) - left
    height = max(y + part.height for part,_,y,_ in items) - top
    strip = Image.new("RGBA",(width,height))
    for part,x,y,_ in items:
        strip.alpha_composite(part,dest=(x-left,y-top))
    put_caption(group,"caption-"+group.replace(" ","-"),strip,left,top,when)


def value(name, key, x, y, w, h, font, preview, samples=("88",), fmt="0", ink=WHITE, bg=PANEL, rate=10, **extra):
    if rate:
        extra.update(UpdateHz=rate)
    if bg:
        extra["Background"] = bg
    d.value(name, key, fmt, list(samples), preview, x, y, w, h=h, font=font, color=ink, **extra)


def badge(tag, cx, y, size, **when):
    # Local users can supply a logo. The public file contains no third-party artwork.
    img = d._logo("lamborghini", (size, size))
    if img:
        key, w, h = img
        d.add(Type="image", Name=tag, X=cx-w//2, Y=y, W=w, H=h, Image=key, MaxColors=6,
              Block=3 if size > 80 else 1, _variant="logo", **when)
    return bool(img)


def selectors(pit=False, **when):
    # One physical TC selector controls the two indications in iRacing.
    row = ((4,91), (97,90), (607,90), (700,87)) if not pit else ((4,76),(83,76),(631,76),(710,76))
    for (x,w), (name,bind,pv,active) in zip(row, (
            ("TCLAT","tcLevel","4","tcActive"), ("ABS","absLevel","4","absActive"),
            ("APS","prop:"+RAW+"dcThrottleShape","1",None), ("TCGRIP","tcLevel","4","tcActive"))):
        tag = ("Pit " if pit else "") + name
        y, h = (2,77) if not pit else (384,73)
        panel(tag,x,y,w,h,**when)
        text(tag,name,x+1,y+1,w-2,25,107,MUTED,**when)
        cue = stops(active,(0,WHITE),(1,AMBER)) if active else {}
        value(tag,bind,x+3,y+26,w-6,h-27,110 if not pit else 22,pv,rate=0,**cue,**when)


def pressure_grid(x, y, w, h, pit=False, **when):
    tag = "Pit tyres" if pit else "Tyres"
    panel(tag,x,y,w,h,**when)
    m = x + w//2
    text(tag,"TYRES",x+5,y+2,w-10,32 if not pit else 36,94,MUTED,**when)
    if pit:
        for dy in (39,106):
            d.add(Type="rect",Name=tag+" row",X=x+1,Y=y+dy,W=w-2,H=1,Color=EDGE,**when)
        d.add(Type="rect",Name=tag+" columns",X=m,Y=y+40,W=1,H=h-41,Color=EDGE,**when)
    else:
        d.add(Type="rect",Name=tag+" columns",X=m,Y=y+60,W=1,H=70,Color=EDGE,**when)
    for i,corner in enumerate(("FrontLeft","FrontRight","RearLeft","RearRight")):
        right, rear = i%2, i//2
        w2 = w//2
        xp = m+(4 if pit else 5) if right else x+(15 if pit else 21)
        wp = w2 - (19 if pit else 26)
        yp = y+(69+rear*37 if pit else 62+rear*40)
        xt = x+w-69 if right else x+4
        yt = y+h-33 if rear else y+(40 if pit else 30)
        value(tag+" "+corner+" temp","ncalc:[TyreTemperature"+corner+"]",xt,yt,65,32,101,
              "34" if pit else ("84","85","87","86")[i],["188"],ink=ICE,**when)
        value(tag+" "+corner+" bar",pressure_bar(corner),xp,yp,wp,34 if pit else 40,101 if pit else 116,
              "1.59" if pit else ("1.82","1.83","1.84","1.82")[i],["2.88"],"0.00",ICE,**when)


def pair(tag,caption,bind,x,y,w,pv,fmt="0",sample="888",ink=WHITE,group=None,**when):
    text(tag,caption,x+4,y,w//2+9,43,94,MUTED,group=group,**when)
    value(tag,bind,x+w//2+18,y,w//2-24,43,116 if fmt != "text" else 22,pv,[sample],fmt,ink,**when)


def bottom(name,cap,key,x,w,pv,wide,fmt="0",font=101,bg=PANEL,**when):
    col = BLACK if bg==AMBER else WHITE
    panel(name,x,383,w,75,bg,**when)
    text(name,cap,x+1,385,w-2,25,107,BLACK if bg==AMBER else MUTED,**when)
    cue = dict(PositiveColor=RED,NegativeColor=GREEN) if key=="delta" else {}
    value(name,key,x+2,410,w-4,46,font,pv,[wide],fmt,col,bg,**cue,**when)


# The FX Pro reserves 10 px at the left and 20 px on top. Coordinates below are
# the reference 800 x 480 grid fitted to the remaining 790 x 460 drawing area.
selectors()
panel("Mode",307,2,176,38)
text("Race mode","RACE1",310,4,170,34,101,WHITE,**race)
text("Qualifying mode","QUALI",310,4,170,34,101,WHITE,**quali)
badge("Mode badge",395,45,29)
panel("Centre",277,82,235,295,CORE)
value("Speed","speed",282,84,225,51,110,"182",["388"],bg=CORE,rate=30)
value("Gear","gearText",282,140,225,173,84,"3",["8","N","R"],"text",bg=CORE,rate=0,empty="N")
value("RPM","rpm",282,320,225,55,110,"6850",["18888"],bg=CORE,rate=30)
pressure_grid(3,82,271,179)
panel("Fuel",3,264,271,113,**race)
pair("Previous fuel","FUEL OLD","fuelLastLap",3,270,271,"2.87","0.00","88.88",group="Fuel",**race)
pair("Fuel level","FUEL STN","fuel",3,323,271,"47.2","0.0","188.8",group="Fuel",**race)
finish_captions("Fuel")
panel("Engine",515,82,272,201,**race)
for i,(cap,key,pv,fmt,wide,fg) in enumerate((
        ("TMOT","waterTemp","84","0","188",ICE), ("TINT","prop:"+RAW+"IntakeAirTemp","30","0","188",GREEN),
        ("TOIL","oilTemp","92","0","188",ICE), ("POIL","prop:"+RAW+"OilPress","4.4","0.0","18.8",GREEN))):
    pair(cap,cap,key,515,89+47*i,272,pv,fmt,wide,fg,group="Engine",**race)
finish_captions("Engine")
panel("Qualifying",515,82,272,179,**quali)
for i,(cap,key,pv,fmt,wide) in enumerate((
        ("BAL","brakeBias","58.1","0.0","88.8"),("LAP","lap","5","0","888"),
        ("TYRE",TYRE,"DRY","text","WET"),("FUEL","fuel","12.4","0.0","188.8"))):
    pair("Qualifying "+cap,cap,key,515,85+43*i,272,pv,fmt,wide,group="Qualifying",**quali)
finish_captions("Qualifying")
for x,cap,key,pv in ((515,"POS",POS,"3"),(606,"INC","prop:"+RAW+"PlayerCarMyIncidentCount","0"),
                     (697,"LAPS","fuelRemainingLaps","16")):
    panel(cap,x,289,89,88)
    text(cap,cap,x+1,291,87,26,107)
    value(cap,key,x+2,318,85,54,110,pv,["888"])

bottom("Brake balance","BRKBAL","brakeBias",3,90,"58.1","88.8","0.0",116,**race)
bottom("Compound","TYRE",TYRE,96,78,"DRY","WET","text",22,**race)
bottom("Last","LAP OLD","lastLapTime",177,162,"1:37.08","88:88.88",r"time:m\:ss\.ff",116,**race)
bottom("Delta","GAIN/LOSS","delta",342,123,"-0.12","+88.88","delta",22,**race)
bottom("Predicted","LAP PRED","predictedLap",468,162,"1:36.86","88:88.88",r"time:m\:ss\.ff",116,**race)
consumption = "prop:DataCorePlugin.Computed.Fuel_LitersPerLap"
bottom("Consumption","CONS",consumption,633,88,"2.9","88.8","0.0",116,AMBER,**race)
bottom("Lap","LAP","lap",724,63,"5","888","0",22,**race)
for i,(cap,key,pv,wide,fmt) in enumerate((
        ("LAP OLD","lastLapTime","1:37.085","88:88.888","laptime"),
        ("GAIN/LOSS","delta","-0.123","+88.888","+0.000;-0.000;0.000"),
        ("LAP PRED","predictedLap","1:36.862","88:88.888","laptime"))):
    bottom("Qualifying "+cap,cap,key,3+262*i,259,pv,wide,fmt,116 if i!=1 else 98,**quali)

# The pit page uses the session's limit, with neutral indication when unavailable.
pit = dict(Visible=PIT,PreviewVisible=False)
d.add(Type="rect",Name="Pit background",X=0,Y=0,W=790,H=460,Color=BLACK,**pit)
d.add(Type="gradient",Name="Pit flag",X=636,Y=8,W=138,H=48,Colors=["#200F19","#AC205C"],**pit)
text("Pit","PIT",638,9,134,46,96,WHITE,**pit)
panel("Pit consumption",47,96,129,104,**pit)
text("Pit use","FCONS",49,100,125,34,94,WHITE,**pit)
d.add(Type="rect",Name="Consumption line",X=48,Y=138,W=127,H=1,Color=EDGE,**pit)
value("Pit consumption",consumption,49,141,125,55,110,"0.0",["88.8"],"0.0",**pit)
pressure_grid(47,203,241,175,True,**pit)
# The pit background follows speed continuously. A separate excess overlay can
# be switched off by the showcase while the car is already over the limit.
d.add(Type="rect",Name="Pit speed frame",X=304,Y=51,W=183,H=156,Color=EDGE,**pit)
# The public file also works on the standard plugin. Read its three values
# together on the formula clock. The local Enhanced build reads a live sample.
excess = f"ncalc:if(({LIMIT})>0,round(max(0,isnull([SpeedKmh],0)-({LIMIT})),0),'-')"
for variant, speed, gap, limit, colour in (
        ("text","ncalc:isnull([SpeedKmh],0)",excess,PIT_LIMIT,
         stops(PIT_SPEED,(0,"#27292C"),(1,"#216A21"),(2,"#BB171A"))),
        ("logo","speed","pitSpeedExcess","pitSpeedLimit",
         stops("pitSpeeding",(0,"#216A21"),(1,"#BB171A")))):
    show = dict(pit,_variant=variant)
    d.add(Type="rect",Name="Pit speed panel",X=305,Y=52,W=181,H=154,Color="#27292C",**colour,**show)
    value("Pit offset",gap,409,53,72,32,101,"0",["188"],bg=None,rate=20,align="right",**show)
    value("Pit speed",speed,310,85,171,76,122,"0",["388"],empty="0",bg=None,rate=20,**show)
    value("Pit limit",limit,310,161,171,45,96,"60",["188"],bg=None,**show)
panel("Pit gear",304,211,183,167,CORE,**pit)
d.add(Type="gradient",Name="Gear top",X=305,Y=212,W=181,H=22,Colors=["#2E3032",CORE],**pit)
d.add(Type="gradient",Name="Gear base",X=305,Y=356,W=181,H=21,Colors=[CORE,"#08090A"],**pit)
value("Pit gear","gearText",313,235,165,120,117,"N",["8","N","R"],"text",bg=CORE,
      rate=0,empty="N",**pit)
panel("Pit status",660,111,72,165,**pit)
panel("Pit auxiliaries",504,304,248,74,**pit)
for i,caption in enumerate(("WIPER","FAN","A/C")):
    text("Pit "+caption,caption,505+i*82,309,81,27,107,WHITE,group="Auxiliary",**pit)
    text("Pit "+caption+" unavailable","--",505+i*82,342,81,30,107,WHITE,group="Auxiliary",**pit)
finish_captions("Auxiliary")
selectors(True,**pit)
panel("Pit ID",286,384,74,73,**pit)
value("Pit set","prop:"+RAW+"PlayerTireCompound",288,404,70,32,101,"ID 0",["ID 0"],"'ID '0",**pit)
badge("Pit badge",395,392,49,**pit)
panel("Pit compound",431,384,74,73,**pit)
value("Pit compound",TYRE,433,404,70,32,101,"DRY",["WET"],"text",**pit)

# Ignition off is black. Keep only the marque lockup for the boot sequence.
off = dict(Visible="ncalc:![EngineIgnitionOn]",PreviewVisible=False)
boot = dict(Visible="ncalc:changed(2000, [EngineIgnitionOn]) and [EngineIgnitionOn]", PreviewVisible=False)
for tag,state in (("Ignition off",off),("Startup",boot)):
    d.add(Type="rect",Name=tag+" background",X=0,Y=0,W=790,H=460,Color=BLACK,**state)
if badge("Startup crest",395,149,150,**boot):
    for i,colour in enumerate(("#108842",WHITE,"#D12438")):
        d.add(Type="rect",Name="Tricolore "+str(i),X=346+i*33,Y=144,W=33,H=2,Color=colour,
              _variant="logo",**boot)
    text("Brand","LAMBORGHINI",130,170,530,80,90,"#F3D077",_variant="text",**boot)
else:
    text("Brand","LAMBORGHINI",130,170,530,80,90,"#F3D077",**boot)
text("Division","SQUADRA CORSE",245,300,300,27,107,"#F3D077",**boot)
assert not caption_groups
d.save()
