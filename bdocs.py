import os; os.makedirs("bdocs",exist_ok=True)
import hashlib, subprocess, build_page as bp, content as c, builds
from docx.shared import Pt, Inches, RGBColor
exec(open('build_docs.py').read().split("def act(")[0])
def box(d,n=2):
    t=d.add_table(rows=1,cols=1); t.style="Table Grid"; x=t.cell(0,0); x.width=Inches(7); x.text="\n"*n; d.add_paragraph()
def q(d,text,start=None,n=2):
    d.add_paragraph().add_run(text).bold=True
    if start: d.add_paragraph("Start with: "+start).runs[0].italic=True
    box(d,n)
def make(f,a,key,main):
    d=doc()
    color_bar(d,f'{c.THEMES[a["k"]]["name"].upper()}  ·  {f["name"]}',c.THEMES[a["k"]]["hex"])
    d.add_heading(a["title"],1); d.add_paragraph("Name: ______________________   Team: ______________   Period: ______")
    d.add_paragraph("Follow the steps and try the simulator on the student page. Write everything here.")
    if main:
        d.add_heading("My design plan",2)
        q(d,"My path: prototype or wireframe?","I will make a ___.",1)
        q(d,"My team and jobs","Builder: ___ Historian: ___ Tester: ___",1)
        q(d,"My design","My design will look like ___. The most important part is ___ because ___.")
    d.add_heading("3. Predict",2); q(d,"My prediction",a["predict"])
    d.add_heading("4. Record",2); d.add_paragraph("Record results from your real test. If you have no prototype, record simulator results and write 'simulator' next to them.")
    w=1.6; table(d,[a["cols"]]+[[r]+["\n"]*(len(a["cols"])-1) for r in a["rows"]],[w]+[(7-w)/(len(a["cols"])-1)]*(len(a["cols"])-1),size=9)
    d.add_heading("5. Explain",2)
    for i,(t,st) in enumerate(a["qs"],1): q(d,f"{i}. {t}",st)
    p=d.add_paragraph(); p.add_run("Word bank: ").bold=True; p.add_run(", ".join(x[0] for x in f["sheet"]["words"]))
    if main:
        d.add_heading("Fix it log",2); q(d,"What broke or confused people, and what did you change?","First ___ happened. I changed ___. Then ___.")
        d.add_heading("My exhibit card",2)
        q(d,"Claim: why did this power fall?","___ fell mainly because ___.")
        q(d,"Evidence: at least 3 facts, each with its source number",None,4)
        q(d,"Reasoning: connect your evidence to your claim. Name a second weak point.","This shows ___. A second weak point was ___.",3)
        leg=f["sheet"]["legacy"]
        q(d,"Why it still matters today"+(f". Clue: {leg[0]} "+"".join(f"[{n}]" for n in leg[1]) if leg else ""),"This still matters because ___.")
        q(d,"School council safeguard: one rule or habit that would help our school with this kind of weak point. If no honest link fits, say why.","Our school could ___ because ___.")
        q(d,"Sources I used",None,3)
    path=f"bdocs/{key}.docx"; d.save(path); subprocess.run(["zip","-qd",path,"*/"],capture_output=True)
    h=hashlib.sha256(open(path,"rb").read()).hexdigest()
    print(key,f"sha256:{h}:{path}","|",f'{f["n"]}. {a["title"]}')
for f in bp.DATA["falls"]:
    n=f["n"]; make(f,f["build"],f"m{n}",True)
    for i,x in enumerate(f["extra"]): make(f,x,f"x{n}_{i}",False)
