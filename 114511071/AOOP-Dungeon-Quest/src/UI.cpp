#include <cmath>
#include "Sound.h"
#include "Art.h"
#include "UI.h"
using K = sf::Keyboard;
using std::to_string;
constexpr unsigned gold=0xffdf58, mint=0x64ffe0, rose=0xff82ab, gray=0xe1c5ff;

UI::UI(sf::RenderTarget& target,bool audio) : out(target), sound(audio) {
    if (sound) enableAudio(true);
    if (!font.loadFromFile("C:/Windows/Fonts/msjhbd.ttc") && !font.loadFromFile("C:/Windows/Fonts/msjh.ttc"))
        font.loadFromFile("C:/Windows/Fonts/msyh.ttc");
}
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
bool UI::click(int x,int y) {
    walk.clear();
    for (auto b : buttons)
        if (b.area.contains(x,y)) return key(b.action);
    if (screen!=Screen::Play || !sf::IntRect(20,20,760,600).contains(x,y)) return true;
    Point destination{(x-20)/40,(y-20)/40};
    if (game.enemy()) {
        if (Game::index(destination)==game.targetId()) return key(K::Space);
    } else {
        walk=game.map().path(game.player().pos(),destination);
        step.restart();
    }
    return true;
}
void UI::tick(sf::Time elapsed) {
    if (screen!=Screen::Play) return;
    game.elapse(elapsed.asMicroseconds());
    if (game.expired()) {
        screen=Screen::Loss;
        buttons.clear();
        walk.clear();
        impact.target=-1;
        if (sound) playCue(Cue::Defeat);
    }
}
void UI::update() {
    if (walk.empty() || step.getElapsedTime().asMilliseconds()<105) return;
    step.restart();
    auto from=game.player().pos(), next=walk.front();
    walk.pop_front();
    auto level=game.level();
    auto items=game.items().size();
    int fish=game.fishId();
    game.move({next.x-from.x,next.y-from.y});
    if (game.enemy() || game.level()!=level) walk.clear();
    if (level!=game.level()) impact.target=-1;
    if (sound && (game.level()!=level || items!=game.items().size() || fish!=game.fishId())) playCue(Cue::Treasure);
}
bool UI::key(K::Key k) {
    walk.clear();
    buttons.clear();
    if (k==K::F2) { sound=!sound; enableAudio(sound); return true; }
    int hp=game.player().hp(), level=game.level();
    auto items=game.items().size();
    int fish=game.fishId();
    bool swing=game.enemy() && screen==Screen::Play && (k==K::Space || k==K::G || (k==K::F && game.ready()));
    bool heavy=swing && game.danger();
    int previousHP=swing?game.enemy()->hp():0;
    if (swing) {
        impact.origin=game.player().pos();
        impact.target=game.targetId();
        impact.guard=k==K::G;
        impact.claw=k==K::F;
    }
    if (screen==Screen::Title) {
        if (k==K::Escape) return false;
        if (k==K::F1) screen=Screen::Help;
        if (k==K::Enter) { game=Game{}; screen=Screen::Play; }
    } else if (screen==Screen::Help) {
        if (k==K::Escape || k==K::Enter) screen=Screen::Title;
    } else if (screen==Screen::Bag) {
        if (k==K::H) game.drink();
        if (k==K::Escape || k==K::I) screen=Screen::Play;
    } else if (screen==Screen::Pause) {
        if (k==K::Escape) screen=Screen::Play;
        if (k==K::M) screen=Screen::Title;
    } else if (screen==Screen::Win || screen==Screen::Loss) {
        if (k==K::R && screen==Screen::Loss) {
            game.retryFloor();
            screen=Screen::Play;
        } else if (k==K::R || k==K::N) {
            game=Game{};
            screen=Screen::Play;
        }
        if (k==K::Escape) screen=Screen::Title;
    } else {
        switch (k) {
            case K::W: case K::Up: game.move({0,-1}); break;
            case K::S: case K::Down: game.move({0,1}); break;
            case K::A: case K::Left: game.move({-1,0}); break;
            case K::D: case K::Right: game.move({1,0}); break;
            case K::Space: game.fight(false); break;
            case K::F: game.fight(false,true); break;
            case K::G: game.fight(true); break;
            case K::H: game.drink(); break;
            case K::I: screen=Screen::Bag; break;
            case K::Escape: screen=Screen::Pause; break;
            default: break;
        }
        if (game.lost()) screen=Screen::Loss;
        if (game.won()) screen=Screen::Win;
    }
    if (screen!=Screen::Play) impact.target=-1;
    if (swing) {
        impact.dealt=previousHP-(game.enemy()?game.enemy()->hp():0);
        impact.taken=hp-game.player().hp();
        impact.timer.restart();
    } else if (screen!=Screen::Play || level!=game.level()) impact.target=-1;
    if (sound) {
        if (screen==Screen::Loss) playCue(Cue::Defeat);
        else if (game.won() || level!=game.level() || items!=game.items().size() || fish!=game.fishId()) playCue(Cue::Treasure);
        else if (swing) {
            playCue(impact.guard?Cue::Block:Cue::Strike);
            if (impact.claw) playCue(Cue::Chime);
            if (impact.taken) playCue(heavy?Cue::Heavy:Cue::Hurt);
            if (!game.enemy()) playCue(Cue::Finish);
        } else if (game.player().hp()>hp) playCue(Cue::Chime);
    }
    return true;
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

void UI::title() {
    float time=clock.getElapsedTime().asSeconds();
    int bob=int(4*std::sin(time*3));
    // Cream sky and candy-striped towers.
    for (int i=1;i<64;i++) {
        int x=i*127%1040,y=i*i*13%334;
        int r=(i+int(time*3))%6==0?5:2;
        box(x-r,y,2*r+2,2,i%2?0xf6b353:0xe6b4dc);
        box(x,y-r,2,2*r+2,i%2?0xf6b353:0xe6b4dc);
    }
    for (int side : {0,1}) {
        int x=side?881:47;
        for (int i=0;i<4;++i) {
            int cx=side?810+i*56:42+i*56;
            box(cx,212+i%2*14,90,24,0xffc5eb);
            box(cx+17,200+i%2*14,48,12,0xffdef1);
        }
        box(x,207,112,208,0x8050bb);
        for (int i=0;i<6;++i) {
            box(x,227+32*i,112,5,0x663da6);
            box(x+12+i%2*56,211+32*i,5,16,0x663da6);
        }
        for (int i=0;i<10;++i)
            box(x+50-7*i,99+i*11,12+i*14,11,i%2?0xff5aa7:0xff9abe);
        box(x-16,204,144,12,0xffe3f5);
        sprite(Art::star,x+32,58+bob,4);
        sprite(Art::heart,x+32,254-bob,4);
    }
    box(0,398,1040,242,0xfff6e5);
    box(0,392,1040,10,0x78ffe1);
    for (int i=0;i<26;++i) {
        box(40*i,402,39,9,0x40b6d2);
        box(40*i+8,411,20,5,0x40b6d2);
        box(40*i+12,416,12,4,0x40b6d2);
    }
    for (int x : {80,928}) {
        sprite(Art::star,x,510+bob,3);
        sprite(Art::heart,x,447-bob,3);
    }
    sprite(Art::knight,460,270+bob,10);
    sprite(Art::slime,234,306-bob,7);
    sprite(Art::king,726,294+bob,8);
    sprite(Art::bat,348,234-bob,5);
    sprite(Art::bat,636,234+bob,5);
    text(520,66,"勇者是隻貓",66,0xffacd2,true);
    text(520,62,"勇者是隻貓",66,0x462567,true);
    box(363,168,314,57,0x45216e);
    box(373,162,294,67,0x45216e);
    text(520,170,"糖  果  城  堡",32,mint,true);
    sprite(Art::star,380,184,2);
    sprite(Art::star,636,184,2);
    button(374,453,292,54,"Enter    開始冒險",K::Enter,gold);
    button(303,538,158,42,"F1   操作說明",K::F1,mint);
    button(473,538,126,42,sound?"F2   靜音":"F2   開聲",K::F2,gray);
    button(611,538,126,42,"Esc   離開",K::Escape,gray);
}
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
void UI::panel() {
    const auto& p=game.player();
    box(800,20,220,600,0x3c2567);
    text(818,38,"FLOOR  0"+to_string(game.level())+"  /  06",22,gold);
    sprite(Art::heart,965,82,3);
    text(818,86,"HP   "+to_string(p.hp())+" / 100",18);
    box(818,118,184,10,0x43324b);
    box(818,118,184*p.hp()/100,10,rose);
    text(818,146,"攻擊 "+to_string(p.attack())+"     防禦 "+to_string(p.defense()));
    text(818,184,"藥水 × "+to_string(p.inventory().potions()),18,mint);
    text(818,222,"敵人 × "+to_string(game.monsters().size()),16);
    int left=game.secondsLeft();
    std::string time=to_string(left/60)+(left%60<10?":0":":")+to_string(left%60);
    text(900,219,"剩 "+time,19,left<=10?rose:gold);
    if (game.ready() && game.enemy()) {
        button(814,250,192,36,"F   貓爪連擊 ×3",K::F,rose);
    } else {
        text(818,255,game.ready()?"貓爪就緒":"揮劍蓄力",16,mint);
        for (int i=0;i<3;++i) box(916+i*30,261,24,10,i<game.charge()?gold:0x805ba9);
    }
    if (auto e=game.enemy()) {
        text(818,290,e->name(),22,rose);
        sprite(Art::star,965,286,3);
        text(818,330,"HP   "+to_string(e->hp())+" / "+to_string(e->maxHp()));
        box(818,363,184,6,0x43324b);
        box(818,363,184*e->hp()/e->maxHp(),6,rose);
        int hit=std::max(1,p.attack()-e->defense());
        std::string hint=game.danger()?"重擊！按 G 格擋":"普通攻擊";
        if (e->hp()<=hit) hint="一劍可擊敗！";
        else if (game.ready() && e->hp()<=3*hit) hint="按 F 可擊敗！";
        text(818,375,hint,17,gold);
        button(814,414,192,39,"Space    揮劍",K::Space,gold);
        button(814,460,192,39,game.danger()?"G    完全格擋":"G    格擋",K::G,mint);
    } else {
        text(818,292,game.message(),16,gold);
        sprite(Art::fish,818,329);
        text(862,337,"小魚乾・自動使用",16,gold);
        text(818,365,"加 5 秒，貓爪能量全滿",16,gray);
        text(818,394,"戰鬥按 F 打出三倍傷害",16,mint);
        text(818,433,"點地面或 WASD 移動",16);
        text(818,470,"碰觸敵人進入戰鬥",16,gray);
    }
    button(814,510,92,40,"H  喝藥",K::H,rose);
    button(914,510,92,40,"I  背包",K::I,mint);
    button(814,562,92,40,"Esc 暫停",K::Escape,gray);
    button(914,562,92,40,sound?"F2 靜音":"F2 開聲",K::F2,gray);
}
void UI::draw() {
    buttons.clear();
    box(0,0,1040,640,0xfff6e5);
    if (screen==Screen::Title) {
        title();
        return;
    }
    if (screen==Screen::Help) {
        box(124,32,792,566,0x493072);
        text(520,60,"冒險指南",32,gold,true);
        text(190,125,"HP 或倒數歸零即戰敗。R 重試本關，N 從第一層重新開始。",17,rose);
        text(190,175,"WASD 或方向鍵一步一格。找寶箱升級武器，拾取紅色藥水。");
        text(190,230,"碰到敵人進入回合戰。按空白鍵攻擊，敵人蓄力時按 G 格擋。");
        text(190,285,"H 補 45 點生命，不消耗回合。I 查看背包。Esc 暫停。");
        text(190,340,"擊敗所有守衛，走到右下角出口。換層恢復 25 點生命並提升防禦。");
        text(190,390,"撿小魚乾自動加 5 秒並蓄滿能量。也可揮劍三次蓄滿，按 F 打三倍傷害。",17,gold);
        text(190,420,"第六層清怪後，在出口擊敗虛空之王。",17);
        text(190,463,"滑鼠左鍵點地面自動行走，遇敵停下。點怪物揮劍，或點右側按鈕。",17,mint);
        button(390,520,260,44,"Enter    返回主選單",K::Enter,gold);
        return;
    }
    world();
    panel();
    if (screen==Screen::Play) return;
    buttons.clear(); // A modal blocks all controls behind it.
    box(135,180,530,280,gold);
    box(138,183,524,274,0x392259);
    if (screen==Screen::Bag) {
        auto& bag=game.player().inventory();
        text(400,210,"冒險背包",28,gold,true);
        text(400,275,"長劍  +"+to_string(bag.weapon())+"     攻擊加成 "+to_string(bag.weapon()*3),20,mint,true);
        button(239,322,322,42,"H   回血藥水 × "+to_string(bag.potions())+"    ( +45 HP )",K::H,rose);
        button(319,390,162,42,"I   關閉",K::I,gray);
    } else if (screen==Screen::Pause) {
        text(400,250,"暫停冒險",30,gold,true);
        button(194,340,150,45,"Esc   繼續",K::Escape,mint);
        button(359,340,247,45,"M   放棄本局並返回選單",K::M,gray);
    } else {
        bool win=screen==Screen::Win;
        text(400,245,win?"虛空之王已倒下":"冒險失敗",32,win?mint:rose,true);
        text(400,310,win?"六層迷宮全數突破！":"第 "+to_string(game.level())+(game.expired()?" 層時間用盡":" 層生命歸零")+"，重試將回到本層起點",20,gold,true);
        if (win) {
            button(200,382,190,44,"R   重新開始",K::R,gold);
            button(410,382,190,44,"Esc   主選單",K::Escape,gray);
        } else {
            button(157,382,148,44,"R   重試本關",K::R,gold);
            button(315,382,175,44,"N   從第一關開始",K::N,mint);
            button(500,382,142,44,"Esc   主選單",K::Escape,gray);
        }
    }
}
