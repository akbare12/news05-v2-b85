from PIL import Image, ImageDraw, ImageFont
import os, textwrap
W,H=1024,1536
BG=(247,240,225); INK=(28,24,20); MAROON=(62,10,18); RED=(185,28,28); GOLD=(217,164,65); CREAM=(255,248,230); TEAL=(15,118,110); NAVY=(30,58,95); GREY=(90,85,78)
FD="/usr/share/fonts/truetype/dejavu/"
def F(n,s): return ImageFont.truetype(FD+n,s)
def sans(s,b=False): return F("DejaVuSans-Bold.ttf" if b else "DejaVuSans.ttf",s)
def serif(s,b=True): return F("DejaVuSerif-Bold.ttf" if b else "DejaVuSerif.ttf",s)
img=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(img)
def rr(box,fill,rad=10,outline=None,width=1): d.rounded_rectangle(box,radius=rad,fill=fill,outline=outline,width=width)
def wrap(t,font,mw):
    words=t.split(); lines=[]; cur=""
    for w in words:
        x=(cur+" "+w).strip()
        if d.textlength(x,font=font)<=mw: cur=x
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines
def text(x,y,t,font,fill=INK,mw=900,lh=None,maxlines=9):
    lh=lh or int(font.size*1.18)
    for ln in wrap(t,font,mw)[:maxlines]:
        d.text((x,y),ln,font=font,fill=fill); y+=lh
    return y
def pill(x,y,t,fill,fg=(255,255,255)):
    f=sans(11,True); w=d.textlength(t,font=f)+16; rr((x,y,x+w,y+20),fill,10); d.text((x+8,y+3),t,font=f,fill=fg); return x+w+6
# masthead maroon-gelap
d.rectangle((0,0,W,112),fill=MAROON); d.rectangle((0,112,W,118),fill=GOLD)
d.text((22,10),"THE WORLD IN ONE PAGE",font=sans(13,True),fill=GOLD)
d.text((20,30),"Saturday 5 December 2026",font=serif(43),fill=CREAM)
d.text((22,84),"Final results only  •  dated, sourced, checked",font=sans(14),fill=(240,214,180))
rr((772,18,1002,96),(255,248,230),10)
d.text((792,26),"35 STORIES",font=sans(25,True),fill=MAROON)
d.text((792,60),"6 CONTINENTS • 13 SCENES",font=sans(12,True),fill=INK)
# ticker merah
d.rectangle((0,118,W,150),fill=RED)
d.text((16,124),"LIVE FINAL  •  Reko Diq siege ends: 8 hostages dead  •  Ukraine strikes kill 12+  •  Fort Hood execution 19:17 UTC",font=sans(15,True),fill=(255,255,255))
# KPI 7
kpis=[("12+","Ukraine killed ¹"),("8","Reko hostages ²"),("1961","first since ³"),("123","drones ¹"),("7","Gambia candidates ⁴"),("1.15M","voters ⁴"),("5","tankers CLAIM ⁹")]
for i,(v,l) in enumerate(kpis):
    x=12+i*143; rr((x,158,x+135,214),(46,38,44),8,(90,70,80))
    d.text((x+10,162),v,font=sans(25,True),fill=GOLD); text(x+10,194,l,sans(10,True),CREAM,122,12,1)
