import re
from diagrams import *
from diagrams import lead
from playwright.sync_api import sync_playwright
from docx.shared import Inches, Pt
exec(open('build_docs.py').read().split("def act(")[0])   # shared Word helpers

MAROON="#800016"
def book(x,y): return R(x,y,62,34,MAROON)+R(x+6,y+5,50,24,G)+L(x+14,y+17,x+46,y+17,MAROON,2)
def lever():
    s=L(40,300,560,300,"#6b6258",2)+L(90,252,510,168,WD,14)+P("M230 224 l-34 76 h68 z",INK,3,G)+book(88,212)
    s+=arrow(505,95,505,155)+T(505,85,"push here",16,"middle",True,M)
    s+=lead(120,212,130,120,"heavy spellbook")+lead(230,260,330,270,"pivot: pencil","start")+lead(380,194,370,100,"ruler")
    return s
def hoops():
    s=L(20,300,580,300,"#6b6258",2)
    for i,(x,h,p) in enumerate([(300,150,10),(400,100,30),(505,180,50)]):
        s+=L(x,300,x,h+34,"#8a6a48",7)+C(x,h,34,"none",MAROON,8)+T(x,h+6,f"{p}",18,"middle",True)
    for i in range(5): s+=R(70,270-i*14,48,13,WD,rx=6)
    s+=L(40,294,170,296,WD,11)+L(40,286,165,222,WD,11)+C(166,210,11,BL)
    s+=P("M176 200 Q290 10 392 92",BL,3,"none",True)+T(100,200,"launcher",16,"middle",True,M)+T(300,325,"hoops score 10, 30 and 50",16,"middle",True,M)
    return s
def castle():
    s=L(20,290,580,290,"#6b6258",2)
    for r in range(5):
        for c in range(4 if r==0 else 3 if r<3 else 2): s+=R(350+c*46+(0 if r==0 else 23 if r<3 else 46),262-r*28,44,26,"#c9b99a")
    s+=P("M416 150 v-40 h60 v40",INK,3,"#c9b99a")+P("M410 110 l36 -45 l36 45 z",INK,3,M)
    for i in range(5): s+=R(70,262-i*13,44,12,WD,rx=6)
    s+=L(40,286,160,287,WD,10)+L(40,278,155,222,WD,10)+C(156,212,10,BL)+arrow(180,205,320,215)
    s+=L(230,270,230,305,M,4)+T(230,325,"launch line",15,"middle",True,M)+lead(455,200,530,90,"castle wall")
    return s
def owlpost():
    s=P("M60 250 C150 100 260 290 350 170 S500 90 540 140",WD,9)
    pts=[(60,250),(165,188),(285,222),(385,150),(540,140)]
    def owl(x,y,n): return P(f"M{x-22} {y-20} l8 -14 l8 10 h12 l8 -10 l8 14 v24 q-22 26 -44 0 z",INK,2,G)+C(x-9,y-8,7)+C(x+9,y-8,7)+C(x-9,y-8,2,INK)+C(x+9,y-8,2,INK)+T(x,y+16,n,15,"middle",True,M)
    for i,(x,y) in enumerate(pts): s+=owl(x,y,i+1)
    s+=P("M165 180 C220 40 330 40 385 140",BL,4,"none",True)+T(275,45,"backup flight (dashed)",16,"middle",True,BL)
    s+=T(275,290,"owl 3 is grounded by a storm",16,"middle",True,M)+R(420,235,165,80)+T(502,258,"CODE KEY",15,"middle",True)+T(502,280,"star = help",14)+T(502,302,"moon = all safe",14)
    return s
def cover():
    return bookcover().replace("TITLE","SPELLBOOK").replace("repeat one shape","your own symbol")

