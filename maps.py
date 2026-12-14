"""Draw one map per fall. Borders: aourednik/historical-basemaps. Coasts and rivers: Natural Earth.
Usage: python maps.py <folder holding the .geojson downloads>"""
import json, math, sys, os
DATA=sys.argv[1]
def load(f): return json.load(open(os.path.join(DATA,f)))["features"]
def polys(g):
    if not g: return []
    return g["coordinates"] if g["type"]=="MultiPolygon" else [g["coordinates"]]
def lines(g):
    if not g: return []
    return g["coordinates"] if g["type"]=="MultiLineString" else [g["coordinates"]]
W,H=600,420
def projector(box):
    w,s,e,n=box; k=math.cos(math.radians((s+n)/2))
    sc=min(W/((e-w)*k),H/(n-s)); cx,cy=(w+e)/2,(s+n)/2
    return lambda x,y:((x-cx)*k*sc+W/2,(cy-y)*sc+H/2)
def path(pts,pr,close=True):
    out=[];last=None
    for p in pts:
        x,y=pr(p[0],p[1])
        if last is None or abs(x-last[0])+abs(y-last[1])>1.2: out.append(f"{x:.0f} {y:.0f}" ); last=(x,y)
    if len(out)<2: return ""
    return "M"+"L".join(out)+("Z" if close else "")
def visible(pts,pr):
    q=[pr(p[0],p[1]) for p in pts]
    return not (max(a for a,b in q)<0 or min(a for a,b in q)>W or max(b for a,b in q)<0 or min(b for a,b in q)>H)
def shape(feats,pr):
    d="".join(path(r,pr) for f in feats for p in polys(f["geometry"]) if visible(p[0],pr) for r in p)
    return d
LAND=load("land.geojson"); RIV=load("rivers.geojson")
def txt(x,y,s,size=15,anchor="middle",fill="#1d1a17",bold=True,italic=False):
    s=s.replace("&","&amp;")
    a=f'font-family="Arial,sans-serif" font-size="{size}" text-anchor="{anchor}" font-weight="{"bold" if bold else "normal"}" font-style="{"italic" if italic else "normal"}"'
    return f'<text x="{x:.0f}" y="{y:.0f}" {a} stroke="#fff" stroke-width="3.5" stroke-linejoin="round">{s}</text><text x="{x:.0f}" y="{y:.0f}" {a} fill="{fill}">{s}</text>'
def locator(box):
    w,s,e,n=box; X,Y,WW,HH=6,H-86,160,80
    pr=lambda x,y:(X+(x+180)/360*WW, Y+(90-y)/180*HH)
    d="".join(path(p[0],pr) for f in LAND for p in polys(f["geometry"]))
    x1,y1=pr(w,n); x2,y2=pr(e,s)
    return f'<rect x="{X}" y="{Y}" width="{WW}" height="{HH}" fill="#cfe3f5" stroke="#1d1a17"/><path d="{d}" fill="#9a8f7d"/><rect x="{x1:.0f}" y="{y1:.0f}" width="{max(x2-x1,6):.0f}" height="{max(y2-y1,6):.0f}" fill="none" stroke="#800016" stroke-width="3"/>'

