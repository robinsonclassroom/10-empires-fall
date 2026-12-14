from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.opc.constants import RELATIONSHIP_TYPE as RT
import content as c, sheets as s, build_page as bp, builds as b
PAGE="https://robinsonclassroom.github.io/10-empires-fall/"
M=RGBColor(0x80,0,0x16); SRC=bp.DATA["sources"]
def doc():
    d=Document(); sec=d.sections[0]; sec.page_width,sec.page_height=Inches(8.5),Inches(11)
    for a in ("left_margin","right_margin","top_margin","bottom_margin"): setattr(sec,a,Inches(.75))
    n=d.styles["Normal"]; n.font.name="Calibri"; n.font.size=Pt(11); n.paragraph_format.space_after=Pt(4)
    for st,sz in (("Title",22),("Heading 1",16),("Heading 2",13),("Heading 3",11)):
        x=d.styles[st]; x.font.name="Calibri"; x.font.size=Pt(sz); x.font.color.rgb=M
        rf=x.element.rPr.rFonts
        for k in ("asciiTheme","hAnsiTheme","eastAsiaTheme","cstheme"): rf.attrib.pop(qn("w:"+k),None)
    return d
def link(p,url,text):
    rid=p.part.relate_to(url,RT.HYPERLINK,is_external=True)
    h=OxmlElement("w:hyperlink"); h.set(qn("r:id"),rid); r=OxmlElement("w:r"); pr=OxmlElement("w:rPr")
    col=OxmlElement("w:color"); col.set(qn("w:val"),"1155CC"); u=OxmlElement("w:u"); u.set(qn("w:val"),"single"); pr.append(col); pr.append(u)
    t=OxmlElement("w:t"); t.text=text; r.append(pr); r.append(t); h.append(r); p._p.append(h)
def shade(cell,hexc):
    tc=cell._tc.get_or_add_tcPr(); sh=OxmlElement("w:shd"); sh.set(qn("w:val"),"clear"); sh.set(qn("w:fill"),hexc); tc.append(sh)
def table(d,rows,widths,head=True,size=10):
    t=d.add_table(rows=len(rows),cols=len(rows[0])); t.style="Table Grid"; t.autofit=False
    for i,row in enumerate(rows):
        for j,v in enumerate(row):
            cell=t.cell(i,j); cell.width=Inches(widths[j]); cell.text=str(v)
            for r in cell.paragraphs[0].runs: r.font.size=Pt(size); r.bold= head and i==0
            if head and i==0: shade(cell,"DECFB2")
    for j,w in enumerate(widths): t.columns[j].width=Inches(w)
    d.add_paragraph()
def cited(d,text,ids,style=None):
    p=d.add_paragraph(style=style); p.add_run(text+(" " if ids else ""))
    for n in ids:
        r=p.add_run(f"[{n}]"); r.font.size=Pt(8); r.font.color.rgb=M
    return p
def bullets(d,items):
    for i in items: d.add_paragraph(i,style="List Bullet")
def lines(d,n=2):
    for _ in range(n): d.add_paragraph("_"*86)
def sources(d,ids):
    for n in ids:
        t,u=SRC[n]; p=d.add_paragraph(f"[{n}] {t}. "); p.paragraph_format.space_after=Pt(0)
        if u: link(p,u,u)
def color_bar(d,text,hexc):
    t=d.add_table(rows=1,cols=1); cell=t.cell(0,0); cell.width=Inches(7); shade(cell,hexc); cell.text=text
    r=cell.paragraphs[0].runs[0]; r.bold=True; r.font.color.rgb=RGBColor(255,255,255); r.font.size=Pt(14)

