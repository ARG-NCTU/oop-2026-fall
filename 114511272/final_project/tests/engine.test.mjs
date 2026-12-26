import test from 'node:test';
import assert from 'node:assert/strict';
import { Weapon,Player,Match,WEAPONS,rayBox,raySphere,lineOfSight,wallDistance,moveEntity } from '../src/engine.js';
import { GRID,SPAWN,BOT_SPAWNS,CRATES,CELL,OBSTACLES,isOpen,findPath,center } from '../src/map.js';

const steady=()=>.5;
function arena(){const m=new Match({mode:'practice',random:steady});m.player.x=SPAWN.x;m.player.z=SPAWN.z;m.player.yaw=0;m.player.pitch=0;for(const bot of m.bots)bot.health=0;const b=m.bots[0];b.health=100;b.x=SPAWN.x;b.z=SPAWN.z-6;return m;}
test('map is rectangular and spawns are navigable',()=>{assert.equal(GRID.length,35);for(const r of GRID)assert.equal(r.length,35);assert.ok(isOpen(Math.floor(SPAWN.x/CELL),Math.floor(SPAWN.z/CELL)));for(const spawn of BOT_SPAWNS)assert.ok(isOpen(...spawn));});
test('all bot positions can reach the player without passing low cover',()=>{for(const spawn of BOT_SPAWNS){const path=findPath(center(...spawn),SPAWN);assert.ok(path.length>0);for(const p of path){assert.ok(isOpen(Math.floor(p.x/CELL),Math.floor(p.z/CELL)));assert.ok(!CRATES.some(c=>c.x===p.x&&c.z===p.z));}}});
test('weapon cannot fire during cooldown or with an empty magazine',()=>{const w=new Weapon(WEAPONS.pistol);assert.ok(w.fire());assert.equal(w.ammo,11);assert.equal(w.fire(),false);w.tick(.3);assert.ok(w.fire());w.ammo=0;w.tick(1);assert.equal(w.fire(),false);});
test('reload completes once, transferring only missing rounds',()=>{const w=new Weapon(WEAPONS.rifle);w.ammo=19;w.reserve=4;assert.ok(w.reload());assert.equal(w.fire(),false);w.tick(1);assert.equal(w.ammo,19);w.tick(1);assert.equal(w.ammo,23);assert.equal(w.reserve,0);w.tick(10);assert.equal(w.ammo,23);assert.equal(w.reload(),false);});
test('switching weapons cancels reload without granting ammunition',()=>{const p=new Player();p.weapon.ammo=2;p.weapon.reload();assert.ok(p.equip('pistol'));p.weapons.rifle.tick(3);assert.equal(p.weapons.rifle.ammo,2);assert.equal(p.weapons.rifle.reserve,100);assert.equal(p.equip('unknown'),false);});
test('armor absorbs 60 percent until depleted and health stays nonnegative',()=>{const p=new Player();p.damage(20);assert.equal(p.health,92);assert.equal(p.armor,38);p.damage(100);assert.equal(p.armor,0);assert.equal(p.health,30);p.damage(99);assert.equal(p.health,0);});
test('ray box handles parallel rays and behind-origin obstacles',()=>{const box={min:{x:-1,y:0,z:-5},max:{x:1,y:2,z:-3}};assert.equal(rayBox({x:0,y:1,z:0},{x:0,y:0,z:-1},box),3);assert.equal(rayBox({x:2,y:1,z:0},{x:0,y:0,z:-1},box),null);assert.equal(rayBox({x:0,y:1,z:0},{x:0,y:0,z:1},box),null);});
test('ray sphere reports front hits and rejects misses',()=>{assert.equal(raySphere({x:0,y:0,z:0},{x:0,y:0,z:-1},{x:0,y:0,z:-5},1),4);assert.equal(raySphere({x:3,y:0,z:0},{x:0,y:0,z:-1},{x:0,y:0,z:-5},1),null);});
test('low cover blocks a low ray but not one above it',()=>{const cover=[{x:0,z:-3,w:2,d:2,h:1.35}];assert.equal(wallDistance({x:0,y:1,z:0},{x:0,y:0,z:-1},20,cover),2);assert.equal(wallDistance({x:0,y:1.65,z:0},{x:0,y:0,z:-1},20,cover),20);});
test('line of sight uses collision geometry',()=>{const wall=[{x:0,z:3,w:2,d:2,h:4}];assert.equal(lineOfSight({x:0,z:0},{x:0,z:6},wall),false);assert.equal(lineOfSight({x:4,z:0},{x:4,z:6},wall),true);});
test('movement cannot tunnel through walls, even during a dash',()=>{const e={x:0,z:0,radius:.35};const wall=[{x:2,z:0,w:1,d:8,h:4}];moveEntity(e,10,0,wall);assert.ok(e.x<1.2);assert.ok(e.x>1);});
test('movement slides along walls',()=>{const e={x:0,z:0,radius:.35};moveEntity(e,4,3,[{x:2,z:0,w:1,d:12,h:4}]);assert.ok(e.x<1.2);assert.ok(e.z>2.9);});
test('diagonal movement is normalized',()=>{const a=new Match({mode:'practice'}),b=new Match({mode:'practice'});const p={x:a.player.x,z:a.player.z};a.tick(.05,{forward:true});b.tick(.05,{forward:true,right:true});assert.ok(Math.abs(Math.hypot(a.player.x-p.x,a.player.z-p.z)-Math.hypot(b.player.x-p.x,b.player.z-p.z))<1e-8);});
test('pause freezes time, weapon cooldown, movement and shooting',()=>{const m=new Match({random:steady});m.pause();const p={x:m.player.x,z:m.player.z,time:m.time,ammo:m.player.weapon.ammo};m.tick(.05,{forward:true,shoot:true});assert.equal(m.fire(),false);assert.equal(m.dash(),false);assert.equal(m.reload(),false);assert.deepEqual({x:m.player.x,z:m.player.z,time:m.time,ammo:m.player.weapon.ammo},p);});
test('dash has a cooldown and cannot be spammed',()=>{const m=new Match({mode:'practice',random:steady});assert.ok(m.dash({right:true}));assert.equal(m.dash(),false);const x=m.player.x;m.tick(.05);assert.ok(m.player.x>x);assert.ok(m.player.dashCooldown>7);for(let i=0;i<161;i++)m.tick(.05);assert.equal(m.player.dashCooldown,0);assert.ok(m.dash());});
test('firing at a head deals higher damage',()=>{const head=arena();assert.ok(head.fire());assert.equal(head.bots[0].health,10);const body=arena();body.player.pitch=-.12;body.fire();assert.equal(body.bots[0].health,70);});
test('enemy behind a wall is not hit',()=>{const m=arena();m.player.x=49.5;m.player.z=64.5;m.bots[0].x=49.5;m.bots[0].z=49.5;m.fire();assert.equal(m.bots[0].health,100);});
test('the nearest target occludes targets behind it',()=>{const m=arena();const second=m.bots[1];second.health=100;second.x=SPAWN.x;second.z=SPAWN.z-12;m.fire();assert.equal(m.bots[0].health,10);assert.equal(second.health,100);});
test('practice never damages the player and targets respawn',()=>{const m=arena();m.bots[0].health=0;for(let i=0;i<60;i++)m.tick(.05);assert.equal(m.bots[0].health,100);assert.equal(m.player.health,100);assert.equal(m.time,90);});
test('round ends on final elimination and does not award twice',()=>{const m=arena();m.mode='combat';m.bots[0].health=1;m.fire();assert.equal(m.state,'round-over');assert.equal(m.playerScore,1);assert.equal(m.fire(),false);m.finish(true,'again');assert.equal(m.playerScore,1);});
test('timeout awards the enemy and rounds reset equipment',()=>{const m=new Match({random:steady,prepTime:0});m.time=.01;m.tick(.05);assert.equal(m.enemyScore,1);assert.equal(m.state,'round-over');m.beginRound();assert.equal(m.round,2);assert.equal(m.player.health,100);assert.equal(m.enemiesLeft,5);assert.equal(m.player.weapon.ammo,25);assert.equal(m.enemyScore,1);});
test('match is complete only after one side wins three rounds',()=>{const m=new Match();m.finish(true,'test');m.beginRound();m.finish(true,'test');assert.equal(m.complete,false);m.beginRound();m.finish(true,'test');assert.equal(m.complete,true);});
test('event unsubscription prevents duplicate notifications',()=>{const m=arena();let calls=0;const unsubscribe=m.onEvent(e=>{if(e.type==='shot')calls++;});m.fire();unsubscribe();m.player.weapon.tick(1);m.fire();assert.equal(calls,1);});
test('combat bot engages a visible player and can deal damage',()=>{const m=arena();m.mode='combat';m.bots[0].fireTimer=0;let attacks=0;m.onEvent(e=>{if(e.type==='enemy-shot')attacks++;});m.tick(.05);assert.equal(m.bots[0].state,'engage');assert.equal(attacks,1);assert.ok(m.player.health<100);assert.ok(m.player.armor<50);});
test('combat bot cannot shoot a player through a wall',()=>{const m=arena();m.mode='combat';m.player.x=49.5;m.player.z=64.5;m.bots[0].x=49.5;m.bots[0].z=49.5;m.bots[0].fireTimer=0;m.tick(.05);assert.equal(m.player.health,100);assert.equal(m.bots[0].state,'patrol');});

