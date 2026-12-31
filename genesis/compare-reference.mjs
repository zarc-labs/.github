// SPDX-License-Identifier: Apache-2.0
// Offline source comparison; no network, build or runtime qualification.
import {readFileSync} from 'node:fs';
import {join} from 'node:path';
import {pathToFileURL} from 'node:url';
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {createHash} from 'node:crypto';

const gitBlob = text => {const bytes=Buffer.from(text,'utf8');return createHash('sha1').update(`blob ${bytes.length}\0`).update(bytes).digest('hex');};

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
 const studioBlobMatchesContent=gitBlob(studio.text)===studio.declaredBlob;
 const status=!studioTextMatches||zarcTextMatches===false||!inventoryMatchesStudioDeclaration||!studioBlobMatchesContent
   ?'DIFFERENT':zarc===null?'INVENTORY_ONLY':'MATCH';
 return {path,status,studioTextMatches,zarcTextMatches,inventoryMatchesStudioDeclaration,studioBlobMatchesContent};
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

// --- Manifest verification ---------------------------------------------------
// The static comparison above only answers "do these five carried files match?".
// genesis/ecosystem-release-manifest.json carries a `checkable_assertions` block whose every entry
// restates a claim the manifest makes in prose — revisions, tag peel targets, blob identities,
// declared version strings, the file that must be absent, ancestry. This evaluates them against real
// git objects so the manifest is checkable rather than aspirational. It shells out to the local
// repository objects only: no network access, no clone, no fetch, and no runtime, installation or
// conformance verdict follows from any result here. An assertion can only be satisfied by a repository
// whose tip it was measured from, so a FAIL after an ordinary merge is expected and is the point: a
// manifest that could not go stale would not be describing anything.

export function makeGitRunner(rootsDir){
 return function git(repo,args){
  try{
   return execFileSync('git',['-C',join(rootsDir,repo),...args],
     {encoding:'utf8',stdio:['ignore','pipe','ignore'],maxBuffer:64*1024*1024}).trim();
  }catch{ return null; }
 };
}

// `git(repo,args)` returns trimmed stdout, or null when the command fails (missing object,
// missing path, non-ancestor). Injecting it keeps the evaluator testable offline.
export function evaluateAssertion(a,git){
 const fail=detail=>({verdict:'FAIL',detail});
 switch(a.kind){
  case 'revision_is_commit':{
   const out=git(a.repo,['rev-parse',a.revision+'^{commit}']);
   return out===a.revision?{verdict:'PASS',detail:'commit object resolves'}:fail('revision does not resolve to a commit');
  }
  case 'tag_peels_to':{
   const out=git(a.repo,['rev-parse',a.tag+'^{}']);
   return out===a.commit?{verdict:'PASS',detail:'tag peels to the recorded commit'}
     :fail('tag '+a.tag+' peels to '+(out===null?'nothing':out)+', not '+a.commit);
  }
  case 'tag_is_lightweight':{
   const type=git(a.repo,['cat-file','-t',a.tag]);
   if(type!=='commit') return fail('cat-file -t reports '+type+', so the ref is not a lightweight tag');
   const out=git(a.repo,['rev-parse',a.tag]);
   return out===a.commit?{verdict:'PASS',detail:'ref resolves straight to the commit, no tag object'}
     :fail('lightweight ref resolves to '+(out===null?'nothing':out)+', not '+a.commit);
  }
  case 'blob_matches':{
   const out=git(a.repo,['rev-parse',a.revision+':'+a.path]);
   return out===a.blob?{verdict:'PASS',detail:'blob identity matches'}
     :fail('blob is '+(out===null?'unresolvable':out)+', manifest says '+a.blob);
  }
  case 'blob_differs':{
   const x=git(a.repo_a,['rev-parse',a.rev_a+':'+a.path_a]);
   const y=git(a.repo_b,['rev-parse',a.rev_b+':'+a.path_b]);
   if(x===null||y===null) return fail('one side does not resolve: '+x+' / '+y);
   return x!==y?{verdict:'PASS',detail:x.slice(0,12)+' != '+y.slice(0,12)}
     :fail('both sides are '+x+', so the recorded divergence is false');
  }
  case 'file_content_matches':{
   const text=git(a.repo,['show',a.revision+':'+a.path]);
   if(text===null) return fail('path does not exist at that revision');
   if(a.expected!==undefined) return text===a.expected?{verdict:'PASS',detail:'content equals expected'}:fail('content is '+JSON.stringify(text.slice(0,60)));
   return text.includes(a.expected_substring)?{verdict:'PASS',detail:'expected substring present'}
     :fail('substring '+JSON.stringify(a.expected_substring)+' absent');
  }
  case 'file_absent':{
   if(git(a.repo,['rev-parse',a.revision+'^{commit}'])!==a.revision) return fail('revision does not resolve; absence cannot be verified');
   const out=git(a.repo,['rev-parse',a.revision+':'+a.path]);
   return out===null?{verdict:'PASS',detail:'path is absent as recorded'}
     :fail('path resolves to '+out+', so the "no version identity" claim is wrong');
  }
  case 'tracked_file_count_at_least':{
   const out=git(a.repo,['ls-tree','-r','--name-only',a.revision]);
   if(out===null) return fail('revision does not resolve');
   const n=out.split('\n').filter(Boolean).length;
   return n>=a.expected_min?{verdict:'PASS',detail:n+' tracked files, at least '+a.expected_min}
     :fail('only '+n+' tracked files against a recorded minimum of '+a.expected_min);
  }
  case 'revision_is_ancestor_of_revision':{
   if(git(a.repo,['cat-file','-e',a.upstream+'^{commit}'])===null) return fail('upstream '+a.upstream+' absent locally');
   if(git(a.repo,['merge-base','--is-ancestor',a.revision,a.upstream])!==null){
     return a.upstream===a.revision?fail('recorded as a strict ancestor but names the same object')
       :{verdict:'PASS',detail:'ancestor relationship holds'};
   }
   return fail(a.revision+' is not an ancestor of '+a.upstream);
  }
  default: return {verdict:'SKIP',detail:'no evaluator for kind '+a.kind+' — an unhandled assertion is never a pass'};
 }
}

