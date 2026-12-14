import re
from diagrams import *
from diagrams import lead
from playwright.sync_api import sync_playwright
from docx.shared import Inches, Pt
exec(open('build_docs.py').read().split("def act(")[0])   # shared Word helpers

from stations import *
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