test('both 5v5 modes freeze the round during shopping and lock purchases at timeout',()=>{
  for(const mode of ['combat','spike']){
    const m=new Match({mode}),start=m.time;
    assert.equal(m.buyTime,15);assert.equal(m.fire(),false);
    assert.ok(m.buy('smg'));
    for(let i=0;i<300;i++)m.tick(.05);
    assert.equal(m.time,start);assert.equal(m.buyTime,0);
    assert.equal(m.buy('sniper'),false);assert.ok(m.fire());
  }
});
test('swaps refund the prior primary without creating credits or extra weapon slots',()=>{
  const m=new Match({mode:'spike'}),p=m.player;
  assert.ok(m.buy('sniper'));assert.equal(m.credits,300);
  assert.equal(m.buy('sniper'),false);assert.equal(m.buy('armor'),false);
  assert.equal(m.buy('pistol'),false);assert.equal(m.buy('invalid'),false);
  assert.ok(m.buy('smg'));assert.equal(m.credits,2400);
  assert.ok(m.buy('armor'));assert.ok(m.buy('rifle'));assert.equal(m.credits,2850);
  assert.deepEqual(Object.keys(p.weapons).sort(),['knife','pistol','rifle']);
});
test('practice supports every primary with slot switching, cooldown and reload',()=>{
  const m=new Match({mode:'practice'}),p=m.player;
  for(const id of ['sniper','marksman','lmg','smg','rifle']){
    assert.ok(m.buy(id));assert.equal(m.credits,3500);
    assert.ok(p.equip('knife'));assert.ok(p.equip('pistol'));assert.ok(p.equip(p.primary));
    const w=p.weapon;assert.equal(w.definition.id,id);
    assert.ok(w.fire());assert.equal(w.fire(),false);assert.ok(w.reload());
    w.tick(w.definition.reload);assert.equal(w.ammo,w.definition.magazine);assert.equal(w.reserve,w.definition.reserve-1);
  }
});
test('a scoped stationary sniper shot hits an armored body without random spread',()=>{
  const m=new Match({mode:'practice',random:()=>.99}),p=m.player;
  m.buy('sniper');p.aiming=true;p.pitch=Math.atan2(1-p.eyeHeight,9);
  const target=m.bots[2];target.armor=50;
  assert.ok(m.fire());assert.equal(target.health,0);assert.equal(m.totalHeadshots,0);
  assert.equal(p.weapon.ammo,4);assert.equal(m.fire(),false);
});
test('purchases are round-specific and reward credits carry forward',()=>{
  const m=new Match({mode:'combat'});m.buy('lmg');m.finish(true,'test');
  assert.equal(m.buy('smg'),false);m.beginRound();
  assert.equal(m.player.primary,'rifle');assert.equal(m.credits,4100);
  assert.equal(m.buyTime,15);m.pause();assert.equal(m.buy('smg'),false);
});
