/* One practice simulator per activity. All numbers are made up for practice. */
const SIMS=(()=>{
const M="#800016",G="#DECFB2",INK="#1d1a17",BLUE="#cfe3f3",GRN="#2E7D32";
const rnd=(a,b)=>a+Math.random()*(b-a), ri=(a,b)=>Math.floor(rnd(a,b+1));
function el(h,p){const d=document.createElement("div");d.innerHTML=h;p&&p.appendChild(d);return d}
function cv(p,h=300,label="Simulator picture"){const c=document.createElement("canvas");c.width=700;c.height=h;c.setAttribute("role","img");c.setAttribute("aria-label",label);p.appendChild(c);return c.getContext("2d")}
function T(g,s,x,y,o={}){g.fillStyle=o.c||INK;g.font=(o.b?"bold ":"")+(o.s||18)+"px sans-serif";g.textAlign=o.a||"left";g.fillText(s,x,y)}
function R(g,x,y,w,h,f,s){if(f){g.fillStyle=f;g.fillRect(x,y,w,h)}if(s){g.strokeStyle=s;g.lineWidth=2;g.strokeRect(x,y,w,h)}}
function L(g,x1,y1,x2,y2,c=INK,w=3){g.strokeStyle=c;g.lineWidth=w;g.beginPath();g.moveTo(x1,y1);g.lineTo(x2,y2);g.stroke()}
function C(g,x,y,r,f=M){g.fillStyle=f;g.beginPath();g.arc(x,y,r,0,7);g.fill()}
function pick(p,label,opts,cur,on){const w=el(`<p><b>${label}</b></p><div class="opts" role="group" aria-label="${label}"></div>`,p),box=w.querySelector(".opts");
 opts.forEach((o,i)=>{const b=document.createElement("button");b.type="button";b.textContent=o;b.className=i===cur?"on":"";b.setAttribute("aria-pressed",i===cur);
  b.onclick=()=>{box.querySelectorAll("button").forEach((x,j)=>{x.className=j===i?"on":"";x.setAttribute("aria-pressed",j===i)});on(i)};box.appendChild(b)})}
function go(p,text,fn){const b=document.createElement("button");b.type="button";b.className="pri";b.textContent=text;b.onclick=fn;const w=el("",p);w.className="gorow";w.appendChild(b);return b}
function slide(p,label,min,max,val,step,unit,on){const w=el(`<label>${label}: <span></span></label><input type="range" min="${min}" max="${max}" step="${step}" value="${val}" aria-label="${label}" style="width:100%">`,p),s=w.querySelector("span"),i=w.querySelector("input");
 const f=()=>{s.textContent=i.value+" "+unit;on&&on(+i.value)};i.oninput=f;s.textContent=val+" "+unit;return i}
const out=p=>{const d=el("",p);d.className="simout";d.setAttribute("aria-live","polite");return d};
const table=(head,rows)=>`<div class="scroll"><table><tr>${head.map(h=>`<th>${h}</th>`).join("")}</tr>${rows.map(r=>`<tr>${r.map(x=>`<td>${x}</td>`).join("")}</tr>`).join("")}</table></div>`;
function anim(ms,step,end){const t0=performance.now();const run=t=>{const k=Math.min(1,(t-t0)/ms);step(k);if(k<1)requestAnimationFrame(run);else end&&end()};requestAnimationFrame(run)}

/* launchers: settings = [name, speed, jitter, hit chance] */
function thrower(p,o,ping){let s=0;const log=o.set.map(()=>[]);const g=cv(p,260,"Launcher and the path of the pom-pom"),sc=o.sc||300;
 function scene(x,y,hit){R(g,0,0,700,260,"#fff");R(g,0,230,700,30,G);for(let m=0;m<=2;m+=.5){const X=60+m*sc;L(g,X,228,X,238);T(g,m+" m",X-14,254,{s:14})}
  L(g,25,230,60,205,M,8);L(g,42,230,42,218,INK,8);C(g,62,203,6,INK);
  if(o.kind==="target"){const X=60+o.at*sc;R(g,X-22,196,44,34,null,M);T(g,o.word||"target",X-22,190,{s:14})}
  if(o.kind==="blocks"){const X=60+o.at*sc;for(let i=0;i<12;i++){const c=i%3,r=Math.floor(i/3),moved=i>=12-(hit||0);R(g,X+c*18+(moved?30+c*8:0),212-r*18+(moved?r*18:0),16,16,G,M)}}
  if(o.kind==="card"){const X=60+o.at*sc;if(hit)R(g,X,224,44,6,M);else R(g,X,190,8,40,M);if(o.set[s][4])R(g,X-18,180,40,50,null,GRN)}
  if(x!=null)C(g,x,y,8)}
 pick(p,o.label,o.set.map(x=>x[0]),0,i=>{s=i;scene()});const res=out(p);
 const b=go(p,"Launch",()=>{b.disabled=true;const [name,v0,j,hp]=o.set[s],v=v0*(1+rnd(-j,j)),d=v*v/9.81,H=d/4;
  anim(800,k=>scene(60+d*k*sc,205+25*k-4*H*k*(1-k)*sc*.8),()=>{let val=+d.toFixed(2),hit=0;
   if(o.kind==="target")val=Math.abs(d-o.at)<.12?1:0;
   if(o.kind==="blocks"){hit=Math.random()<hp?ri(2,o.set[s][4]):0;val=hit}
   if(o.kind==="card"){hit=Math.random()<hp?1:0;val=hit}
   log[s].push(val);if(log[s].length>5)log[s].shift();if(o.kind==="blocks"||o.kind==="card")scene(null,null,hit);show();b.disabled=false;ping()})});
 b.parentNode.after(res);
 function show(){const what=o.kind==="target"?"Hit (1) or miss (0)":o.kind==="blocks"?"Blocks moved":o.kind==="card"?"Knocked down (1 yes, 0 no)":"Distance (m)";
  res.innerHTML=`<p><b>Practice results: ${what}</b></p>`+table(["Setting","Last tries","Average","Biggest minus smallest"],o.set.map((x,i)=>{const a=log[i];return [x[0],a.join(", ")||"not tried",a.length?(a.reduce((u,v)=>u+v,0)/a.length).toFixed(2):"",a.length?(Math.max(...a)-Math.min(...a)).toFixed(2):""]}))}
 scene();show()}

function relay(p,o,ping){let closed=0,backup=0;const g=cv(p,240,"Road with five relay stations");const X=i=>60+i*97;
 function scene(pos,y){R(g,0,0,700,240,"#fff");L(g,60,110,645,110,G,14);if(backup&&closed){g.setLineDash([8,8]);L(g,X(closed-1),110,X(closed),190,M);L(g,X(closed),190,X(closed+1),110,M);g.setLineDash([])}
  T(g,"Start",30,75,{b:1});T(g,"Finish",610,75,{b:1});for(let i=1;i<=5;i++){C(g,X(i),110,18,closed===i?"#999":M);T(g,closed===i?"X":i,X(i),116,{a:"center",c:"#fff",b:1})}if(pos!=null)C(g,pos,y,9,GRN)}
 pick(p,"Close a station",["None","1","2","3","4","5"],0,i=>{closed=i;scene()});pick(p,"Backup route",["Off","On"],0,i=>{backup=i;scene()});const res=out(p);
 const b=go(p,"Send the message",()=>{b.disabled=true;const ok=!closed||backup,end=ok?645:X(closed-1),secs=Math.round(rnd(20,24)+(closed&&backup?rnd(8,12):0));
  anim(1800,k=>{const x=60+(end-60)*k;let y=110;if(closed&&backup){const a=X(closed-1),m=X(closed),z=X(closed+1);if(x>a&&x<z)y=110+80*(1-Math.abs(x-m)/(m-a))}scene(x,y)},()=>{res.innerHTML=ok?`<p><b>Delivered in ${secs} practice seconds.</b></p>`:`<p><b>The message stopped before station ${closed}.</b> Try turning on the backup route.</p>`;b.disabled=false;ping()})});scene()}

function walls(p,o,ping){const on=[1,1,1,1],names=["Ditch","Outer wall","Inner wall","Tower"],xs=[200,310,450,520],cost=[3,5,8,4];const g=cv(p,240,"Side view of layered walls");
 function scene(x){R(g,0,0,700,240,"#fff");R(g,0,190,700,50,G);if(on[0])R(g,180,190,60,26,BLUE,INK);if(on[1])R(g,295,135,26,55,"#b9a98c",INK);if(on[2])R(g,430,85,40,105,"#a8977a",INK);if(on[3])R(g,505,45,45,145,"#9b8a6e",INK);
  names.forEach((n,i)=>on[i]&&T(g,n,xs[i]+5,30+(i%2)*0,{a:"center",s:14}));R(g,600,150,60,40,M);T(g,"city",612,176,{c:"#fff"});if(x!=null)C(g,x,x>180&&x<240&&on[0]?205:180,9,INK)}
 names.forEach((n,i)=>pick(p,n,["Built","Not built"],0,v=>{on[i]=v?0:1;scene()}));const res=out(p);
 go(p,"Test the layers",()=>{const t=2+cost.reduce((a,c,i)=>a+(on[i]?c:0),0);anim(600+t*100,k=>scene(20+580*k),()=>{res.innerHTML=`<p><b>Practice time to cross: ${t} minutes.</b> Layers built: ${on.filter(Boolean).length}.</p>`;ping()})});scene()}

function archive(p,o,ping){let lost=-1,copies=0;const res=el("",p),g=cv(res,230,"Three bags of knowledge cards"),msg=out(p);
 const where=i=>[Math.floor(i/4)];
 function scene(found){R(g,0,0,700,230,"#fff");for(let b=0;b<3;b++){const x=20+b*230;R(g,x,30,200,180,lost===b?"#ddd":G,M);T(g,"Bag "+"ABC"[b]+(lost===b?" (lost)":""),x+10,24,{b:1});
  for(let i=0;i<4;i++){const n=b*4+i;if(lost!==b){R(g,x+12+(i%2)*92,45+Math.floor(i/2)*58,82,48,found===n?"#fff3a0":"#fff",INK);T(g,"ABC"[b]+(i+1),x+53+(i%2)*92,75+Math.floor(i/2)*58,{a:"center",b:1})}}
  if(copies&&lost!==b)T(g,"+ copies of bag "+"ABC"[(b+1)%3],x+100,195,{a:"center",s:14})}}
 pick(p,"Keep a second copy in another bag",["No","Yes"],0,i=>{copies=i;scene()});pick(p,"Disaster",["All bags safe","Lose bag A","Lose bag B","Lose bag C"],0,i=>{lost=i-1;scene();ping()});
 go(p,"Ask a classmate to find an item",()=>{const b=ri(0,2),i=ri(0,3),code="ABC"[b]+(i+1),gone=lost===b&&!copies,t=ri(4,9)+(lost===b&&copies?ri(4,8):0);scene(b*4+i);msg.innerHTML=gone?`<p><b>Item ${code} is gone.</b> Its bag was lost and there was no copy.</p>`:`<p><b>Item ${code} found in ${t} practice seconds.</b></p>`;ping()});scene()}

function soil(p,o,ping){const g=cv(p,260,"Two soil plots standing in water");let h=0;
 function scene(){R(g,0,0,700,260,"#fff");[[80,"Soil A",1],[420,"Soil B",.55]].forEach(([x,n,f])=>{R(g,x-40,190,280,50,BLUE);R(g,x,80,200,160,"#e8d9bd",INK);const wet=Math.min(150,f*(1-Math.exp(-h/10))*150);R(g,x+1,239-wet,198,wet,"#8a6a45");T(g,n+": "+(wet/15).toFixed(1)+" cm wet",x+100,65,{a:"center",b:1})})}
 slide(p,"Hours since adding water",0,48,0,1,"hours",v=>{h=v;scene();ping()});scene()}

function quipu(p,o,ping){const v=[23,7,40],col=["#B3261E","#1565C0","#2E7D32"],nm=["Cord 1","Cord 2","Cord 3"];let hide=0;const g=cv(p,320,"Quipu with three knotted cords"),msg=out(p);
 function scene(){R(g,0,0,700,320,"#fff");L(g,60,40,640,40,"#7a5c2e",10);v.forEach((n,i)=>{const x=180+i*170;L(g,x,40,x,300,col[i],5);const t=Math.floor(n/10),u=n%10;for(let k=0;k<t;k++)C(g,x,75+k*13,8,col[i]);for(let k=0;k<u;k++)C(g,x,200+k*11,8,col[i]);T(g,hide?"?":String(n),x+22,45+20,{b:1,s:22});T(g,nm[i],x,315,{a:"center",s:14})});T(g,"tens",40,100);T(g,"ones",40,230)}
 v.forEach((_,i)=>slide(p,nm[i]+" count",0,99,v[i],1,"",n=>{v[i]=n;scene();ping()}));pick(p,"Numbers",["Show","Hide and decode"],0,i=>{hide=i;scene()});scene()}

function harbor(p,o,ping){let bar=0,day=0;const g=cv(p,280,"Harbor with supply ships"),msg=out(p);
 function scene(k=0){R(g,0,0,700,280,BLUE);R(g,0,0,230,280,G);R(g,70,100,110,80,M);T(g,"city",105,146,{c:"#fff",b:1});if(bar)R(g,300,40,18,220,"#777",INK);
  for(let i=0;i<3;i++){const x=bar?Math.max(330,620-k*400):620-k*400;R(g,x,70+i*70,50,22,"#7a5c2e");L(g,x+25,70+i*70,x+25,45+i*70)}
  const s=Math.max(0,100-(bar?day*4:day*.5));R(g,20,240,200,20,"#fff",INK);R(g,20,240,2*s,20,GRN);T(g,"Food and supplies "+Math.round(s)+"%",20,232,{b:1,s:14})}
 pick(p,"Stone barrier across the harbor",["Off","On"],0,i=>{bar=i;scene();ping()});slide(p,"Days",0,30,0,1,"days",v=>{day=v;scene()});go(p,"Send supply ships",()=>anim(1200,k=>scene(k),()=>{msg.innerHTML=bar?"<p><b>Ships stopped at the barrier.</b></p>":"<p><b>Ships reached the city.</b></p>";ping()}));scene()}

function copies(p,o,ping){let c=1,cut=0;const g=cv(p,220,"Cards with copies of four items"),msg=out(p);
 function scene(){R(g,0,0,700,220,"#fff");const cards=[];for(let k=0;k<c;k++)"ABCD".split("").forEach(x=>cards.push(x));const left=new Set();cards.forEach((x,i)=>{const X=30+(i%6)*110,Y=20+Math.floor(i/6)*95,gone=cut&&(i+1)%3===0;if(!gone)left.add(x);R(g,X,Y,90,75,gone?"#ddd":G,M);T(g,gone?"X":x,X+45,Y+48,{a:"center",b:1,s:30})});
  msg.innerHTML=`<p><b>Total cards: ${cards.length}. Items lost: ${4-left.size}.</b></p>`}
 pick(p,"Copies of each item",["1","2","3"],0,i=>{c=i+1;cut=0;scene()});go(p,"Remove every third card",()=>{cut=1;scene();ping()});scene()}

function load(p,o,ping){let s=0,n=0,cap=0;const g=cv(p,260,"Coins loaded until the structure gives way"),msg=out(p),log=o.set.map(()=>"not tried");
 const reset=()=>{n=0;cap=Math.round(o.set[s][1]*rnd(.9,1.1));scene()};
 function scene(){const broke=n>=cap;R(g,0,0,700,260,"#fff");R(g,90,150,90,90,M);R(g,520,150,90,90,M);const sag=broke?80:Math.min(45,n/cap*45),mid=150+sag;
  g.strokeStyle="#7a5c2e";g.lineWidth=s>0?9:5;g.beginPath();g.moveTo(180,150);
  if(o.arch&&s>0&&!broke){g.quadraticCurveTo(350,40+sag*2,520,150);g.stroke();L(g,180,90+sag/2,520,90+sag/2,"#555",6)}else{g.quadraticCurveTo(350,150+sag*2,520,150);g.stroke()}
  if(!o.arch&&s===2){L(g,180,95,520,95,"#7a5c2e",4);for(let x=220;x<500;x+=50)L(g,x,95,x,150+sag*.9,"#7a5c2e",2)}
  const y=o.arch&&s>0&&!broke?80+sag/2:mid-5;for(let i=0;i<Math.min(n,40);i++)C(g,310+(i%8)*11,y-Math.floor(i/8)*11,6,"#b8860b");T(g,"Coins: "+n+(broke?"  It gave way!":""),350,30,{a:"center",b:1,s:22})}
 pick(p,o.label,o.set.map(x=>x[0]),0,i=>{s=i;reset()});const add=k=>{if(n>=cap)return;n=Math.min(cap,n+k);if(n>=cap){log[s]=cap-1;show()}scene();ping()};
 go(p,"Add 1 coin",()=>add(1));go(p,"Add 5 coins",()=>add(5));go(p,"Start this design again",reset);const show=()=>msg.innerHTML=table(["Design","Coins held"],o.set.map((x,i)=>[x[0],log[i]]));reset();show()}

function swing(p,o,ping){let t=0;const g=cv(p,300,"Trebuchet arm at four moments"),msg=out(p);
 function scene(){R(g,0,0,700,300,"#fff");R(g,0,270,700,30,G);const px=200,py=170,a=t<=2?(.75-Math.min(t,2)*.75):-.75,an=a;
  const lx=px-Math.cos(an)*-130,ly=py-Math.sin(an)*-130;const long=[px-Math.cos(an)*130,py+Math.sin(an)*130],short=[px+Math.cos(an)*55,py-Math.sin(an)*55];
  L(g,px-45,270,px,py,INK,6);L(g,px+45,270,px,py,INK,6);L(g,long[0],long[1],short[0],short[1],M,9);C(g,px,py,7,INK);R(g,short[0]-18,short[1]+8,36,32,"#666");
  let bx=long[0],by=long[1];if(t>1.4){const u=(t-1.4)/1.6,sx=px-Math.cos(0)*-20,sy=70;bx=px-60+u*520;by=80+ (u*u)*180-u*30}C(g,bx,by,9,GRN);T(g,"pivot",px-18,py+28,{s:14});T(g,"load",bx+10,by-8,{s:14})}
 const names=["Ready","Swing","Release","Landing"],energy=["Weight raised: most energy is stored.","Weight falling: stored energy becomes motion.","Pom-pom flying: it carries motion energy.","Pom-pom lands: energy leaves as sound and heat."];
 const sl=slide(p,"Slow motion: move through time",0,3,0,.05,"",v=>{t=v;upd()});
 function upd(){scene();const i=Math.min(3,Math.round(t));let h=`<p><b>Moment: ${names[i]}</b></p>`;if(o.energy){const stored=t<=1.4?100-t/1.4*80:20,move=t<.05?0:t<2.95?100-stored:5;h=`<p><b>${energy[i]}</b></p><p>Stored energy <meter min="0" max="100" value="${t>=2.95?0:stored}"></meter> Motion energy <meter min="0" max="100" value="${move}"></meter></p>`}msg.innerHTML=h}
 go(p,"Play slowly",()=>anim(4000,k=>{t=k*3;sl.value=t;upd()},ping));upd()}

function ratio(p,o,ping){let s=10;const g=cv(p,260,"Lever with a movable pivot"),msg=out(p);
 function scene(){R(g,0,0,700,260,"#fff");const total=30,x0=80,w=540,px=x0+w*s/total,tilt=.18,end=(x)=>[x,150+(x-px)*tilt*-1];const a=end(x0),b=end(x0+w);L(g,a[0],a[1],b[0],b[1],M,10);g.fillStyle=INK;g.beginPath();g.moveTo(px,156);g.lineTo(px-25,230);g.lineTo(px+25,230);g.fill();T(g,"pull end",a[0]-40,a[1]+35);T(g,"cup end",b[0]-30,b[1]-15);
  msg.innerHTML=table(["Short side (cm)","Long side (cm)","Ratio (long divided by short)","Cup moves for each 1 cm of pull"],[[s,total-s,((total-s)/s).toFixed(2),((total-s)/s).toFixed(2)+" cm"]])}
 slide(p,"Pivot: distance from the pull end",4,15,10,1,"cm",v=>{s=v;scene();ping()});scene()}

function sheetSim(p,o,ping){let data;const msg=out(p),g=cv(p,250,"Bar graph of the averages");let show=0;
 function make(){data=o.rows.map((r,i)=>Array.from({length:o.n},()=>+(rnd(.8,1.1)+i*.35).toFixed(2)));draw()}
 function draw(){const mean=data.map(a=>a.reduce((x,y)=>x+y,0)/a.length);msg.innerHTML=table(["",...Array.from({length:o.n},(_,i)=>"Try "+(i+1)),"Mean","Range"],o.rows.map((r,i)=>[r,...data[i],show?mean[i].toFixed(2):"?",show?(Math.max(...data[i])-Math.min(...data[i])).toFixed(2):"?"]))+(show&&o.formula?`<p><code>=AVERAGE(B2:F2)</code> gives ${mean[0].toFixed(2)}. <code>=MAX(B2:F2)-MIN(B2:F2)</code> gives the range.</p>`:"");
  R(g,0,0,700,250,"#fff");L(g,60,210,660,210);L(g,60,20,60,210);o.rows.forEach((r,i)=>{const x=110+i*190;if(show){R(g,x,210-mean[i]*100,90,mean[i]*100,M);T(g,mean[i].toFixed(2)+" m",x+45,200-mean[i]*100,{a:"center",b:1})}T(g,r,x+45,235,{a:"center"})})}
 go(p,"Get new practice tries",()=>{show=0;make();ping()});go(p,"Check my math and draw the graph",()=>{show=1;draw();ping()});make()}

function predictLine(p,o,ping){let guess=2,tested=0;const g=cv(p,280,"Line graph of weight and distance"),msg=out(p),pts=[[10,.7],[20,1.2],[30,1.6]];let real=0;const X=c=>60+c*11,Y=d=>240-d*80;
 function scene(){R(g,0,0,700,280,"#fff");L(g,60,240,660,240);L(g,60,20,60,240);T(g,"coins",610,270);T(g,"m",35,35);for(let c=10;c<=50;c+=10)T(g,c,X(c),260,{a:"center",s:14});for(let d=1;d<=2;d++)T(g,d,45,Y(d)+5,{s:14});
  pts.forEach((q,i)=>{if(i)L(g,X(pts[i-1][0]),Y(pts[i-1][1]),X(q[0]),Y(q[1]),M);C(g,X(q[0]),Y(q[1]),7)});C(g,X(40),Y(guess),8,"#1565C0");T(g,"my guess",X(40)+12,Y(guess),{s:14});if(tested){C(g,X(40),Y(real),8,GRN);T(g,"test",X(40)+12,Y(real)+18,{s:14})}}
 slide(p,"Guess the distance for 40 coins",0,2.6,2,.05,"m",v=>{guess=v;tested=0;scene()});go(p,"Test 40 coins",()=>{real=+rnd(1.8,1.95).toFixed(2);tested=1;scene();msg.innerHTML=`<p><b>Test: ${real} m. Your guess was off by ${Math.abs(real-guess).toFixed(2)} m.</b></p>`;ping()});scene()}

function travel(p,o,ping){let d=1500;const g=cv(p,180,"A walker and relay riders on the same road"),msg=out(p);
 function scene(k){const walk=d/20,relay=9*d/1500;R(g,0,0,700,180,"#fff");L(g,40,60,660,60,G,12);L(g,40,130,660,130,G,12);T(g,"Walking",40,35,{b:1});T(g,"Relay",40,105,{b:1});const day=k*walk;C(g,40+620*Math.min(1,day/walk),60,11,"#1565C0");C(g,40+620*Math.min(1,day/relay),130,11);T(g,"Day "+Math.round(day),660,25,{a:"right"})}
 slide(p,"Distance",300,1500,1500,100,"miles",v=>{d=v;scene(0)});go(p,"Race them",()=>anim(3000,scene,()=>{msg.innerHTML=`<p><b>Walking: ${(d/20).toFixed(0)} days. Relay: about ${(9*d/1500).toFixed(1)} days.</b></p>`;ping()}));scene(0)}

function scaleLine(p,o,ping){let s=500;const g=cv(p,200,"Wall line drawn to scale"),msg=out(p);
 function scene(){const cm=6500/s;R(g,0,0,700,200,"#fff");const w=cm*9;L(g,40,90,40+w,90,M,10);for(let i=0;i<=cm;i++)L(g,40+i*9,115,40+i*9,i%5?122:130);L(g,40,115,40+w,115);T(g,"ruler in cm",40,155);msg.innerHTML=`<p><b>Scale 1 cm = ${s} m. 6,500 m becomes ${cm.toFixed(1)} cm on paper.</b></p>`}
 slide(p,"Choose the scale: 1 cm equals",100,1000,500,100,"m",v=>{s=v;scene();ping()});scene()}

function thenNow(p,o,ping){let a=0,b=0;const pro=["Tall stone wall","Locked door","Password"],th=["Ladder","Giant cannon","Someone guesses the word","A borrowed key"];
 const res=[["Harder to get over a tall wall.","Cannons could break famous walls in 1453.","A guessed word does not move a wall.","A key does not open a solid wall."],["A ladder does not open the door itself.","A door is not built to stop this.","The door has no word to guess.","A borrowed key opens it."],["A ladder does not change a password.","Force does not type the word.","A guessed password lets someone in.","A key does not type a password."]];
 const msg=out(p);const show=()=>{msg.innerHTML=`<p class="verdict"><b>${pro[a]} against ${th[b].toLowerCase()}:</b> ${res[a][b]}</p>`};pick(p,"Protection",pro,0,i=>{a=i;show();ping()});pick(p,"New challenge",th,0,i=>{b=i;show();ping()});p.appendChild(msg);show()}

function timeline(p,o,ping){let s=20;const ev=[[-451,"Twelve Tables"],[-27,"emperors begin"],[476,"476 CE"],[1453,"1453 CE"]],g=cv(p,220,"Timeline drawn to scale"),msg=out(p);
 const yrs=(a,b)=>b-a-(a<0&&b>0?1:0);
 function scene(){R(g,0,0,700,220,"#fff");L(g,40,110,660,110,INK,4);ev.forEach(([y,n],i)=>{const x=40+620*yrs(-451,y)/yrs(-451,1453);L(g,x,90,x,130,M,4);T(g,n,x,i%2?160:70,{a:i===0?"left":i===3?"right":"center",s:15})});
  msg.innerHTML=table(["From","To","Years","Length (cm)"],[0,1,2].map(i=>{const n=yrs(ev[i][0],ev[i+1][0]);return [ev[i][1],ev[i+1][1],n,(n/s).toFixed(1)]}))}
 slide(p,"Scale: 1 cm equals",10,50,20,5,"years",v=>{s=v;scene();ping()});scene()}

function area(p,o,ping){let l=30,w=20,f=100,room=80;const g=cv(p,240,"Model plot and full size plot"),msg=out(p);
 function scene(){R(g,0,0,700,240,"#fff");R(g,40,40,l*3,w*3,G,M);T(g,"model",40,30);R(g,300,30,l*7,w*5,BLUE,M);T(g,"full size (not to the same scale)",300,22,{s:14});const full=l*f/100*w*f/100;
  msg.innerHTML=table(["Plot","Length","Width","Area"],[["Model",l+" cm",w+" cm",(l*w)+" sq cm"],["Full size",(l*f/100)+" m",(w*f/100)+" m",full.toFixed(0)+" sq m"],["Classroom","","",room+" sq m"]])+`<p><b>The full-size plot is ${(full/room).toFixed(1)} times the classroom.</b></p>`}
 slide(p,"Model length",10,50,30,1,"cm",v=>{l=v;scene();ping()});slide(p,"Model width",10,40,20,1,"cm",v=>{w=v;scene()});slide(p,"Times longer at full size",10,100,100,10,"times",v=>{f=v;scene()});slide(p,"Classroom area",40,120,80,5,"sq m",v=>{room=v;scene()});scene()}

function paint(p,o,ping){const cols=o.colors,W=12,H=8;let cur=0,panel=0,hide=0;const grids=o.panels.map(()=>Array(W*H).fill(-1));
 pick(p,"Panel",o.panels,0,i=>{panel=i;draw()});pick(p,o.label,cols.map(c=>c[0]),0,i=>{cur=i});const box=el("",p),msg=out(p);box.className="paint";
 for(let i=0;i<W*H;i++){const b=document.createElement("button");b.type="button";b.setAttribute("aria-label",`row ${Math.floor(i/W)+1} column ${i%W+1}`);b.onclick=()=>{grids[panel][i]=grids[panel][i]===cur?-1:cur;draw();ping()};box.appendChild(b)}
 function draw(){[...box.children].forEach((b,i)=>{const v=grids[panel][i];b.style.background=v<0?"#fff":cols[v][1]});msg.innerHTML=hide?"<p><b>Partner view:</b> the key is hidden. Ask your partner what each color means.</p>":`<p><b>Key:</b> ${cols.map((c,i)=>`${c[0]}: ${grids.flat().filter(v=>v===i).length} squares`).join(". ")}.</p>`}
 go(p,"Show or hide the key",()=>{hide=!hide;draw()});go(p,"Clear this panel",()=>{grids[panel].fill(-1);draw()});draw()}

function emblem(p,o,ping){const colors=[["Maroon",M],["Blue","#1565C0"],["Green",GRN],["Purple","#6A1B9A"],["Orange","#B84A00"]],syms=["Star","Sun","Mountain","Wave","Book"];let c=0,s=0,w=0,peek=0;const g=cv(p,300,"Preview of your design"),msg=out(p);
 function sym(x,y,r,k){g.save();g.translate(x,y);g.strokeStyle=g.fillStyle="#fff";g.lineWidth=5;g.beginPath();
  if(k===0){for(let i=0;i<10;i++){const a=i*Math.PI/5-Math.PI/2,q=i%2?r*.45:r;g[i?"lineTo":"moveTo"](Math.cos(a)*q,Math.sin(a)*q)}g.fill()}
  if(k===1){g.arc(0,0,r*.5,0,7);g.fill();for(let i=0;i<8;i++){const a=i*Math.PI/4;g.beginPath();g.moveTo(Math.cos(a)*r*.65,Math.sin(a)*r*.65);g.lineTo(Math.cos(a)*r,Math.sin(a)*r);g.stroke()}}
  if(k===2){g.moveTo(-r,r*.6);g.lineTo(-r*.3,-r*.6);g.lineTo(0,0);g.lineTo(r*.4,-r*.4);g.lineTo(r,r*.6);g.fill()}
  if(k===3){for(let j=-1;j<=1;j++){g.beginPath();g.moveTo(-r,j*r*.45);for(let i=-r;i<=r;i+=4)g.lineTo(i,j*r*.45+Math.sin(i/9)*7);g.stroke()}}
  if(k===4){g.fillRect(-r,-r*.6,r*.95,r*1.2);g.fillRect(r*.05,-r*.6,r*.95,r*1.2)}g.restore()}
 function scene(){R(g,0,0,700,300,"#fff");const col=colors[c][1];
  if(peek<0){T(g,"Time is up. What did your classmate learn?",350,150,{a:"center",b:1,s:24});return}
  if(o.shape==="seal"){C(g,350,150,135,col);g.strokeStyle=G;g.lineWidth=6;g.setLineDash([14,10]);g.beginPath();g.arc(350,150,118,0,7);g.stroke();g.setLineDash([]);sym(350,135,55,s);T(g,o.words[w],350,235,{a:"center",c:"#fff",b:1,s:22})}
  else if(o.shape==="banner"){L(g,200,20,500,20,"#7a5c2e",10);g.fillStyle=col;g.beginPath();g.moveTo(230,24);g.lineTo(470,24);g.lineTo(470,280);g.lineTo(350,245);g.lineTo(230,280);g.fill();sym(350,120,60,s);T(g,o.words[w],350,220,{a:"center",c:"#fff",b:1,s:22})}
  else if(o.shape==="cover"){R(g,230,10,240,280,col,INK);R(g,245,25,210,250,null,G);sym(350,135,60,s);g.save();g.globalAlpha=.55;g.translate(350,135);g.rotate(Math.PI/5);sym(0,0,60,s);g.restore();[[270,50],[430,50],[270,250],[430,250]].forEach(q=>sym(q[0],q[1],17,s));T(g,o.words[w],350,240,{a:"center",c:"#fff",b:1,s:20})}
  else{R(g,120,20,460,260,col,INK);T(g,o.words[w],350,75,{a:"center",c:"#fff",b:1,s:30});sym(350,160,55,s);T(g,"Fact [source number] and a question for visitors",350,255,{a:"center",c:"#fff",s:17})}}
 pick(p,"Color",colors.map(x=>x[0]),0,i=>{c=i;peek=0;scene();ping()});pick(p,"Symbol",syms,0,i=>{s=i;peek=0;scene();ping()});pick(p,o.wordLabel,o.words,0,i=>{w=i;peek=0;scene()});
 if(o.shape==="sign")go(p,"Run the 10 second read test",()=>{peek=0;scene();setTimeout(()=>{peek=-1;scene();ping()},10000)});scene()}

function story(p,o,ping){let i=0;const secs=o.cards.map(()=>10),view=el("",p),msg=out(p);view.className="story";
 function draw(){const c=o.cards[i];view.innerHTML=`<p class="st">${o.kind==="slides"?(i?"Cause slide":"Menu slide"):"Part "+(i+1)+" of "+o.cards.length}</p><h3>${c[0]}</h3><p>${c[1]}</p>`;
  if(o.kind==="slides"){(i?[["Back to menu",0]]:o.cards.slice(1).map((x,j)=>[x[0],j+1])).forEach(([t,j])=>go(view,t,()=>{i=j;draw();ping()}))}
  if(o.time)msg.innerHTML=`<p><b>Total planned time: ${secs.reduce((a,b)=>a+b,0)} seconds</b> (aim for 30 to 60).</p>`}
 if(o.kind!=="slides"){pick(p,o.kind==="comic"?"Panel":"Shot",o.cards.map((c,j)=>String(j+1)),0,j=>{i=j;if(sl)sl.value=secs[j],sl.oninput();draw();ping()})}
 let sl=o.time?slide(p,"Seconds for this shot",5,20,10,1,"seconds",v=>{secs[i]=v;draw()}):null;
 if(o.kind!=="slides")go(p,"Play it through",()=>{let j=0;const next=()=>{if(!view.isConnected)return;i=j;draw();if(++j<o.cards.length)setTimeout(next,1800);else ping()};next()});draw()}

function find(p,o,ping){let mode=0,v=[],t0=0;const box=el("",p),msg=out(p),times=["not tried","not tried"];
 pick(p,"Show the data as",["Quipu","Spreadsheet"],0,i=>{mode=i;box.innerHTML="";msg.textContent=""});
 go(p,"Start: find the biggest number",()=>{v=[];while(v.length<4){const n=ri(11,99);v.includes(n)||v.push(n)}t0=performance.now();msg.textContent="Tap the biggest one.";
  box.innerHTML=mode?table(["Cord","Number"],v.map((n,i)=>["Cord "+(i+1),n])):`<div class="cords">${v.map((n,i)=>`<div aria-label="Cord ${i+1}: ${Math.floor(n/10)} tens, ${n%10} ones"><b>Cord ${i+1}</b><div class="k">${"&#9679;<br>".repeat(Math.floor(n/10))}</div><hr><div class="k">${"&#8226;<br>".repeat(n%10)}</div></div>`).join("")}</div><p class="st">Top knots are tens. Bottom knots are ones.</p>`;
  const row=el("",box);v.forEach((n,i)=>go(row,"Cord "+(i+1),()=>{if(n===Math.max(...v)){times[mode]=((performance.now()-t0)/1000).toFixed(1)+" s";msg.innerHTML=table(["Quipu","Spreadsheet"],[times]);box.innerHTML="";ping()}else msg.textContent="Not that one. Look again."}))})}

const launcher=(label,set,x={})=>[thrower,Object.assign({label,set},x)];
const PANELS=["1","2","3"],ART=[["Maroon",M],["Gold","#c9a227"],["Blue","#1565C0"],["Black",INK]];
const cfg={
m1:launcher("Where is the fulcrum stack?",[["Near the band",3.0,.06],["Middle",3.6,.06],["Far from the band",3.3,.06]]),
m2:[relay,{}],
m3:launcher("Pull height",[["Low",2.7,.04],["Medium",3.4,.07],["High",4.0,.12]]),
m4:launcher("Pivot spot",[["Near the pull end",3.7,.07],["A bit farther",3.3,.07],["Near the middle",2.7,.07]]),
m5:[paint,{panels:["Cause 1","Cause 2","Cause 3"],label:"Tile color",colors:ART}],
m6:[walls,{}], m7:[archive,{}],
m8:launcher("Counterweight",[["Light",2.6,.05],["Medium",3.4,.05],["Heavy",4.0,.05]]),
m9:[soil,{}], m10:[quipu,{}],
x1_0:[sheetSim,{rows:["Near","Middle","Far"],n:3}],
x1_1:[story,{kind:"comic",cards:[["Ships arrive","Draw Roman ships coming toward Syracuse."],["A plan","Draw Archimedes planning a machine."],["Machines at work","Draw the machines troubling the ships."],["The city falls","Draw how the city still fell, and why."]]}],
x1_2:[story,{kind:"video",time:1,cards:[["Name and history","Say what the machine is and one fact with its source."],["Parts of the lever","Point to the fulcrum, force and load."],["One launch","Show a safe launch down the taped lane."],["What we learned","Say one thing your test showed."]]}],
x2_0:launcher("Launch spot",[["From the shore",3.0,.1],["From the causeway",3.14,.06]],{kind:"target",at:1.0}),
x2_1:[travel,{}],
x2_2:[emblem,{shape:"seal",wordLabel:"Motto",words:["Swift","Trusted","True word","Open road"]}],
x3_0:[sheetSim,{rows:["Low","Medium","High"],n:5,formula:1}],
x3_1:launcher("Version",[["Before the change",3.1,.1],["More sticks in the fulcrum",3.5,.08],["Spoon moved out",3.4,.1],["More bands",3.3,.05]]),
x3_2:[harbor,{}], x4_0:[ratio,{}],
x4_1:[emblem,{shape:"banner",wordLabel:"Motto",words:["Stand together","Hold firm","Serve all","Learn and grow"]}],
x4_2:[swing,{}],
x5_0:[story,{kind:"slides",cards:[["Why did the western empire fall?","Tap a cause."],["Cause 1","Put your first cause, one fact and its source here."],["Cause 2","Put your second cause, one fact and its source here."],["Cause 3","Put your third cause, one fact and its source here."]]}],
x5_1:[load,{arch:1,label:"Design",set:[["Flat strip",5],["Single arch",16],["Double arch",30]]}],
x5_2:[timeline,{}],
x6_0:launcher("Wall design",[["Design A: straight wall",3.14,.08,.8,6],["Design B: wide base",3.14,.08,.55,3]],{kind:"blocks",at:.9}),
x6_1:[scaleLine,{}], x6_2:[thenNow,{}],
x7_0:launcher("Setup",[["No case",3.14,.07,.8,0],["With case",3.14,.07,.2,1]],{kind:"card",at:.9}),
x7_1:[emblem,{shape:"cover",wordLabel:"Book title",words:["Our Stories","Our Rules","How Things Work","Our Town"]}],
x7_2:[copies,{}], x8_0:[predictLine,{}], x8_1:[swing,{energy:1}],
x8_2:[emblem,{shape:"sign",wordLabel:"Title",words:["Weight Makes It Fly","Test The Throw","Built To Launch","How It Falls"]}],
x9_0:launcher("Version",[["Loose fulcrum",2.4,.3],["Tighter fulcrum bands",3.1,.14],["Tight bands and spoon fixed",3.4,.06]]),
x9_1:[paint,{panels:["Build","Add water","Wait","Harvest idea"],label:"Picture color",colors:ART}],
x9_2:[area,{}],
x10_0:[load,{label:"Design",set:[["2 floor strings",8],["4 floor strings",17],["With hand ropes",28]]}],
x10_1:[find,{}],
x10_2:[paint,{panels:PANELS,label:"Color and its meaning",colors:[["Red: crops",M],["Blue: water",BLUE],["Green: animals",GRN]]}],
};
Object.assign(cfg,{
wz_levit:[ratio,{}],
wz_hoop:launcher("Fulcrum spot",[["First fulcrum spot",3.0,.1],["New fulcrum spot",3.14,.08]],{kind:"target",at:1.0,word:"hoop"}),
wz_castle:launcher("Wall",[["First wall",3.14,.08,.8,6],["Improved wall",3.14,.08,.55,3]],{kind:"blocks",at:.9}),
wz_owl:[relay,{}],
wz_cover:[emblem,{shape:"cover",wordLabel:"Book title",words:["Charms of Our Town","Our Stories","Things to Remember","How Things Work"]}],
});
return {keys:Object.keys(cfg),mount(key,node,ping){node.innerHTML="";const [f,o]=cfg[key];f(node,o,ping||(()=>{}))}};
})();
