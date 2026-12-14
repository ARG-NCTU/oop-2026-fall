#include "UI.h"
#include "Art.h"
#include <cmath>

namespace {
constexpr unsigned mint = 0x64ffe0;
constexpr unsigned rose = 0xff82ab;
}

void UI::world() {
    const unsigned stone[]={0x9066cf,0x488fc6,0x319e93,0xc36496,0x6265c3,0xc35379};
    unsigned base=stone[game.level()-1];
    int bob=int(clock.getElapsedTime().asSeconds()*3)%2*3;
    for (int j=0;j<Map::height;++j) {
        for (int i=0;i<Map::width;++i) {
            int x=20+i*40, y=20+j*40, seed=(i*17+j*11+i*j)%9;
            if (!game.map().open({i,j})) {
                box(x+2,y+3,36,35,base-0x201b2a);
                box(x,y+5,40,26,base);
                box(x+3,y+2,34,32,base);
                box(x+4,y+2,32,5,base+0x263027);
                box(x+6,y+6,9,4,0xffdfff);
                if (seed==1 || seed==3) {
                    box(x+25,y+18,3,11,base+0x22202a);
                    box(x+21,y+22,11,3,base+0x22202a);
                }
                if ((i==0 || i==18) && j==7) sprite(Art::torch,x+2,y-bob);
            } else {
                box(x,y,39,39,seed%2?0xfff8e9:0xfff4df);
                box(x+6+seed*2,y+24,6,3,0xeedcbe);
                if (!game.map().open({i,j-1})) box(x,y,40,6,0xefdcc7);
            }
        }
    }
    for (Point p : walk) box(37+p.x*40,37+p.y*40,6,6,0x028f94);
    sprite(Art::gate,702,542);
    int fish=game.fishId();
    if (fish>=0) sprite(Art::fish,22+fish%19*40,22+fish/19*40-bob);
    for (auto [id,item] : game.items())
        sprite(item==Item::Chest?Art::chest:Art::bottle,22+id%19*40,22+id/19*40);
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
