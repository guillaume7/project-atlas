// Run from project-atlas after building the local evidence bundle.
import {readFileSync as read} from "node:fs";
import assert from "node:assert/strict";
import {catalog} from "../../amiga-assets-workbench/assets/browser/dow_terrain.js";
import {deploy,check} from "../../amiga-assets-workbench/assets/browser/dow_worlds.js";
import {neighborhood} from "../../amiga-assets-workbench/assets/browser/dow_parcels.js";
import {worldCoach} from "../../amiga-assets-workbench/assets/browser/dow_coach.mjs";
const dir="../amiga-assets-workbench/.local/library/dogs-of-war/";
const book=catalog(JSON.parse(read(dir+"visual.json")).missions);
const {plans}=JSON.parse(read(".local/cemetery.json"));
const {module,instance:{exports:e}}=await WebAssembly.instantiate(read(dir+"shooter.wasm"));
let wins=0,full=0;
const seeds=[1,7,23,61];
const signatures=new Set();
for(const seed of seeds)for(const p of plans)for(const stage of [1,2,3]){
    const w=neighborhood(book,p,seed,stage);
    if(p===plans[0]&&stage===3)signatures.add(JSON.stringify(w.cells));
    for(const l of w.lots.filter(l=>l.source&&l.h===6)){
        for(let v=l.y;v<l.y+l.h;v++)for(let u=l.x;u<l.x+l.w;u++){
            if([22,49].includes(w.cells[60*v+u].at(-1)))check({...w,exit:[u,v+1]});
        }
    }
    const [gx,gy,gw,gh]=w.growth.green;
    check({...w,exit:[gx+(gw>>1),gy+(gh>>1)]});
    deploy(e,w);
    const drive=worldCoach(e,module);
    while(e.status(5)<12000&&!e.status(2))drive();
    if(e.status(2)===1){
        wins++;
        if(new Int32Array(e.memory.buffer,e.entities(),8)[4]===3)full++;
    }
}
const worlds=plans.length*seeds.length*3;
console.log({worlds,wins,full});
assert.equal(signatures.size,seeds.length);
assert.equal(wins,worlds);
assert.equal(full,worlds);
