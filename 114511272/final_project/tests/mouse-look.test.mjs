import test from 'node:test';
import assert from 'node:assert/strict';
import { applyMouseLook, normalizeYaw, MouseLookTracker, requestMouseCapture } from '../src/mouse-look.js';

test('mouse movement turns the view without holding any mouse button',()=>{
  const player={yaw:0,pitch:0,aiming:false};
  assert.equal(applyMouseLook(player,{movementX:100,movementY:-50,buttons:0}),true);
  assert.ok(player.yaw<0);assert.ok(player.pitch>0);
});
test('paused or menu state ignores mouse movement',()=>{
  const player={yaw:1,pitch:.2,aiming:false};
  assert.equal(applyMouseLook(player,{movementX:100,movementY:100},{active:false}),false);
  assert.deepEqual(player,{yaw:1,pitch:.2,aiming:false});
});
test('mouse look is not bounded by the screen when relative input continues',()=>{
  const player={yaw:0,pitch:0,aiming:false};
  for(let i=0;i<100;i++)applyMouseLook(player,{movementX:100,movementY:0});
  assert.ok(Math.abs(normalizeYaw(player.yaw-(-22)))<1e-10);
  assert.ok(player.yaw>=-Math.PI&&player.yaw<Math.PI);
});
test('pitch is clamped and aiming reduces mouse sensitivity',()=>{
  const player={yaw:0,pitch:0,aiming:false},aimed={yaw:0,pitch:0,aiming:true};
  applyMouseLook(player,{movementX:50,movementY:1e6});
  applyMouseLook(aimed,{movementX:50,movementY:0});
  assert.equal(player.pitch,-1.35);assert.ok(Math.abs(aimed.yaw-player.yaw*.65)<1e-10);
});
test('invalid motion does not corrupt player orientation',()=>{
  const player={yaw:0,pitch:0,aiming:false};
  assert.equal(applyMouseLook(player,{movementX:Infinity,movementY:0}),false);
  assert.equal(player.yaw,0);assert.equal(player.pitch,0);
});
