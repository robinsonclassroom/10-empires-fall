"""Original labeled classroom diagrams, drawn as SVG (600 x 340)."""
INK="#1d1a17"; M="#800016"; G="#DECFB2"; BL="#1565C0"; GR="#2E7D32"; WD="#b9874f"

def esc(s): return str(s).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
def T(x,y,s,size=16,anchor="middle",bold=False,fill=INK):
    return f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" text-anchor="{anchor}" font-weight="{"bold" if bold else "normal"}" fill="{fill}">{esc(s)}</text>'
def L(x1,y1,x2,y2,c=INK,w=3,dash=False):
    d=' stroke-dasharray="8 6"' if dash else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"{d}/>'
def R(x,y,w,h,fill="white",stroke=INK,sw=2,rx=4):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def C(x,y,r,fill="white",stroke=INK,sw=2):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def P(d,c=INK,w=3,fill="none",dash=False):
    ds=' stroke-dasharray="8 6"' if dash else ''
    return f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="{fill}" stroke-linejoin="round"{ds}/>'
def arrow(x1,y1,x2,y2,c=M):
    import math
    a=math.atan2(y2-y1,x2-x1); s=""
    for da in (2.6,-2.6): s+=L(x2,y2,x2+12*math.cos(a+da),y2+12*math.sin(a+da),c,3)
    return L(x1,y1,x2,y2,c,3)+s
def lead(x,y,tx,ty,label,anchor="middle"):
    """label with a thin pointer to the part"""
    return L(tx,ty+(6 if ty<y else -18),x,y,"#6b6258",1.5)+T(tx,ty,label,16,anchor,True,M)
def wrap(x,y,s,width=16,size=15,fill=INK,bold=False):
    words=str(s).split(); lines=[""]
    for w in words:
        if len(lines[-1])+len(w)+1>width and lines[-1]: lines.append(w)
        else: lines[-1]=(lines[-1]+" "+w).strip()
    return "".join(T(x,y+i*(size+3),l,size,"middle",bold,fill) for i,l in enumerate(lines))

# ---- templates
def catapult(load="pom-pom"):
    s=L(40,300,560,300,"#6b6258",2)
    for i in range(5): s+=R(230,268-i*16,60,15,WD,rx=7)
    s+=L(120,292,430,296,WD,13)+L(120,284,420,190,WD,13)+L(108,278,136,306,M,5)
    s+=P("M418 188 q22 -26 48 -20 q4 26 -30 34 z",INK,3,"#d9d9d9")+C(444,168,11,BL)
    s+=arrow(500,135,500,215)+T(505,128,"push, then let go",15,"middle",False,M)
    s+=lead(260,230,200,90,"fulcrum: 5 sticks")+lead(330,218,330,60,"arm")+lead(448,166,470,70,load)
    s+=lead(122,292,90,200,"rubber band")+lead(350,296,420,330,"base stick")
    return s
def traction():
    s=L(40,310,560,310,"#6b6258",2)+P("M250 310 L300 160 L350 310",WD,11)+C(300,160,9,INK)
    s+=L(140,200,520,120,WD,12)+C(525,116,13,"#d9d9d9")+C(525,104,8,BL)
    s+=L(140,200,110,290,M,3)+arrow(110,262,100,300)+C(100,312,6,M)
    s+=lead(300,158,300,70,"pivot (pencil)")+lead(190,190,110,120,"short side: pull here")
    s+=lead(430,139,430,60,"long side: throws")+lead(525,104,545,40,"cup","end")
    s+=lead(118,265,170,335,"pull string","start")+lead(340,285,440,250,"A-frame")
    return s
def counterweight():
    s=L(40,310,560,310,"#6b6258",2)+P("M230 310 L280 150 L330 310",WD,11)
    s+=L(200,110,500,270,WD,12)+C(280,152,10,INK)+L(200,110,200,150,INK,3)+R(174,150,52,48,"#9aa0a6")
    s+=P("M500 270 q10 40 -40 36",M,3)+C(458,306,9,BL)
    s+=P("M380 130 q60 -40 90 30",M,3,"none",True)+arrow(462,140,472,164)
    s+=lead(200,175,90,150,"counterweight")+lead(280,152,330,70,"axle: pencil in a straw")
    s+=lead(420,226,500,190,"long arm")+lead(236,130,120,70,"short arm")+lead(460,304,540,335,"sling","end")
    return s