def scene(box,kind,sky):
    global d
    _orig=d; _ov=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(_ov)
    x0,y0,x1,y1=box; rr(box,sky,8); d.rectangle((x0,y1-24,x1,y1),fill=(74,96,58))
    cx,cy=(x0+x1)//2,(y0+y1)//2
    if kind=="siege":
        for dx in (-55,0,55): d.rectangle((cx+dx-22,y1-78,cx+dx+22,y1-24),fill=(120,96,70)); d.polygon([(cx+dx-26,y1-78),(cx+dx,y1-104),(cx+dx+26,y1-78)],fill=(70,45,35))
        d.ellipse((cx-16,y0+14,cx+16,y0+46),fill=(255,190,60)); d.polygon([(cx,y0+8),(cx+10,y0+34),(cx+34,y0+30),(cx+14,y0+46),(cx+24,y0+70),(cx,y0+54),(cx-24,y0+70),(cx-14,y0+46),(cx-34,y0+30),(cx-10,y0+34)],fill=(230,90,30))
    elif kind=="strike":
        for dx in (-60,-15,35): d.polygon([(cx+dx,y0+18),(cx+dx+42,y0+34),(cx+dx+8,y0+42)],fill=(40,40,48)); d.line((cx+dx+8,y0+42,cx+dx-18,y1-38),fill=(255,170,40),width=4)
        d.rectangle((x0+18,y1-62,x1-18,y1-48),fill=(90,140,180)); d.rectangle((cx-8,y1-88,cx+8,y1-24),fill=(110,110,115))
    elif kind=="fort":
        d.rectangle((cx-70,y1-92,cx+70,y1-24),fill=(150,130,105)); d.polygon([(cx-78,y1-92),(cx,y1-122),(cx+78,y1-92)],fill=(80,55,40))
        for dx in (-42,0,42): d.rectangle((cx+dx-11,y1-76,cx+dx+11,y1-40),fill=(45,55,75))
        d.ellipse((x1-58,y0+12,x1-22,y0+48),fill=(255,210,90))
    elif kind=="vote":
        d.ellipse((cx-34,cy-42,cx+34,cy+26),fill=(245,245,245),outline=(60,60,60),width=3); d.ellipse((cx-10,cy-18,cx+14,cy+6),fill=RED); d.rectangle((cx-52,y1-42,cx+52,y1-24),fill=(90,60,35))
    elif kind=="missile":
        d.line((x0+24,y1-34,cx+30,y0+30),fill=(255,255,255),width=5); d.polygon([(cx+30,y0+18),(cx+52,y0+42),(cx+22,y0+44)],fill=(220,60,40)); d.ellipse((cx+38,y0+8,cx+78,y0+48),fill=(255,180,50))
    elif kind=="tent":
        for dx in (-48,18): d.polygon([(cx+dx-34,y1-26),(cx+dx,y1-78),(cx+dx+34,y1-26)],fill=(225,215,190),outline=(120,110,90)); d.polygon([(cx+dx-10,y1-26),(cx+dx,y1-54),(cx+dx+10,y1-26)],fill=(80,70,60))
        d.rectangle((x0+10,y1-30,x1-10,y1-20),fill=(80,140,190))
    elif kind=="forum":
        d.rectangle((cx-66,y1-84,cx+66,y1-24),fill=(235,230,215)); 
        for dx in (-48,-16,16,48): d.rectangle((cx+dx-7,y1-74,cx+dx+7,y1-30),fill=NAVY)
        d.polygon([(cx-74,y1-84),(cx,y1-112),(cx+74,y1-84)],fill=TEAL)
    elif kind=="convoy":
        for dx in (-58,8): rr((cx+dx-30,y1-62,cx+dx+30,y1-34),(40,45,60),8); d.ellipse((cx+dx-22,y1-40,cx+dx-6,y1-24),fill=(20,20,20)); d.ellipse((cx+dx+8,y1-40,cx+dx+24,y1-24),fill=(20,20,20))
        for dx,dy in ((-70,-70),(-20,-88),(42,-72)): d.ellipse((cx+dx,cy+dy,cx+dx+14,cy+dy+14),fill=(130,130,130))
    elif kind=="tanker":
        d.polygon([(x0+18,y1-44),(x1-18,y1-44),(x1-42,y1-22),(x0+42,y1-22)],fill=(55,65,80)); d.rectangle((cx-46,y1-70,cx+30,y1-44),fill=(180,70,50)); d.rectangle((x0+10,y1-22,x1-10,y1-14),fill=(45,110,160))
    elif kind=="f1":
        rr((cx-72,y1-58,cx+62,y1-36),RED,12); d.polygon([(cx-18,y1-58),(cx+8,y1-82),(cx+34,y1-58)],fill=(30,30,40)); d.ellipse((cx-58,y1-42,cx-30,y1-14),fill=(15,15,15)); d.ellipse((cx+28,y1-42,cx+56,y1-14),fill=(15,15,15)); d.rectangle((cx+52,y1-78,cx+66,y1-34),fill=(25,25,25))
    elif kind=="ball":
        d.ellipse((cx-38,cy-44,cx+38,cy+32),fill=(255,255,255),outline=(30,30,30),width=3); d.polygon([(cx,cy-22),(cx+18,cy-8),(cx+11,cy+14),(cx-11,cy+14),(cx-18,cy-8)],fill=(25,25,25))
    elif kind=="fire":
        d.ellipse((cx-34,y0+10,cx+34,y0+78),fill=(255,190,40))
        for dx in (-52,0,52): d.polygon([(cx+dx,y1-24),(cx+dx+16,y1-78),(cx+dx+32,y1-24)],fill=(220,80,25))
    elif kind=="plane":
        d.polygon([(x0+20,cy+10),(x1-24,cy-28),(x1-52,cy+2),(cx+8,cy+8),(cx-6,y1-30),(cx-28,cy+10)],fill=(240,240,245),outline=(70,80,100)); d.polygon([(cx-42,cy),(cx-70,y0+18),(cx-30,cy-4)],fill=RED)
    else:
        d.ellipse((cx-30,cy-36,cx+30,cy+24),fill=GOLD)
    _mask=Image.new("L",(W,H),0); ImageDraw.Draw(_mask).rounded_rectangle(box,radius=8,fill=255)
    img.paste(_ov,(0,0),_mask); d=_orig
