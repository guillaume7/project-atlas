import {town} from "../../amiga-assets-workbench/assets/browser/dow_growth.js";
// Build a private campaign from local evidence, without distributing terrain.
import {readFileSync as read,writeFileSync as write} from "node:fs";
import {catalog} from "../../amiga-assets-workbench/assets/browser/dow_terrain.js";
import {generate,check} from "../../amiga-assets-workbench/assets/browser/dow_worlds.js";
import {neighborhood} from "../../amiga-assets-workbench/assets/browser/dow_parcels.js";
const book=catalog(JSON.parse(read("../amiga-assets-workbench/.local/library/dogs-of-war/visual.json")).missions);
const {plans}=JSON.parse(read(".local/cemetery.json"));
const parcel=plans.find(p=>p.side==="west"&&p.residential&&p.name.endsWith("Aisles")&&p.gates===1&&p.rows===2&&p.pairs===1);
const seed=Number(process.argv[2]||7);
if(!Number.isInteger(seed)||seed<1||seed>999999)throw Error("Choose seed 1–999999");
const worlds=[generate(book,0),neighborhood(book,parcel,seed),town(book,seed)];
worlds.forEach(check);
write(".local/urban-campaign.json",JSON.stringify({version:1,worlds}));