def act(d,f,a,key,extra=False):
    th=c.THEMES[a["k"]]
    d.add_page_break()
    color_bar(d,f'{th["name"].upper()}  ·  {f["n"]}. {f["name"]}  ·  {"WANT MORE" if extra else "BUILD"}',th["hex"])
    d.add_heading(a["title"],1)
    d.add_paragraph("Name: ______________________   Team: ______________   Date: __________")
    p=d.add_paragraph(); p.add_run("Goal: ").bold=True; p.add_run(a["goal"]+"  Time: "+a["time"]+".")
    d.add_heading("Step 5 Design: look at the design",2); d.add_picture(f"dia/{key}.png",width=Inches(5.0))
    d.add_heading("Gather your materials",2); d.add_paragraph("    ".join("\u2610 "+m for m in a["mats"]))
    d.add_heading("Step 6 Build & test: build checklist",2)
    for i,t in enumerate(a["steps"],1): d.add_paragraph(f"\u2610 Task {i}. {t}").paragraph_format.space_after=Pt(2)
    if a["src"]: cited(d,"Design and physics sources:",a["src"])
    d.add_heading("6A Predict (before you test)",2).paragraph_format.page_break_before=True; d.add_paragraph(a["predict"]); lines(d,2)
    d.add_heading("6B Record",2)
    w=min(1.8,7/len(a["cols"])); first=1.7 if len(a["cols"])<5 else 1.4
    table(d,[a["cols"]]+[[r]+["\n"]*(len(a["cols"])-1) for r in a["rows"]],[first]+[(7-first)/(len(a["cols"])-1)]*(len(a["cols"])-1),size=9)
    d.add_heading("6C Explain",2)
    for i,(q,st) in enumerate(a["qs"],1):
        d.add_paragraph(f"{i}. {q}").runs[0].bold=True
        d.add_paragraph("Start with: "+st).runs[0].italic=True; lines(d,2)
    p=d.add_paragraph(); p.add_run("Word bank: ").bold=True; p.add_run(", ".join(w[0] for w in f["sheet"]["words"]))

# ---------------- student packet
F=bp.falls()
import reading
def yt(d,label,v):
    p=d.add_paragraph(); p.add_run(label+": ").bold=True; link(p,"https://www.youtube.com/watch?v="+v["id"],v["title"]); d.add_paragraph("Watch for: "+v["task"])
def sheet(d,f):
    sh=f["sheet"]; th=c.THEMES[f["k"]]
    d.add_page_break()
    color_bar(d,f'{th["word"]} | {th["name"].upper()}  ·  {f["n"]}. {f["name"]} ({f["when"]})',th["hex"])
    d.add_heading("Read",2); p=d.add_paragraph(); p.add_run("Goal: ").bold=True; p.add_run(sh["goal"])
    cited(d,sh["where"],sh["where_src"]); 
    d.add_picture(f'maps/{f["n"]}.png',width=Inches(6.0))
    cited(d,"Borders are approximate and may not match the exact year of the story. City dots are placed by approximate modern location.",[40,41]+([42] if f["n"]==8 else []))
    for t,i in f["story"]: cited(d,t,i)
    d.add_heading("Dig deeper",3)
    for t,i in f["more"]: cited(d,t,i)
    yt(d,"Video 1",f["rv"])
    p=d.add_paragraph(); p.add_run(sh["box"][0]+" ").bold=True; p.add_run(sh["box"][1])
    p=d.add_paragraph(); p.add_run("Words to know: ").bold=True; p.add_run("; ".join(f"{a} = {b}" for a,b in sh["words"]))
    cited(d,"Evidence A: "+f["ab"][0][0],f["ab"][0][1]); cited(d,"Evidence B: "+f["ab"][1][0],f["ab"][1][1])
    d.add_heading("Questions",2); n=f["n"]; R=reading.R[n]
    pp=d.add_paragraph("Answer in your own Google Doc: "); link(pp,f["doc"],"make your copy"); d.add_paragraph("Or write on this page if your teacher prints it.")
    qs=[(t,"The reading says ___.") for t in R[3]]+[(f["lens"].replace("Map it: ","Map: "),"On the map I see ___."),(R[1]["task"],"The video shows ___.")]
    qs+=[(f"{a}: {b}",s_) for a,b,s_ in sh["qs"]]+[(R[2]["task"],"The video shows ___.")]+[(t,"I think ___ because ___.") for t in R[4]]
    for i,(q,st) in enumerate(qs,1):
        if i==8: yt(d,"Video 2",f["tv"])
        d.add_paragraph().add_run(f"{i}. {q}").bold=True
        d.add_paragraph("Start with: "+st).runs[0].italic=True; lines(d,2)
    d.add_heading("My weak point card",2)
    table(d,[["Weak point","One fact and its source number","Why it still matters","School safeguard (or why none fits)"],["\n\n\n","","",""]],[1.3,2.1,1.7,1.9])
    d.add_paragraph("Share: Tell a neighbor one answer and why. What did they add or ask?"); lines(d,1)
    d.add_heading("Build",2)
    d.add_paragraph(f'Your Activity Sheet is next: {f["build"]["title"]}. Prototype path: build it. Wireframe path: {f["wire"]}')
    p=d.add_paragraph(); p.add_run("Want more? ").bold=True; p.add_run("Ask for one of these Want More Sheets: "+"; ".join(f'{c.THEMES[x["k"]]["name"]}: {x["title"]}' for x in f["extra"])+".")
    d.add_heading("Read more",3); sources(d,f["srcs"])
    act(d,f,f["build"],f'm{f["n"]}')