export function checkManifest(manifest,git){
 const assertions=manifest?.checkable_assertions;
 if(!Array.isArray(assertions)||assertions.length===0){
  return {scope:'Manifest assertions evaluated against local git objects; no runtime, installation or conformance verdict',
   verdict:'INCOMPLETE',summary:{total:0,pass:0,fail:0,skip:0},checks:[],reason:'No assertions to verify'};
 }
 const checks=assertions.map((a,i)=>{
  if(!a||typeof a!=='object'||Array.isArray(a)||typeof a.kind!=='string'||!a.kind){
   return {index:i,kind:'INVALID',repo:null,verdict:'FAIL',detail:'Malformed assertion'};
  }
  return {index:i,kind:a.kind,repo:a.repo||null,...evaluateAssertion(a,git)};
 });
 const pass=checks.filter(x=>x.verdict==='PASS').length;
 const fail=checks.filter(x=>x.verdict==='FAIL').length;
 const skip=checks.filter(x=>x.verdict==='SKIP').length;
 return {scope:'Manifest assertions evaluated against local git objects; no runtime, installation or conformance verdict',
  verdict:fail?'FAIL':skip?'INCOMPLETE':'PASS',summary:{total:checks.length,pass,fail,skip},checks};
}

function manifestSelfTest(){
 const SHA='0'.repeat(40),OTHER='1'.repeat(40);
 const objects={
  ['rev-parse '+SHA+'^{commit}']:SHA,
  ['rev-parse '+OTHER+'^{commit}']:OTHER,
  ['rev-parse v9^{}']:SHA,
  ['cat-file -t v9']:"commit",
  ['rev-parse v9']:SHA,
  ['rev-parse '+SHA+':p.json']:"b".repeat(40),
  ['rev-parse '+OTHER+':p.json']:"c".repeat(40),
  ['rev-parse '+SHA+':gone.json']:null,
  ['show '+SHA+':v.txt']:"9.9.9",
  ['show '+SHA+':v2.txt']:'name x\nversion = "9.9.9"\n',
  ['ls-tree -r --name-only '+SHA]:'a\nb\nc',
  ['cat-file -e '+OTHER+'^{commit}']:"",
  ['merge-base --is-ancestor '+SHA+' '+OTHER]:""
 };
 const git=(repo,args)=>{const k=args.join(' ');return Object.prototype.hasOwnProperty.call(objects,k)?objects[k]:null;};
 const eq=(a,want)=>assert.equal(evaluateAssertion(a,git).verdict,want,JSON.stringify(a));
 eq({kind:'revision_is_commit',repo:'r',revision:SHA},'PASS');
 eq({kind:'revision_is_commit',repo:'r',revision:'missing'},'FAIL');
 eq({kind:'tag_peels_to',repo:'r',tag:'v9',commit:SHA},'PASS');
 eq({kind:'tag_peels_to',repo:'r',tag:'v9',commit:OTHER},'FAIL');
 eq({kind:'tag_is_lightweight',repo:'r',tag:'v9',commit:SHA},'PASS');
 eq({kind:'blob_matches',repo:'r',revision:SHA,path:'p.json',blob:'b'.repeat(40)},'PASS');
 eq({kind:'blob_matches',repo:'r',revision:SHA,path:'p.json',blob:'z'.repeat(40)},'FAIL');
 eq({kind:'blob_differs',repo_a:'r',rev_a:SHA,path_a:'p.json',repo_b:'r',rev_b:OTHER,path_b:'p.json'},'PASS');
 eq({kind:'blob_differs',repo_a:'r',rev_a:SHA,path_a:'p.json',repo_b:'r',rev_b:SHA,path_b:'p.json'},'FAIL');
 eq({kind:'file_content_matches',repo:'r',revision:SHA,path:'v.txt',expected:'9.9.9'},'PASS');
 eq({kind:'file_content_matches',repo:'r',revision:SHA,path:'v2.txt',expected_substring:'version = "9.9.9"'},'PASS');
 eq({kind:'file_content_matches',repo:'r',revision:SHA,path:'v2.txt',expected_substring:'absent text'},'FAIL');
 eq({kind:'file_absent',repo:'r',revision:SHA,path:'gone.json'},'PASS');
 eq({kind:'file_absent',repo:'r',revision:SHA,path:'p.json'},'FAIL');
 eq({kind:'file_absent',repo:'r',revision:'missing',path:'gone.json'},'FAIL');
 eq({kind:'tracked_file_count_at_least',repo:'r',revision:SHA,expected_min:3},'PASS');
 eq({kind:'tracked_file_count_at_least',repo:'r',revision:SHA,expected_min:4},'FAIL');
 eq({kind:'revision_is_ancestor_of_revision',repo:'r',revision:SHA,upstream:OTHER},'PASS');
 eq({kind:'invented_kind',repo:'r'},'SKIP');
 const report=checkManifest({checkable_assertions:[{kind:'revision_is_commit',repo:'r',revision:SHA},{kind:'invented_kind'}]},git);
 assert.equal(report.verdict,'INCOMPLETE');
 assert.deepEqual(report.summary,{total:2,pass:1,fail:0,skip:1});
 assert.equal(checkManifest({checkable_assertions:[]},git).verdict,'INCOMPLETE');
 assert.equal(checkManifest({},git).verdict,'INCOMPLETE');
 assert.equal(checkManifest({checkable_assertions:[null]},git).verdict,'FAIL');
 assert.equal(checkManifest({checkable_assertions:[{}]},git).verdict,'FAIL');
 console.log('Genesis manifest checker: self-tests passed (including empty and malformed inputs)');
}

