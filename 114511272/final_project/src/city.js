import * as T from '../vendor/three.module.js';
import {bevel as block,cylinder as drum,finish,piece} from './models.js';
import {CELL,GRID,OBSTACLES,groundAt} from './map.js';

const limestone=finish(0xf4dfba),ink=finish(0x192f3a),gold=finish(0xf0ae45,.4),teal=finish(0x147575),
  glass=finish(0x285466,.42,.22),copper=finish(0xb95a38,.34),leaf=finish(0x366843),lime=finish(0x8caa51),
  steel=finish(0x465463,.56),concrete=finish(0xa09f95),red=finish(0xc84436),indigo=finish(0x404161),
  sea=finish(0x409b9e,.48,.29),rubber=finish(0x1e242b),white=finish(0xf1eee3),ochre=finish(0xd58a37);
const mint=new T.MeshBasicMaterial({color:0x7bffe1}),rose=new T.MeshBasicMaterial({color:0xff8666});
const foliage=new T.IcosahedronGeometry(1,1),panels=new Map();
function local(parent,x,y,z,angle=0){
  const g=new T.Group();g.position.set(x,y,z);g.rotation.y=angle;parent.add(g);return g;
}
function board(g,title,w,h,y,z,bg='#132f39',fg='#ffdd8c'){
  const key=title+bg+fg;
  if(!panels.has(key)){
    const c=document.createElement('canvas');c.width=512;c.height=128;
    const ctx=c.getContext('2d');ctx.fillStyle=bg;ctx.fillRect(0,0,512,128);
    ctx.strokeStyle=fg;ctx.lineWidth=3;ctx.strokeRect(7,7,498,114);
    ctx.fillStyle=fg;ctx.font='900 72px Segoe UI, sans-serif';ctx.textAlign='center';
    ctx.fillText(title,256,89,456);
    const map=new T.CanvasTexture(c);map.colorSpace=T.SRGBColorSpace;map.anisotropy=4;
    panels.set(key,new T.MeshBasicMaterial({map}));
  }
  const m=piece(g,new T.PlaneGeometry(w,h),panels.get(key),0,y,z);m.castShadow=false;
}
function bush(g,x,y,z,r,i){
  const m=piece(g,foliage,i%2?leaf:lime,x,y,z);m.scale.set(r,r*.81,r*.95);
}
function canopy(g,y,cloth,width=3){
  for(let i=0;i<7;i++){
    const x=width*((i+.5)/7-.5),mat=i%2?limestone:cloth;
    block(g,width/7,.07,.82,mat,x,y,.39,.009).rotation.x=.31;
    block(g,width/7,.18,.07,mat,x,y-.18,.76,.024);
  }
}
function facade(g,style,h,n,upperOnly){
  const band=(y,mat=limestone)=>block(g,3,.15,.17,mat,0,y,.056,.012);
  const pane=(w,d,y,mat=glass)=>block(g,w,d,.067,mat,0,y,.025,.012);
  const upright=(x,y,height,mat)=>block(g,.092,height,.123,mat,x,y,.081,.009);
  if(style==='villa'||style==='tower'){
    band(3.08);
    for(let y=1.73;y<h-.84;y+=3.08){
      if(y<2&&n%3===0){pane(1.33,2.36,1.18,copper);block(g,.07,2.28,.099,gold,0,1.15,.05);continue;}
      pane(1.02,1.51,y);upright(0,y,1.5,limestone);
      block(g,1.55,.12,.24,limestone,0,y-.8,.09);
      for(const sign of [-1,1])block(g,.39,1.52,.095,teal,sign*.737,y,.07,.012);
      if(y>3&&!upperOnly&&n%2){
        block(g,1.96,.21,.62,limestone,0,y-.84,.28);
        block(g,1.95,.06,.06,ink,0,y-.29,.56);
        for(let j=-3;j<=3;j++)block(g,.036,.54,.036,ink,j*.293,y-.56,.56);
      }
    }
  }else if(style==='cafe'||style==='market'){
    const fabric=style==='market'?red:teal;
    pane(2.59,2.49,1.31,n%3?glass:ink);
    for(const x of [-1.25,-.46,.46,1.25])upright(x,1.32,2.57,limestone);
    if(n%3){
      block(g,2.64,.56,.155,fabric,0,.28,.07);
      for(let i=-2;i<=2;i++)block(g,.25,.24+i*i*.042,.08,n%2?gold:limestone,i*.433,.89,.083);
    }
    band(h-.22,fabric);
    if(!upperOnly)canopy(g,2.98,fabric);
    if(n%3===1)board(g,style==='market'?'MERCATO':'CAFFÈ',2.52,.61,3.64,.105);
    else for(const x of [-1,1])block(g,.39,.45,.135,fabric,x,3.62,.083);
  }else if(style==='garden'||style==='loft'){
    const greenhouse=style==='garden',frame=greenhouse?teal:steel;
    pane(2.96,h-.62,h/2,greenhouse?sea:glass);
    for(let i=-2;i<=2;i++)upright(i*.7,h/2,h-.36,frame);
    for(let j=1;j<=3;j++)band(h*j/4,frame);
    if(greenhouse){
      block(g,2.98,.78,.18,teal,0,.39,.085);
      for(let i=0;i<7;i++)bush(g,-1.24+i*.39,.69+.28*Math.cos(n+i),.023,.26,i);
      if(n%4===0)board(g,'FLORA',2.09,.56,2.73,.17);
    }else if(n%2)block(g,.12,h-.38,.21,gold,1.36,h/2,.11);
  }else if(style==='works'){
    band(.43,ink);band(3.34,steel);
    if(n%3){
      pane(2.76,2.97,1.5,steel);
      for(let i=0;i<10;i++)block(g,2.72,.052,.083,ink,0,.21+i*.29,.07,.006);
      if(n%2)board(g,'B  /  07',1.81,.51,1.69,.14,'#e49937','#172c38');
    }else{
      for(let i=0;i<3;i++)drum(g,.117,.117,h-.12,i===2?gold:steel,-1+i*.32,h/2,.093);
      block(g,1.18,2.32,.13,ink,.55,1.16,.085);
      block(g,.79,.25,.075,mint,.55,2.02,.16);
    }
    pane(2.54,1.07,4.21);for(let i=-2;i<=2;i++)upright(i*.46,4.21,1.1,ink);
  }else{
    const cinema=style==='cinema',light=cinema?rose:mint;
    pane(2.52,h-1.7,h/2+.24,ink);
    for(const x of [-1.28,1.28]){
      upright(x,h/2,h-.29,gold);
      block(g,.07,h-2,.085,light,x*.88,h/2+.23,.073,.012);
    }
    band(3.02,gold);band(h-.52,gold);
    for(let i=-1;i<=1;i++)block(g,.25,2.1-Math.abs(i)*.66,.17,cinema?copper:teal,i*.37,h-2,.105);
    if(!cinema){
      const disc=drum(g,.72,.72,.13,teal,0,1.62,.12,24);disc.rotation.x=Math.PI/2;
      piece(g,new T.TorusGeometry(.55,.031,6,24),gold,0,1.62,.21);
      block(g,.08,1.52,.06,mint,0,1.62,.219).rotation.z=.7;
    }
  }
}
function roof(g,o,roofMat,roofGeometry){
  const {w,d,h,style}=o;
  if(style==='garden'){
    const angle=Math.atan2(1.25,w/2),length=Math.hypot(w/2,1.25);
    for(const s of [-1,1]){
      const wing=local(g,s*w/4,h+.6,0);wing.rotation.z=-s*angle;
      block(wing,length,.12,d,sea,0,0,0);
      for(let k=0;k<=d;k+=1.5)block(wing,length,.18,.082,teal,0,0,k-d/2);
    }
    for(const s of [-1,1]){
      const tri=new T.BufferGeometry();tri.setAttribute('position',new T.Float32BufferAttribute([-s*w/2,h,0,s*w/2,h,0,0,h+1.25,0],3));tri.computeVertexNormals();piece(g,tri,sea,0,0,s*d/2);
    }
  }else if(['villa','tower','cafe'].includes(style)){
    piece(g,roofGeometry(w+.31,d+.31,style==='villa'?1.68:.83),roofMat,0,h,0);
    if(style==='villa'){block(g,.58,2,.69,copper,w*.25,h+.81,0);block(g,.74,.22,.85,limestone,w*.25,h+1.82,0);}
  }else if(style==='observatory'){
    for(const side of [-1,1]){
      const mural=local(g,0,5.047,side*(d/2+.225),side===1?0:Math.PI);
      piece(mural,new T.CircleGeometry(1.29,32),indigo,0,0,0);
      for(const radius of [1.28,.97,.72])piece(mural,new T.TorusGeometry(radius,.024,6,40),gold,0,0,.018);
      piece(mural,new T.CircleGeometry(.36,24),gold,0,0,.043);
      for(let i=0;i<12;i++){
        const a=i*Math.PI/6;
        piece(mural,new T.CircleGeometry(i%3===0?.094:.046,8),mint,Math.cos(a)*.97,Math.sin(a)*.97,.044);
      }
      const orbit=piece(mural,new T.TorusGeometry(1.74,.036,6,44),limestone,0,0,.061);
      orbit.scale.y=.275;orbit.rotation.z=.427;
    }
    drum(g,3.78,4.04,.52,gold,0,h+.18,0,32);
    piece(g,new T.SphereGeometry(3.7,32,16,0,Math.PI*2,0,Math.PI/2),teal,0,h+.39,0);
    for(let i=0;i<6;i++)piece(g,new T.TorusGeometry(3.71,.048,6,32,Math.PI),gold,0,h+.39,0).rotation.y=i*Math.PI/6;
    drum(g,.34,.65,.6,gold,0,h+4,0);drum(g,.043,.089,2,ink,0,h+5,0);
    piece(g,new T.OctahedronGeometry(.68),mint,0,h+6,0);
  }else if(style==='works'){
    for(const s of [-1,1]){
      const x=s*w*.21,y=h+(s===1?1.53:1);
      drum(g,.331,.42,(y-h)*2,steel,x,y,0);
      drum(g,.391,.391,.27,gold,x,2*y-h-.42,0);
      drum(g,.476,.476,.145,ink,x,2*y-h,0);
    }
  }else if(style==='cinema'){
    for(let i=0;i<3;i++)block(g,w-i*1.45,.61,d-i*.84,indigo,0,h+.29+i*.6,0);
    for(const s of [-1,1]){
      const front=local(g,0,0,s*d/2,s===1?0:Math.PI);
      block(front,5.93,.94,.61,ink,0,3.87,.27);
      for(const y of [3.38,4.36])block(front,5.97,.085,.7,rose,0,y,.31);
      board(front,'★   L U M A   ★',5.68,.88,3.87,.593,'#322034','#ffdf93');
      for(const x of [-1.83,0,1.83])block(front,.112,2.15,.096,gold,x,1.19,.13);
    }
  }else{
    block(g,w+.22,.23,d+.22,ink,0,h+.07,0);
    block(g,w*.56,.95,d*.48,style==='market'?red:steel,0,h+.5,0);
  }
}
export function buildDistricts(root,materials,roofGeometry){
  const {stone,cream,coral,sage,yellow,blue,roofMat}=materials;
  const fronts={observatory:indigo,cinema:indigo,villa:coral,cafe:cream,market:yellow,works:blue,garden:sage,loft:steel,tower:cream};
  for(const o of OBSTACLES){
    if(o.kind==='parapet'){block(root,o.w,o.h,o.d,stone,o.x,o.h/2,o.z);continue;}
    if(o.kind!=='wall')continue;
    const g=local(root,o.x,0,o.z),{w,h,d,style}=o;
    const finishMat=style==='villa'?[coral,sage,cream][o.seed%3]:
      style==='cafe'?[cream,yellow,sage][o.seed%3]:fronts[style];
    block(g,w,h,d,finishMat,0,h/2,0,.034);
    block(g,w+.14,.23,d+.14,style==='works'?ink:stone,0,h-.115,0);
    block(g,w+.08,.22,d+.08,concrete,0,.11,0);
    roof(g,o,roofMat,roofGeometry);
    for(const [dx,dz,angle] of [[0,1,0],[0,-1,Math.PI],[1,0,Math.PI/2],[-1,0,-Math.PI/2]]){
      const span=dx?d:w;
      for(let a=(CELL-span)/2;a<span/2;a+=CELL){
        const x=dx*w/2+dz*a,z=dz*d/2-dx*a;
        const bx=o.x+x+dx*1.5,bz=o.z+z+dz*1.5;
        const i=Math.floor(bx/CELL),j=Math.floor(bz/CELL);
        if(GRID[j]?.[i]!=='.')continue;
        facade(local(g,x,0,z,angle),style,h,i+j,groundAt(bx,bz)>.3);
      }
    }
  }
}

