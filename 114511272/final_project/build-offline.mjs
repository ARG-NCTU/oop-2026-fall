import {readFileSync, readdirSync, writeFileSync, mkdirSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import path from 'node:path';

const root = fileURLToPath(new URL('.', import.meta.url));
const read = name => readFileSync(path.join(root,name),'utf8');
// Bare specifiers let all modules share the same bundled Three.js instance.
const imports = {};
function embed(name, code) {
  const rewritten = code.replace(/(\bfrom\s*['"])(\.{1,2}\/[^'"]+)(['"])/g,
    (_, before, target, after) => before+'neon/'+path.posix.join(path.posix.dirname(name),target)+after);
  imports['neon/'+name] = 'data:text/javascript;base64,'+Buffer.from(rewritten).toString('base64');
}
for (const file of readdirSync(path.join(root,'src')).filter(f=>f.endsWith('.js'))) {
  embed('src/'+file,read('src/'+file));
}
embed('vendor/three.module.js',read('vendor/three.module.js'));
const agents=read('agents.html');
embed('gallery.js',agents.match(/<script type="module">([\s\S]*?)<\/script>/)[1]);
const gallery=agents.slice(agents.indexOf('<style>'),agents.indexOf('<script type="module">'))
  .replace('href="./"','href="#play"');
const main=read('index.html')
  .replace('<link rel="stylesheet" href="style.css">',()=>'<style id="game-css">'+read('style.css')+'</style>')
  .replace('href="agents.html"','href="#agents"');
const boot=`
<template id="gallery">${gallery}</template>
<script type="importmap">${JSON.stringify({imports})}</script>
<script type="module">
  window.addEventListener('hashchange',()=>location.reload());
  const isGallery=location.hash==='#agents';
  if(isGallery){
    document.getElementById('game-css').remove();
    document.title='特務展示｜霓虹突襲';
    document.body.replaceChildren(document.getElementById('gallery').content.cloneNode(true));
  }
  try {
    await import(isGallery?'neon/gallery.js':'neon/src/main.js');
  } catch(error) {
    document.body.textContent='無法載入遊戲，請用新版 Chrome 或 Edge 開啟。'+error.message;
    console.error(error);
  }
</script>
<!-- Three.js license
${read('vendor/THREE-LICENSE.txt')}
-->`;
const html=main.replace('<script type="module" src="src/main.js"></script>',()=>boot);
if(!html.includes('type="importmap"') || html.includes('href="style.css"')) throw Error('Unexpected page layout');
mkdirSync(path.join(root,'dist'),{recursive:true});
writeFileSync(path.join(root,'dist','NeonBreach.html'),html);
