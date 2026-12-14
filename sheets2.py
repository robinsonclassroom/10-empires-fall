"""Question, Activity and Want More sheets, matched step for step to the student page."""
import os, hashlib, subprocess, build_page as bp, content as c, reading
from docx.shared import Pt, Inches, RGBColor
exec(open('build_docs.py').read().split("def act(")[0])
os.makedirs("v2",exist_ok=True)
def short(f): return f["name"].split(":")[0]
def box(d,n=2):
    t=d.add_table(rows=1,cols=1); t.style="Table Grid"; x=t.cell(0,0); x.width=Inches(7); x.text="\n"*n; d.add_paragraph()
def ask(d,label,text,start=None,n=2):
    p=d.add_paragraph(); p.add_run(label+". ").bold=True; p.add_run(text).bold=True; p.paragraph_format.keep_with_next=True
    if start:
        s=d.add_paragraph("Start with: "+start); s.runs[0].italic=True; s.paragraph_format.keep_with_next=True
    box(d,n)
def note(d,text): d.add_paragraph(text).runs[0].italic=True
def done(d,text):
    p=d.add_paragraph(); p.add_run("☐ Done. ").bold=True; p.add_run(text)
def yt(d,label,v):
    p=d.add_paragraph(); p.add_run(label+": ").bold=True; link(p,"https://www.youtube.com/watch?v="+v["id"],v["title"])
def head(d,kind,f,title,hexc,who):
    color_bar(d,f'{kind.upper()}  ·  Fall {f["n"]}  ·  {f["name"]}',hexc)
    if title: d.add_heading(title,1)
    d.add_paragraph(who)
    p=d.add_paragraph("The step numbers here match the step numbers on the student page (the website where you got this sheet). Do the parts in order.")
def save(d,key,title):
    path=f"v2/{key}.docx"; d.save(path); subprocess.run(["zip","-qd",path,"*/"],capture_output=True)
    print(key,f"sha256:{hashlib.sha256(open(path,'rb').read()).hexdigest()}:{os.path.abspath(path)}","|",title)

def question(f):
    n=f["n"]; more,rv,tv,rq,tq=reading.R[n]; d=doc(); title=f"Question Sheet - Fall {n} {short(f)}"
    head(d,"Question Sheet",f,None,c.THEMES[f["k"]]["hex"],"Name: ______________________   Period: ______")
    table(d,[["Student page step","What you write here"],["3 Read","3A My prediction, 3B Dig deeper notes, questions 1 to 4"],["4 Think","4A Warm-up 1, questions 5 to 8, 4B Plan one answer, questions 9 and 10, 4C Share, 4D Weak point card"]],[1.6,5.4])
    d.add_heading("STEP 3: READ",1)
    ask(d,"3A My prediction (before you read)","Which of the five weak points do you think matters most, and why?","I predict ___ because ___.",1)
    d.add_paragraph().add_run("3B Dig deeper notes: the most important detail in each part").bold=True
    table(d,[["Part","Most important detail"],["Part 1","\n"],["Part 2","\n"],["Part 3","\n"]],[.9,6.1])
    note(d,"Use What happened and Dig deeper for questions 1 and 2.")
    for i,t in enumerate(rq,1): ask(d,f"Question {i}",t,"The reading says ___.")
    note(d,"Use Where in the world (the map) for question 3.")
    ask(d,"Question 3",f["lens"].replace("Map it: ","Map: "),"On the map I see ___.")
    yt(d,"Video 1",rv); ask(d,"Question 4",rv["task"],"The video shows ___.")
    done(d,"3A, 3B and questions 1 to 4 have answers. On the student page, check the step 3 box, then press Mark complete & next.")
    d.add_heading("STEP 4: THINK",1); d.paragraphs[-1].paragraph_format.page_break_before=True
    d.add_paragraph().add_run("4A Warm-up 1: Test the evidence").bold=True
    d.add_paragraph("Evidence A: "+f["ab"][0][0]); ask(d,"Evidence A","What question could this help answer?","This helps explain ___.",1)
    d.add_paragraph("Evidence B: "+f["ab"][1][0]); ask(d,"Evidence B","What does this add that Evidence A does not?","It adds ___.",1)
    k=5
    for lab,text,start in f["sheet"]["qs"]: ask(d,f"Question {k}",f"{lab}: {text}",start); k+=1
    yt(d,"Video 2",tv); ask(d,"Question 8",tv["task"],"The video shows ___.")
    note(d,"Warm-up 2 is on the student page. Read it. There is nothing to write for it.")
    d.add_paragraph().add_run("4B Warm-up 3: Plan one answer (use it for question 9 or 10)").bold=True
    table(d,[["My claim: I think ___.","\n"],["My evidence and source number: The reading says ___ [ ].","\n"],["My reasoning: This matters because ___.","\n"]],[2.8,4.2],head=False)
    ask(d,"Question 9",tq[0],"I think ___ because ___."); ask(d,"Question 10",tq[1],"I think ___ because ___.")
    ask(d,"4C Share","Tell a neighbor one answer and why. What did they add or ask?",None,1)
    d.add_paragraph().add_run("4D My weak point card").bold=True
    note(d,"Pick the weak point that mattered most. In the last box, write one rule or habit that could help our school, or say why none fits.")
    table(d,[["Weak point","One fact and its source number","Why it still matters","School safeguard (or why none fits)"],["\n\n\n","","",""]],[1.3,2.1,1.7,1.9])
    done(d,"4A, questions 5 to 10, 4B, 4C and 4D have answers. On the student page, check the step 4 box, then go to step 5 Design.")
    note(d,"Turn in this Question Sheet on Google Classroom at step 7, together with your Activity Sheet.")
    save(d,f"q{n}",title)

