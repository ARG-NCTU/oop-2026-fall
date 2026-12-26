import { OBSTACLES, groundAt } from './map.js';
import { Bot } from './actors.js';
import { clamp } from './geometry.js';

function overlapsCircle(x,z,r,o){const px=clamp(x,o.x-o.w/2,o.x+o.w/2),pz=clamp(z,o.z-o.d/2,o.z+o.d/2);return (x-px)**2+(z-pz)**2<r*r;}
export function moveEntity(entity,dx,dz,obstacles=OBSTACLES){
  const terrain=obstacles===OBSTACLES;
  function step(x,z){
    if(obstacles.some(o=>overlapsCircle(x,z,entity.radius,o)))return;
    if(terrain){
      const before=groundAt(entity.x,entity.z),after=groundAt(x,z);
      const feet=entity.y??before;
      if(after>Math.max(before,feet)+.08)return;
      // Follow slopes, but preserve airborne height when running off a ledge.
      if(entity instanceof Bot||feet<=after||(feet<=before+.001&&before-after<.08))entity.y=after;
    }
    entity.x=x;entity.z=z;
  }
  const steps=Math.max(1,Math.ceil(Math.hypot(dx,dz)/.12));
  for(let i=0;i<steps;i++){
    step(entity.x+dx/steps,entity.z);
    step(entity.x,entity.z+dz/steps);
  }
}