d=doc(); d.add_heading("Siege Science: When Great Powers Fall",0)
d.add_paragraph("Student packet. Name: ______________________  Period: ______  Team: ______________________")
p=d.add_paragraph("Interactive page: "); link(p,PAGE,PAGE)
d.add_heading("Why do great powers fall?",1)
for t,i in s.LEAD_READ: cited(d,t,i)
table(d,[["Weak point","Look for"]]+[list(x) for x in c.CRACKS],[2,5])
d.add_heading("The physics of the siege",1)
for t,i in s.PHYSICS_READ: cited(d,t,i)
d.add_paragraph("Predict: Which weak point do you think matters most, and why? I predict ___ because ___."); lines(d,2)
d.add_heading("Choose your fall",1)
table(d,[["#","Color","Fall","Build"]]+[[x["n"],c.THEMES[x["k"]]["word"],x["name"],x["project"]] for x in F],[.35,.8,2.9,2.95])
d.add_paragraph("My top 3 choices: ______  ______  ______. Print or copy only the page set for your choice.")
sources(d,[14,16,18,21,29,30,10])
for f in F: sheet(d,f)
d.add_page_break(); d.add_heading("Design and test (every team)",1)
d.add_heading("Day 3: Blueprint or wireframe",2); d.add_paragraph("Draw and label. List parts, roles and one safety step."); lines(d,12)
d.add_heading("Days 4 to 6: Test log",2)
table(d,[["Setting (change one thing)","Try 1","Try 2","Try 3","Average"]]+[["","","","",""] for _ in range(4)],[2.6,1,1,1,1.4])
d.add_paragraph("Revision log: what broke or confused people, what I changed, what happened."); lines(d,5)
d.add_heading("Days 7 and 8: Exhibit card",2)
for q in ["Claim: ___ fell mainly because ___.","Evidence: at least 3 facts, each with its source number.","Reasoning: This shows ___. A second weak point was ___.","Why it still matters today.","School council safeguard: Our school could ___ because ___. (If no honest link fits, explain why.)","Sources used."]:
    d.add_paragraph(q).runs[0].bold=True; lines(d,3 if q.startswith(("Ev","Re")) else 2)
d.save("Siege Science Student Packet.docx")

# ---------------- want more sheets
d=doc(); d.add_heading("Siege Science: Want More Activity Sheets",0)
d.add_paragraph("Optional activities. Print only the pages a student chooses. Each fall has three.")
table(d,[["Fall","Activity 1","Activity 2","Activity 3"]]+[[f'{f["n"]}. {f["name"]}']+[f'{x["title"]} ({c.THEMES[x["k"]]["name"]})' for x in f["extra"]] for f in F],[1.6,1.8,1.8,1.8],size=9)
for f in F:
    for i,x in enumerate(f["extra"]): act(d,f,x,f'x{f["n"]}_{i}',True)
d.add_page_break(); d.add_heading("Sources",1)
sources(d,sorted({n for f in F for x in f["extra"] for n in x["src"]}|{n for f in F for n in f["srcs"]}))
d.save("Siege Science Want More Sheets.docx")

# ---------------- teacher guide
d=doc(); d.add_heading("Siege Science: When Great Powers Fall",0)
d.add_paragraph("Teacher guide. Grade 9 World History and World Geography. An 8-day exploration that draws on Units 3, 4 and 5. Prepared December 13, 2026.")
p=d.add_paragraph("Student page (share it from the page before class): "); link(p,PAGE,PAGE)
d.add_heading("At a glance",1)
bullets(d,["Students choose 1 of 10 falls, work alone or in teams of up to 3, and build a prototype or a wireframe.",
 "Days 1 to 4 before winter break: 30 graded points. Days 5 to 8 after break: 40 points. Every student writes their own weak point card and exhibit card.",
 "Best projects go to World Culture Night. A Siege Science station runs at STEAM night.",
 "Each student activity is built like the Unit 3 Meet the Societies pages: goal, where, what happened, key term, words, evidence, three questions with sentence starters, card and share."])
