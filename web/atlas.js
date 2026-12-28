import {surface,planar} from "./planar.js";
const $=id=>document.getElementById(id);
const root="/library/dogs-of-war/";
async function read(name,json=true){
    const res=await fetch(root+name);
    if(!res.ok)throw Error("Import the cataloged Dogs of War disk in the workbench first.");
    return json?res.json():new Uint8Array(await res.arrayBuffer());
}
function el(tag,text,parent){
    const e=document.createElement(tag);e.textContent=text;parent.append(e);return e;
}
function action(parent,text,fn){
    const b=el("button",text,parent);b.onclick=fn;return b;
}
const names=["","Desert","Country","Town"];
const pct=n=>(100*n).toFixed(1)+"%";
async function start(){
    const [data,visual,report,examples,...banks]=await Promise.all([
        read("atlas.json"),read("visual.json"),read("benchmark.json"),read("completions.json"),
        ...[1,2,3].map(n=>read("graphics-"+n+".bin",false))
    ]);
    const maps=new Map(data.maps.map(m=>[m.id,m])), cache=new Map();
    const notesKey="atlas-notes-"+data.revision;
    const notes=JSON.parse(localStorage.getItem(notesKey)||"{}");
    let m,bank,x,y,matches,tiles,selected,origin;
    function art(mission){
        if(cache.has(mission))return cache.get(mission);
        const info=visual.missions[mission],bytes=banks[Number(info.background[9])-1];
        const images=Array.from({length:210},(_,i)=>planar(bytes,{width:16,height:16,offset:6172},i,info.palette,true));
        for(let i=0;i<6;i++){
            const sheet=planar(bytes,{width:64,height:32,offset:28},i,info.palette);
            for(let j=0;j<8;j++){
                const tile=surface(16,16);
                tile.getContext("2d").drawImage(sheet,-16*(j%4),-16*(j>>2));images.push(tile);
            }
        }
        cache.set(mission,images);return images;
    }
    function draw(){
        const c=$("map").getContext("2d"),layer=$("layer").selectedIndex;
        c.clearRect(0,0,192,1152);
        m.cells.forEach((s,i)=>s.forEach((t,j)=>{
            if(layer===1&&j||layer===2&&!j)return;
            c.drawImage(tiles[t],i%12*16,Math.floor(i/12)*16);
        }));
        if(selected){
            c.fillStyle="#ffcc4855";
            for(const [u,v] of selected.mask)c.fillRect((origin[1]+u)*16,(origin[2]+v)*16,16,16);
        }
        c.strokeStyle="#000";c.lineWidth=3;c.strokeRect(x*16,y*16,16,16);
        c.strokeStyle="#ffda59";c.lineWidth=1;c.strokeRect(x*16+.5,y*16+.5,15,15);
    }
    function mark(){
        [selected,origin]=matches[$("matches").selectedIndex]||[];
        draw();
        for(const id of ["object","occurrences","relations"])$(id).replaceChildren();
        if(!selected){
            $("object").textContent="No repeated mask covers this cell. A unique feature or partial object is possible.";
            return;
        }
        const o=selected,canvas=surface(o.width*16,o.height*16);
        canvas.style.width=Math.min(240,o.width*48)+"px";
        for(const [u,v,t] of o.mask)canvas.getContext("2d").drawImage(tiles[t],u*16,v*16);
        $("object").append(canvas);
        el("p",o.support+" occurrences in "+o.missions+" mission(s). Method counts overlap.",$("object"));
        el("small",Object.entries(o.methods).map(([k,v])=>k+" "+v).join(" · "),$("object"));
        for(const r of o.occurrences){
            const b=action($("occurrences"),r[0]+" ("+r.slice(1)+")",()=>visit(...r,o.id));
            b.classList.toggle("active",r===origin);
        }
        for(const a of bank.assemblies.filter(a=>a.object===o.id)){
            action($("relations"),a.axis+" step "+a.step+" · "+a.examples.length+"/"+a.trials,()=>visit(...a.examples[0][0],o.id));
        }
        for(const v of bank.variants.filter(v=>[v.a,v.b].includes(o.id))){
            const other=bank.objects.find(obj=>obj.id===(v.a===o.id?v.b:v.a));
            action($("relations"),"≈ "+other.id+" · edge Δ "+pct(v.disagreement)+" · mask Δ "+pct(v.silhouette),
                ()=>visit(...other.occurrences[0],other.id));
        }
        if(!$("relations").children.length)el("p","No recurring spacing or similar mask passed the thresholds.",$("relations"));
    }
    function visit(id,u,v,preferred,scroll=true){
        m=maps.get(id);x=u;y=v;tiles=art(m.mission);bank=data.banks[m.bank];
        const probe=[...$("probe").options].find(o=>o.value===[id,x,y].join(","));
        $("probe").value=probe?.value||"";
        $("strip").value=id;$("where").textContent="x "+x+" · y "+y;
        const stack=m.cells[y*12+x],block=Math.floor((71-y)/2)*3+Math.floor(x/4);
        $("source").textContent=m.source+" · block "+block+" · file offset 0x"+(28+m.offsets[block]).toString(16)+
            " · "+m.emptyTopRows+" leading rows without overlays";
        $("layers").replaceChildren();
        stack.forEach((t,i)=>{
            const box=el("div",(i?"Overlay ":"Ground ")+t,$("layers")),img=surface(16,16);
            img.getContext("2d").drawImage(tiles[t],0,0);img.style.width="64px";box.append(img);
            el("small",bank.tiles[t].uses+" uses",box);
        });
        matches=[];
        for(const obj of bank.objects)for(const r of obj.occurrences){
            if(r[0]===id&&x>=r[1]&&x<r[1]+obj.width&&y>=r[2]&&y<r[2]+obj.height
                &&obj.mask.some(([i,j])=>i===x-r[1]&&j===y-r[2]))matches.push([obj,r]);
        }
        matches.sort(([a],[b])=>Number(!!b.methods.reciprocal)-Number(!!a.methods.reciprocal)||b.mask.length-a.mask.length);
        $("matches").replaceChildren(...matches.map(([o,r])=>new Option(o.id+" · "+o.width+"×"+o.height+" at "+r.slice(1)+" · "+o.support+"×",o.id)));
        if(preferred)$("matches").selectedIndex=matches.findIndex(([o,r])=>o.id===preferred&&r[1]===u&&r[2]===v);
        $("matches").disabled=!matches.length;
        mark();
        $("rules").replaceChildren();
        const rules=bank.rules.filter(r=>r.tile===stack.at(-1)).sort((a,b)=>b.confidence-a.confidence);
        for(const r of rules.slice(0,8)){
            const b=action($("rules"),r.direction+" → "+r.neighbor+"   "+r.support+"/"+r.trials+" · "+pct(r.confidence),()=>visit(...r.examples[0]));
            b.style.setProperty("--p",pct(r.confidence));
            b.title="Entropy "+r.entropy+" bits. Exceptions: "+r.exceptions.map(r=>r.join("/")).join(", ");
        }
        if(!rules.length)el("p","No repeated foreground pair at this cell.",$("rules"));
        $("stats").textContent=names[m.bank]+" · "+bank.objects.length+" overlapping candidates · "+bank.rules.length+" directional pairs";
        $("note").value=notes[[id,x,y]]?.text||"";$("saved").textContent="";$("case").replaceChildren();
        if(scroll)$("scroll").scrollTop=(y+.5)*$("map").clientHeight/72-$("scroll").clientHeight/2;
    }
    for(const s of data.maps)$("strip").add(new Option(names[s.bank]+" · slot "+s.mission+" / "+s.section,s.id));
    $("strip").onchange=()=>visit($("strip").value,5,36);
    $("layer").onchange=draw;$("matches").onchange=mark;
    $("map").onclick=e=>{
        const r=e.target.getBoundingClientRect();
        visit(m.id,Math.floor((e.clientX-r.left)*12/r.width),Math.floor((e.clientY-r.top)*72/r.height),null,false);
    };
    $("probe").onchange=()=>{
        const [id,u,v]=$("probe").value.split(",");
        if(id)visit(id,+u,+v);
    };
    const t=report.total;
    $("accuracy").textContent=t.tested+" masked overlays · frequency "+pct(t.frequency/t.tested)+" · adjacency "+pct(t.adjacency/t.tested)+" · grammar "+pct(t.grammar/t.tested)+" · masks with fallback "+pct(t.hybrid/t.tested)+". Each button cycles through withheld missions.";
    for(const key of ["hit","miss","mask"]){
        let index=0;
        action($("cases"),"Next "+key,()=>{
            const trial=examples[index++%examples.length][key];
            visit(...trial.ref);
            for(const k of ["actual","grammar"]){
                const box=el("div",k+" "+trial[k],$("case")),img=surface(16,16);
                img.getContext("2d").drawImage(tiles[trial[k]],0,0);img.style.width="64px";box.append(img);
            }
            el("p",trial.method+" · training examples "+(trial.examples.map(r=>r.join("/")).join(", ")||"pooled neighbors")+". Mask browser above uses the full corpus.",$("case"));
        });
    }
    $("save").onclick=()=>{
        notes[[m.id,x,y]]={map:m.id,x,y,mask:selected?.id,text:$("note").value,evidence:"C"};
        localStorage.setItem(notesKey,JSON.stringify(notes));$("saved").textContent="Saved in this browser.";
    };
    $("export").onclick=()=>{
        const url=URL.createObjectURL(new Blob([JSON.stringify({revision:data.revision,notes},null,2)],{type:"application/json"}));
        const a=document.createElement("a");a.href=url;a.download="atlas-notes.json";a.click();URL.revokeObjectURL(url);
    };
    $("work").hidden=false;$("loading").hidden=true;
    const query=new URLSearchParams(location.search);
    const id=query.get("strip"),u=Number(query.get("x")),v=Number(query.get("y"));
    if(maps.has(id)&&Number.isInteger(u)&&u>=0&&u<12&&Number.isInteger(v)&&v>=0&&v<72)visit(id,u,v);
    else visit("2.3",1,13);
}
start().catch(e=>{$("loading").hidden=false;$("loading").textContent=e.message;console.error(e);});
