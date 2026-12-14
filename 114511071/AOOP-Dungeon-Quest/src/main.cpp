#include "UI.h"
#include "Sound.h"
#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#include <imm.h>

#include <string>
#include <fstream>
int main(int argc, char** argv) {
    if (argc==2 && std::string(argv[1])=="--audio-check") return audioCheck()?0:16;
    sf::RenderWindow window(sf::VideoMode(1040,640), L"勇者是隻貓",
                            sf::Style::Titlebar | sf::Style::Close);
    // This window has no text fields. Keep IME composition from consuming game keys.
    ImmAssociateContext(window.getSystemHandle(), nullptr);
    window.setFramerateLimit(60);
    window.setKeyRepeatEnabled(false);
    UI ui(window,argc==1);
    if (argc==2 && std::string(argv[1])=="--replay") {
        sf::Texture capture;
        if (!capture.create(1040,640)) return 2;
        auto save=[&](const char* path) {
            ui.draw();
            capture.update(window);
            window.display();
            return capture.copyToImage().saveToFile(path);
        };
        if (!save("title.png")) return 3;
        using K=sf::Keyboard;
        ui.click(360,550);
        if (!save("help.png")) return 4;
        ui.click(510,538);
        ui.draw();
        ui.click(510,475);
        if (!save("play.png")) return 5;
        ui.click(960,530);
        if (!save("bag.png")) return 6;
        ui.click(80,240);
        ui.click(400,410);
        ui.draw();
        ui.click(850,580);
        ui.draw();
        ui.click(250,360);
        // Click the first guard and let the same timed movement as live play run.
        ui.click(80,240);
        for (int i=0;i<5;++i) {
            sf::sleep(sf::milliseconds(110));
            ui.update();
        }
        ui.draw();
        ui.click(80,240);
        if (!ui.hitConfirmed()) return 10;
        sf::sleep(sf::milliseconds(140));
        if (!save("strike.png")) return 11;
        ui.key(K::Escape);
        ui.tick(sf::seconds(130));
        ui.key(K::Escape);
        ui.key(K::I);
        ui.tick(sf::seconds(130));
        ui.key(K::I);
        if (!ui.playingFloor(1)) return 13;
        ui.tick(sf::seconds(120));
        if (!ui.finished(false) || !save("timeout.png")) return 14;
        ui.key(K::R);
        if (!ui.playingFloor(1)) return 15;
        ui.key(K::Escape);
        ui.key(K::M);
        ui.key(K::Enter);
        for (std::string result : {"loss","win"}) {
            std::ifstream replay(result+".txt");
            if (!replay) return 7;
            char key;
            bool boss=false, lastFloor=false, special=false;
            while (replay >> key) {
                bool action=key=='F' || key=='X' || key=='G' || key=='H';
                if (result=="win" && action) {
                    ui.draw();
                    ui.click(850,key=='F'?268:key=='X'?430:key=='G'?480:530);
                    if (key=='F' && !special) {
                        sf::sleep(sf::milliseconds(170));
                        if (!save("claw.png")) return 18;
                        special=true;
                    }
                } else ui.key(key=='X'?K::Space:static_cast<K::Key>(K::A+key-'A'));
                if (!lastFloor && ui.playingFloor(6)) {
                    if (!save("floor6.png")) return 17;
                    lastFloor=true;
                }
                if (ui.facingBoss() && !boss) {
                    boss=true;
                    if (!save("boss.png")) return 8;
                }
            }
            if (!ui.finished(result=="win") || !save((result+".png").c_str())) return 9;
            if (result=="loss") {
                ui.click(210,400);
                if (!ui.playingFloor(4) || !save("retry.png")) return 12;
                ui.key(K::Escape);
                ui.key(K::M);
                ui.key(K::Enter);
            } else ui.key(K::R);
        }
        return 0;
    }
    sf::Clock repeat,frame;
    bool focused=window.hasFocus();
    sf::Keyboard::Key held=sf::Keyboard::Unknown;
    int delay=250;
    while (window.isOpen()) {
        auto elapsed=frame.restart();
        if (focused) ui.tick(elapsed);
        sf::Event event;
        while (window.pollEvent(event)) {
            if (event.type == sf::Event::Closed) return 0;
            if (event.type==sf::Event::MouseMoved)
                ui.hover(event.mouseMove.x,event.mouseMove.y);
            if (event.type==sf::Event::MouseButtonPressed && event.mouseButton.button==sf::Mouse::Left) {
                held=sf::Keyboard::Unknown;
                if (!ui.click(event.mouseButton.x,event.mouseButton.y)) return 0;
            }
            if (event.type==sf::Event::LostFocus) {
                focused=false;
                ui.stopWalking();
            }
            if (event.type==sf::Event::GainedFocus) {
                focused=true;
                frame.restart();
            }
            if (event.type == sf::Event::LostFocus ||
                (event.type==sf::Event::KeyReleased && event.key.code==held))
                held=sf::Keyboard::Unknown;
            if (event.type == sf::Event::KeyPressed) {
                if (!ui.key(event.key.code)) return 0;
                held=event.key.code;
                repeat.restart();
                delay=250;
            }
        }
        using K=sf::Keyboard;
        if (repeat.getElapsedTime().asMilliseconds()>=delay &&
            (held==K::W || held==K::A || held==K::S || held==K::D ||
             held==K::Left || held==K::Right || held==K::Up || held==K::Down)) {
            ui.key(held);
            repeat.restart();
            delay=115;
        }
        ui.update();
        window.clear();
        ui.draw();
        window.display();
    }
}