d.add_heading("Choices made for you, and what to check",1)
bullets(d,["I found no STEAM night theme colors in your files. Colors follow the letters S, T, E, A, M. Change the signs if your school's colors differ.",
 "I found no dates for STEAM night, World Culture Night or winter break, so the plan uses day numbers.",
 "Timing assumes 50-minute periods, as in your scope and sequence. It has not been tried with a class.",
 "Falls 6 to 10 come before students study Units 4 and 5. The reading on each page gives the background they need.",
 "Supply counts are my estimates for about 30 students in 10 teams.",
 "Each fall has two YouTube videos, found by search. I have not watched any of them. Preview all of them and test your school filter. Crash Course uses joking narration, so check those especially.",
 "The diagrams are my own drawings. The catapult steps follow a university extension lesson [31] and the trebuchet designs are adapted from a pencil trebuchet activity [39]. I have not physically built any of the designs, so test build each one before class.",
 "Trips per day, map scales and counts in the activities are classroom estimates or student data, not historical figures.",
 "Sources are mostly reference works (World History Encyclopedia, EBSCO, OpenStax, Wikipedia). Before outside review, consider replacing the Wikipedia citations with scholarly sources."])
d.add_heading("Standards",1)
d.add_paragraph("Assessed for every student through the claim-evidence-reasoning card: WG 4.3 (causes of cooperation and conflict) [1]. The standards below depend on the fall chosen, and one activity covers only part of each. Record them as partial coverage unless the whole class shares the learning [1].")
table(d,[["#","Fall","Also touches","Home unit"]]+[[x["n"],x["name"],", ".join(x["std"]) or "WG 4.3 only",x["unit"]] for x in F],[.35,3.6,1.8,1.25])
d.add_paragraph("WG 3.3, 3.4 and 3.7 are not claimed here. Social studies skills practiced: using evidence, maps, and building an argument [1].")
d.add_heading("Why it is designed this way",1)
table(d,[["Idea","In this exploration"],["Backward design [38]","The two rubrics below were set first; every day produces evidence for them."],["ICAP [35]","Students generate (designs, claims) and interact (peer tests, share), not only listen."],["Universal Design for Learning [36]","Choice of fall, color and product path; page and print; sentence starters."],["Claim, evidence, reasoning [37]","The exhibit card."],["Self-government portfolio","One school council safeguard per student, with an honest way to say no link fits."]],[2.2,4.8])
d.add_heading("8-day plan",1)
table(d,[["Day","Focus","Turn in","When"]]+[list(x) for x in c.DAYS],[.6,3.1,2.3,1.0])
d.add_heading("Day 1 lesson: Why do great powers fall?",1)
d.add_paragraph("Objective: Students name possible causes of a collapse and choose a fall to investigate.")
table(d,[["Minutes","Teacher does","Students do"],["7","Hook (pick one below).","Predict and explain."],["10","Read the lead-in together; model one weak point with Western Rome [16].","Annotate the five weak points."],["13","Tower of weak points: each team stacks a paper-cup tower. Call a weak point; the team decides what to pull and why.","Connect each pull to a real kind of pressure."],["12","Tour the 10 color cards.","Rank top 3."],["8","Physics preview with a ruler and pencil lever. Exit ticket.","Predict one weak point."]],[.8,3.3,2.9])
d.add_paragraph("Hook options:")
bullets(d,["Science: lift a book with a ruler; move the pencil pivot and ask what changed.","Engineering: ask which of two paper walls will survive a tossed pom-pom.","Art: show a picture of a ruin and ask what had to go wrong.","Math: put ten fall dates on a floor timeline and look for gaps and clusters.","Technology: ask what would stop working at school if messages stopped for a day."])
d.add_heading("Days 2 to 8",1)
table(d,[["Day","Open (5 min)","Work (40 min)","Close (5 min)"],
["2","Which weak point did you predict?","Copy your question sheet; read, watch and answer questions 1 to 10; fill the weak point card (may need a second period).","Share one answer with a neighbor."],
["3","Show a labeled and an unlabeled sketch. Which could you build?","Design; collect supplies list; assign roles (builder, historian, tester). Safety talk.","Teacher sign-off."],
["4","Check the checkpoint rubric.","Build a first prototype or finish the wireframe. Score as you circulate.","Name one thing to change after break."],
["5","Reread your weak point card.","Return checkpoints; build or revise.","Record one change and why."],
["6","Review fair testing: change one thing.","Run trials or peer tests; log results.","Which result surprised you?"],
["7","Model one strong claim.","Exhibit card and school safeguard.","Partner checks sources."],
["8","Set up and set safety lanes.","Gallery walk with peer nominations.","Reflect: what pattern showed up across falls?"]],[.5,1.6,3.3,1.6])
d.add_paragraph("Absent on build days or no build possible: use the wireframe path. It can earn full points.")
d.add_heading("Supplies",1)
table(d,[["Item","Per team","Class (about 10 teams)","Used by"]]+[list(x) for x in c.SUPPLIES],[2.7,1.2,1.4,1.7],size=9)
d.add_paragraph("A basic craft-stick catapult needs about 7 craft sticks, 5 to 6 rubber bands, a plastic spoon and a soft object [31].")
d.add_heading("Materials for every build",1)
table(d,[["Fall","Activity","Materials"]]+[[f'{f["n"]}. {f["name"]}',a["title"]+(" (optional)" if j else ""),", ".join(a["mats"])] for f in F for j,a in enumerate([f["build"]]+f["extra"])],[1.4,1.6,4.0],size=8)
d.add_heading("Safety",1)
for t,i in c.SAFETY: cited(d,t,i,"List Bullet")
d.add_paragraph("Follow your school's and district's safety rules first. Use rings or boxes as targets. Because these falls involved real suffering, students model machines and explain causes; they do not act out attacks or use people or sacred places as targets.")
d.add_heading("Differentiation and support",1)
table(d,[["Support","Core","Extension"],["Pre-cut kit; word card; read aloud; wireframe path; answer two of three questions first; partner roles.","Full page, one tested change, exhibit card.","Add a counterargument; compare two falls; graph a second variable; check a claim against a second source."]],[2.4,2.0,2.6])
d.add_paragraph("Multilingual learners: preview the words to know with pictures, allow home-language planning, and accept labeled diagrams as part of reasoning. Follow each student's IEP or 504 plan.")
d.add_heading("Checkpoint rubric (Day 4, 30 points)",1)
table(d,[["Criterion","Points","Full","Partial","Missing"]]+[list(x) for x in c.CHECKPOINT],[1.6,.6,2.0,1.6,1.2],size=9)
d.add_heading("Final rubric (Day 8, 40 points)",1)
table(d,[["Criterion","Points","Full credit"]]+[list(x) for x in c.FINAL],[2.0,.7,4.3])
d.add_heading("Question look-fors",1)
LOOK={1:["Machines slowed or damaged the attack; they did not stop Rome.","Any date with a reason tied to loss of freedom.","Mountains separate and protect."],2:["Tyre was offshore.","Either, supported.","Names a real channel and weak point."],3:["Supplies and help could not arrive by sea.","Who wrote it, when, and whether other accounts agree.","Reasoned view; keep discussion respectful."],4:["Any order with a reason.","More pullers, more force, longer throw.","Confusion, conflict, or slow decisions."],5:["Cause paired with evidence that could test it.","Either view with the eastern half addressed.","A real rule and its reason."],6:["Water protected other sides.","Walls that held before could be broken.","A realistic protection."],7:["Libraries reopened; later events also mattered.","Water and transport; flood or route for attack.","A real record with a reason."],8:["Engineers from Southwest Asia built it.","Also long siege and other pressures.","Heavier weight usually throws harder, up to the limits of the build."],9:["Any ranking with evidence.","Admitting failure is unlikely to be boasting; compare other accounts.","Lake farming; island can be cut off."],10:["Divided leadership and weaker forces.","Resentment of rule by force.","A real belonging practice."]}
table(d,[["Fall","Q5","Q6","Q7"]]+[[x["name"]]+LOOK[x["n"]] for x in F],[1.6,1.8,1.8,1.8],size=9)
d.add_heading("Question sheets and videos",1)
p=d.add_paragraph("Before class: open the folder "); link(p,reading.FOLDER,"Siege Science Sheets - USE THESE"); p.add_run(", choose Share, and give students view access (your school domain, or anyone with the link). The folder holds all 50 sheets, so one setting covers them. Without it, the copy links will not work for students. Test one link from a student account.")
d.add_paragraph("The page and the sheets use the same step numbers (1 Start to 7 Exhibit) and part codes (3A to 7F). All student writing happens in Google Docs. The web page has no typing boxes. It records that a student tapped a copy button and checked a box, but it cannot see inside a Doc, so collect the copies in Google Classroom.")
d.add_paragraph("Each student makes two copies for the chosen fall: the Question Sheet (steps 3 and 4) and the Activity Sheet (steps 5, 6 and 7). Each optional Want more activity adds one Want More Sheet. Students turn in the Question Sheet and Activity Sheet at step 7. Show the class the step table on the Start page before they begin. The folder to share is named Siege Science Sheets - USE THESE; do not share the folder marked OLD. The paper packet still works as a no-computer option.")
table(d,[["Fall","Question sheet","Video 1 (Read)","Video 2 (Think)"]]+[[f["name"],"","",""] for f in F],[1.6,1.1,2.15,2.15],size=9)
t=d.tables[-1]
for r,f in enumerate(F,1):
    for col,(u,label) in enumerate([(f["doc"],"Make a copy"),("https://www.youtube.com/watch?v="+f["rv"]["id"],f["rv"]["title"]),("https://www.youtube.com/watch?v="+f["tv"]["id"],f["tv"]["title"])],1):
        cell=t.cell(r,col); cell.text=""; link(cell.paragraphs[0],u,label)