def hero(box,num,kicker,title,body,why,src,status,kind,sky,accent):
    x0,y0,x1,y1=box; rr(box,(255,255,255),10,(205,188,165),2); d.rectangle((x0,y0,x0+8,y1),fill=accent)
    sw=int((x1-x0)*0.34); scene((x1-sw-10,y0+34,x1-10,y1-12),kind,sky)
    d.ellipse((x0+14,y0+10,x0+44,y0+40),fill=accent); d.text((x0+22 if num<10 else x0+18,y0+15),str(num),font=sans(16,True),fill=(255,255,255))
    d.text((x0+52,y0+14),kicker,font=sans(12,True),fill=accent)
    y=text(x0+16,y0+44,title,serif(22 if x1-x0>600 else 19),INK,(x1-x0)-sw-42,26 if x1-x0>600 else 23,3)
    y=text(x0+16,y+2,body,sans(13),INK,(x1-x0)-sw-42,16,3)
    y=text(x0+16,y+4,"WHY IT MATTERS: "+why,sans(11,True),MAROON,(x1-x0)-sw-42,14,2)
    pill(x0+16,y1-28,src,NAVY); pill(x0+16+d.textlength(src,font=sans(11,True))+28,y1-28,status,TEAL if status!="CLAIM" else RED)
hero((12,222,1012,392),1,"PAKISTAN • SECURITY","Reko Diq siege ends: 8 hostages dead","Eight hostages and a soldier died; 7 gunmen killed, 1,000+ evacuated.","Mining-site violence at evacuation scale.","Reuters","CONFIRMED","siege",(250,205,150),MAROON)
hero((12,400,506,572),2,"UKRAINE • WAR","Russian strikes kill 12+","123 drones, 25 missiles; Kaniv road shut, power cuts.","Winter energy pressure.","AP","CONFIRMED","strike",(170,195,225),NAVY)
hero((518,400,1012,572),3,"USA • JUSTICE","Fort Hood gunman executed","Nidal Hasan, 19:17 UTC; first since 1961, killed 13 in 2009.","Long legal saga ends.","AP","OFFICIAL","fort",(245,220,175),TEAL)
d.rectangle((0,576,W,924),fill=(196,214,205))
cards=[
(4,"GAMBIA • VOTE","Marble vote: Barrow seeks 3rd term","1.15M voters, 7 candidates; polls close 17:00 UTC.","Reuters","CONFIRMED","vote",(190,220,240)),
(5,"SAUDI • DEFENCE","Houthi missile downed over Riyadh","Intercepted for a 3rd night, officials reported.","AFP","REPORTED","missile",(250,215,170)),
(6,"GAZA • WEATHER","Winter storms flood tent camps","12 camps and 1,000+ shelters hit by flooding.","Al Jazeera","REPORTED","tent",(175,200,220)),
(7,"QATAR • DIPLOMACY","Doha Forum opens, AI warning","Guterres and MI6 chief warn; 6,750 delegates.","Reuters","OFFICIAL","forum",(200,225,215)),
(8,"VENEZUELA • POLITICS","Stones thrown at Machado convoy","Opposition leader unhurt in the attack.","AP","CONFIRMED","convoy",(245,225,180)),
(9,"IRAN • GULF","IRGC claims 5 tankers exploded","Claim made in the Gulf; never confirmed.","IRGC claim","CLAIM","tanker",(175,205,230)),
(10,"UAE • F1","Hadjar takes first pole, Abu Dhabi","Breakthrough qualifying lap seals pole position.","F1","CONFIRMED","f1",(240,205,190)),
(11,"ENGLAND • FOOTBALL","Chelsea beat 10-man Liverpool 3-0","Red card turned the match; Chelsea ran clear.","BBC Sport","CONFIRMED","ball",(190,225,190)),
(12,"AUSTRALIA • HEAT","Sydney fire bans as heat nears 40C","Total fire bans issued ahead of extreme heat.","ABC","OFFICIAL","fire",(255,220,160)),
(13,"INDIA • AVIATION","SpiceJet halts scheduled flights","Flights halted 5-10 Dec, airline announced.","PTI","OFFICIAL","plane",(190,215,245)),
]
for i,c in enumerate(cards):
    col=i%2; row=i//2; x=12+col*500; y=580+row*68
    num,kick,title,body,src,status,kind,sky=c
    rr((x,y,x+488,y+62),(255,255,255),8,(215,200,175))
    scene((x+8,y+8,x+92,y+54),kind,sky)
    d.ellipse((x+12,y+10,x+36,y+34),fill=MAROON,outline=(255,255,255),width=2); d.text((x+18 if num<10 else x+15,y+14),str(num),font=sans(12,True),fill=(255,255,255))
    d.text((x+98,y+8),kick,font=sans(10,True),fill=TEAL)
    text(x+98,y+24,title,sans(15,True),INK,300,17,1)
    text(x+98,y+43,body,sans(11),GREY,300,13,1)
    pill(x+404,y+8,src,NAVY); pill(x+404,y+34,status,TEAL if status!="CLAIM" else RED)
