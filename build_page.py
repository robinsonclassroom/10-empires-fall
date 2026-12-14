import builds
import json, content as c, sheets as s, reading as r
SUP={1:["Craft sticks","Rubber bands","Plastic spoon or bottle cap","Pom-poms","Measuring tape","Safety glasses"],
2:["Chart paper and markers","Index cards","Stopwatch","Masking tape for the road"],
3:["Craft sticks","Rubber bands","Plastic spoon","Pom-poms","Measuring tape","Safety glasses","Graph paper"],
4:["Craft sticks or dowels","Pencil for the pivot","String","Fabric scrap or cup","Rubber bands","Pom-poms","Safety glasses"],
5:["Cardstock","Colored paper squares","Glue stick","Markers"],
6:["Cardboard","Blocks","Colored paper tiles","Glue stick","Ruler","Pom-poms and safety glasses for the launcher test"],
7:["Index cards","Zip bags","Stopwatch","Chart paper"],
8:["Craft sticks","Dowel or pencil axle","Washers or coins","String","Fabric scrap","Pom-poms","Measuring tape","Safety glasses"],
9:["Clear tub","Soil and sand","Small sticks","Water","Paper towels","Ruler"],
10:["String","Yarn in 4 colors","Scissors","Data table"]}
E_extra={1:[2,3],2:[],3:[],4:[],5:[],6:[],7:[],8:[],9:[],10:[]}
def falls():
    out=[]
    for x in c.C:
        n=x["n"]; d=dict(x); sh=dict(s.P[n]); d["sheet"]=sh; d["ab"]=s.E_AB[n]; d["supplies"]=SUP[n]
        ids=set(sh["where_src"])
        for t in x["story"]: ids|=set(t[1])
        for t in s.E_AB[n]: ids|=set(t[1])
        if sh["legacy"]: ids|=set(sh["legacy"][1])
        d["map"]=open(f"maps/{n}.svg").read(); ids|={40,41}|({42} if n==8 else set()); d["srcs"]=sorted(ids)
        d["more"],d["rv"],d["tv"]=r.R[n][:3]; d["doc"]=r.copy_url(n)
        for t in d["more"]: ids|=set(t[1])
        d["build"]=dict(builds.MAIN[n],doc=r.BDOCS[f"m{n}"]); d["extra"]=[dict(x,doc=r.BDOCS[f"x{n}_{i}"]) for i,x in enumerate(builds.EXTRA[n])]
        for a in [d["build"]]+d["extra"]: ids|=set(a["src"])
        d["srcs"]=sorted(ids); out.append(d)
    return out
c.SOURCES[8]=("Unit 3 Meet the Societies readings (your project; original sources are listed there)","")
DATA={"falls":falls(),"themes":c.THEMES,"weak":c.CRACKS,"sources":c.SOURCES,"safety":c.SAFETY,"lead":s.LEAD_READ,"physics":s.PHYSICS_READ}
if __name__=="__main__":
    html=open("page_tpl.html").read().replace("__SIMS__",open("sims.js").read()).replace("__DATA__",json.dumps(DATA).replace("</","<\\/"))
    open("index.html","w").write(html)
