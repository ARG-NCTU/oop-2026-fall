#pragma once
#include "Game.h"
#include <SFML/Graphics.hpp>

class UI {
    enum class Screen { Title, Help, Play, Bag, Pause, Win, Loss };
    Screen screen = Screen::Title;
    Game game;
    sf::Font font;
    sf::RenderTarget& out;
    void box(int x,int y,int w,int h,unsigned rgb);
    void text(int x,int y,std::string s,int size=18,unsigned rgb=0xf0ebde,bool center=false);
    struct Button { sf::IntRect area; sf::Keyboard::Key action; };
    std::vector<Button> buttons;
    sf::Vector2i cursor{-1,-1};
    void button(int x,int y,int w,int h,std::string label,sf::Keyboard::Key action,unsigned color);
    std::deque<Point> walk;
    sf::Clock step;
    struct Impact {
        sf::Clock timer;
        Point origin{0,0};
        int target=-1, dealt=0, taken=0;
        bool guard=false, claw=false;
    } impact;
    void drawStrike();
    bool sound;
    sf::VertexArray quads{sf::Quads};
    void flush();
    sf::Clock clock;
    void sprite(const char* const* rows,int x,int y,int scale=3);
    void title();
    void world();
    void drawTerrain(int bob);
    void drawWorldItems(int bob);
    void drawWorldActors(int bob);
    void panel();
public:
    explicit UI(sf::RenderTarget& target,bool audio=true);
    bool key(sf::Keyboard::Key k);
    void draw();
    bool hitConfirmed() const { return game.enemy() && game.enemy()->hp()<game.enemy()->maxHp(); }
    void hover(int x,int y) { cursor={x,y}; }
    void stopWalking() { walk.clear(); }
    bool click(int x,int y);
    void update();
    void tick(sf::Time elapsed);
    bool playingFloor(int n) const { return screen==Screen::Play && game.level()==n; }
    bool finished(bool win) const { return screen==(win?Screen::Win:Screen::Loss); }
    bool facingBoss() const { return dynamic_cast<const Boss*>(game.enemy())!=nullptr; }
};
