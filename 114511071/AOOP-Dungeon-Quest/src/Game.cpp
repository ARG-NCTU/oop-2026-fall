#include "Game.h"
#include <algorithm>
#include <random>
#include <vector>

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

void Game::loadFloor() {
    // More guards and the final boss need additional time.
    constexpr int limits[]={50,55,60,65,70,85};
    remainingUs=limits[floorNo-1]*1000000;
    energy=0;
    checkpoint=hero;
    target=-1;
    battle=Battle{};
    maze = Map(floorNo);
    foes.clear();
    loot.clear();
    notice = "消滅守衛，開啟出口";
    std::vector<Point> rooms;
    for (int y=1; y<14; y+=2)
        for (int x=1; x<18; x+=2)
            if (x+y>4 && !(Point{x,y}==gate)) rooms.push_back({x,y});
    std::mt19937 rng(42+floorNo);
    std::shuffle(rooms.begin(),rooms.end(),rng);
    loot[index(rooms[0])] = Item::Chest;
    loot[index(rooms[1])] = Item::Potion;
    if (floorNo==6) {
        // Guards and chests occupy odd-coordinate rooms. This corridor is always free.
        auto path=maze.path(hero.pos(),gate);
        loot[index(path.at(path.size()-2))]=Item::Potion;
    }
    // Prefer a side passage away from the mandatory encounters.
    fish=index(rooms[8]);
    for (size_t i=8;i<rooms.size();++i) {
        Point p=rooms[i];
        int exits=0;
        for (Point d : {Point{0,1},{0,-1},{1,0},{-1,0}})
            if (maze.open(p+d)) ++exits;
        if (exits==1 && maze.path({1,1},p).size()>=6) {
            fish=index(p);
            break;
        }
    }
    int guards=2+floorNo/2+(floorNo>=5);
    for (int i=0;i<guards;++i) {
        auto& slot=foes[index(rooms[i+2])];
        if (floorNo>=3 && i%3==1)
            slot=std::make_unique<Sentinel>(floorNo);
        else if (floorNo>=2 && i%3==0)
            slot=std::make_unique<Bat>(floorNo);
        else
            slot=std::make_unique<Monster>(20+6*floorNo,7+2*floorNo,floorNo);
    }
}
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
