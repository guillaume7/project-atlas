import {readFileSync as read, writeFileSync} from "node:fs";
import assert from "node:assert/strict";
import {catalog} from "../../amiga-assets-workbench/assets/browser/dow_terrain.js";
import {generate,deploy,solid} from "../../amiga-assets-workbench/assets/browser/dow_worlds.js";
import {historical} from "../../amiga-assets-workbench/assets/browser/dow_history.js";
import {worldCoach} from "../../amiga-assets-workbench/assets/browser/dow_coach.mjs";
const dir="../amiga-assets-workbench/.local/library/dogs-of-war/";
const book=catalog(JSON.parse(read(dir+"visual.json")).missions);
const {module,instance:{exports:e}}=await WebAssembly.instantiate(read(dir+"shooter.wasm"));
let wins=0,full=0;
const widths=new Map(),prior=new Map(),stats={};
const runs=Number(process.argv[2]||1);
for(let seed=1;seed<=runs;seed++)for(let stage=1;stage<=3;stage++){
    const worlds=[1,2].map(b=>historical(book,b,seed,stage));
    for(const w of worlds){
        const {events}=w.growth;
        if(stage===3){
            const s=stats[w.name]??={transfers:0,shortcuts:0,courts:0,trade:0,infill:0,replaced:0,apron:0,irregular:0};
            if(events.some(e=>e.kind==="transfer"))s.transfers++;
            if(w.growth.routes.some(r=>r.local))s.shortcuts++;
            if(w.growth.courts.length)s.courts++;
            if(w.lots.some(l=>["market garden","shop"].includes(l.use)))s.trade++;
            if(events.some(e=>e.kind==="infill"))s.infill++;
            if(events.some(e=>e.kind==="redevelop"&&!e.scope))s.replaced++;
            if(events.some(e=>e.scope==="apron"))s.apron++;
            if(w.lots.some(l=>{
                if(!l.plot)return false;
                const xs=l.plot.map(i=>i%60),ys=l.plot.map(i=>i/60|0);
                return l.plot.length<(Math.max(...xs)-Math.min(...xs)+1)*(Math.max(...ys)-Math.min(...ys)+1);
            }))s.irregular++;
        }
        if(seed===1)console.log(w.name,stage,events.reduce((d,e)=>(d[e.kind]=(d[e.kind]||0)+1,d),{}));
        const current=w.lots.filter(l=>l.plot);
        const {paved,footpath}=w.growth.transport;
        if(stage===1)assert.equal(paved,0);
        else assert(paved>=widths.get(w.bank));
        if(stage===3)assert.equal(footpath,0);
        widths.set(w.bank,paved);
        for(const {patch,gates} of w.growth.courts){
            assert(gates.every(i=>patch.includes(i)));
            assert(patch.every(i=>!solid(w.cells[i])));
        }
        for(const l of current){
            assert.equal(l.title.at(-1).owner,l.center);
            assert.equal(l.title.length,stage-l.era+1);
            if(l.orientation!=="S"){
                const entry=l.elevation.entry;
                assert.equal(entry%60,l.orientation==="W"?l.x:l.x+l.w-1);
                assert.equal(l.thresholds[0],entry+(l.orientation==="W"?-1:1));
                assert(solid(w.cells[entry]));
            }
            assert([l.door,l.step,...l.thresholds,...l.approach].every(i=>!solid(w.cells[i])));
            for(const [k,i] of l.boundary.entries()){
                assert(l.plot.includes(i)&&solid(w.cells[i]));
                if(k)assert([1,60].includes(Math.abs(i-l.boundary[k-1])));
            }
        }
        const used=new Set();
        for(const l of current)for(const i of l.plot){
            assert(!used.has(i));used.add(i);
        }
        if(stage>1)for(const l of prior.get(w.bank)){
            const next=current.find(n=>n.x===l.x&&n.y===l.y);
            assert.deepEqual(next.plot,l.plot);
            assert.deepEqual(next.title.slice(0,-1),l.title);
            if(next.center!==l.center)assert(events.some(e=>e.kind==="transfer"&&e.era===stage&&
                e.x===l.x&&e.y===l.y&&e.from===l.center&&e.to===next.center));
        }
        const key=w.bank+"-routes";
        if(stage>1)assert.deepEqual(w.growth.routes.filter(r=>r.era<stage),prior.get(key));
        prior.set(key,w.growth.routes);
        prior.set(w.bank,current);
        for(const {path} of w.growth.routes)for(let i=1;i<path.length;i++){
            const delta=Math.abs(path[i]-path[i-1]);
            assert(delta===1||delta===60);
            assert(!used.has(path[i]));
        }
        deploy(e,w);
        const drive=worldCoach(e,module);
        while(e.status(5)<12000&&!e.status(2))drive();
        if(e.status(2)===1){
            wins++;
            if(new Int32Array(e.memory.buffer,e.entities(),8)[4]===3)full++;else console.log("life lost",w.name,seed,stage);
        }else console.log("failure",w.name,seed,stage);
    }
    if(seed===1)writeFileSync(`.local/era-${stage}.json`,JSON.stringify({worlds}));
    if(seed===1&&stage===3)writeFileSync(".local/history.json",JSON.stringify({version:1,worlds:[generate(book,0),...worlds]}));
}
console.log({wins,full,stats});
assert.equal(wins,runs*6);
