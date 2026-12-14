import os; os.makedirs("gdocs",exist_ok=True)
"""One question sheet per fall (.docx, uploaded to Google Docs)."""
import hashlib, build_page as bp, content as c, reading
from docx.shared import Pt, Inches, RGBColor
exec(open('build_docs.py').read().split("def act(")[0])
def box(d):
    t=d.add_table(rows=1,cols=1); t.style="Table Grid"; x=t.cell(0,0); x.width=Inches(7); x.text="\n\n"; d.add_paragraph()
def q(d,n,text,start=None):
    p=d.add_paragraph(); p.add_run(f"{n}. {text}").bold=True
    if start: d.add_paragraph("Start with: "+start).runs[0].italic=True
    box(d)
def yt(d,label,v):
    p=d.add_paragraph(); p.add_run(label+": ").bold=True; link(p,"https://www.youtube.com/watch?v="+v["id"],v["title"])
for f in bp.DATA["falls"]:
    n=f["n"]; more,rv,tv,rq,tq=reading.R[n]; d=doc()
    color_bar(d,f'{c.THEMES[f["k"]]["name"].upper()}  ·  {f["name"]}',c.THEMES[f["k"]]["hex"])
    d.add_paragraph("Name: ______________________   Period: ______")
    p=d.add_paragraph("Keep the student page open. Read and watch first, then answer here. "); link(p,"https://claude.ai/artifact/LTJNgMZ1B37du58rQvN35C","Open the student page")
    d.add_heading("Part 1: Read",1); d.add_paragraph("Use Where in the world, the map, What happened, and Dig deeper.")
    for i,t in enumerate(rq,1): q(d,i,t,"The reading says ___.")
    q(d,3,f["lens"].replace("Map it: ","Map: "),"On the map I see ___.")
    yt(d,"Watch",rv); q(d,4,rv["task"],"The video shows ___.")
    d.add_heading("Part 2: Think like a historian",1)
    k=5
    for lab,text,start in f["sheet"]["qs"]: q(d,k,f"{lab}: {text}",start); k+=1
    yt(d,"Watch",tv); q(d,k,tv["task"],"The video shows ___."); k+=1
    for t in tq: q(d,k,t,"I think ___ because ___."); k+=1
    d.add_heading("My weak point card",1)
    table(d,[["Weak point","One fact and its source number","Why it still matters","School safeguard (or why none fits)"],["\n\n\n","","",""]],[1.3,2.1,1.7,1.9])
    d.add_paragraph("Turn in this copy on Google Classroom.")
    path=f"gdocs/fall{n}.docx"; d.save(path)
    import subprocess; subprocess.run(["zip","-qd",path,"*/"],capture_output=True)
    print(n,"sha256:"+hashlib.sha256(open(path,"rb").read()).hexdigest()+":"+""+path, f["name"])