# peta utuh kiri-bawah pin 1-13
mx0,my0,mx1,my1=12,928,500,1408
rr((mx0,my0,mx1,my1),(24,42,66),10,(60,90,120),2)
d.text((mx0+14,my0+8),"WORLD MAP — pictured stories 1-13",font=sans(14,True),fill=CREAM)
def XY(lon,lat): return (mx0+14+(lon+180)/360*460,my0+58+(78-lat)*1.95)
def P(pts,fill=(120,165,105)): d.polygon([XY(a,b) for a,b in pts],fill=fill,outline=(80,115,75))
P([(-168,66),(-140,70),(-125,72),(-110,68),(-95,69),(-85,66),(-80,73),(-75,62),(-65,50),(-70,44),(-76,35),(-81,26),(-84,30),(-90,21),(-97,16),(-105,20),(-114,29),(-122,37),(-124,46),(-132,56),(-152,60),(-165,60)])
P([(-78,7),(-70,11),(-62,10),(-52,5),(-44,-3),(-35,-8),(-39,-15),(-48,-26),(-57,-34),(-65,-41),(-70,-52),(-74,-50),(-73,-37),(-70,-20),(-75,-15),(-80,-5)])
P([(-10,36),(-9,43),(-2,49),(0,51),(5,53),(8,57),(18,56),(21,60),(25,66),(32,70),(45,68),(40,60),(30,50),(28,41),(22,37),(15,38),(10,44),(3,43),(-2,37)])
P([(-17,15),(-10,31),(0,35),(10,37),(20,32),(32,31),(35,28),(43,12),(51,12),(48,5),(40,-5),(40,-15),(35,-24),(28,-33),(20,-35),(17,-28),(13,-18),(9,-1),(-8,4),(-13,8)])
P([(30,70),(60,69),(90,75),(120,73),(150,70),(178,66),(162,60),(156,51),(142,50),(140,40),(129,33),(122,31),(120,25),(108,12),(103,6),(100,8),(97,16),(92,22),(88,22),(80,13),(77,8),(72,20),(66,25),(57,27),(52,29),(48,30),(44,29),(39,21),(35,28),(36,36),(30,41),(28,46),(32,55),(40,64)])
P([(113,-22),(114,-34),(118,-35),(124,-33),(130,-32),(136,-35),(140,-38),(147,-38),(150,-37),(153,-27),(153,-22),(146,-19),(142,-11),(142,-17),(136,-15),(136,-12),(132,-11),(126,-14),(122,-17),(117,-20)])
pins=[(1,72,32),(2,32,49),(3,-98,39),(4,-15,13),(5,43,20),(6,30,34),(7,54,27),(8,-66,8),(9,58,37),(10,61,18),(11,-3,53),(12,151,-34),(13,80,20)]
for n,px,py in pins:
    cx,cy=XY(px,py); cx,cy=int(cx),int(cy)
    d.ellipse((cx-11,cy-11,cx+11,cy+11),fill=RED,outline=(255,255,255),width=2)
    d.text((cx-4 if n<10 else cx-7,cy-7),str(n),font=sans(11,True),fill=(255,255,255))
