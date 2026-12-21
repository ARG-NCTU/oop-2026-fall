import test from 'node:test';
import assert from 'node:assert/strict';
import { spawn } from 'node:child_process';
import { fileURLToPath } from 'node:url';

test('local server serves game modules and rejects traversal and writes',async t=>{
  const child=spawn(process.execPath,[fileURLToPath(new URL('../server.mjs',import.meta.url))],{env:{...process.env,PORT:'0'},stdio:['ignore','pipe','pipe'],windowsHide:true});
  t.after(()=>child.kill());
  const url=await new Promise((resolve,reject)=>{
    let text='';const timeout=setTimeout(()=>reject(new Error('Server readiness timeout')),6000);
    child.stdout.on('data',data=>{text+=data;const match=text.match(/Local: (http:\/\/127\.0\.0\.1:\d+)/);if(match){clearTimeout(timeout);resolve(match[1]);}});
    child.once('error',error=>{clearTimeout(timeout);reject(error);});
  });
  const health=await fetch(url+'/health');assert.equal(health.status,200);assert.equal((await health.json()).app,'neon-breach');
  const home=await fetch(url);assert.equal(home.status,200);assert.match(await home.text(),/NEON BREACH/);
  const module=await fetch(url+'/src/engine.js');assert.equal(module.status,200);assert.match(module.headers.get('content-type'),/javascript/);
  assert.equal((await fetch(url+'/%2e%2e%2fREADME.md')).status,403);
  assert.equal((await fetch(url+'/index.html',{method:'POST',body:'test'})).status,405);
  assert.equal((await fetch(url+'/.gitignore')).status,403);
  assert.equal((await fetch(url+'/missing-file.js')).status,404);
});