def graph(xl="setting",yl="distance",kind="bar",labels=("1","2","3")):
    s=L(90,280,560,280)+L(90,280,90,40)+T(325,330,xl,17,"middle",True,M)+T(92,28,yl,17,"start",True,M)
    for i in range(1,6): s+=L(90,280-i*44,560,280-i*44,"#cfc6b4",1)+T(74,285-i*44,"___",13)
    for i,lb in enumerate(labels):
        x=170+i*140
        if kind=="bar": s+=P(f"M{x-35} 280 V{150-i*30} H{x+35} V280",M,2,"none",True)
        else: s+=C(x,220-i*60,8,M)
        s+=T(x,302,lb,15)
    if kind=="line": s+=P("M170 220 L310 160 L450 100",M,2,"none",True)
    return s
def panels(labels,title=""):
    n=len(labels); w=(580-(n-1)*12)/n; s=T(300,30,title,18,"middle",True,M) if title else ""
    for i,lb in enumerate(labels):
        x=10+i*(w+12)
        s+=R(x,55,w,200,"white")+C(x+18,73,13,M)+T(x+18,78,i+1,14,"middle",True,"white")
        s+=R(x+10,95,w-20,115,"#f3eee3","#9a8f7d",1)+T(x+w/2,158,"draw here",13,"middle",False,"#6b6258")
        s+=wrap(x+w/2,228,lb,int(w/8),14)
        if i<n-1: s+=arrow(x+w-2,160,x+w+14,160)
    s+=T(300,300,"Add one caption line under each box",15)
    return s
def relay():
    s=P("M50 260 C150 100 260 290 350 170 S500 90 550 130",WD,10)
    pts=[(50,260),(160,190),(285,222),(385,150),(550,130)]
    for i,(x,y) in enumerate(pts): s+=C(x,y,22,G,M,3)+T(x,y+6,i+1,18,"middle",True)
    s+=P("M160 190 C220 60 330 60 385 150",BL,4,"none",True)
    s+=T(270,70,"backup route (dashed)",16,"middle",True,BL)+T(70,305,"start",16,"middle",True,M)+T(545,180,"finish",16,"middle",True,M)
    s+=lead(285,222,330,300,"relay station")+R(420,240,170,85)+T(505,262,"CODE KEY",15,"middle",True)+T(505,286,"red = help",14)+T(505,310,"blue = all clear",14)
    return s
def causeway():
    s=R(0,200,600,140,"#cfe3f5","none",0,0)+R(0,160,150,180,G)+T(75,190,"shore",17,"middle",True)
    s+=R(150,215,240,34,"#9b8b74")+P("M430 250 h140 v-60 l-25 -20 h-90 l-25 20 z",INK,3,"#e8dcc4")+T(500,230,"island city",16,"middle",True)
    s+=R(315,100,60,115,WD)
    for y in (125,155,185): s+=L(315,y,375,y)
    s+=L(345,100,385,62,INK,6)+C(390,56,9,BL)+arrow(398,54,460,120)
    s+=lead(230,230,220,300,"causeway: stones or blocks")+lead(330,150,220,90,"siege tower")+lead(385,62,480,35,"small launcher")
    return s
def route():
    s=R(20,30,560,270,"#f7f1e3")+P("M70 250 L170 190 L260 210 L350 130 L440 150 L520 80",M,4,"none",True)
    for i,(x,y) in enumerate([(70,250),(260,210),(440,150),(520,80)]): s+=C(x,y,11,G,M,3)+T(x,y-18,"ABCD"[i],17,"middle",True)
    s+=L(60,60,210,60,INK,4)
    for x in (60,110,160,210): s+=L(x,52,x,68)
    s+=T(135,90,"map scale: ___ cm = ___ miles",15)+T(380,270,"measure each leg with string",16,"middle",True,M)
    return s
