import {buildDistricts,streetCover} from './city.js';
import * as THREE from '../vendor/three.module.js';
import {SURFACES,TERRACES,groundAt,GRID,CELL,OBSTACLES,CRATES,SITES,MAP_WIDTH,MAP_DEPTH,MAP_CODE} from './map.js';
import {bevel,cylinder,finish,piece,labelTexture,instanceStatic} from './models.js';
function texture(kind){
  const c=document.createElement('canvas');c.width=c.height=512;const g=c.getContext('2d');let seed=17;const random=()=>((seed=seed*16807%2147483647)-1)/2147483646;
  g.fillStyle=kind==='paving'?'#c3bba6':kind==='roof'?'#a95d42':'#e4d2af';g.fillRect(0,0,512,512);
  if(kind==='paving'){for(let y=0;y<512;y+=64)for(let x=-64;x<512;x+=128){const offset=(y/64)%2?64:0;g.fillStyle=`hsl(38,${12+random()*10}%,${62+random()*14}%)`;g.fillRect(x+offset+2,y+2,123,59);g.strokeStyle='#817e7160';g.strokeRect(x+offset+3,y+3,121,57);}}
  if(kind==='roof'){for(let y=0;y<512;y+=32)for(let x=0;x<512;x+=32){g.fillStyle=random()>.5?'#b97050':'#9b4e39';g.fillRect(x+1,y+2,28,28);g.fillStyle='#d1946970';g.fillRect(x+3,y+3,3,26);}}
  for(let i=0;i<15000;i++){g.fillStyle=`rgba(${random()>.5?'255,250,226':'56,51,44'},${random()*.06})`;g.fillRect(random()*512,random()*512,1+random()*2,1+random()*2);}
  const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=4;return t;
}
function sign(root,title,sub,w,h,x,y,z,angle=0,bg='#263e47',accent='#eac083'){
  const m=piece(root,new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({map:labelTexture(title,sub,bg,accent),side:THREE.DoubleSide}),x,y,z);m.rotation.y=angle;return m;
}
function arch(root,x,z,width,rotation,stone){
  const group=new THREE.Group();root.add(group);group.position.set(x,0,z);group.rotation.y=rotation;
  const arc=piece(group,new THREE.TorusGeometry(width/2,.19,7,36,Math.PI),stone,0,2.7,0);arc.scale.y=.5;
  for(const side of [-1,1]){bevel(group,.32,2.7,.48,stone,side*(width/2+.12),1.35,0,.04);bevel(group,.58,.22,.65,stone,side*(width/2+.12),.12,0,.03);}
}
function roofGeometry(w,d,h=.95){
  const positions=[],uv=[];const corners=[[-w/2,0,-d/2],[w/2,0,-d/2],[w/2,0,d/2],[-w/2,0,d/2]];
  for(let i=0;i<4;i++){positions.push(...corners[(i+1)%4],...corners[i],0,h,0);uv.push(1,0,0,0,.5,1);}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(positions,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));g.computeVertexNormals();return g;
}
function rock(root,x,z,w,d,h){const g=new THREE.CylinderGeometry(.65,.35,1,7,3);const a=g.attributes.position;for(let i=0;i<a.count;i++){const y=a.getY(i);a.setXYZ(i,a.getX(i)*w*(.9+.10*Math.sin(i*13)),y*h,a.getZ(i)*d*(.9+.1*Math.cos(i*9)));}g.computeVertexNormals();return piece(root,g,finish(0x768386,.1,.95),x,-h/2-3,z);}
export function buildFacility(scene){
  const root=new THREE.Group();scene.add(root);
  const stone=finish(0xded4bb,.02,.88),cream=finish(0xf2dfb7,.02,.90),coral=finish(0xd68e78,.02,.88),sage=finish(0x9eafa0,.02,.88),yellow=finish(0xe2b574,.02,.88),blue=finish(0x71959b,.04,.8),dark=finish(0x3b525b,.22,.65),iron=finish(0x3a4648,.65,.55),wood=finish(0x80523a,.08,.9),leaf=finish(0x588166,.02,.95),leafLight=finish(0x829e66,.02,.94),clay=finish(0xb47754,.06,.85);
  const plaster=texture('plaster');for(const mat of [cream,coral,sage,yellow,blue])mat.map=plaster;
  const floorTex=texture('paving');floorTex.repeat.set(GRID[0].length,GRID.length);const paving=finish(0xffffff,.05,.9);paving.map=floorTex;
  const floor=piece(root,new THREE.PlaneGeometry(MAP_WIDTH,MAP_DEPTH),paving,MAP_WIDTH/2,-.012,MAP_DEPTH/2);floor.rotation.x=-Math.PI/2;floor.castShadow=false;
  bevel(root,MAP_WIDTH,3,MAP_DEPTH,stone,MAP_WIDTH/2,-1.56,MAP_DEPTH/2,.4);rock(root,MAP_WIDTH/2,MAP_DEPTH/2,MAP_WIDTH*.70,MAP_DEPTH*.70,19);
  const roofMat=finish(0xffffff,.1,.85);roofMat.map=texture('roof');
  buildDistricts(root,{stone,cream,coral,sage,yellow,blue,roofMat},roofGeometry);
  // Real walkable archways span the lane openings rather than blocking a route.
  arch(root,28.5,46.5,9,0,stone);arch(root,52.5,25.5,15,0,stone);
  // One mesh per solid slope, using the same endpoint heights as the simulation.
  const slate=finish(0x59616a,.08,.86),deck=finish(0xc5d2ce,.03,.91);
  deck.map=texture('paving');
  const trims=new Map(TERRACES.map(t=>[t.code,finish(t.color,.15,.48)]));
  for(const t of SURFACES){
    const {x0,x1,z0,z1,y0,y1,slope}=t,w=x1-x0,d=z1-z0,x=(x0+x1)/2,z=(z0+z1)/2;
    const length=Math.hypot(d,y1-y0),tilt=-Math.atan(slope),accent=trims.get(t.code);
    const top=new THREE.PlaneGeometry(w,length);
    const uv=top.getAttribute('uv');
    for(let i=0;i<uv.count;i++)uv.setXY(i,uv.getX(i)*w/3,uv.getY(i)*length/3);
    const slab=piece(root,top,deck,x,(y0+y1)/2,z);slab.rotation.x=tilt-Math.PI/2;
    for(const edge of [x0,x1]){
      const side=new THREE.BufferGeometry();
      side.setAttribute('position',new THREE.Float32BufferAttribute([edge,-.03,z0,edge,y0,z0,edge,y1,z1,edge,-.03,z1],3));
      side.setIndex(edge===x0?[0,2,1,0,3,2]:[0,1,2,0,2,3]);side.computeVertexNormals();piece(root,side,slate);
      const sx=edge===x0?1:-1;
      bevel(root,.17,.17,length,accent,edge+sx*.07,(y0+y1)/2-.054,z,.013).rotation.x=tilt;
      bevel(root,.07,.026,length,iron,edge+sx*.32,(y0+y1)/2+.009,z,.004).rotation.x=tilt;
      if(!slope){
        for(let k=z0+.3;k<z1;k+=3)bevel(root,.095,t.h,.23,stone,edge,t.h/2,k,.012);
        bevel(root,.10,.12,d,stone,edge,.22,z,.008);
      }
    }
    if(slope){
      const dir=Math.sign(slope);
      const stripes=new THREE.Group();root.add(stripes);
      stripes.position.set(x,(y0+y1)/2+.018,z);stripes.rotation.x=tilt;
      for(let j=-3;j<=3;j++){
        bevel(stripes,w-.85,.015,.042,slate,0,0,j*1.21,.003);
        if(j%2===0)for(const s of [-1,1])
          bevel(stripes,1.04,.019,.19,accent,s*.44,.012,j*1.21,.004).rotation.y=s*dir*.51;
      }
      const label=sign(root,t.code,'HIGH GROUND   /   +'+t.h.toFixed(1)+' M',3.5,.84,x,.03,z-dir*(d/2+.68),dir>0?Math.PI:0);
      label.rotation.order='YXZ';label.rotation.x=-Math.PI/2;
    }
  }
  for(const raw of CRATES){
    const base=groundAt(raw.x,raw.z),c=raw;
    const box=new THREE.Group();root.add(box);box.position.y=base;if(streetCover(box,c))continue;
    if(c.kind==='fountain'){
      bevel(root,c.w,c.h,c.d,stone,c.x,c.h/2,c.z,.16);bevel(root,c.w-.25,.12,c.d-.25,blue,c.x,c.h-.02,c.z,.08);
      cylinder(root,.40,.52,1.25,stone,c.x,1.35,c.z,12);cylinder(root,.90,.70,.15,stone,c.x,1.9,c.z,16);
      const water=new THREE.Mesh(new THREE.CylinderGeometry(1.18,1.18,.025,24),new THREE.MeshPhysicalMaterial({color:0x68c6cb,roughness:.12,metalness:.2,transparent:true,opacity:.72}));water.position.set(c.x,c.h+.05,c.z);root.add(water);continue;
    }
    bevel(box,c.w,c.h,c.d,wood,c.x,c.h/2,c.z,.055);for(const side of [-1,1]){for(let k=0;k<5;k++)bevel(box,.035,c.h-.10,.035,clay,c.x-c.w*.4+k*c.w*.2,c.h/2,c.z+side*(c.d/2+.005),.004);bevel(box,c.w+.025,.08,.045,iron,c.x,c.h*.25,c.z+side*c.d/2,.009);bevel(box,c.w+.025,.08,.045,iron,c.x,c.h*.8,c.z+side*c.d/2,.009);}
    if(!base&&c.h<1.5&&(c.x<30||c.x>80)){bevel(box,c.w-.08,.20,c.d-.08,clay,c.x,c.h-.03,c.z,.035);for(let k=0;k<5;k++){const shrub=piece(box,new THREE.IcosahedronGeometry(.42,1),k%2?leaf:leafLight,c.x+Math.sin(k*2.4)*c.w*.25,c.h+.15,c.z+Math.cos(k*2.4)*c.d*.25);shrub.scale.y=.65;}}
  }
  // B's striped market canopy sits above the low collision cover.
  for(const c of CRATES.filter(c=>!c.kind&&c.x>70&&c.x<92&&c.h<1.5&&!groundAt(c.x,c.z))){
    for(const side of [-1,1])cylinder(root,.035,.035,2.45,wood,c.x+side*(c.w/2-.12),1.22,c.z-c.d/2+.12,8);
    for(let i=0;i<6;i++){const mat=i%2?cream:coral;const awning=bevel(root,c.w/6+.01,.055,c.d+.15,mat,c.x-c.w/2+c.w*(i+.5)/6,2.45,c.z,.006);awning.rotation.x=.10;}
  }
  // Painted site directions on the approach cover and the new central divider.
  for(const [x,z,name,sub,paint] of [[43.5,86.9,'A   /   WEST','GARDEN    «','#ffbd65'],[64.5,86.9,'B   /   EAST','MARKET    »','#71f8d3'],[51,78.23,'MID  /  02','ARCADE   «        »   HIGH','#b8c5ff']]){
    sign(root,name,sub,2.42,.72,x,1.54,z,0,'#213844',paint);
  }
  // Bell tower and four clock faces, all seated within solid building footprints.
  const tx=64.5,tz=25.5;
  bevel(root,2.7,10.0,2.7,cream,tx,9.7,tz,.08);bevel(root,3.1,.25,3.1,stone,tx,14.75,tz,.04);
  const cone=piece(root,new THREE.ConeGeometry(2.25,2.2,4),roofMat,tx,16,tz);cone.rotation.y=Math.PI/4;
  const clockCanvas=document.createElement('canvas');clockCanvas.width=clockCanvas.height=256;const cg=clockCanvas.getContext('2d');cg.fillStyle='#e7d9b6';cg.fillRect(0,0,256,256);cg.strokeStyle='#384c50';cg.lineWidth=8;cg.beginPath();cg.arc(128,128,108,0,Math.PI*2);cg.stroke();for(let i=0;i<12;i++){const a=i*Math.PI/6;cg.lineWidth=5;cg.beginPath();cg.moveTo(128+Math.sin(a)*90,128-Math.cos(a)*90);cg.lineTo(128+Math.sin(a)*99,128-Math.cos(a)*99);cg.stroke();}cg.lineWidth=7;cg.beginPath();cg.moveTo(128,128);cg.lineTo(128,57);cg.moveTo(128,128);cg.lineTo(178,150);cg.stroke();const clockTex=new THREE.CanvasTexture(clockCanvas);clockTex.colorSpace=THREE.SRGBColorSpace;
  for(const [dx,dz,angle] of [[0,1,0],[1,0,Math.PI/2],[0,-1,Math.PI],[-1,0,-Math.PI/2]]){const clock=piece(root,new THREE.CircleGeometry(.85,32),new THREE.MeshBasicMaterial({map:clockTex}),tx+dx*1.36,12.6,tz+dz*1.36);clock.rotation.y=angle;}
  for(const site of SITES){const accent=site.id==='A'?'#f1ba79':'#77ddcf';const pad=piece(root,new THREE.PlaneGeometry(8.2,8.2),new THREE.MeshStandardMaterial({color:site.id==='A'?0xbfa386:0x8ba9a3,roughness:.9}),site.x,.012,site.z);pad.rotation.x=-Math.PI/2;pad.castShadow=false;const stamp=sign(root,site.id+' / CORE',site.id==='A'?'GIARDINO / A':'CAMPANILE / B',3.4,.85,site.x,.027,site.z,0,'#3c5054',accent);stamp.rotation.x=-Math.PI/2;}
  for(const [x,z,title,sub] of [[52.5,90,'SKYWARD QUARTER','WEST / A     MID     B / EAST'],[40.5,46,'A / GIARDINO','GARDEN ARCADE'],[72,63,'B / MERCATO','MARKET PASSAGE']]){const marker=sign(root,title,sub,3.2,.8,x,.035,z);marker.rotation.x=-Math.PI/2;}
  // Floating satellite blocks, levitation crystals, and low cloud banks around the island.
  for(const [x,z,w,d] of [[-22,18,14,12],[128,38,18,13],[-18,96,12,16],[85,-25,16,12],[140,105,12,10]]){
    rock(root,x,z,w,d,10);bevel(root,w*.75,1,d*.75,stone,x,-2.7,z,.2);bevel(root,w*.5,7,d*.48,[cream,coral,sage][Math.abs(Math.round(x))%3],x,.4,z,.06);const r=piece(root,new THREE.ConeGeometry(w*.43,1.7,4),roofMat,x,4.8,z);r.rotation.y=Math.PI/4;
    const crystal=piece(root,new THREE.OctahedronGeometry(1.4,0),new THREE.MeshBasicMaterial({color:0x86e6e8}),x,-12,z);crystal.scale.y=2;
  }
  const cloudMat=new THREE.MeshBasicMaterial({color:0xe7f2ed,transparent:true,opacity:.58,depthWrite:false});
  for(let i=0;i<26;i++){const a=i*2.39996,r=73+(i%4)*13,x=MAP_WIDTH/2+Math.cos(a)*r,z=MAP_DEPTH/2+Math.sin(a)*r;const cloud=piece(root,new THREE.SphereGeometry(1,12,8),cloudMat,x,-13-(i%3)*3,z);cloud.scale.set(13+i%5,2,7+i%4);cloud.castShadow=false;}
  instanceStatic(root);return root;
}
export function skyTexture(){const c=document.createElement('canvas');c.width=4;c.height=512;const g=c.getContext('2d'),gradient=g.createLinearGradient(0,0,0,512);gradient.addColorStop(0,'#3d779d');gradient.addColorStop(.48,'#a8d4df');gradient.addColorStop(.76,'#e7eee5');gradient.addColorStop(1,'#a3bfce');g.fillStyle=gradient;g.fillRect(0,0,4,512);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return t;}



