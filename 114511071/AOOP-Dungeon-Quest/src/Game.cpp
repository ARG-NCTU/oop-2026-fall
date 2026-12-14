#include "Game.h"
#include <algorithm>

Game::Game() { loadFloor(); }

void Game::elapse(long long microseconds) {
    if (lost() || cleared || microseconds<=0) return;
    remainingUs -= int(std::min<long long>(remainingUs,microseconds));
}

void Game::retryFloor() {
    if (!lost() || cleared) return;
    hero=checkpoint;
    loadFloor();
}

void Game::move(Point direction) {
    if (cleared || enemy() || lost()) return;
    Point p = hero.pos() + direction;
    if (!maze.open(p)) return;
    if (foes.count(index(p))) {
        target = index(p);
        battle = Battle{};
        return;
    }
    if (p == gate && foes.empty()) {
        ++floorNo;
        hero.advance();
        loadFloor();
        return;
    }
    hero.moveTo(p);
    if (index(p)==fish) {
        fish=-1;
        energy=3;
        remainingUs+=5000000;
        notice="+5 秒！戰鬥按 F 連擊";
    }
    if (p == gate) notice = "出口封印中，請先清怪";
    auto it = loot.find(index(p));
    if (it != loot.end()) {
        notice = it->second==Item::Chest ? "劍攻擊 +3，藥水 +1" : "拾取藥水 +1";
        hero.pickup(it->second);
        loot.erase(it);
    }
}