def seal():
    s=C(300,170,140,G,M,6)+C(300,170,105,"white",M,3)+P("M300 110 l18 40 h40 l-32 26 12 42 -38 -24 -38 24 12 -42 -32 -26 h40 z",M,3,"none",True)
    s+=T(300,55,"name of your message service",15,"middle",True)+T(300,300,"motto",15,"middle",True)
    s+=lead(300,170,100,90,"one symbol")+lead(380,240,520,300,"border pattern")
    return s
def twocol(a="Before",b="After",hint="draw and label"):
    s=""
    for x,t in ((15,a),(310,b)):
        s+=R(x,30,275,270,"white")+R(x,30,275,42,G)+T(x+137,58,t,17,"middle",True)+T(x+137,180,hint,15,"middle",False,"#6b6258")
    return s+arrow(280,165,322,165)
def harbor():
    s=R(0,0,600,340,"#cfe3f5","none",0,0)+P("M0 0 H330 Q300 90 210 110 Q150 150 180 230 Q100 260 0 240 Z",INK,3,G)
    s+=T(110,90,"city",18,"middle",True)+P("M180 230 Q300 250 330 150",INK,4)+T(255,190,"harbor",16,"middle",True,BL)
    for i in range(9): s+=R(300+i*14,238-i*13,16,16,"#8d8577")
    for x,y in ((470,120),(500,230),(430,290)): s+=P(f"M{x-30} {y} h60 l-12 18 h-36 z M{x} {y} v-32 l22 24 z",INK,2,"white")
    s+=lead(370,180,470,60,"stone barrier")+lead(470,295,300,320,"ships blocked outside")
    return s
def leverratio():
    s=L(80,170,520,170,WD,14)+P("M230 182 l-28 60 h56 z",INK,3,G)
    s+=C(505,148,14,"#d9d9d9")+arrow(95,110,95,158)+T(95,100,"pull",16,"middle",True,M)
    for a,b,t in ((80,230,"short side: ___ cm"),(230,520,"long side: ___ cm")):
        s+=L(a,270,b,270,BL,2)+L(a,260,a,280,BL,2)+L(b,260,b,280,BL,2)+T((a+b)/2,300,t,16,"middle",True,BL)
    s+=lead(230,215,330,230,"fulcrum","start")+T(300,40,"ratio = long side divided by short side",18,"middle",True)
    return s
def banner(word="kingdom name"):
    s=L(150,40,450,40,WD,12)+P("M170 46 H430 V290 L300 240 L170 290 Z",M,4,G)+C(300,130,48,"white",M,3)
    s+=T(300,75,word,17,"middle",True)+T(300,136,"symbol",15,"middle",False,"#6b6258")+T(300,215,"motto: ____",16)
    s+=lead(440,40,520,100,"stick")+lead(185,200,80,200,"2 colors")
    return s
def mosaic(labels=("cause 1","cause 2","cause 3")):
    cols=["#b3261e","#1565C0","#2E7D32"]; s=""
    for i,lb in enumerate(labels):
        x=20+i*195
        for r in range(6):
            for c in range(5):
                s+=R(x+c*33+2,40+r*33+2,29,29,cols[i] if (r+c+i)%3==0 or (r==2) else "#eadfc6","white",2,2)
        s+=R(x,250,168,45,"white")+T(x+84,278,lb+": ______",15,"middle",True)
    s+=T(300,325,"Each tile is a small paper square",15)
    return s
def arch():
    s=L(40,300,560,300,"#6b6258",2)+R(90,240,70,60,"#9aa0a6")+R(440,240,70,60,"#9aa0a6")
    s+=P("M160 300 C190 110 410 110 440 300",M,14)+R(230,130,140,26,"white")
    for i in range(3): s+=R(262,104-i*22,76,20,"#9aa0a6")
    s+=arrow(380,70,345,100)+lead(300,104,470,60,"add coins or books","middle")+lead(200,190,80,110,"card strip arch")
    s+=lead(125,270,110,200,"end block")+lead(475,270,520,200,"end block")+lead(300,143,300,235,"flat deck")
    return s