function selfTest(){
 const path='edition6/example.json',blob=gitBlob('a\nb');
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
 assert.equal(compareRow({...row,studio:{...studio,declaredBlob:'c'.repeat(40)},inventoryBlob:'c'.repeat(40)}).status,'DIFFERENT');
 console.log('Genesis static comparator: 8 assertions passed');
 manifestSelfTest();
}

const USAGE='Usage:\n'+
 '  node genesis/compare-reference.mjs <OAIF-checkout> <ZARC-checkout> <Studio-checkout>\n'+
 '  node genesis/compare-reference.mjs --self-test\n'+
 '  node genesis/compare-reference.mjs --check-manifest <manifest.json> <directory-holding-the-repo-checkouts>\n'+
 '  node genesis/compare-reference.mjs --check-manifest <manifest.json> <dir> --json\n';

if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href){
 const argv=process.argv.slice(2);
 if(argv.length===1&&argv[0]==='--self-test') selfTest();
 else if(argv[0]==='--check-manifest'){
  const json=argv.includes('--json');
  const pos=argv.filter(x=>x!=='--json');
  if(pos.length!==3){ console.error(USAGE); process.exitCode=2; }
  else{
   const manifest=JSON.parse(readFileSync(pos[1],'utf8'));
   if(!Array.isArray(manifest.checkable_assertions)||manifest.checkable_assertions.length===0){
    console.error('Manifest has no checkable_assertions array; nothing was verified.'); process.exitCode=2;
   }else{
    const report=checkManifest(manifest,makeGitRunner(pos[2]));
    console.log(json?JSON.stringify(report,null,2):report.checks
      .map(c=>c.verdict.padEnd(6)+' '+c.kind+' '+(c.repo===null?'(a/b)':c.repo)+' — '+c.detail).join('\n')
      +'\n\nGenesis manifest check: '+report.verdict+' — '
      +report.summary.pass+' pass, '+report.summary.fail+' fail, '+report.summary.skip+' skip of '+report.summary.total);
    if(report.verdict!=='PASS') process.exitCode=1;
   }
  }
 }
 else if(argv.length===3){
   const report=compareSources(...argv);
   console.log(JSON.stringify(report,null,2));
   if(report.status==='DIFFERENT') process.exitCode=1;
 }else{
   console.error(USAGE);
   process.exitCode=2;
 }
}
