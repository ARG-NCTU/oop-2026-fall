#include "Game.h"
#include <algorithm>
#include <random>
#include <vector>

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
    populateFloor();
}

void Game::populateFloor() {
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