def timeline(labels=("start","trouble","turning point","fall")):
    s=L(40,170,560,170,M,6)
    for i,lb in enumerate(labels):
        x=70+i*153
        s+=C(x,170,13,G,M,3)+(R(x-62,60,124,70) if i%2==0 else R(x-62,210,124,70))
        y=60 if i%2==0 else 210
        s+=T(x,y+28,lb,15,"middle",True)+T(x,y+55,"year: ____",14)+L(x,170,x,130 if i%2==0 else 210,INK,2)
    s+=T(300,325,"scale: 1 cm = ____ years",17,"middle",True,BL)
    return s
def wall():
    s=R(0,280,600,60,G,"none",0,0)+P("M60 280 h110 l-18 45 h-74 z",INK,3,"#cfe3f5")
    s+=R(230,190,45,90,"#c9b99a")+R(400,90,70,190,"#c9b99a")+R(385,60,100,45,"#c9b99a")
    for x in (385,415,445,465): s+=R(x,42,18,20,"#c9b99a")
    s+=arrow(10,150,90,190)+T(60,130,"attacker",16,"middle",True,M)
    s+=lead(115,310,110,240,"1. ditch")+lead(252,200,230,130,"2. outer wall")+lead(435,150,540,180,"3. inner wall")+lead(435,70,330,40,"tower")
    return s
def blocks():
    s=L(20,290,580,290,"#6b6258",2)
    for r in range(5):
        for c in range(3): s+=R(130+c*46,262-r*28,44,26,"#c9b99a")
    for r in range(5):
        for c in range(4 if r==0 else 3 if r<3 else 2):
            s+=R(400+c*46+(0 if r==0 else 23 if r<3 else 46),262-r*28,44,26,"#c9b99a")
    s+=T(198,130,"Design A: straight",17,"middle",True)+T(490,130,"Design B: wide base",17,"middle",True)
    s+=C(40,225,11,BL)+arrow(55,220,118,215)+T(55,190,"pom-pom",15,"middle",True,M)
    return s
def archive():
    s=R(70,40,330,260,"#f3eee3",WD,6)
    for r in range(3):
        s+=L(70,125+r*87 if r<2 else 298,400,125+r*87 if r<2 else 298,WD,6)
        for c in range(5):
            s+=R(90+c*60,55+r*85,42,62,["#cfe3f5",G,"#e6d3ee","#d7ead8","#f6d5c8"][c])+T(111+c*60,92+r*85,f"{'ABC'[r]}{c+1}",14,"middle",True)
    s+=R(420,70,165,200)+T(502,95,"FINDER LIST",15,"middle",True)
    for i,t in enumerate(["water = A1","rules = A2","health = B1","maps = B2","..."]): s+=T(502,125+i*28,t,14)
    s+=T(235,325,"Label every card with a code",16,"middle",True,M)
    return s
def bookcover():
    s=R(180,20,240,300,G,M,5)+R(180,20,30,300,M,M,1)+R(215,45,185,250,"none",M,2)
    for x,y in ((315,170),):
        for r in (70,45):
            s+=P(f"M{x} {y-r} L{x+r*.7} {y-r*.7} L{x+r} {y} L{x+r*.7} {y+r*.7} L{x} {y+r} L{x-r*.7} {y+r*.7} L{x-r} {y} L{x-r*.7} {y-r*.7} Z",M,3)
        s+=R(x-35,y-35,70,70,"none",BL,3,0)+P(f"M{x} {y-50} L{x+50} {y} L{x} {y+50} L{x-50} {y} Z",BL,3)
    s+=T(312,75,"TITLE",18,"middle",True)+lead(195,250,90,250,"spine")+lead(360,170,510,110,"repeat one shape")+lead(380,290,500,310,"border")
    return s
def copies():
    s=R(245,20,110,55,G)+T(300,54,"original",17,"middle",True)
    for i,x in enumerate((80,240,400)):
        s+=arrow(300,78,x+60,140)+R(x,145,120,55)+T(x+60,178,f"copy {i+1}",16,"middle",True)+T(x+60,230,"place: ____",15)
    s+=P("M405 140 l110 70 M515 140 l-110 70",M,5)+T(300,285,"Test: cross out 1 of every 3. What is left?",18,"middle",True,M)
    return s
