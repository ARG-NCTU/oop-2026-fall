#include "Game.h"

void Game::move(Point direction) {
    if (cleared || enemy() || lost()) return;
    const bool horizontal = direction.y == 0 && (direction.x == -1 || direction.x == 1);
    const bool vertical = direction.x == 0 && (direction.y == -1 || direction.y == 1);
    if (!horizontal && !vertical) return;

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
    collectAt(p);
}

void Game::collectAt(Point p) {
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

void Game::drink() {
    if (lost() || cleared) return;
    if (hero.drink()) notice = "使用藥水，恢復生命";
    else notice = hero.hp()==hero.maxHp() ? "生命已滿" : "藥水已用完";
}