ACTS=[
("levit","2E7D32","SCIENCE","Levitation Class, No Wands","Lift a heavy spellbook with a ruler. Where should the pivot go?",lever,
 ["Put the pencil under the middle of the ruler. Set the spellbook on one end.","Push down gently on the other end. Notice how hard you push.","Move the pencil close to the book. Push again.","Move the pencil far from the book. Push again, gently.","Circle the easiest spot below."],
 ["Pivot spot","Easy, medium or hard?","How far did my hand move?"],["Middle","Near the book","Far from the book"],
 "The easiest lift was with the pivot ______ because ______________________.",
 ("A lever can trade a bigger force for a longer movement, but it cannot create energy.",[29]),["ruler","round pencil","1 small hardback book","2 extra books for a second group"]),
("hoop","B3261E","MATH","Quidditch Hoop Shot","Score through three hoops with a catapult.",hoops,
 ["Put on safety glasses. Stand behind the launch line.","An adult checks that the lane is empty.","Predict which hoop you can hit.","Load one pom-pom, push the spoon down and let go.","Take 3 shots. Then move the fulcrum stack and take 3 more.","Add your points."],
 ["Round","Shot 1","Shot 2","Shot 3","Total"],["First fulcrum spot","New fulcrum spot"],
 "Moving the fulcrum made my shots ______.",
 ("Did you know? With no air resistance, on level ground, a 45 degree launch goes farthest.",[30]),["spoon catapult (7 craft sticks, 5 to 6 rubber bands, 1 plastic spoon)","pom-poms","3 hoops or paper rings on stands","safety glasses","masking tape"]),
("castle","B84A00","ENGINEERING","Defend the Castle","Build a wall that can take 5 hits.",castle,
 ["Build a wall with 15 blocks behind the taped outline.","Draw your wall shape in the box.","Put on safety glasses. Stand behind the launch line. An adult checks the lane.","Launch 5 pom-poms at the wall.","Count the blocks that moved. Change one thing and test again."],
 ["Test","My wall shape","Blocks moved"],["First wall","Improved wall"],
 "I changed ______, and the wall ______.",
 ("Real history: Constantinople's land walls had a ditch, an outer wall and an inner wall. In 1453 cannons broke them.",[17]),["30 small blocks","spoon catapult","pom-poms","safety glasses","masking tape"]),
("owl","1565C0","TECHNOLOGY","Owl Post","Send a secret message even when one owl cannot fly.",owlpost,
 ["Each person takes an owl station number.","Read the code key. Owl 1 picks one symbol.","Pass the symbol from owl to owl. Time it.","A storm grounds one owl. Remove that station.","Plan a backup flight and send again. Time it."],
 ["Flight","Seconds","Did the message arrive correctly?"],["All owls","One owl grounded"],
 "My backup plan was ______________________.",
 ("Real history: the Persian Empire used relay messengers to help run a very large empire.",[8]),["5 numbered station cards with an owl drawing","code key card","message cards","stopwatch"]),
("cover","6A1B9A","ART","Design a Spellbook Cover","Make a cover for a book worth saving.",cover,
 ["Fold the cardstock into a cover.","Draw a border with a ruler.","Trace one shape in the center, turn it and trace it again.","Add your own title and symbol.","On the back, write one thing the world should never forget."],
 ["Part","My choice"],["Title","Main shape","Colors"],
 "I would save a book about ______ because ______________________.",
 ("Real history: in 1258 Baghdad, a great center of learning, was attacked. Libraries matter because they keep knowledge.",[18]),["cardstock","rulers","lids to trace","markers"]),
]
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={"width":600,"height":340},device_scale_factor=2)
    for a in ACTS:
        pg.set_content('<body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="600" height="340" viewBox="0 0 600 340">'+a[5]()+'</svg>'); pg.screenshot(path=f"dia/wz_{a[0]}.png")
    br.close()

d=doc(); d.add_heading("Wizarding Siege Science: STEAM Night Station Pack",0)
d.add_paragraph("Pages 2 to 6 are one visitor sheet per stop. Print one of each as a table sign, plus copies for visitors. This page is for the adults running the station.")
table(d,[["Stop","Color","Was","Adult says"]]+[["Levitation Class","Green","Lever","A lever trades force and distance."],["Quidditch Hoop Shot","Red","Launch lane","Predict first, then launch."],["Defend the Castle","Orange","Wall Design Test","Change only one thing at a time."],["Owl Post","Blue","Relay message system","What happens when one link fails?"],["Spellbook Cover","Purple","Geometric Book Cover","What knowledge would you protect?"]],[1.9,.8,1.8,2.5])
d.add_heading("Supplies",2)
table(d,[["Stop","Set out"]]+[[a[3],"; ".join(a[11])] for a in ACTS],[1.9,5.1])
d.add_heading("Muggle History corner",2)
cited(d,"Keep the history map and the two trebuchet demonstrators here with a sign: \"Muggle History: these really happened.\" Flags mark Syracuse, Han China, Xiangyang and Baghdad.",[4,12,18,21])
d.add_heading("Safety",2)
bullets(d,["Keep the Hoop Shot and Castle lanes apart, each with its own taped line and an adult.","Soft pom-poms only. Safety glasses on at both lanes. Never aim at a person."])
cited(d,"Eye protection and projectile guidance:",[32,33])
d.add_paragraph("Follow school and district rules first. Test every stop before STEAM night; these setups have not been physically tried.")
for k,hx,area,name,goal,_,steps,cols,rows,predict,fact,mats in ACTS:
    d.add_page_break(); color_bar(d,f"{area}  ·  {name}",hx)
    p=d.add_paragraph(); p.add_run("Your quest: ").bold=True; p.add_run(goal)
    d.add_picture(f"dia/wz_{k}.png",width=Inches(5.2))
    d.add_heading("Do this",2)
    for i,t in enumerate(steps,1): d.add_paragraph(f"☐ {i}. {t}").paragraph_format.space_after=Pt(2)
    d.add_heading("Write it down",2)
    table(d,[cols]+[[r]+[""]*(len(cols)-1) for r in rows],[7/len(cols)]*len(cols))
    d.add_paragraph(predict)
    cited(d,*fact)
d.add_page_break(); d.add_heading("Sources for the whole station",2); sources(d,[4,8,12,17,18,21,29,30,31,32,33])
d.save("Wizarding STEAM Night Station Pack.docx")

md=["# STEAM night station: wizarding theme (record for alignment)","Made December 14, 2026 at the teacher's request. For STEAM night only; replaces the station theme in Exploration_Siege_Science_Teacher_Guide.md. The student page, packet and Want More sheets stay history-focused. Word file: Wizarding STEAM Night Station Pack. Not yet test run.","Keep real history labeled as \"Muggle History\" (history map, two trebuchet demonstrators). Keep the five STEAM colors, not house colors. Do not recast real cultures' tools as magic.",""]
for k,hx,area,name,goal,_,steps,cols,rows,predict,fact,mats in ACTS:
    md+=[f"## {name} ({area})",goal,"Steps: "+" ".join(f"({i}) {t}" for i,t in enumerate(steps,1)),f"Record: {', '.join(cols)}. {predict}",f"{fact[0]} {fact[1]}","Supplies: "+"; ".join(mats),""]
open('wizard.md','w').write("\n".join(md))