d.add_heading("Activity Sheets and Want More Sheets",1)
d.add_paragraph("Each title opens a copy of that sheet.")
table(d,[["Fall","Main build","Want more 1","Want more 2","Want more 3"]]+[[f["name"],"","","",""] for f in F],[1.1,1.35,1.35,1.35,1.35],size=8)
t=d.tables[-1]
for r,f in enumerate(F,1):
    for col,a in enumerate([f["build"]]+f["extra"],1):
        cell=t.cell(r,col); cell.text=""; link(cell.paragraphs[0],a["doc"],a["title"])
d.add_heading("Practice simulators",1)
d.add_paragraph("Every build and test page has a simulator: 40 in all. Each uses made-up practice numbers, not historical or lab data, and none was compared with a physical build. Students can use one to predict or rehearse, then record real test results. If a team cannot build or test, have them write the word simulator beside those numbers in part 6B. Simulator settings reset when a student leaves the page.")
d.add_heading("Look-fors for questions 1, 2, 9 and 10",2)
table(d,[["Fall","Q1","Q2","Q9","Q10"]]+[[x["name"]]+reading.KEYS[x["n"]] for x in F],[1.2,1.45,1.45,1.45,1.45],size=8)
d.add_paragraph("Questions 3, 4 and 8 ask what the student sees on the map or in the video, so accept accurate details. Look-fors for questions 5 to 7 are in the table above under Question look-fors.")
d.add_paragraph("Plan for about two class periods for Read and Think now that both are longer, or assign one video as homework. This is an estimate that has not been tried with a class.")
d.add_heading("World Culture Night selection",1)
bullets(d,["Nominate by rubric score and peer vote. Aim for at least one project per color, up to 10.",
 "Each display: color sign, the fall on a map, the model or wireframe, the exhibit card, and sources.",
 "Present the people as more than their defeat: add one thing they made or passed on, with a source. These histories connect to communities living today."])
