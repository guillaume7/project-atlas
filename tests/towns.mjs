import {readFileSync as read} from "node:fs";
import assert from "node:assert/strict";
import {catalog} from "../../amiga-assets-workbench/assets/browser/dow_terrain.js";
import {town} from "../../amiga-assets-workbench/assets/browser/dow_growth.js";
import {deploy} from "../../amiga-assets-workbench/assets/browser/dow_worlds.js";
import {worldCoach} from "../../amiga-assets-workbench/assets/browser/dow_coach.mjs";
const dir="../amiga-assets-workbench/.local/library/dogs-of-war/";
const book=catalog(JSON.parse(read(dir+"visual.json")).missions);
const {module,instance:{exports:e}}=await WebAssembly.instantiate(read(dir+"shooter.wasm"));
let wins=0,full=0;
for(let seed=1;seed<=100;seed++)for(let stage=1;stage<=3;stage++){
    const w=town(book,seed,stage);
    deploy(e,w);
    const drive=worldCoach(e,module);
    while(e.status(5)<12000&&!e.status(2))drive();
    if(e.status(2)===1){
        wins++;
        if(new Int32Array(e.memory.buffer,e.entities(),8)[4]===3)full++;
    }else console.log({seed,stage});
}
console.log({wins,full});
assert.equal(wins,300);
