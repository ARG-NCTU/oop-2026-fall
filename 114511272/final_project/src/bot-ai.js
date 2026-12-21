import { SITES, ROUTES, findPath } from './map.js';
import { Bot } from './actors.js';
import { distance } from './geometry.js';
import { moveEntity } from './movement.js';

export const AI_PROFILES=Object.freeze({
  easy:{accuracy:.42,damage:14,interval:.22,burst:2,reaction:.55,speed:2.5,armor:15,range:29},
  normal:{accuracy:.70,damage:22,interval:.145,burst:3,reaction:.28,speed:3.1,armor:30,range:38},
  hard:{accuracy:.84,damage:26,interval:.12,burst:4,reaction:.16,speed:3.6,armor:50,range:44},
});

export function goalFor(match, bot){
  if(match.mode!=='spike')return bot.lastKnown||match.player;
  const o=match.objective;if(o.planted)return o.site;
  const side=match.sideFor(bot);if(side==='attack'){
    const route=ROUTES[(bot.id+match.round-1)%ROUTES.length];if(bot.routeRound!==match.round){bot.routeRound=match.round;bot.routeStep=0;}
    while(bot.routeStep<route.points.length-1&&distance(bot,route.points[bot.routeStep])<2.1)bot.routeStep++;
    return route.points[bot.routeStep];
  }
  return SITES[(bot.id+match.round)%2];
}
export function chooseSkill(match, bot,target){
  if(bot.skillTimer>0||!match.canAct(bot))return;bot.skillTimer=.8+match.random()*1.0;
  const skills=bot.agent.skills;
  if((skills.e.kind==='heal'&&bot.health<72)||(skills.e.kind==='shield'&&bot.armor<50)){if(match.castFor(bot,'e'))return;}
  if(!target)return;
  if(bot.ultimatePoints>=6&&distance(bot,target)<20&&match.castFor(bot,'x',target))return;
  if(skills.q.kind==='smoke'){if((bot.health<55||distance(bot,target)>16)&&match.castFor(bot,'q',target))return;}
  else if(match.castFor(bot,'q',target))return;
  if(skills.e.kind==='dash'&&(bot.health<45||distance(bot,target)>13))match.castFor(bot,'e',target,{right:bot.id%2===0,left:bot.id%2!==0});
}
export function friendlyBlocks(match, bot,target){
  const dx=target.x-bot.x,dz=target.z-bot.z,len=dx*dx+dz*dz;
  return match.actorsFor(bot.team).some(a=>{if(a===bot)return false;const t=((a.x-bot.x)*dx+(a.z-bot.z)*dz)/len;return t>.03&&t<.97&&Math.abs(bot.eyeHeight+t*(target.eyeHeight-bot.eyeHeight)-a.eyeHeight)<1.45&&Math.hypot(bot.x+t*dx-a.x,bot.z+t*dz-a.z)<.42;});
}
export function tickBots(match, dt){
  for(const bot of match.allBots){
    if(!bot.alive){bot.deathAge+=dt;if(match.mode==='practice'&&bot.deathAge>2.5)Object.assign(bot,new Bot(bot.id,bot.spawn,match.random));continue;}
    if(match.mode==='practice')continue;
    const profile=match.profile(bot);bot.pathTimer-=dt;bot.fireTimer-=dt;bot.skillTimer-=dt;bot.memory=Math.max(0,bot.memory-dt);
    const targets=match.opponents(bot).filter(a=>match.visible(bot,a,profile.range)).sort((a,b)=>distance(bot,a)-distance(bot,b));const target=targets[0];
    if(target){bot.lastKnown={x:target.x,z:target.z};bot.memory=3;bot.facing=Math.atan2(target.x-bot.x,target.z-bot.z);bot.yaw=bot.facing-Math.PI;bot.pitch=Math.atan2(target.eyeHeight-bot.eyeHeight,distance(bot,target));bot.reveal=Math.max(bot.reveal,.4);bot.revealedTo=target.team;}
    match.chooseSkill(bot,target);
    if(bot.channel){bot.state=bot.channel.kind;continue;}
    if(bot.dashLeft>0){moveEntity(bot,bot.dashVector.x*24*dt,bot.dashVector.z*24*dt);bot.dashLeft=Math.max(0,bot.dashLeft-dt);continue;}
    bot.state=target?'engage':'patrol';
    if(target&&bot.fireTimer<=0&&!(bot.disabled>0)){
      if(bot.weapon.ammo===0){bot.weapon.reload();bot.state='reload';}
      else if(!match.friendlyBlocks(bot,target)&&bot.weapon.fire()){
        const d=distance(bot,target),accuracy=profile.accuracy*Math.max(.40,1-d/85)*(target.dashLeft>0?.22:1)*(bot.burst>2?.85:1);
        bot.burst++;bot.fireTimer=bot.burst>=profile.burst?profile.reaction+.25+match.random()*.25:profile.interval;if(bot.burst>=profile.burst)bot.burst=0;
        match.emit(bot.team==='blue'?'ally-shot':'enemy-shot',{bot,origin:{x:bot.x,y:bot.y+1.4,z:bot.z},point:{x:target.x,y:target.eyeHeight-.1,z:target.z}});
        if(match.random()<accuracy){const headshot=match.difficulty==='hard'&&bot.team==='red'&&match.random()<.14;match.dealDamage(target,profile.damage*(headshot?1.7:1),bot,bot.weapon.definition.name,headshot);match.checkElimination();if(match.state!=='active')return;}
      }
    }
    if(target&&distance(bot,target)<18){
      // Short lateral peeks keep stationary fire from becoming a free headshot.
      const sign=Math.sin(match.elapsed*2+bot.id)>0?1:-1,d=distance(bot,target)||1,speed=(bot.disabled>0?.25:1.25)*dt;
      moveEntity(bot,-(target.z-bot.z)/d*speed*sign,(target.x-bot.x)/d*speed*sign);
    }else{
      if(bot.pathTimer<=0){bot.pathTimer=bot.memory>0?.55:1.1;const goal=bot.memory>0&&bot.lastKnown?bot.lastKnown:match.goalFor(bot);bot.path=findPath(bot,goal);}
      if(bot.path.length){const targetPoint=bot.path[0],d=distance(bot,targetPoint);if(d<.22)bot.path.shift();else{const speed=profile.speed*(bot.disabled>0?.2:1)*(bot.buffs.overdrive>0?1.35:1);moveEntity(bot,(targetPoint.x-bot.x)/d*speed*dt,(targetPoint.z-bot.z)/d*speed*dt);if(!target){bot.facing=Math.atan2(targetPoint.x-bot.x,targetPoint.z-bot.z);bot.yaw=bot.facing-Math.PI;}}}
    }
  }
}
