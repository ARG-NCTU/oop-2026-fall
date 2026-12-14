#pragma once
#include "Entity.h"
class Battle {
    int round = 1;
public:
    int turn() const { return round; }
    void play(Player& player, Monster& foe, bool guard, bool claw=false);
};
