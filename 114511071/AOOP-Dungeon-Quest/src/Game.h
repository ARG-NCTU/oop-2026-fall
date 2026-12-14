#pragma once
#include "Entity.h"
#include "Map.h"
#include "Battle.h"
#include <memory>
#include <map>
#include <string>
class Game {
    Player hero;
    Player checkpoint;
    Map maze;
    int floorNo = 1;
    int remainingUs = 0;
    bool cleared = false;
    std::string notice;
    void loadFloor();
    void populateFloor();
    std::map<int,std::unique_ptr<Monster>> foes;
    int target = -1;
    int fish = -1;
    int energy = 0;
    Battle battle;
    std::map<int,Item> loot;
public:
    Game();
    void retryFloor();
    void elapse(long long microseconds);
    int secondsLeft() const { return (remainingUs+999999)/1000000; }
    bool expired() const { return remainingUs==0; }
    bool lost() const { return !hero.alive() || expired(); }
    static constexpr Point gate{17,13};
    int targetId() const { return target; }
    int level() const { return floorNo; }
    bool won() const { return cleared; }
    const std::string& message() const { return notice; }
    const auto& items() const { return loot; }
    void drink() {
        if (lost() || cleared) return;
        if (hero.drink()) notice = "使用藥水，恢復生命";
        else notice = hero.hp()==hero.maxHp() ? "生命已滿" : "藥水已用完";
    }
    static int index(Point p) { return p.y*Map::width+p.x; }
    const auto& monsters() const { return foes; }
    const Monster* enemy() const { return target<0 ? nullptr : foes.at(target).get(); }
    bool danger() const { return enemy() && enemy()->charged(battle.turn()); }
    int fishId() const { return fish; }
    int charge() const { return energy; }
    bool ready() const { return energy==3; }
    void fight(bool guard, bool claw=false);
    const Map& map() const { return maze; }
    const Player& player() const { return hero; }
    void move(Point direction);
};
