#include "UI.h"
#include "Art.h"
#include <cmath>

namespace {
constexpr unsigned mint = 0x64ffe0;
constexpr unsigned rose = 0xff82ab;
}

void UI::drawWorldActors(int bob) {
    for (auto& pair : game.monsters()) {
        int id=pair.first,x=22+id%19*40,y=22+id/19*40;
        if (pair.second.get()==game.enemy()) box(x,y+35,36,4,rose);
        auto foe=pair.second.get();
        auto pixels=dynamic_cast<Boss*>(foe)?Art::king:
                    dynamic_cast<Sentinel*>(foe)?Art::sentinel:
                    dynamic_cast<Bat*>(foe)?Art::bat:Art::slime;
        float hitTime=impact.timer.getElapsedTime().asSeconds();
        if (id==impact.target && impact.dealt && hitTime<0.25f)
            x+=int(5*std::sin(65*hitTime));
        sprite(pixels,x,y-bob);
        if (foe==game.enemy() && game.danger())
            text(x+18,y-22,"!",19,0xbc1656,true);
    }
    Point p=game.player().pos();
    box(22+p.x*40,57+p.y*40,36,3,mint);
    int dx=0,dy=0;
    float t=impact.timer.getElapsedTime().asSeconds();
    if (impact.target>=0 && p==impact.origin && t<0.24f && impact.dealt>0) {
        int reach=int(10*(1-std::abs(t/0.12f-1)));
        dx=reach*(impact.target%Map::width-p.x);
        dy=reach*(impact.target/Map::width-p.y);
    }
    sprite(Art::knight,22+p.x*40+dx,21+p.y*40+dy);
    drawStrike();
}
