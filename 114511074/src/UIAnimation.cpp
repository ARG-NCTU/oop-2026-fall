#include "UI.h"
#include "UIColors.h"
#include <algorithm>
#include <cmath>
using std::to_string;
using namespace UIColors;

void UI::drawStrike() {
    float t=impact.timer.getElapsedTime().asSeconds();
    if (impact.target<0 || t>=0.65f) return;
    int x=40+40*(impact.target%Map::width), y=40+40*(impact.target/Map::width);
    int px=40+40*impact.origin.x, py=40+40*impact.origin.y;
    unsigned tint=impact.guard?mint:gold;
    if (t<0.30f) {
        int sweep=int(16*t/0.30f);
        if (impact.dealt>0) {
            for (int i=0;i<8;++i) {
                int n=sweep-i;
                if (n<0 || n>12) continue;
                box(x-20+3*n,y+16-3*n,7,7,tint);
                box(x-19+3*n,y+17-3*n,4,4,0xffffff);
            }
            for (int d : {-1,1}) {
                box(x+d*(sweep+6),y+sweep,4,4,tint);
                box(x+d*sweep,y-6-sweep,4,4,0xfff6db);
            }
        }
        if (impact.guard) {
            for (int i=-4;i<=4;++i)
                box(px+4*i,py+19-2*std::abs(i),4,4,mint);
        }
    }
    // A curved blade trail, impact sparks and a delayed enemy swipe.
    if (impact.dealt && t<0.41f) {
        float phase=t/0.41f;
        for (int i=0;i<14;++i) {
            float angle=-2.8f+phase*5.6f-0.13f*i;
            int size=std::max(2,8-i/2);
            box(x+int(23*std::cos(angle)),y+int(19*std::sin(angle)),
                size,size,i<4?0xfffeed:i<9?gold:rose);
        }
        for (int i=0;i<8;++i) {
            float angle=i*0.7854f;
            int r=int(phase*35);
            int sx=x+int(r*std::cos(angle)),sy=y+int(r*std::sin(angle));
            box(sx-3,sy,8,2,i%2?mint:gold);
            box(sx,sy-3,2,8,0xfff4ff);
        }
    }
    if (impact.claw && t<0.47f) {
        for (int claw=-1;claw<=1;++claw) {
            int head=int(t*48)-claw*2;
            for (int j=0;j<12;++j) {
                int k=head-j;
                if (k<0 || k>14) continue;
                box(x-20+k*3,y-20+k*3+claw*9,6,6,claw?rose:mint);
                box(x-19+k*3,y-19+k*3+claw*9,3,3,0xffffff);
            }
        }
    }
    if (impact.taken && t>0.18f && t<0.45f) {
        int sweep=int((t-0.18f)*100);
        for (int i=0;i<3;++i)
            for (int j=0;j<6;++j)
                box(px+10-sweep+j+5*i,py-15+sweep-j+3*i,4,4,j<2?0xffffff:rose);
    }
    if (impact.guard && t<0.5f) {
        int r=17+int(t*20);
        for (int i=0;i<28;++i) {
            float a=i*0.2244f;
            box(px+int(r*std::cos(a)),py+int(r*std::sin(a)),4,4,i%2?mint:0xe1ffff);
        }
        if (!impact.taken) text(px,py-43,"擋下！",14,mint,true);
    }
    auto number=[&](int cx,int cy,int amount,unsigned color) {
        if (!amount) return;
        std::string label="-"+to_string(amount);
        int top=cy-25-int(t*29);
        box(cx-17,top,34,24,0x392259);
        text(cx,top,label,18,color,true);
    };
    number(x,y,impact.dealt,tint);
    number(px,py,impact.taken,rose);
}
