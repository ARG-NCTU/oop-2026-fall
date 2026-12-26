import test from 'node:test';
import assert from 'node:assert/strict';
import {GRID,CELL,MAP_WIDTH,MAP_DEPTH,SPAWN,ATTACK_SPAWNS,DEFEND_SPAWNS,PRACTICE_SPAWNS,SITES,ROUTES,CRATES,OBSTACLES,cellAt,center,isOpen,findPath,zoneAt} from '../src/map.js';
import {Match,lineOfSight,moveEntity} from '../src/engine.js';
test('skyward map is 105 by 105 metres and larger than the previous 63 metre arena',()=>{assert.equal(MAP_WIDTH,105);assert.equal(MAP_DEPTH,105);assert.ok(MAP_WIDTH*MAP_DEPTH>2.5*63*63);assert.ok(GRID.every(r=>r.length===35));});
test('all team and practice spawns have clearance and a path to both sites',()=>{for(const c of [...ATTACK_SPAWNS,...DEFEND_SPAWNS,...PRACTICE_SPAWNS]){const p=center(...c);assert.ok(isOpen(...c));assert.ok(!CRATES.some(o=>Math.abs(o.x-p.x)<o.w/2+.4&&Math.abs(o.z-p.z)<o.d/2+.4));for(const site of SITES)assert.ok(findPath(p,site).length>0);}});
test('all walkable streets form one connected navigation graph',()=>{const blocked=new Set(CRATES.map(c=>{const p=cellAt(c.x,c.z);return `${p.x},${p.z}`;})),start=cellAt(SPAWN.x,SPAWN.z),queue=[start],seen=new Set([`${start.x},${start.z}`]);for(let i=0;i<queue.length;i++)for(const [dx,dz] of [[1,0],[-1,0],[0,1],[0,-1]]){const p={x:queue[i].x+dx,z:queue[i].z+dz},k=`${p.x},${p.z}`;if(isOpen(p.x,p.z)&&!blocked.has(k)&&!seen.has(k)){seen.add(k);queue.push(p);}}for(let z=0;z<GRID.length;z++)for(let x=0;x<GRID[0].length;x++)if(isOpen(x,z)&&!blocked.has(`${x},${z}`))assert.ok(seen.has(`${x},${z}`),`unreachable ${x},${z}`);});
test('four attack routes reach their named site through distinct lane waypoints',()=>{assert.equal(ROUTES.length,4);assert.equal(ROUTES.filter(r=>r.site==='A').length,2);assert.equal(ROUTES.filter(r=>r.site==='B').length,2);const signatures=new Set();for(const route of ROUTES){let from=SPAWN;for(const to of route.points){assert.ok(findPath(from,to).length>0);from=to;}const site=SITES.find(s=>s.id===route.site);assert.deepEqual(from,{x:site.x,z:site.z});signatures.add(JSON.stringify(route.points));}assert.equal(signatures.size,4);});
test('merged wall collision covers exactly the solid map cells',()=>{const walls=OBSTACLES.filter(o=>o.kind==='wall'||o.kind==='parapet');assert.ok(walls.length<70);for(let z=0;z<GRID.length;z++)for(let x=0;x<GRID[0].length;x++){const p=center(x,z),covered=walls.some(o=>Math.abs(p.x-o.x)<o.w/2&&Math.abs(p.z-o.z)<o.d/2);assert.equal(covered,!isOpen(x,z),`${x},${z}`);}});
test('cover stays on streets and never overlaps a spawn or site centre',()=>{for(const c of CRATES){const p=cellAt(c.x,c.z);assert.ok(isOpen(p.x,p.z));for(const site of SITES)assert.ok(Math.abs(site.x-c.x)>c.w/2||Math.abs(site.z-c.z)>c.d/2);}});
test('practice targets remain visible from the practice spawn',()=>{for(const p of PRACTICE_SPAWNS)assert.ok(lineOfSight({...SPAWN,y:1.65},{...center(...p),y:1.7}));});
test('named zones identify both sites, middle and attacking court',()=>{assert.equal(zoneAt(SITES[0].x,SITES[0].z),'A 花園');assert.equal(zoneAt(SITES[1].x,SITES[1].z),'B 鐘樓');assert.equal(zoneAt(SPAWN.x,SPAWN.z),'進攻方庭院');assert.equal(zoneAt(40.5,64.5),'中央廣場');});
test('AI route progress advances at waypoints and gives allies multiple approach lanes',()=>{const m=new Match({mode:'spike'});m.buyTime=0;const goals=new Set();for(const b of m.allies){const route=ROUTES[(b.id+m.round-1)%4];Object.assign(b,route.points[0]);const goal=m.goalFor(b);assert.deepEqual(goal,route.points[1]);goals.add(JSON.stringify(goal));}assert.equal(goals.size,4);});
test('island parapets prevent escape even during a large movement step',()=>{const p={...center(17,33),radius:.34};moveEntity(p,0,100);assert.ok(p.z<MAP_DEPTH-CELL);assert.ok(p.z>95);});
import {TERRACES,groundAt} from '../src/map.js';
import {wallDistance} from '../src/engine.js';
test('both ramps of every terrace support continuous movement and vertical bullet impacts',()=>{
  for(const t of TERRACES)for(const side of [1,-1]){
    const x=t.x0+1.5,z=side===1?t.z0:t.z1;
    const p={x,z,y:0,radius:.34};
    moveEntity(p,0,side*t.ramp/2);
    assert.ok(Math.abs(p.y-t.h/2)<1e-6);
    assert.ok(Math.abs(wallDistance({x,y:5,z:p.z},{x:0,y:-1,z:0})-(5-p.y))<1e-6);
    moveEntity(p,0,side*t.ramp/2);
    assert.ok(Math.abs(p.y-t.h)<1e-6);
    moveEntity(p,0,-side*t.ramp);
    assert.ok(p.y<1e-6);
  }
});
test('mid ledge rejects sideways climbing, blocks low fire and allows elevated shots',()=>{
  const p={x:59,z:56,y:0,radius:.34};
  moveEntity(p,3,0);assert.ok(p.x<60);
  for(const y of [1.6,3.2])assert.equal(lineOfSight({x:58,z:56,y},{x:67,z:56,y}),y>2.7);
});
test('jump lands back on deck and a drop falls onto the lower street',()=>{
  const m=new Match({mode:'practice'}),p=m.player;
  Object.assign(p,{x:61,z:56,y:2.7});
  m.tick(.02,{jump:true});assert.ok(p.y>2.7);
  for(let i=0;i<45;i++)m.tick(.02,{});
  assert.equal(p.y,2.7);moveEntity(p,-2,0);assert.equal(p.y,2.7);
  for(let i=0;i<40;i++)m.tick(.02,{});
  assert.equal(p.y,0);
});
test('AI can follow each route on foot with no vertical shortcuts',()=>{
  for(const route of ROUTES){
    const p={...SPAWN,y:0,radius:.4};
    for(const goal of route.points){
      const path=findPath(p,goal);assert.ok(path.length);
      for(const next of path){
        assert.ok(Math.abs(groundAt(next.x,next.z)-p.y)<1);
        moveEntity(p,next.x-p.x,next.z-p.z);
        assert.ok(Math.hypot(p.x-next.x,p.z-next.z)<.001,JSON.stringify(next));
        assert.ok(Math.abs(p.y-groundAt(next.x,next.z))<.001);
      }
    }
  }
});
test('attack courtyard cannot see straight through to central plaza',()=>{
  assert.equal(lineOfSight({...SPAWN,y:1.65},{...center(17,22),y:1.65}),false);
});
test('shots at the old head height miss a raised target while uphill aim hits',()=>{
  for(const aimed of [false,true]){
    const m=new Match({mode:'practice',random:()=>.5});
    Object.assign(m.player,{x:71,z:56,yaw:Math.PI/2,pitch:aimed?Math.atan2(2.75,6.5):0});
    Object.assign(m.bots[0],{x:64.5,z:56,y:2.7});
    m.fire();assert.equal(m.hits,Number(aimed));
  }
});
test('district blocks have varied heights and distinct landmarks',()=>{
  const walls=OBSTACLES.filter(o=>o.kind==='wall');
  assert.ok(new Set(walls.map(w=>w.h)).size>=10);
  for(const style of ['cinema','garden','observatory','works','market','loft','villa','cafe','tower'])
    assert.ok(walls.some(o=>o.style===style),style);
  assert.ok(Math.max(...walls.map(o=>o.h))-Math.min(...walls.map(o=>o.h))>5);
});
test('A van blocks at the rear but allows standing fire over its hood',()=>{
  const clear=(x,y)=>lineOfSight({x,y,z:26},{x,y,z:31});
  assert.equal(clear(19.5,1.65),false);
  assert.equal(clear(22.5,1.65),true);
  assert.equal(clear(22.5,1.1),false);
  assert.equal(clear(19.5,2.7),true);
});
test('cargo, planters and roadblocks use real collision, visibility and AI avoidance',()=>{
  for(const kind of ['freight','barrier','garden','power','kiosk','van','hood']){
    const objects=CRATES.filter(c=>c.kind===kind);
    assert.ok(objects.length>0);
    for(const c of objects){
      const start={x:c.x,z:c.z};
      assert.deepEqual(findPath(SPAWN,start),[]);
      const hit=wallDistance({...start,y:10},{x:0,y:-1,z:0});
      assert.ok(Math.abs(10-hit-groundAt(c.x,c.z)-c.h)<.001,JSON.stringify(c));
    }
  }
  const p={x:82.5,z:28,radius:.34,y:0};
  moveEntity(p,0,6);assert.ok(p.z>29&&p.z<30.3);
  assert.equal(lineOfSight({x:82.5,z:28,y:1.6},{x:82.5,z:34,y:1.6}),false);
});
