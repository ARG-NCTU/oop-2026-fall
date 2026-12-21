import assert from 'node:assert/strict';
import { Weapon, WEAPONS, Player, Bot } from './src/engine.js';

const a = new Weapon(WEAPONS.rifle);
const b = new Weapon(WEAPONS.rifle);
assert.ok(a.fire());
assert.deepEqual([a.ammo, b.ammo], [24, 25]);
assert.equal(Bot.prototype.damage, Player.prototype.damage);
console.log('第 4–5 頁｜兩把步槍各剩', a.ammo, b.ammo, '發。Bot 沿用 Player.damage。');

const player = new Player();
const original = player.weapon;
assert.ok(original.fire());
assert.ok(player.equip('pistol'));
assert.ok(player.equip('rifle'));
assert.equal(player.weapon, original);
assert.equal(player.weapon.ammo, 24);
console.log('第 6 頁｜切回原本的步槍，剩', player.weapon.ammo, '發。');

for (const [armor, expected] of [[50, 88], [5, 75]]) {
  const target = new Player();
  target.armor = armor;
  target.damage(30);
  assert.equal(target.health, expected);
  console.log('第 10 頁｜原有護甲', armor, '點，受到 30 點傷害後剩', target.health, '點生命值。');
}

const pistol = new Weapon(WEAPONS.pistol);
assert.ok(pistol.fire());
assert.equal(pistol.fire(), false);
assert.equal(pistol.ammo, 11);
pistol.tick(0.3);
assert.ok(pistol.fire());
console.log('第 12 頁｜手槍立即連射失敗，經過 0.3 秒後成功。');
