// SPDX-License-Identifier: Apache-2.0
// Offline source comparison; no network, build or runtime qualification.
import {readFileSync} from 'node:fs';
import {join} from 'node:path';
import {pathToFileURL} from 'node:url';
import assert from 'node:assert/strict';

const inputs = [
 ['edition6/genesis-zonal.json','src/engineering/integration/oaif/contract/edition6/genesis-zonal.json'],
 ['edition6/migrated-temperature.json',null],
 ['edition6/bundle.schema.json','src/engineering/integration/oaif/contract/edition6/bundle.schema.json'],
 ['edition6/LANGUAGE.md','docs/upstream/oaif-6.0.0/edition6/LANGUAGE.md'],
 ['edition6/release.json','src/engineering/integration/oaif/contract/edition6/release.json']
];

export function extractStudio(source,key) {
 const marker=JSON.stringify(key)+': {blob: ';
 const pos=source.indexOf(marker);
 if(pos<0 || source.indexOf(marker,pos+marker.length)>=0) throw Error('Missing or duplicate entry: '+key);
 const match=/^"([0-9a-f]{40})",\s*source:\s*\[/.exec(source.slice(pos+marker.length));
 if(!match) throw Error('Unrecognized entry: '+key);
 const start=pos+marker.length+match[0].length-1;
 const end=source.indexOf("].join('')",start);
 if(end<0) throw Error('Missing source terminator: '+key);
 const parts=JSON.parse(source.slice(start,end+1));
 if(!Array.isArray(parts)||!parts.every(x=>typeof x==='string')) throw Error('Invalid source array: '+key);
 return {declaredBlob:match[1],text:parts.join('')};
}

export function compareRow({path,oaif,zarc,studio,inventoryBlob}) {
 const studioTextMatches=studio.text===oaif;
 const zarcTextMatches=zarc===null?null:zarc===oaif;
 const inventoryMatchesStudioDeclaration=inventoryBlob===studio.declaredBlob;
 const status=!studioTextMatches||zarcTextMatches===false||!inventoryMatchesStudioDeclaration
   ?'DIFFERENT':zarc===null?'INVENTORY_ONLY':'MATCH';
 return {path,status,studioTextMatches,zarcTextMatches,inventoryMatchesStudioDeclaration};
}

export function compareSources(oaifRoot,zarcRoot,studioRoot) {
 const load=(root,path)=>readFileSync(join(root,path),'utf8');
 const source=load(studioRoot,'studio/oaif5-zonal-lab.mjs');
 const inventory=JSON.parse(load(zarcRoot,'docs/upstream/oaif-6.0.0/VENDOR-MANIFEST.json'));
 const rows=inputs.map(([path,zarcPath])=>{
   const records=inventory.files.filter(x=>x.path===path);
   if(records.length!==1) throw Error('Missing or duplicate vendor record: '+path);
   return compareRow({path,oaif:load(oaifRoot,path),zarc:zarcPath===null?null:load(zarcRoot,zarcPath),
     studio:extractStudio(source,path),inventoryBlob:records[0].git_blob});
 });
 return {scope:'Static UTF-8 text comparison only; no runtime or release verdict',
   status:rows.some(x=>x.status==='DIFFERENT')?'DIFFERENT':'PARTIAL_MATCH',rows};
}

function selfTest(){
 const path='edition6/example.json',blob='a'.repeat(40);
 const fixture=JSON.stringify(path)+': {blob: "'+blob+'", source: ["a\\n","b"].join(\'\')}';
 const studio=extractStudio(fixture,path);
 assert.deepEqual(studio,{declaredBlob:blob,text:'a\nb'});
 assert.throws(()=>extractStudio(fixture,'missing'));
 assert.throws(()=>extractStudio(fixture+fixture,path));
 const row={path,oaif:'a\nb',zarc:'a\nb',studio,inventoryBlob:blob};
 assert.equal(compareRow(row).status,'MATCH');
 assert.equal(compareRow({...row,zarc:null}).status,'INVENTORY_ONLY');
 assert.equal(compareRow({...row,oaif:'changed'}).status,'DIFFERENT');
 assert.equal(compareRow({...row,inventoryBlob:'b'.repeat(40)}).status,'DIFFERENT');
 console.log('Genesis static comparator: 7 assertions passed');
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href){
 if(process.argv.length===3&&process.argv[2]==='--self-test') selfTest();
 else if(process.argv.length===5){
   const report=compareSources(...process.argv.slice(2));
   console.log(JSON.stringify(report,null,2));
   if(report.status==='DIFFERENT') process.exitCode=1;
 }else{
   console.error('Usage: node compare-reference.mjs <OAIF-checkout> <ZARC-checkout> <Studio-checkout>');
   process.exitCode=2;
 }
}
