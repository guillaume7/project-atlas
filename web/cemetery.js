import {surface,planar} from "./planar.js";
const $=id=>document.getElementById(id);
async function get(name){
    const res=await fetch("/library/dogs-of-war/"+name);
    if(!res.ok)throw Error("Missing "+name);
    return name.endsWith(".bin")?res.arrayBuffer():res.json();
}
async function boot(){
    const [report,atlas,visual,buf]=await Promise.all(["cemetery.json","atlas.json","visual.json","graphics-2.bin"].map(get));
    const data=new Uint8Array(buf),palette=visual.missions.find(m=>m.background==="graphics-2.bin"&&m.sections.length).palette;
    const tiles=Array.from({length:210},(_,i)=>planar(data,{width:16,height:16,offset:6172},i,palette,true));
    for(let i=0;i<6;i++){
        const sheet=planar(data,{width:64,height:32,offset:28},i,palette);
        for(let j=0;j<8;j++){
            const t=surface(16,16);
            t.getContext("2d").drawImage(sheet,-16*(j%4),-16*(j>>2));tiles.push(t);
        }
    }
    function draw(c,cells,w){
        c.width=16*w;c.height=16*cells.length/w;c.style.width=c.width*2+"px";
        const ctx=c.getContext("2d");
        cells.forEach((s,i)=>s.forEach(t=>ctx.drawImage(tiles[t],16*(i%w),16*(i/w|0))));
    }
    let plan;
    function inspect(){
        const p=report.patches[+$("patch").value],m=atlas.maps.find(m=>m.id===p.strip);
        const first=Math.max(0,p.rows[0]-1),end=p.rows.at(-1)+3;
        draw($("sample"),m.cells.slice(first*12,end*12),12);
        $("evidence").textContent="Columns "+p.columns.join(", ")+" · rows "+p.rows.join(", ")+". "+
            (p.pathRows.length?"Cross paths at "+p.pathRows.join(", ")+".":"No broad cross paths in this patch.");
    }
    function update(){
        plan=report.plans.find(p=>p.side===$("side").value&&p.residential===Boolean(+$("street").value)&&p.name.endsWith($("type").value)&&["rows","pairs","gates"].every(k=>p[k]===+$(k).value));
        $("size").textContent=plan.stones.length+" graves · "+plan.w+" × "+plan.h+" tiles";
        draw($("design"),plan.cells,plan.w);
        $("readout").textContent="Spacing "+plan.pitch.join(" × ")+" tiles · "+plan.ports.length+" open gates";
        $("patch").value=report.patches.findIndex(p=>p.pitch[0]===plan.pitch[0]);
        inspect();
    }
    report.patches.forEach((p,i)=>$("patch").add(new Option("Strip "+p.strip+" · rows "+p.rows[0]+"–"+(p.rows.at(-1)+1),i)));
    $("patch").onchange=inspect;
    $("design").onpointermove=e=>{
        const r=e.target.getBoundingClientRect(),x=Math.floor((e.clientX-r.left)*plan.w/r.width),y=Math.floor((e.clientY-r.top)*plan.h/r.height);
        $("readout").textContent="("+x+", "+y+") · ground → overlays   "+(plan.cells[y*plan.w+x]?.join(" → ")||"preserve terrain");
    };
    document.querySelector("nav").onchange=update;
    $("save").onclick=()=>{
        const a=document.createElement("a");a.href=URL.createObjectURL(new Blob([JSON.stringify(plan)],{type:"application/json"}));
        a.download="atlas-cemetery-"+plan.w+"x"+plan.h+".json";a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000);
    };
    $("status").textContent=report.count+" paired headstones · "+report.patches.length+" visible patches · "+report.plans.length+" editable configurations";
    $("trial").textContent="Interior row reconstruction · midpoint "+report.exact.midpoint+"/"+report.trials+" · with paths "+report.exact.path+"/"+report.trials+". These trials share strips and cannot establish generalization.";
    const doors=report.frontage;
    $("setback").textContent=doors.filter(d=>d.paved).length+" of "+doors.length+" door tiles have paving three rows south. The cottages and garden wings are proposed arrangements.";
    doors.forEach((d,i)=>$("door").add(new Option(d.strip+" · "+d.x+", "+d.y+(d.paved?" · paved":" · exception"),i)));
    $("door").onchange=()=>{
        const d=doors[+$("door").value],m=atlas.maps.find(m=>m.id===d.strip);
        draw($("threshold"),m.cells.slice((d.y-3)*12,(d.y+4)*12),12);
    };
    $("door").value=1;$("door").onchange();
    const {buildings,shared,walls}=report.residential;
    const complete=buildings.filter(b=>b.complete);
    $("widths").textContent=complete.length+" bounded facades · widths "+complete.map(b=>b.box[2]).sort().join(", ")+
        " tiles. "+shared.length+" connected surfaces serve multiple buildings. "+walls.length+" horizontal wall span has both corners visible.";
    buildings.forEach((b,i)=>$("facade").add(new Option(b.strip+" · "+b.box[0]+","+b.box[1]+" · "+b.box[2]+" tiles · "+(b.complete?"bounded":"fragment"),i)));
    $("facade").onchange=()=>{
        const b=buildings[+$("facade").value],m=atlas.maps.find(m=>m.id===b.strip);
        const first=Math.max(0,b.box[1]-1),end=Math.min(72,b.box[1]+b.box[3]+5);
        draw($("streetView"),m.cells.slice(first*12,end*12),12);
        const ctx=$("streetView").getContext("2d");
        ctx.strokeStyle="#ffda75";ctx.lineWidth=1;
        ctx.strokeRect(b.box[0]*16+.5,(b.box[1]-first)*16+.5,b.box[2]*16-1,b.box[3]*16-1);
        ctx.strokeStyle="#fff";ctx.lineWidth=2;
        for(const points of b.traces){
            ctx.beginPath();
            for(const [x,y] of points)ctx.lineTo(x*16+8,(y-first)*16+8);
            ctx.stroke();
        }
        $("route").textContent=b.doors.length+" possible doors · "+(b.traces.length?"traced walks of "+b.traces.map(t=>t.length-1).join(", ")+" steps":"no exposed route confirmed");
    };
    $("facade").value=buildings.findIndex(b=>b.complete&&b.doors.length===2);
    $("facade").onchange();
    update();$("work").hidden=false;
}
boot().catch(err=>$("status").textContent=err.message);