d.add_heading("STEAM night station: Siege Science, the physics of weapons",1)
d.add_paragraph("Question on the sign: How did machines, and much more than machines, change history? About 5 minutes per visitor. Use teacher-built demonstrators, or student prototypes if they are ready by that date.")
table(d,[["Stop","Visitor does","Say","Sign color"],["1. Lever","Move the pivot under a ruler and lift a small load.","A lever trades force and distance; it adds no energy [29].","Green"],["2. Two power sources","Compare a pulled arm with a dropped-weight arm.","People powered traction trebuchets; a falling weight powered the later kind [14,21].","Orange"],["3. Launch lane","Predict, then launch a pom-pom at three angles.","Ideal range on level ground peaks at 45 degrees; real launchers differ [30].","Red"],["4. History map","Place a flag: where did this machine appear?","Syracuse, Han China, Xiangyang, Baghdad [4,12,18,21].","Blue"],["5. Design wall","Sketch a better defense.","In 1453 cannons broke famous walls [17].","Purple"]],[1.3,2.0,2.8,.9],size=9)
d.add_paragraph("Station supplies: 1 ruler and pencil, a small load, 2 demonstrator launchers, a bag of pom-poms, safety glasses for visitors, a ring target, masking tape, a printed world map, sticky flags, paper and markers, 5 color signs.")
d.add_paragraph("Visitor card: My prediction for the best angle: ____. What happened: ____. One reason a great power might fall besides weapons: ____.")
d.add_paragraph("Station rules: adult at the launch lane at all times; one launcher loaded at a time; eye protection on [33].")
d.add_heading("Sources",1)
used=sorted({n for f in F for n in f["srcs"]}|{1,10,12,14,16,17,18,21,29,30,31,32,33,34,35,36,37,38,39})
sources(d,used)
d.save("Siege Science Teacher Guide.docx")
