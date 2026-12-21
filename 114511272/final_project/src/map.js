export const CELL=3;
export const MAP_NAME='浮城街區';
export const MAP_CODE='SKYWARD QUARTER';
const SIZE=35,layout=Array.from({length:SIZE},()=>Array(SIZE).fill('#'));
function street(x1,z1,x2,z2){for(let z=z1;z<=z2;z++)for(let x=x1;x<=x2;x++)layout[z][x]='.';}
function building(x1,z1,x2,z2){for(let z=z1;z<=z2;z++)for(let x=x1;x<=x2;x++)layout[z][x]='#';}
// A northern defender spine, two sites, asymmetric main lanes and a contested middle.
street(11,1,23,5);street(5,5,14,7);street(20,5,30,7);street(15,4,19,11);
street(3,7,11,13);street(24,7,31,13);
street(3,12,5,26);street(2,23,8,28);street(7,27,14,30);
street(28,12,31,25);street(25,24,32,28);street(20,28,28,30);
street(12,28,22,33);street(15,23,19,30);
street(12,15,22,24);street(14,10,20,16);
street(9,11,14,14);street(8,13,10,18);street(10,17,13,19);
street(21,10,25,13);street(23,12,25,20);street(21,18,25,20);
// Doglegs, a market island and split arches interrupt long, unbroken sightlines.
building(3,18,3,21);building(29,19,31,20);street(27,17,28,22);street(27,21,31,23);
building(15,17,17,19);building(17,11,18,12);building(6,9,7,9);building(27,10,28,10);
// Stagger the two approaches and open small, offset pockets behind the corners.
street(2,11,3,23);street(3,18,3,21);building(4,19,5,20);
street(5,19,7,22);street(6,16,7,19);building(5,17,5,18);
street(1,9,2,10);street(1,8,1,9);street(6,24,10,25);street(10,23,10,24);
street(30,19,31,20);building(28,15,29,16);street(26,14,27,17);
street(32,12,33,16);street(32,11,32,12);building(32,14,32,14);street(23,22,25,23);
building(28,25,29,26);building(25,9,25,10);
building(16,24,17,25);building(18,18,18,19);building(14,21,14,22);
street(20,25,21,26);street(21,14,21,14);street(10,20,10,21);street(11,21,11,21);
building(13,12,13,13);building(18,6,18,7);
// Reclaim former building footprints for street furniture with independent hit boxes.
street(6,9,7,9);street(27,10,28,10);street(14,21,14,22);street(18,6,18,7);
export const GRID=layout.map(row=>row.join(''));
export const MAP_WIDTH=SIZE*CELL,MAP_DEPTH=SIZE*CELL;
export const center=(gx,gz)=>({x:(gx+.5)*CELL,z:(gz+.5)*CELL});
export const SPAWN=center(17,31);
export const ATTACK_SPAWNS=[[17,31],[15,32],[19,32],[14,31],[20,31]];
export const DEFEND_SPAWNS=[[17,3],[7,6],[28,6],[14,10],[23,10]];
export const BOT_SPAWNS=DEFEND_SPAWNS;
export const PRACTICE_SPAWNS=[[15,28],[16,28],[17,28],[18,28],[19,28]];
export const SITES=[{id:'A',...center(8,10),radius:5.4},{id:'B',...center(29,11),radius:5.4}];
export const ROUTES=[
  {name:'西巷 → A 要道',site:'A',points:[[10,29],[4,25],[3,17],[3,11],[8,10]]},
  {name:'中庭 → A 拱廊',site:'A',points:[[15,26],[13,21],[13,16],[10,13],[8,10]]},
  {name:'東街 → B 要道',site:'B',points:[[25,29],[30,25],[30,21],[30,17],[30,13],[29,11]]},
  {name:'中庭 → B 市集',site:'B',points:[[19,26],[20,23],[20,17],[20,13],[24,13],[29,11]]},
].map(r=>({...r,points:r.points.map(p=>center(...p))}));
// Each raised route is a continuous solid with two sloped ends and a level deck.
export const TERRACES=[
  {name:'西巷哨台',code:'A / WEST',x0:6,x1:12,z0:36,z1:72,h:2.4,ramp:9,color:0xe99a4a},
  {name:'中庭高台',code:'MID',x0:60,x1:66,z0:42,z1:75,h:2.7,ramp:9,color:0x90a4ef},
  {name:'東街露台',code:'B / EAST',x0:90,x1:96,z0:36,z1:72,h:2.1,ramp:9,color:0x42c6ad},
];
export const SURFACES=TERRACES.flatMap(t=>{
  const a=t.z0+t.ramp,b=t.z1-t.ramp;
  return [[t.z0,a,0,t.h],[a,b,t.h,t.h],[b,t.z1,t.h,0]].map(([z0,z1,y0,y1])=>
    ({...t,z0,z1,y0,y1,slope:(y1-y0)/(z1-z0)}));
});
export function groundAt(x,z){
  for(const t of TERRACES)if(x>=t.x0&&x<t.x1&&z>=t.z0&&z<t.z1)
    return t.h*Math.min(1,(z-t.z0)/t.ramp,(t.z1-z)/t.ramp);
  return 0;
}
export const ZONES=[
  {name:'防守方廣場',label:'DEFENDER',x1:11,z1:1,x2:23,z2:5,color:'#8dc9f2'},
  {name:'A 花園',label:'A GARDEN',x1:3,z1:7,x2:11,z2:13,color:'#e9b774'},
  {name:'B 鐘樓',label:'B TOWER',x1:24,z1:7,x2:31,z2:13,color:'#81dfca'},
  {name:'中央廣場',label:'MID PLAZA',x1:12,z1:15,x2:22,z2:24,color:'#c8b6f4'},
  {name:'A 拱廊',label:'A ARCH',x1:8,z1:11,x2:14,z2:18,color:'#e9b774'},
  {name:'B 市集',label:'B MARKET',x1:21,z1:10,x2:25,z2:20,color:'#81dfca'},
  {name:'西巷',label:'WEST LANE',x1:2,z1:14,x2:8,z2:28,color:'#e9b774'},
  {name:'東街',label:'EAST LANE',x1:27,z1:14,x2:32,z2:28,color:'#81dfca'},
  {name:'進攻方庭院',label:'ATTACKER',x1:12,z1:28,x2:22,z2:33,color:'#91d8d3'},
];
export function zoneAt(x,z){const deck=TERRACES.find(t=>x>=t.x0&&x<t.x1&&z>=t.z0&&z<t.z1);if(deck)return deck.name;const p=cellAt(x,z);return ZONES.find(a=>p.x>=a.x1&&p.x<=a.x2&&p.z>=a.z1&&p.z<=a.z2)?.name||'連接通道';}
export const CRATES=[
  {x:19.5,z:28.5,w:3,d:2.38,h:2.52,kind:'van'},
  {x:22.5,z:28.5,w:3,d:2.38,h:1.46,kind:'hood'},
  {x:43.5,z:64.5,w:2.38,d:3,h:2.52,kind:'van',turn:true},
  {x:43.5,z:67.5,w:2.38,d:3,h:1.46,kind:'hood',turn:true},
  {x:82.5,z:31.5,w:3,d:2.45,h:2.65,kind:'freight'},
  {x:85.5,z:31.5,w:3,d:2.45,h:2.65,kind:'freight'},
  {x:55.5,z:19.5,w:2.7,d:2.7,h:2.45,kind:'power'},
  {x:55.5,z:22.5,w:2.7,d:1.18,h:1.2,kind:'barrier'},
  {x:34.5,z:19.5,w:2.95,d:1.08,h:1.26,kind:'barrier'},
  {x:70.5,z:16.5,w:2.7,d:2.5,h:2.3,kind:'freight'},
  {x:13.5,z:34.5,w:2.9,d:1.38,h:1.31,kind:'garden'},
  {x:91.5,z:25.5,w:2.9,d:1.16,h:1.27,kind:'barrier'},
  {x:46.5,z:10.5,w:2.5,d:2.5,h:1.27,kind:'garden'},
  {kind:'barrier',x:7.5,z:55.5,w:2.5,d:2.7,h:1.22},
  {kind:'power',x:10.5,z:49.5,w:2.4,d:2.4,h:2.15},
  {kind:'freight',x:91.5,z:58.5,w:2.4,d:2.4,h:2.15},
  {kind:'barrier',x:61.5,z:61.5,w:2.4,d:2.5,h:1.28},
  {kind:'power',x:43.5,z:85.5,w:2.7,d:2.6,h:2.45},
  {kind:'freight',x:64.5,z:85.5,w:2.7,d:2.6,h:2.45},
  {kind:'kiosk',x:22.5,z:40.5,w:2.5,d:2.5,h:2.3},
  {kind:'power',x:79.5,z:37.5,w:2.7,d:2.7,h:2.3},
  {kind:'power',x:55.5,z:43.5,w:2.7,d:2.7,h:2.35},
  {kind:'garden',x:25.5,z:34.5,w:2.4,d:2.4,h:1.35},
  {kind:'garden',x:13.5,z:46.5,w:2.1,d:2.1,h:1.35},
  {x:10.5,z:76.5,w:2.0,d:2.0,h:1.2},
  {kind:'barrier',x:40.5,z:67.5,w:2.1,d:2.1,h:1.35},
  {kind:'barrier',x:64.5,z:52.5,w:2.0,d:2.0,h:1.35},
  {x:73.5,z:49.5,w:2.1,d:2.1,h:1.35},
  {kind:'barrier',x:94.5,z:49.5,w:2.2,d:2.2,h:1.35},
  {kind:'barrier',x:85.5,z:34.5,w:2.2,d:2.2,h:1.35},
  {x:82.5,z:76.5,w:2.0,d:2.0,h:1.35},
  {x:55.5,z:67.5,w:3.0,d:3.0,h:1.1,kind:'fountain'},
];
export function isOpen(gx,gz){return gz>=0&&gz<SIZE&&gx>=0&&gx<SIZE&&GRID[gz][gx]==='.';}
export function cellAt(x,z){return {x:Math.floor(x/CELL),z:Math.floor(z/CELL)};}
// Long island perimeter blocks are split into independently styled lots.
function lot(x,z,w,d){
  const seed=(x*31+z*17+w*13+d*5);
  let style=x<12?['villa','cafe','garden'][seed%3]:x>=23?['works','market','loft'][seed%3]:['loft','villa','cafe','works'][seed%4];
  if(x===15&&z===17)style='observatory';
  if(x===16&&z===24)style='cinema';
  if(x===12&&z===25)style='cafe';
  if(x===20&&z===27)style='works';
  if(x===6&&z===14||x===1&&z===5)style='garden';
  if(x===28&&z===15||x===28&&z===25)style='market';
  if(x===20&&z===8)style='tower';
  if(x===5&&z===17||x===1&&z===16||x===12&&z===8)style='villa';
  if(x===8&&z===19)style='cafe';
  if(x===22&&z===25||x===31&&z===5)style='loft';
  const h=({observatory:8.6,cinema:7.4,tower:9.4,garden:4.4,cafe:4.1,works:5.3,market:4.8,loft:9.5,villa:6.6})[style]+(seed%5)*.28;
  return {x:(x+w/2)*CELL,z:(z+d/2)*CELL,w:w*CELL,d:d*CELL,h,kind:'wall',style,seed};
}
export function makeObstacles(){
  const walls=[{x:MAP_WIDTH/2,z:CELL/2,w:MAP_WIDTH,d:CELL,h:1.35},{x:MAP_WIDTH/2,z:MAP_DEPTH-CELL/2,w:MAP_WIDTH,d:CELL,h:1.35},{x:CELL/2,z:MAP_DEPTH/2,w:CELL,d:MAP_DEPTH-2*CELL,h:1.35},{x:MAP_WIDTH-CELL/2,z:MAP_DEPTH/2,w:CELL,d:MAP_DEPTH-2*CELL,h:1.35}].map(o=>({...o,kind:'parapet'}));
  const seen=Array.from({length:SIZE},()=>Array(SIZE).fill(false));
  for(let z=1;z<SIZE-1;z++)for(let x=1;x<SIZE-1;x++){
    if(seen[z][x]||GRID[z][x]!== '#')continue;let w=1,d=1;while(x+w<SIZE-1&&!seen[z][x+w]&&GRID[z][x+w]==='#')w++;
    while(z+d<SIZE-1&&Array.from({length:w},(_,i)=>!seen[z+d][x+i]&&GRID[z+d][x+i]==='#').every(Boolean))d++;
    for(let dz=0;dz<d;dz++)for(let dx=0;dx<w;dx++)seen[z+dz][x+dx]=true;
    for(let i=0;i<w;i+=5)for(let j=0;j<d;j+=5)
      walls.push(lot(x+i,z+j,Math.min(5,w-i),Math.min(5,d-j)));
  }
  return walls.concat(CRATES.map(c=>({...c,h:c.h+groundAt(c.x,c.z),kind:c.kind||'crate'})));
}
export const OBSTACLES=makeObstacles();
const crateCells=new Set(CRATES.map(c=>{const p=cellAt(c.x,c.z);return p.z*SIZE+p.x;}));
export function findPath(from,to){
  const start=cellAt(from.x,from.z),goal=cellAt(to.x,to.z);if(!isOpen(start.x,start.z)||!isOpen(goal.x,goal.z)||crateCells.has(goal.z*SIZE+goal.x))return [];
  const key=(x,z)=>z*SIZE+x,queue=[start],previous=new Map([[key(start.x,start.z),null]]);let found=null;
  for(let i=0;i<queue.length;i++){const p=queue[i];if(p.x===goal.x&&p.z===goal.z){found=p;break;}
    for(const [dx,dz] of [[1,0],[-1,0],[0,1],[0,-1]]){const n={x:p.x+dx,z:p.z+dz},k=key(n.x,n.z);if(isOpen(n.x,n.z)&&!crateCells.has(k)&&!previous.has(k)&&(!dx||groundAt((p.x+.5)*CELL,(p.z+.5)*CELL)===groundAt((n.x+.5)*CELL,(n.z+.5)*CELL))){previous.set(k,p);queue.push(n);}}
  }
  if(!found)return [];const result=[];while(previous.get(key(found.x,found.z))){result.push(center(found.x,found.z));found=previous.get(key(found.x,found.z));}return result.reverse();
}