def chinampa():
    s=R(40,70,520,240,"none",INK,4)+R(44,190,512,116,"#cfe3f5","none",0,0)
    s+=R(160,240,280,66,"#6e5136")+R(160,200,280,40,"#8a6a48")+R(160,165,280,35,"#a5825c")
    for x in (160,230,300,370,440): s+=L(x,130,x,305,WD,8)
    for y in (215,245,275): s+=P(f"M160 {y} q35 -12 70 0 t70 0 t70 0 t70 0",GR,3)
    for x in (200,265,335,400): s+=L(x,165,x,138,GR,4)+C(x,132,9,GR)
    s+=lead(230,135,150,45,"stick posts")+lead(300,185,330,45,"soil layers")+lead(100,240,95,130,"water canal")+lead(440,248,500,135,"woven sides")
    s+=arrow(480,290,430,250,BL)+T(505,325,"water creeps in",15,"middle",True,BL)
    return s
def areagrid():
    s=""
    for r in range(9): s+=L(150,40+r*30,450,40+r*30,"#cfc6b4",1)
    for c in range(11): s+=L(150+c*30,40,150+c*30,280,"#cfc6b4",1)
    s+=R(180,100,240,120,"none",M,5)+T(300,92,"length = ____ cm",16,"middle",True,M)+T(105,165,"width =",16,"middle",True,M)+T(105,188,"____ cm",16,"middle",True,M)
    s+=T(300,315,"area = length x width",19,"middle",True)
    return s
def quipu():
    s=L(40,60,560,60,WD,9)+T(300,35,"main cord",17,"middle",True,M)
    for i,(x,col,lb,n) in enumerate([(130,M,"red: walkers",(2,4)),(300,BL,"blue: bus",(1,3)),(470,GR,"green: car",(0,5))]):
        s+=L(x,62,x,285,col,6)
        for k in range(n[0]): s+=C(x,115+k*18,9,col)
        for k in range(n[1]): s+=C(x,200+k*16,8,col)
        s+=T(x,310,lb,15,"middle",True)+T(x,332,f"= {n[0]*10+n[1]}",16,"middle",True,M)
    s+=R(10,95,85,60,G)+T(52,120,"TENS",14,"middle",True)+T(52,140,"(high)",13)+R(10,195,85,60,G)+T(52,220,"ONES",14,"middle",True)+T(52,240,"(low)",13)
    return s
def bridge():
    s=R(20,150,120,160,G)+R(460,150,120,160,G)+P("M140 160 Q300 290 460 160",WD,6)+P("M140 100 Q300 220 460 100",INK,3)
    for i in range(1,8):
        x=140+i*40; t=i/8; y1=160+260*t*(1-t); y2=100+240*t*(1-t)
        s+=L(x,y2,x,y1,INK,2)+R(x-12,y1-5,24,10,WD)
    s+=P("M270 225 h60 l-10 45 h-40 z",M,3,"white")+C(288,255,6,"#9aa0a6")+C(310,255,6,"#9aa0a6")+L(300,225,300,215)
    s+=lead(190,130,110,60,"hand rope")+lead(380,205,480,70,"floor planks")+lead(300,265,300,325,"cup with coins")+lead(80,170,75,280,"book or desk")
    return s
def textile():
    s=""; cols={1:M,0:"#eadfc6",2:BL}
    pat=[[1,0,1,0,2,2,0,0],[0,1,0,1,2,2,0,0],[1,0,1,0,0,0,2,2],[0,1,0,1,0,0,2,2]]
    for r in range(8):
        for c in range(8): s+=R(120+c*32,30+r*32,30,30,cols[pat[r%4][c]],"white",2,1)
    s+=R(410,70,170,170)+T(495,95,"CODE KEY",15,"middle",True)
    for i,(col,t) in enumerate([(M,"= ______"),(BL,"= ______"),("#eadfc6","= ______")]): s+=R(430,115+i*38,26,26,col)+T(470,134+i*38,t,16,"start")
    s+=T(248,312,"one block = one piece of information",16,"middle",True,M)
    return s

def svg(name,*a):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 340" role="img"><rect width="600" height="340" fill="#fff"/>{globals()[name](*a)}</svg>'
