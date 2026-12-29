// Run from project-atlas after building the local evidence bundle.
import {readFileSync as read} from "node:fs";
import assert from "node:assert/strict";
import {catalog} from "../../amiga-assets-workbench/assets/browser/dow_terrain.js";
import {deploy} from "../../amiga-assets-workbench/assets/browser/dow_worlds.js";
import {neighborhood} from "../../amiga-assets-workbench/assets/browser/dow_parcels.js";
import {worldCoach} from "../../amiga-assets-workbench/assets/browser/dow_coach.mjs";
const dir="../amiga-assets-workbench/.local/library/dogs-of-war/";
const book=catalog(JSON.parse(read(dir+"visual.json")).missions);
const {plans}=JSON.parse(read(".local/cemetery.json"));
const {module,instance:{exports:e}}=await WebAssembly.instantiate(read(dir+"shooter.wasm"));
let wins=0,full=0;
for(const p of plans){
    const w=neighborhood(book,p);
    deploy(e,w);
    const drive=worldCoach(e,module);
    while(e.status(5)<12000&&!e.status(2))drive();
    if(e.status(2)===1){
        wins++;
        if(new Int32Array(e.memory.buffer,e.entities(),8)[4]===3)full++;
    }
}
console.log({worlds:plans.length,wins,full});
assert.equal(wins,plans.length);
