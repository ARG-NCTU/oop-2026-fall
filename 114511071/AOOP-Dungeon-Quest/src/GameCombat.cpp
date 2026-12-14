#include "Game.h"
#include <algorithm>

void Game::fight(bool guard, bool claw) {
    if (!enemy() || lost() || (claw && (!ready() || guard))) return;
    if (claw) energy=0;
    else if (!guard) energy=std::min(3,energy+1);
    battle.play(hero, *foes.at(target), guard, claw);
    if (!enemy()->alive()) {
        if (floorNo==6 && target==index(gate)) cleared=true;
        foes.erase(target);
        notice = "擊敗守衛";
        if (foes.empty() && !cleared) {
            if (floorNo==6) {
                foes[index(gate)] = std::make_unique<Boss>();
                notice = "虛空之王已現身";
            } else notice = "出口已開啟";
        }
        target = -1;
    }
}
