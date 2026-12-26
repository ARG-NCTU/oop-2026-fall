#include "UI.h"
#include "Art.h"
#include "UIColors.h"
using K = sf::Keyboard;
using namespace UIColors;

void UI::button(int x,int y,int w,int h,std::string label,K::Key action,unsigned color) {
    sf::IntRect area(x,y,w,h);
    buttons.push_back({area,action});
    bool over=area.contains(cursor);
    box(x+5,y+5,w-10,h,0x1d1237);
    box(x+4,y,w-8,h,color);
    box(x,y+4,w,h-8,color);
    box(x+5,y+3,w-10,h-6,over?0xfff8ea:0x493072);
    box(x+3,y+5,w-6,h-10,over?0xfff8ea:0x493072);
    text(x+w/2,y+h/2-12,label,h>48?21:16,over?0x382258:color,true);
}
void UI::box(int x,int y,int w,int h,unsigned rgb) {
    sf::Color color((rgb<<8)|255);
    for (sf::Vector2i p : {sf::Vector2i{x,y},{x+w,y},{x+w,y+h},{x,y+h}})
        quads.append(sf::Vertex(sf::Vector2f(p),color));
}
void UI::flush() {
    if (quads.getVertexCount()) out.draw(quads);
    quads.clear();
}
void UI::text(int x,int y,std::string s,int size,unsigned rgb,bool center) {
    flush();
    sf::Text line(sf::String::fromUtf8(s.begin(),s.end()),font,size);
    line.setFillColor(sf::Color((rgb<<8)|255));
    if (center) x -= int(line.getLocalBounds().width/2);
    line.setPosition(x,y);
    out.draw(line);
}
void UI::sprite(const char* const* rows,int x,int y,int scale) {
    const std::string keys="owbgrRGtmvVp";
    const unsigned colors[]={0x241542,0xfffaf4,0x79caff,gold,0xff4987,0xd22a76,
                             0xf68c38,0xaf505a,mint,0xff98eb,0x9c5ae7,0xffa6d9};
    if (rows==Art::knight || rows==Art::bottle || rows==Art::star || rows==Art::bat) {
        int border=scale>=5?3:2;
        for (int j=0;j<12;++j)
            for (int i=0;i<12;++i)
                if (rows[j][i]!='.')
                    box(x+i*scale-border,y+j*scale-border,scale+2*border,scale+2*border,0x452861);
    }
    for (int j=0;j<12;j++)
        for (int i=0;i<12;i++) {
            auto k=keys.find(rows[j][i]);
            if (k==std::string::npos) continue;
            unsigned color=colors[k];
            if (rows==Art::gate && !game.monsters().empty() && color==mint) color=0x854b66;
            box(x+i*scale,y+j*scale,scale,scale,color);
        }
}
