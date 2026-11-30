import{spawnSync}from'node:child_process';import assert from'node:assert/strict';import fs from'node:fs';
// Static deployment contract: all entry resources are relative; source snapshots exist.
const html=fs.readFileSync('dist/index.html','utf8');const refs=[...html.matchAll(/(?:src|href)="([^"]+)"/g)].map(m=>m[1]).filter(v=>v.endsWith('.js')||v.endsWith('.css'));
assert(refs.length>=2);for(const ref of refs){assert(ref.startsWith('./'));assert(fs.existsSync('dist/'+ref.slice(2)))}
for(const file of ['data/processed/seoul_pet_care.json','data/processed/seoul_pet_care.csv','data/processed/seoul_districts.geojson','data/raw/report-2024/seoul-pet-smartlife-20240529.pdf','fonts/exhibit-regular.ttf'])assert(fs.existsSync('dist/'+file));
const r=spawnSync(process.execPath,['scripts/validate-data.mjs'],{encoding:'utf8'});assert.equal(r.status,0,r.stdout+r.stderr);console.log('PASS static entry URLs, built assets, original data files and source PDF.');
