#include "Battle.h"
#include <algorithm>
void Battle::play(Player& player, Monster& foe, bool guard, bool claw) {
    if (!player.alive() || !foe.alive()) return;
    bool heavy = foe.charged(round++);
    if (guard) {
        if (!heavy) player.damage(2);
        return;
    }
    int hit=std::max(1, player.attack()-foe.defense());
    foe.damage(claw ? 3*hit : hit);
    if (foe.alive()) {
        int incoming=std::max(1, foe.attack()-player.defense());
        player.damage(incoming*(heavy?2:1));
    }
}