// Local +X points from the van body to the hood. Two pieces allow different shot heights.
export function streetCover(parent,c){
  const {kind,w,h,d}=c;
  if(!['van','hood','barrier','garden','freight','power','kiosk'].includes(kind))return false;
  const g=local(parent,c.x,0,c.z,c.turn?-Math.PI/2:0);
  if(kind==='van'||kind==='hood'||kind==='freight'&&c.z===31.5){
    const long=kind==='freight'?1.52:1.54;
    for(const s of [-1,1])for(const x of [-.93,0,.93])
      block(g,.68,.009,.084,limestone,x,.015,s*long,.002);
  }
  if(kind==='van'||kind==='hood'){
    const cab=kind==='hood',paint=c.turn?ochre:teal;
    block(g,3,.37,2.34,rubber,0,.33,0,.065);
    block(g,3,h-.41,2.36,paint,0,(h+.41)/2,0,.095);
    block(g,2.98,.118,2.36,limestone,0,h-.071,0,.046);
    for(const s of [-1,1]){
      const wheelX=cab?.65:-.7;
      for(const [r,depth,z,mat] of [[.49,.21,1.126,rubber],[.285,.047,1.239,steel],[.145,.05,1.26,limestone]])
        drum(g,r,r,depth,mat,wheelX,.49,s*z,20).rotation.x=Math.PI/2;
      block(g,2.96,.125,.053,limestone,0,1.1,s*1.18);
      if(cab){
        block(g,.105,.26,.49,white,1.49,1.01,s*.74);
        block(g,.057,.37,.18,gold,1.52,.92,s*1.02);
      }else{
        block(g,1.01,.73,.07,glass,.89,1.914,s*1.17);
        block(g,.39,.07,.075,ink,.59,1.353,s*1.18);
        block(g,.074,1.84,.069,ink,.263,1.424,s*1.161);
        block(g,.07,.64,.23,red,-1.48,.96,s*.97);
        const side=local(g,-.624,0,s*1.195,s<0?Math.PI:0);
        board(side,'VIA  08',1.49,.48,1.78,.01);
      }
    }
    if(cab){
      block(g,.108,.32,2.36,ink,1.49,.45,0);
      for(let i=0;i<4;i++)block(g,.05,.048,1.04,ink,1.493,.85+i*.084,0);
      block(g,2.38,.029,1.89,paint,.025,1.456,0);
    }else{
      block(g,.08,.78,2.06,glass,1.479,1.914,0);
      block(g,.072,1.82,.065,ink,-1.488,1.42,0);
      for(const s of [-1,1])block(g,.074,.66,.91,glass,-1.48,1.82,s*.516);
    }
  }else if(kind==='barrier'){
    block(g,w,h,d,concrete,0,h/2,0,.124);
    block(g,w+.024,.195,d+.024,ink,0,h-.236,0,.023);
    block(g,w+.019,.157,d+.019,limestone,0,.109,0,.023);
    for(const s of [-1,1])for(let i=-2;i<=2;i++)
      block(g,.223,.192,.024,gold,i*w/5,h-.236,s*(d/2+.023),.006).rotation.z=-.45;
    for(const x of [-w*.31,w*.31])block(g,.21,.11,d+.015,steel,x,h*.43,0,.011);
  }else if(kind==='garden'){
    block(g,w,h-.14,d,limestone,0,(h-.14)/2,0,.075);
    block(g,w+.019,.221,d+.019,teal,0,.27,0);
    block(g,w,.163,d,copper,0,h-.086,0,.04);
    for(let i=0;i<9;i++){
      const x=(i-4)*w*.098,z=.21*Math.cos(i*4.2);
      bush(g,x,h+.037,z,.274,i);
      if(i%2){const flower=piece(g,foliage,i%3?rose:gold,x,h+.255,z);flower.scale.setScalar(.094);}
    }
  }else if(kind==='freight'){
    const paint=c.z>70?teal:c.z>40?ochre:copper;
    block(g,w-.05,h,d-.05,paint,0,h/2,0,.06);
    for(const s of [-1,1]){
      for(let i=0;i<8;i++)block(g,.092,h-.17,.067,paint,w*(i-3.5)/8,h/2,s*(d/2-.013),.012);
      for(const x of [-1,1])block(g,.134,h,.134,ink,x*(w/2-.067),h/2,s*(d/2-.067));
      for(const y of [.086,h-.086])block(g,w,.17,.124,steel,0,y,s*(d/2-.061));
      for(const z of [-.27,0,.27])block(g,.11,h-.22,.065,steel,s*(w/2-.038),h/2,d*z);
      for(const x of [-1,1])block(g,.36,.124,.039,gold,x*(w/2-.313),h-.32,s*(d/2+.024));
    }
    if(c.z<80)board(g,'NB  /  04',1.294,.376,h*.61,d/2+.032);
  }else if(kind==='power'){
    block(g,w,h,d,steel,0,h/2,0,.119);
    for(const y of [.11,h-.11])block(g,w+.024,.22,d+.024,ink,0,y,0,.044);
    for(let i=0;i<4;i++){
      const span=i%2?d:w,face=local(g,0,0,0,i*Math.PI/2),depth=(i%2?w:d)/2;
      for(const x of [-1,1]){
        block(face,.153,h-.37,.078,gold,x*(span/2-.207),h/2,depth-.017);
        block(face,.057,h-.58,.066,ink,x*(span/2-.46),h/2,depth-.017);
      }
      for(let k=0;k<4;k++)block(face,span*.52,.08,.048,ink,0,.415+k*.143,depth+.002);
      block(face,span*.45,.091,.048,mint,0,h-.39,depth+.002);
      if(c.z<80)board(face,'⚡   POWER',span*.52,.351,h*.597,depth+.031);
    }
  }else{
    block(g,w,h,d,teal,0,h/2,0,.066);
    for(let i=0;i<4;i++){
      const side=local(g,0,0,0,i*Math.PI/2);
      block(side,w-.22,1,.06,glass,0,1.356,d/2);
      for(let j=-1;j<=1;j++)block(side,.064,1,.073,limestone,j*.598,1.356,d/2+.04);
      board(side,'FIORI',1.66,.395,.537,d/2+.032);
    }
    block(g,w+.11,.261,d+.11,copper,0,h-.133,0,.062);
  }
  return true;
}