ATH=("Athens",23.73,37.98);ROME=("Rome",12.48,41.89);CON=("Constantinople",28.98,41.01)
MAPS={
1:dict(box=(10,33,33,43),file="bc400",names=["Greek city-states","Greek colonies"],key="Greek city-states and colonies, about 400 BCE",
   places=[(*ATH,9,5,"start"),("Chaeronea",22.85,38.50,-8,-8,"end"),("Corinth",22.88,37.91,-9,14,"end"),("Syracuse",15.29,37.07,-9,16,"end")],
   labels=[("Mediterranean Sea",19,34.4),("GREECE",21.5,40.3),("Sicily",14,38.5)],rivers=[]),
2:dict(box=(20,20,76,45),file="bc400",names=["Achaemenid Empire"],key="Persian (Achaemenid) Empire, about 400 BCE",
   places=[("Susa",48.25,32.19,0,-9,"middle"),("Sardis",28.04,38.49,0,-9,"middle"),("Tyre",35.20,33.27,-9,14,"end"),("Persepolis",52.89,29.93,9,14,"start")],
   labels=[("Mediterranean Sea",27,34),("Egypt",30,26),("IRAN",58,34),("Arabia",45,23)],rivers=[]),
3:dict(box=(-6,30,30,47),file="bc200",names=["Carthage"],key="Lands of Carthage, about 200 BCE (before the last war)",
   places=[("Carthage",10.32,36.85,-9,-6,"end"),(*ROME,9,4,"start")],
   labels=[("Mediterranean Sea",18,34.5),("North Africa",17,31.3),("ITALY",15.5,43),("Sicily",14.2,38.3)],rivers=[]),
4:dict(box=(92,17,128,44),file="100",names=["Han"],key="Han Empire, about 100 CE",
   places=[("Luoyang",112.62,34.70,-9,-6,"end"),("Guandu",114.0,34.75,9,14,"start")],
   labels=[("CHINA",105,30),("Yellow River",108,41.8),("Pacific Ocean",124,24)],rivers=["Huang","Yangtze","Chang Jiang"]),
5:dict(box=(-11,27,45,57),file="400",names=["Western Roman Empire"],also=["Eastern Roman Empire"],key="Western Roman Empire, about 400 CE",key2="Eastern Roman Empire",
   places=[(*ROME,-9,14,"end"),("Ravenna",12.20,44.42,9,0,"start"),(*CON,0,-10,"middle")],
   labels=[("Mediterranean Sea",18,34),("Atlantic",-7,48)],rivers=[]),
6:dict(box=(-8,26,46,49),file="600",names=["Eastern Roman Empire"],key="Byzantine (Eastern Roman) Empire, about 600 CE (far smaller by 1453)",
   places=[(*CON,0,-10,"middle")],
   labels=[("Black Sea",35,43.3),("Mediterranean Sea",18,34),("ITALY",15.5,41),("Egypt",30,28)],rivers=[]),
7:dict(box=(20,12,76,46),file="800",names=["Abbasid Caliphate"],key="Abbasid Caliphate, about 800 CE (much smaller by 1258)",
   places=[("Baghdad",44.37,33.31,9,-6,"start")],
   labels=[("Arabia",45,23),("Persia",55,32),("Egypt",30,26),("Mediterranean Sea",25,34),("Tigris River",39,38.5)],rivers=["Tigris","Euphrates"]),
8:dict(box=(92,17,128,44),file="1100",names=["Song Empire"],key="Song Empire, about 1100 CE (lost the north in 1127)",
   places=[("Kaifeng (capital to 1127)",114.35,34.79,-9,-6,"end"),("Xiangyang",112.15,32.03,-9,-6,"end"),("Hangzhou (later capital)",120.16,30.25,-9,16,"end")],
   labels=[("CHINA",105,29),("Yangtze River",101,25.5),("Pacific Ocean",124,24)],rivers=["Huang","Yangtze","Chang Jiang","Han"]),
9:dict(box=(-108,12,-86,25),file="1500",names=["Aztec Empire"],key="Aztec Empire, about 1500 CE",
   places=[("Tenochtitlan",-99.13,19.43,-9,-6,"end"),("Tlaxcala",-98.24,19.32,9,14,"start")],
   labels=[("MEXICO",-103,22.5),("Gulf of Mexico",-93,23),("Pacific Ocean",-97,14)],rivers=[]),
10:dict(box=(-92,-40,-46,6),file="1530",names=["Inca Empire"],key="Inca Empire, about 1530 CE",
   places=[("Cusco",-71.97,-13.53,9,4,"start"),("Cajamarca",-78.51,-7.16,9,4,"start")],
   labels=[("SOUTH AMERICA",-58,-10),("Pacific Ocean",-84,-18),("Andes Mountains",-60,-24)],rivers=[]),
}
def draw(n):
    m=MAPS[n]; pr=projector(m["box"]); F=load(f'world_{m["file"]}.geojson')
    pick=lambda names:[f for f in F if f["properties"].get("NAME") in names]
    main=pick(m["names"]); assert main,(n,m["names"])
    s=f'<rect width="{W}" height="{H}" fill="#cfe3f5"/><path d="{shape(LAND,pr)}" fill="#f3eee3" stroke="#6b6258" stroke-width="1"/>'
    if m.get("also"): s+=f'<path d="{shape(pick(m["also"]),pr)}" fill="#DECFB2" fill-opacity=".9" stroke="#8a6a48" stroke-width="1.5" stroke-dasharray="4 3"/>'
    s+=f'<path d="{shape(main,pr)}" fill="#800016" fill-opacity=".38" stroke="#800016" stroke-width="2"/>'
    for f in RIV:
        if f["properties"].get("name") in m["rivers"]:
            s+="".join(f'<path d="{path(l,pr,False)}" fill="none" stroke="#1565C0" stroke-width="2"/>' for l in lines(f["geometry"]) if visible(l,pr))
    for t,x,y in m["labels"]:
        X,Y=pr(x,y); water=any(k in t for k in ("Sea","Ocean","Gulf","River","Atlantic"))
        s+=txt(X,Y,t,14,fill="#0d4a8a" if water else "#4a443d",bold=not water,italic=water)
    for name,x,y,dx,dy,a in m["places"]:
        X,Y=pr(x,y); s+=f'<circle cx="{X:.0f}" cy="{Y:.0f}" r="5.5" fill="#1d1a17" stroke="#fff" stroke-width="2"/>'+txt(X+dx,Y+dy,name,15,a)
    rows=[("#800016",".45",m["key"])]+([("#DECFB2","1",m["key2"])] if m.get("key2") else [])
    for i,(c,o,t) in enumerate(rows):
        y=8+i*26; s+=f'<rect x="6" y="{y}" width="{len(t)*7.6+40:.0f}" height="24" rx="4" fill="#fff" stroke="#1d1a17"/><rect x="12" y="{y+5}" width="18" height="14" fill="{c}" fill-opacity="{o}" stroke="#1d1a17"/>'+txt(36,y+17,t,13,"start")
    s+=locator(m["box"])
    alt=f'Map: {m["key"]}. Places marked: '+", ".join(p[0] for p in m["places"])+"."
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{alt}">{s}</svg>'

from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={"width":W,"height":H},device_scale_factor=2)
    for n in MAPS:
        v=draw(n); open(f"maps/{n}.svg","w").write(v)
        pg.set_content('<body style="margin:0">'+v.replace("<svg ",f'<svg width="{W}" height="{H}" ',1)); pg.screenshot(path=f"maps/{n}.png")
    br.close()