rr((mx0+14,my1-92,mx1-14,my1-40),(255,255,255),8)
d.text((mx0+24,my1-86),"TIMELINE (UTC)",font=sans(12,True),fill=MAROON)
d.text((mx0+24,my1-66),"03:59 Tianwen-2  •  17:00 Gambia polls close  •  19:17 Fort Hood",font=sans(12,True),fill=INK)
d.text((mx0+14,my1-28),"Pins = card numbers  •  6 continents covered",font=sans(12,True),fill=CREAM)
# ALSO gelap kanan-bawah, sumber kanan, 22 item => total 35
also=[
("Greece cyberattack hits tax portal","BBC"),("Bolivia diesel strike spreads","Reuters"),("Uganda bus crash kills 10","AFP"),
("Italy: Meloni addresses parliament","ANSA"),("Lebanon: Hezbollah vows response","Al Jazeera"),("India: Modi at summit talks","PTI"),
("Ukraine ZNPP runs on diesel","IAEA"),("Mauritania boat capsizes off coast","AFP"),("Brazil: Bolsonaro sentence latest","Reuters"),
("Chess: Sindarov-Gukesh clash","FIDE"),("SpaceX launches NROL-132","SpaceX"),("Uganda/Sudan: RSF border tension","Reuters"),
("Germany: Mercedes 7B deal signed","dpa"),("France tightens tourist visas","AFP"),("Wall Street tests key level","Bloomberg"),
("Bitcoin drops to $40.8-42k; $4.3B liquidations","CoinDesk"),("China Tianwen-2 samples Kamo'oalewa 03:59 UTC","Xinhua"),
("DR Congo: Uvira rebel push condemned","UN"),("NZ recount: Labour no majority","RNZ"),("Kaniv dam road shut after strikes","AP"),
("Reko Diq: 1,000+ evacuated","Reuters"),("Gambia polls close 17:00 UTC","Reuters")]
ax0,ay0,ax1,ay1=512,928,1012,1408
rr((ax0,ay0,ax1,ay1),(31,24,28),10)
d.text((ax0+16,ay0+10),"ALSO TODAY — 22 more dated stories",font=sans(16,True),fill=GOLD)
y=ay0+40
for i,(t,src) in enumerate(also):
    n=14+i
    d.text((ax0+14,y),str(n),font=sans(12,True),fill=GOLD)
    text(ax0+44,y,t,sans(13),CREAM,330,15,1)
    sw=d.textlength(src,font=sans(11,True)); d.text((ax1-14-sw,y+1),src,font=sans(11,True),fill=(170,210,255))
    y+=19
# DATE CHECK 2 baris
rr((12,1416,1012,1472),(255,243,205),8,(217,164,65),2)
d.text((24,1422),"DATE CHECK — left out, not 5 Dec:",font=sans(15,True),fill=MAROON)
d.text((24,1444),"F-16 Hormuz  •  Fujian tunnel 26  •  Bolton 6mo  •  US jobs -6,000  •  Tunisia 23  •  Sarov  (all 4 Dec)",font=sans(15,True),fill=INK)
d.rectangle((0,1480,W,H),fill=MAROON)
d.text((20,1492),"Status: CONFIRMED / OFFICIAL = verified  •  REPORTED = attributed  •  CLAIM = unconfirmed  •  Sources on every story",font=sans(13,True),fill=CREAM)
d.text((20,1514),"Saturday 5 December 2026  •  35 stories  •  13 drawn scenes  •  map pins 1-13  •  final results, not schedules",font=sans(13),fill=(240,214,180))
os.makedirs(os.path.dirname(os.path.abspath(__file__)),exist_ok=True)
img.save(os.path.join(os.path.dirname(os.path.abspath(__file__)),"entry.png"))
print("saved entry.png",img.size)
