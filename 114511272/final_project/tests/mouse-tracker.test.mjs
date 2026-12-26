import test from 'node:test';
import assert from 'node:assert/strict';
import { applyMouseLook, MouseLookTracker, requestMouseCapture } from '../src/mouse-look.js';

test('unlocked mode ignores bogus relative deltas and uses client coordinates',()=>{
 const tracker=new MouseLookTracker();
 assert.equal(tracker.sample({clientX:300,clientY:200,movementX:5000,movementY:-2000}),null);
 assert.deepEqual(tracker.sample({clientX:304,clientY:198,movementX:5000,movementY:-2000}),{movementX:4,movementY:-2});
});
test('re-entering the canvas establishes a fresh baseline without a jump',()=>{
 const tracker=new MouseLookTracker();tracker.sample({clientX:1270,clientY:400});tracker.reset();
 assert.equal(tracker.sample({clientX:4,clientY:400}),null);
 assert.deepEqual(tracker.sample({clientX:7,clientY:400}),{movementX:3,movementY:0});
});
test('capture drops the centering event but preserves a large fast flick',()=>{
 const tracker=new MouseLookTracker();tracker.sample({clientX:900,clientY:400});
 assert.equal(tracker.sample({movementX:-900,movementY:-400},{locked:true}),null);
 assert.deepEqual(tracker.sample({movementX:1500,movementY:10},{locked:true}),{movementX:1500,movementY:10});
});
test('unlocking and resuming do not retain old cursor coordinates',()=>{
 const tracker=new MouseLookTracker();tracker.sample({clientX:200,clientY:100});
 tracker.sample({movementX:0,movementY:0},{locked:true});tracker.sample({movementX:50,movementY:0},{locked:true});
 assert.equal(tracker.sample({clientX:1000,clientY:600}),null);
 tracker.sample({clientX:1003,clientY:602},{active:false});
 assert.equal(tracker.sample({clientX:10,clientY:10}),null);
});
test('OS cursor-warp spikes are rejected without poisoning later movement',()=>{
 const tracker=new MouseLookTracker();tracker.sample({movementX:0,movementY:0},{locked:true});
 assert.equal(tracker.sample({movementX:20000,movementY:0},{locked:true}),null);
 assert.deepEqual(tracker.sample({movementX:-12,movementY:3},{locked:true}),{movementX:-12,movementY:3});
});
test('many full rotations preserve heading and forward direction',()=>{
 const player={yaw:0,pitch:0,aiming:false};let total=0;
 for(let i=0;i<10000;i++){const dx=i%2?950:-615;total-=dx*.0022;applyMouseLook(player,{movementX:dx,movementY:0});}
 assert.ok(Math.abs(Math.sin(player.yaw)-Math.sin(total))<1e-7);
 assert.ok(Math.abs(Math.cos(player.yaw)-Math.cos(total))<1e-7);
});
test('unsupported raw input falls back to ordinary pointer lock',async()=>{
 const calls=[];
 await requestMouseCapture({requestPointerLock(options){calls.push(options);if(options){const e=new Error('unsupported');e.name='NotSupportedError';return Promise.reject(e);}return Promise.resolve();}});
 assert.deepEqual(calls,[{unadjustedMovement:true},undefined]);
});
test('denied pointer capture is not retried in a loop',async()=>{
 let calls=0;
 await assert.rejects(requestMouseCapture({requestPointerLock(){calls++;const e=new Error('denied');e.name='SecurityError';throw e;}}),/denied/);
 assert.equal(calls,1);
});