def record(d,a):
    w=1.6; table(d,[a["cols"]]+[[r]+["\n"]*(len(a["cols"])-1) for r in a["rows"]],[w]+[(7-w)/(len(a["cols"])-1)]*(len(a["cols"])-1),size=9)
def words(d,f):
    p=d.add_paragraph(); p.add_run("Word bank: ").bold=True; p.add_run(", ".join(x[0] for x in f["sheet"]["words"]))

def activity(f):
    n=f["n"]; a=f["build"]; d=doc(); title=f"Activity Sheet - Fall {n} {short(f)}"
    head(d,"Activity Sheet",f,a["title"],c.THEMES[a["k"]]["hex"],"Name: ______________________   Team: ______________   Period: ______")
    table(d,[["Student page step","What you write here"],["5 Design","5A My path, 5B My team and jobs, 5C My design"],["6 Build & test","6A Predict, 6B Record, 6C Explain, 6D Fix it log"],["7 Exhibit","7A to 7F: My exhibit card"]],[1.6,5.4])
    d.add_heading("STEP 5: DESIGN",1)
    ask(d,"5A My path","Prototype (build it) or wireframe (draw and label it)?","I will make a ___.",1)
    ask(d,"5B My team and jobs","Who does each job?","Builder: ___ Historian: ___ Tester: ___",1)
    ask(d,"5C My design","What will it look like, and what is the most important part?","My design will look like ___. The most important part is ___ because ___.")
    done(d,"5A, 5B and 5C have answers. Show your teacher, then check the step 5 box on the student page.")
    d.add_heading("STEP 6: BUILD & TEST",1); d.paragraphs[-1].paragraph_format.page_break_before=True
    ask(d,"6A Predict (before you test)",a["predict"])
    note(d,"Now do the Build checklist on the student page and try the practice simulator. Wireframe path: make your drawing, then record simulator results in 6B and write 'simulator' next to them.")
    d.add_paragraph().add_run("6B Record your results").bold=True; record(d,a)
    d.add_paragraph().add_run("6C Explain").bold=True
    for i,(t,st) in enumerate(a["qs"],1): ask(d,f"6C question {i}",t,st)
    ask(d,"6D Fix it log","What broke or confused people, and what did you change?","First ___ happened. I changed ___. Then ___.")
    words(d,f)
    done(d,"6A to 6D have answers. Check the step 6 box on the student page.")
    d.add_heading("STEP 7: EXHIBIT (My exhibit card)",1); d.paragraphs[-1].paragraph_format.page_break_before=True
    ask(d,"7A Claim","Why did this power fall?","___ fell mainly because ___.")
    ask(d,"7B Evidence","Give at least 3 facts, each with its source number.",None,4)
    ask(d,"7C Reasoning","Connect your evidence to your claim. Name a second weak point.","This shows ___. A second weak point was ___.",3)
    leg=f["sheet"]["legacy"]
    ask(d,"7D Why it still matters today","Why should people care now?"+(f" Clue: {leg[0]} "+"".join(f"[{x}]" for x in leg[1]) if leg else ""),"This still matters because ___.")
    ask(d,"7E School council safeguard","One rule or habit that would help our school with this kind of weak point. If no honest link fits, say why.","Our school could ___ because ___.")
    ask(d,"7F Sources I used","List the source numbers you used.",None,2)
    done(d,"7A to 7F have answers. Turn in this Activity Sheet and your Question Sheet on Google Classroom, then check the step 7 box.")
    save(d,f"m{n}",title)

def extra(f,i,a):
    n=f["n"]; d=doc(); title=f"Want More Sheet - Fall {n} {a['title']}"
    head(d,"Want More Sheet (optional)",f,a["title"],c.THEMES[a["k"]]["hex"],"Name: ______________________   Team: ______________   Period: ______")
    p=d.add_paragraph(); p.add_run("Where this is on the student page: ").bold=True; p.add_run(f'step 6 Build & test, then the Want more button "{a["title"]}".')
    ask(d,"A Predict (before you start)",a["predict"])
    note(d,"Now do the Build checklist on the student page and try the practice simulator.")
    d.add_paragraph().add_run("B Record your results").bold=True; record(d,a)
    d.add_paragraph().add_run("C Explain").bold=True
    for j,(t,st) in enumerate(a["qs"],1): ask(d,f"C question {j}",t,st)
    words(d,f)
    done(d,"A, B and C have answers. Turn in this sheet on Google Classroom. Then press Back to my main build.")
    save(d,f"x{n}_{i}",title)

for f in bp.DATA["falls"]:
    question(f); activity(f)
    for i,x in enumerate(f["extra"]): extra(f,i,x)
