const $=id=>document.getElementById(id);
const root="/library/dogs-of-war/";
const kinds={building:"Buildings",garden:"Gardens & plots",road:"Road segments",junction:"Junctions",
    settlement:"Settlement candidates",terrace:"Deck connections",frontage:"Single frontages",border:"Landscape borders",crossing:"Crossings",span:"Ambiguous spans"};
const stats=obj=>Object.entries(obj).map(([k,v])=>k+" × "+v).join(" · ");
function add(parent,tag,text=""){
    const node=document.createElement(tag);node.textContent=text;parent.append(node);return node;
}
function button(parent,label,fn){add(parent,"button",label).onclick=fn;}
function row(parent){const r=add(parent,"div");r.className="row";return r;}
function cellLink([id,x,y]){return "/atlas.html?strip="+id+"&x="+x+"&y="+y;}
async function start(){
    const image=new Image();image.src=root+"originals.png";
    const [data,{objects,tests,summary:s,morphology}]=await Promise.all([
        ...["atlas","spatial"].map(name=>fetch(root+name+".json").then(r=>r.json())),image.decode()
    ]);
    const byId=new Map(objects.map(o=>[o.id,o]));
    let list,current,focus,active;
    const c=$("map").getContext("2d");c.imageSmoothingEnabled=false;
    const describe=r=>r.strip+" · "+r.name+" · "+r.box.slice(0,2).join(", ");
    const info=$("observations"),p=t=>add(info,"p",t),heading=t=>add(info,"h3",t);
    function showObject(id){
        const r=byId.get(id);
        $("kind").value=r.kind;$("extent").value="";filter(id);
    }
    function outline(points,color){
        const set=new Set(points.map(String));
        c.strokeStyle=color;c.lineWidth=2;c.fillStyle=color+"26";c.beginPath();
        for(const [x,y] of points){
            c.fillRect(x*32,y*32,32,32);
            for(const [i,j] of [[1,0],[0,1],[-1,0],[0,-1]]){
                if(set.has(String([x+i,y+j])))continue;
                const u=x*32+16+i*15,v=y*32+16+j*15;
                c.moveTo(u-j*16,v-i*16);c.lineTo(u+j*16,v+i*16);
            }
        }
        c.stroke();
    }
    function paint(scroll=true){
        const [id,x,y]=focus,index=data.maps.findIndex(m=>m.id===id),m=data.maps[index];
        $("strip").textContent=id;$("bank").textContent=["","Desert","Country","Town"][m.bank];
        c.drawImage(image,index%4*196,Math.floor(index/4)*1156,192,1152,0,0,384,2304);
        if($("overlay").checked){
            if(current){
                outline(current.mask,"#ffcd60");
                const related=[...(current.buildings||[]),...(current.neighbors||[])];
                for(const key of related)outline(byId.get(key).mask,"#60e5ed");
                outline(current.doors||current.openings||current.corners?.map(k=>k.outer)||[],"#60e5ed");
                for(const route of current.routes||[]){
                    c.lineWidth=4;c.strokeStyle="#fe85d8";c.beginPath();
                    for(const [i,j] of route.points)c.lineTo(i*32+16,j*32+16);
                    c.stroke();
                }
                for(const a of current.contacts||[]){
                    c.beginPath();c.moveTo(a.start[0]*32+16,a.start[1]*32+16);
                    c.lineTo(a.end[0]*32+16,a.end[1]*32+16);c.stroke();
                }
            }
            outline([[x,y]],"#fe85d8");
        }
        const block=Math.floor((71-y)/2)*3+Math.floor(x/4);
        $("source").textContent="("+x+", "+y+") · layers "+m.cells[y*12+x].join(" → ")+
            " · "+m.source+" + 0x"+(28+m.offsets[block]).toString(16);
        $("open").href=cellLink(focus);
        if(scroll)$("scroll").scrollTop=(y+.5)*$("map").clientHeight/72-$("scroll").clientHeight/2;
    }
    $("overlay").onchange=()=>paint(false);
    $("map").onclick=e=>{
        const r=$("map").getBoundingClientRect();
        focus=[focus[0],Math.floor((e.clientX-r.left)*12/r.width),Math.floor((e.clientY-r.top)*72/r.height)];
        paint(false);
    };
    function details(r){
        const [x,y,w,h]=r.box;
        $("title").textContent=r.name;
        $("status").textContent=r.complete===true?"BOUNDED CANDIDATE":r.complete===false?"FRAGMENT":"SPATIAL HYPOTHESIS";
        info.replaceChildren();
        p(w+" × "+h+" bounds · "+r.mask.length+" cells · "+(r.edges.length?"touches "+r.edges.join("/"):"inside strip"));
        const jump=id=>button(info,describe(byId.get(id)),()=>showObject(id));
        const links=morphology?.edges.filter(e=>e.source===r.id||e.target===r.id)||[];
        if(links.length){
            heading("Urban morphology · "+r.id);
            for(const e of links){
                const target=e.source===r.id?e.target:e.source;
                const note=e.contacts?e.contacts+" adjacent cells":e.length?e.length+" tiles":e.steps?e.steps+" steps from "+e.door.join(","):"candidate membership";
                button(info,(e.source===r.id?"→ ":"← ")+e.relation+" · "+target+" · "+note,()=>showObject(target));
            }
        }
        if(r.kind==="building"){
            p(r.roofRows+" roof rows · "+r.facadeRows+" facade rows · "+r.basis+".");
            p(r.doors.length? "Possible doors at "+r.doors.map(a=>a.join(",")).join(" / ")+".":"No recognised door. An entrance is not assumed.");
            if(r.underlays&&Object.keys(r.underlays).length)p("Backing overlays · "+stats(r.underlays));
            heading("Circulation within 3 cells");
            for(const [d,a] of Object.entries(r.probes))p(d+" · "+a.hits.length+"/"+a.span+" rays reach a surface · "+a.visible+" fully in frame");
            for(const g of objects.filter(g=>g.buildings?.includes(r.id)))jump(g.id);
            if(r.peers?.length)heading("Same bank, extent and roof depth");
            for(const a of r.peers||[]){
                p(a.sameTop+"/"+a.cells+" matching top tiles. "+a.sameUnder+" shared backing tiles, "+a.changedAboveSameUnder.length+" with different faces.");
                jump(a.id);
            }
            const scores=tests.facade.filter(t=>t.object===r.id);
            if(scores.length){
                heading("Second row · select a prediction");
                const buttons=row(info);
                for(const t of scores)button(buttons,t.prediction===null?"?":t.prediction===t.actual?"✓":"×",()=>trial("facade",t));
            }
        }else if(r.kind==="garden"){
            p(r.area+" interior cells · "+r.planted+" planting markers.");
            if(r.zones)for(const [k,v] of Object.entries(r.zones))p(k+" · "+v.planted+" planting markers in "+v.area+" cells");
            heading("Perimeter contacts");p(stats(r.rim));
            p(r.openings.length?r.openings.length+" gaps or ground transitions.":"No visible ground transition.");
            p("Green areas may include yards or open terrain. The wall detector includes the rim in the footprint.");
            for(const id of r.neighbors||[])jump(id);
        }else if(r.kind==="junction"){
            p("Arms "+r.arms.join(" · ")+". Inner and outer corner pairs follow.");
            for(const a of r.corners)p((a.quadrant[1]<0?"N":"S")+(a.quadrant[0]<0?"W":"E")+" · "+a.observed.join(" → "));
            heading("Reciprocal centre lines");
            for(const [d,id] of Object.entries(r.links||{}))button(info,d+" → "+describe(byId.get(id)),()=>showObject(id));
            if(!Object.keys(r.links||{}).length)p("No traced link to another visible centre.");
        }else if(r.buildings){
            p(r.completeMembers+" of "+r.buildings.length+" members have bounded outlines.");
            if(r.routes){
                p(r.deck+" exposed deck cells connect to "+r.paved+" paving cells. Pink lines trace the shortest visible links from possible doors to paving.");
                p(r.doorFrontages+" frontages with a traced link. Passability remains unverified.");
            }else if(r.gaps)p("Same roof line. Horizontal gaps in cells · "+r.gaps.join(", ")+".");
            else p("South-facing rays reach one connected surface. Lines show proximity. Passability remains unknown.");
            for(const id of r.buildings){
                const distances=r.contacts?.filter(a=>a.building===id).map(a=>a.distance);
                if(r.routes){
                    const lengths=r.routes.filter(a=>a.building===id).map(a=>a.points.length-1);
                    p(lengths.length?"Steps to paving · "+lengths.join(", "):"No visible door link.");
                }
                if(distances?.length)p("Closest contact · "+Math.min(...distances)+" cells");
                jump(id);
            }
            if(r.routes||r.gaps)return;
            heading("Sensitivity across all strips");
            p("Shared groups at 1, 2 and 3 cells · "+[1,2,3].map(d=>s.probes[d].sharedSouth).join(", ")+".");
        }else if(r.axis){
            p(r.axis+" · "+r.width+" cells between kerbs · "+r.length+" consecutive slices · "+r.crosswalk+" crossing markers.");
            if(r.kind==="span")p("This may measure a street length across a junction. Excluded from the width distribution.");
            heading("Accepted widths in this bank");p(stats(s.widths[r.bank]));
        }else if(r.kind==="border"){
            p(r.length+" edge cells · "+r.below+" flower markers below · "+r.above+" above.");
        }else p("Connected component of town crossing markers. The painted area does not establish a route.");
    }
    function choose(index){
        $("instance").selectedIndex=(index+list.length)%list.length;
        current=list[$("instance").selectedIndex];active=current;
        history.replaceState(null,"","?object="+current.id);
        $("index").textContent=($("instance").selectedIndex+1)+" / "+list.length;
        const [x,y,w,h]=current.box;
        const nearest=([i,j])=>Math.abs(i-x-(w-1)/2)+Math.abs(j-y-(h-1)/2);
        focus=[current.strip,...(current.center||[...current.mask].sort((a,b)=>nearest(a)-nearest(b))[0])];
        $("trial").replaceChildren();details(current);paint();
    }
    function filter(id){
        const kind=$("kind").value;
        $("extent").disabled=!["building","garden"].includes(kind);
        if($("extent").disabled)$("extent").value="";
        list=objects.filter(r=>r.kind===kind&&(!$("extent").value||String(r.complete)===$("extent").value));
        list.sort((a,b)=>Number(!!b.complete)-Number(!!a.complete));
        $("instance").replaceChildren(...list.map(r=>new Option(describe(r),r.id)));
        choose(Math.max(0,list.findIndex(r=>r.id===id)));
    }
    for(const [key,name] of Object.entries(kinds))if(s.counts[key])$("kind").add(new Option(name+" · "+s.counts[key],key));
    $("kind").onchange=$("extent").onchange=()=>filter();
    $("instance").onchange=()=>choose($("instance").selectedIndex);
    $("prev").onclick=()=>choose($("instance").selectedIndex-1);
    $("next").onclick=()=>choose($("instance").selectedIndex+1);
    function trial(key,t){
        if($("test").value!==key){$("test").value=key;scores();}
        const panel=$("trial");panel.replaceChildren();
        focus=t.ref;current=t.object?byId.get(t.object):null;
        if(current)details(current);
        else{
            $("status").textContent="HELD-OUT CELL";$("title").textContent=$("test").selectedOptions[0].textContent;
            info.replaceChildren();p("Input tile "+t.context+" one cell north of the pink target.");
            p(key==="flower"?"1 means flower marker 201 is present. 0 means absent.":"The answer is the uppermost overlay. −1 indicates bare ground.");
        }
        add(panel,"p","Withheld mission "+t.mission+" · "+t.ref.join(" / ")+" · context "+t.context);
        add(panel,"p","Predicted "+(t.prediction??"unseen")+" · observed "+t.actual+" · baseline "+(t.baseline??"unseen"));
        if(t.support)add(panel,"p","Votes · "+stats(t.votes));
        for(const ref of t.witnesses){
            const a=add(panel,"a","Training example "+ref.join("/")+" ↗");a.href=cellLink(ref);add(panel,"br");
        }
        button(panel,"Return to "+active.name,()=>choose($("instance").selectedIndex));paint();
    }
    function scores(){
        const key=$("test").value,a=s.holdout[key],panel=$("result");
        panel.replaceChildren();$("trials").replaceChildren();$("trial").replaceChildren();
        add(panel,"small",a.covered+" / "+a.eligible+" covered · "+a.missions+" missions");
        for(const [label,n] of [["Context rule",a.correct],["Frequency",a.marginal]]){
            add(panel,"strong",n+" / "+a.covered);add(panel,"span",label);
            const bar=add(panel,"meter");bar.max=a.covered;bar.value=n;
        }
        const f=s.facadeRows,b=s.closedFacadeRows;
        add(panel,"p",({facade:f.correct+" exact rows across "+f.eligible+" candidates. Only "+b.correct+" of "+b.eligible+" bounded cases was exact.",
            module:"Selected architectural parts from all strips. Unseen upper tiles receive no prediction.",
            corner:"The quadrant predicts the outer tile. Only two missions contain these junctions.",
            flower:"Tile 106 often precedes flowers. The effect varies sharply between missions."})[key]);
        for(const outcome of ["hit","miss","unseen"]){
            const choices=tests[key].filter(t=>t.outcome===outcome);let i=0;
            if(choices.length)button($("trials"),"Next "+outcome,()=>trial(key,choices[i++%choices.length]));
        }
    }
    $("test").onchange=()=>{scores();choose($("instance").selectedIndex);};
    $("work").hidden=false;$("loading").hidden=true;scores();
    const requested=new URLSearchParams(location.search).get("object");
    if(byId.has(requested))showObject(requested);else filter();
}
start().catch(e=>{$("loading").hidden=false;$("loading").textContent=e.message;console.error(e);});
