#include "Game.h"
#include "Entity.h"
#include <cassert>
#include <queue>
#include <iostream>
#include <fstream>
#include <algorithm>

// Find a shortest path using only open tiles. Never modify game state directly.
std::string route(const Game& game, int goal) {
    std::map<int,std::string> paths;
    std::queue<Point> q;
    q.push(game.player().pos());
    paths[Game::index(q.front())]="";
    while (!q.empty()) {
        Point p=q.front();
        q.pop();
        int id=Game::index(p);
        if (id==goal) return paths.at(id);
        for (auto [key,d] : std::map<char,Point>{{'A',{-1,0}},{'D',{1,0}},{'W',{0,-1}},{'S',{0,1}}}) {
            Point next=p+d;
            int n=Game::index(next);
            if (!game.map().open(next) || paths.count(n)) continue;
            paths[n]=paths.at(id)+key;
            q.push(next);
        }
    }
    assert(false && "unreachable room");
    return "";
}

void runCampaign(bool careful) {
    Game game;
    std::ofstream log(careful?"build/win.txt":"build/loss.txt");
    Player entry=game.player();
    int fights=0;
    for (int action=0; action<3000 && !game.won() && game.player().alive(); ++action) {
        game.elapse(game.enemy()?800000:180000);
        if (game.expired()) { std::cerr<<"Timeout floor "<<game.level()<<std::endl; std::exit(2); }
        if (game.enemy()) {
            if (careful && game.player().hp()<=55 && game.player().inventory().potions()) {
                game.drink();
                log << 'H';
            }
            int hit=std::max(1,game.player().attack()-game.enemy()->defense());
            bool claw=careful && game.ready() && game.enemy()->hp()>hit &&
                      (!game.danger() || game.enemy()->hp()<=3*hit);
            bool guard=careful && game.danger() && game.enemy()->hp()>hit && !claw;
            int beforeHP=game.enemy()->hp();
            log << (claw?'F':guard?'G':'X');
            game.fight(guard,claw);
            if (claw) {
                assert(!game.charge());
                assert((game.enemy()?game.enemy()->hp():0)==std::max(0,beforeHP-3*hit));
            }
            if (!game.enemy()) ++fights;
            continue;
        }
        int goal=Game::index(Game::gate);
        auto before=game.player().inventory().potions();
        auto itemCount=game.items().size();
        if (!game.items().empty()) {
            goal=game.items().begin()->first;
            for (auto [id,item] : game.items()) if (item==Item::Chest) goal=id;
        } else if (!game.monsters().empty()) {
            size_t best=1000;
            for (auto& foe : game.monsters()) {
                auto distance=route(game,foe.first).size();
                if (distance<best) { best=distance; goal=foe.first; }
            }
        }
        auto path=route(game,goal);
        assert(!path.empty());
        char key=path.front();
        log << key;
        int level=game.level();
        int fish=game.fishId();
        int left=game.secondsLeft();
        game.move({(key=='D')-(key=='A'),(key=='S')-(key=='W')});
        if (level==game.level() && fish>=0 && game.fishId()<0)
            assert(game.ready() && game.secondsLeft()==left+5);
        if (level==game.level() && game.items().size()<itemCount)
            assert(game.player().inventory().potions()==before+1);
        if (level!=game.level()) {
            constexpr int limits[]={50,55,60,65,70,85};
            assert(game.secondsLeft()==limits[game.level()-1]);
            entry=game.player();
            if (game.level()==6) {
                const auto loot=game.items();
                assert(loot.size()==3);
                auto road=game.map().path(entry.pos(),Game::gate);
                auto supply=Game::index(road.at(road.size()-2));
                assert(loot.at(supply)==Item::Potion && !game.monsters().count(supply));
                game.elapse(86000000);
                assert(game.expired());
                game.retryFloor();
                assert(game.items()==loot && game.secondsLeft()==85);
                assert(game.player().inventory().potions()==entry.inventory().potions());
            }
            assert(game.level()==level+1 && game.player().defense()==3+level);
            std::cout << "Floor " << level << " remaining " << left << "s HP " << game.player().hp() << std::endl;
        }
    }
    std::cout << "Floor " << game.level() << " remaining " << game.secondsLeft() << "s HP " << game.player().hp()
              << " fights " << fights << " sword " << game.player().inventory().weapon() << std::endl;
    if (careful) {
        assert(game.items().empty());
        assert(game.won() && game.level()==6 && fights==24);
        assert(game.player().inventory().weapon()==6);
    } else {
        assert(!game.player().alive() && !game.won());
        int floor=game.level();
        game.retryFloor();
        auto& p=game.player();
        assert(game.level()==floor && !game.enemy() && p.pos()==entry.pos());
        assert(p.hp()==entry.hp() && p.attack()==entry.attack() && p.defense()==entry.defense());
        assert(p.inventory().potions()==entry.inventory().potions());
        assert(p.inventory().weapon()==entry.inventory().weapon());
        assert(game.items().size()==2 && int(game.monsters().size())==2+floor/2+(floor>=5));
        for (auto& foe : game.monsters()) assert(foe.second->hp()==foe.second->maxHp());
        std::cout << "Retry floor " << floor << " HP " << p.hp() << " sword " << p.inventory().weapon() << std::endl;
    }
}
void testFirstEncounter() {
    Game game;
    game.drink();
    assert(game.player().inventory().potions()==2);
    // Follow the first floor's south corridor to the slime.
    for (int i=0; i<4; ++i) game.move({0,1});
    assert(game.enemy() && game.enemy()->hp()==26);
    game.fight(false,true); // No energy yet; this must not spend a turn.
    assert(game.enemy()->hp()==26 && game.player().hp()==100 && !game.charge());
    game.fight(false);
    assert(game.enemy()->hp()==15 && game.player().hp()==94);
    game.fight(false);
    assert(game.danger() && game.enemy()->hp()==4 && game.player().hp()==88);
    game.fight(true);
    assert(!game.danger() && game.enemy()->hp()==4 && game.player().hp()==88);
    game.drink();
    assert(game.player().hp()==100 && game.player().inventory().potions()==1);

    // Timing out mid-fight must freeze both combat and inventory until retry.
    game.elapse(50000000);
    game.fight(false);
    game.drink();
    assert(game.lost() && game.enemy() && game.enemy()->hp()==4);
    assert(game.player().inventory().potions()==1);
    game.retryFloor();
    assert(!game.enemy() && !game.charge() && game.secondsLeft()==50);
    assert(game.player().inventory().potions()==2);
    for (int i=0; i<4; ++i) game.move({0,1});
    assert(game.enemy() && game.enemy()->hp()==26 && !game.danger());
}

void testRejectsNonCardinalMovement() {
    Game game;
    const Point start = game.player().pos();
    assert(game.map().open({3, 1}) && game.map().open({3, 3}));

    game.move({2, 0});
    assert(game.player().pos() == start && !game.enemy());
    game.move({2, 2});
    assert(game.player().pos() == start && !game.enemy());
}

void testShortestPathsAcrossMaze() {
    constexpr Point start{1, 1};
    constexpr int unreachable = Map::width * Map::height;
    const Point directions[] = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};

    for (int level = 1; level <= 6; ++level) {
        const Map maze(level);
        int distance[Map::height][Map::width];
        for (auto& row : distance) std::fill_n(row, Map::width, unreachable);
        distance[start.y][start.x] = 0;

        // Relax neighboring distances repeatedly to check BFS against an independent algorithm.
        bool changed;
        do {
            changed = false;
            for (int y = 0; y < Map::height; ++y) {
                for (int x = 0; x < Map::width; ++x) {
                    if (distance[y][x] == unreachable) continue;
                    for (Point direction : directions) {
                        const Point next = Point{x, y} + direction;
                        const int candidate = distance[y][x] + 1;
                        if (maze.open(next) && candidate < distance[next.y][next.x]) {
                            distance[next.y][next.x] = candidate;
                            changed = true;
                        }
                    }
                }
            }
        } while (changed);

        for (int y = 0; y < Map::height; ++y) {
            for (int x = 0; x < Map::width; ++x) {
                if (!maze.open({x, y})) continue;
                const Point goal{x, y};
                const auto path = maze.path(start, goal);
                assert(distance[y][x] != unreachable);
                assert(path.size() == static_cast<std::size_t>(distance[y][x]));

                Point previous = start;
                for (Point step : path) {
                    assert(maze.open(step));
                    assert(std::abs(step.x - previous.x) + std::abs(step.y - previous.y) == 1);
                    previous = step;
                }
                assert(previous == goal);
            }
        }
    }
}

void testInteriorWallCollision() {
    Game game;
    assert(game.map().open({1, 2}) && !game.map().open({2, 2}));
    game.move({0, 1});
    const Point corridor{1, 2};
    assert(game.player().pos() == corridor);
    game.move({1, 0});
    assert(game.player().pos() == corridor);
    game.move({0, -1});
    assert((game.player().pos() == Point{1, 1}));
}

void testCombatBlocksMovement() {
    Game game;
    for (int i = 0; i < 4; ++i) game.move({0, 1});
    const Point pos = game.player().pos();
    const int target = game.targetId();
    assert(game.enemy() && game.map().open(pos + Point{0, -1}));

    game.move({0, -1});
    assert(game.player().pos() == pos);
    assert(game.targetId() == target && game.enemy());
}

void testPathRejectsInvalidEndpoints() {
    const Point start{1, 1};
    const Point invalid[] = {
        {2, 2}, {-1, 1}, {Map::width, 1}, {1, -1}, {1, Map::height}
    };
    const Map maze;
    for (Point point : invalid) {
        assert(!maze.open(point));
        assert(maze.path(point, start).empty());
        assert(maze.path(start, point).empty());
    }
}

void testRetryDoesNotResetActiveFloor() {
    Game game;
    game.move({0, 1});
    game.elapse(7'000'000);
    const Point before = game.player().pos();
    const auto loot = game.items();
    const auto monsterCount = game.monsters().size();
    const int fish = game.fishId();

    game.retryFloor();
    assert(game.level() == 1 && game.secondsLeft() == 43);
    assert(game.player().pos() == before && game.items() == loot);
    assert(game.monsters().size() == monsterCount && game.fishId() == fish);
}

void testNonpositiveElapsedTime() {
    Game game;
    game.elapse(8'000'000);
    assert(game.secondsLeft() == 42);
    game.elapse(0);
    assert(game.secondsLeft() == 42 && !game.expired());
    game.elapse(-2'000'000);
    assert(game.secondsLeft() == 42 && !game.expired());
}

void testTimerRoundsUp() {
    Game game;
    game.elapse(999'999);
    assert(game.secondsLeft() == 50);
    game.elapse(1);
    assert(game.secondsLeft() == 49);
    game.elapse(999'999);
    assert(game.secondsLeft() == 49);
    game.elapse(1);
    assert(game.secondsLeft() == 48);
}

void testTimerSaturatesAtZero() {
    Game game;
    game.elapse(5'000'000'000LL);
    assert(game.expired() && game.secondsLeft() == 0);
    assert(game.lost() && game.player().alive());
    game.elapse(1);
    assert(game.expired() && game.secondsLeft() == 0);
    game.retryFloor();
    assert(!game.lost() && game.secondsLeft() == 50);
}

void testGateStaysSealed() {
    Game game;
    const auto path = game.map().path(game.player().pos(), Game::gate);
    assert(!path.empty());
    for (Point next : path) {
        const Point pos = game.player().pos();
        const Point direction{next.x - pos.x, next.y - pos.y};
        game.move(direction);
        while (game.enemy() && !game.lost()) game.fight(game.danger());
        if (!(game.player().pos() == next)) game.move(direction);
        assert(game.player().pos() == next);
    }
    assert(!game.monsters().empty());
    assert(game.level() == 1 && !game.won());
}

int main() {
    testGateStaysSealed();
    testTimerSaturatesAtZero();
    testTimerRoundsUp();
    testNonpositiveElapsedTime();
    testRetryDoesNotResetActiveFloor();
    testPathRejectsInvalidEndpoints();
    testCombatBlocksMovement();
    testInteriorWallCollision();
    testShortestPathsAcrossMaze();
    testRejectsNonCardinalMovement();
    testFirstEncounter();
    Game timed;
    timed.elapse(49999999);
    assert(!timed.lost() && timed.secondsLeft()==1);
    timed.elapse(1);
    assert(timed.expired() && timed.lost() && timed.player().alive());
    timed.move({0,1});
    assert((timed.player().pos()==Point{1,1}));
    timed.retryFloor();
    assert(!timed.lost() && timed.secondsLeft()==50);
    Game bonus;
    for (char key : route(bonus,bonus.fishId())) {
        while (bonus.enemy()) bonus.fight(false);
        bonus.move({(key=='D')-(key=='A'),(key=='S')-(key=='W')});
        while (bonus.enemy()) {
            bonus.fight(false);
            if (!bonus.enemy()) bonus.move({(key=='D')-(key=='A'),(key=='S')-(key=='W')});
        }
    }
    assert(bonus.ready() && bonus.secondsLeft()==55 && bonus.fishId()<0);
    bonus.elapse(55000000);
    bonus.retryFloor();
    assert(!bonus.ready() && bonus.fishId()>=0 && bonus.secondsLeft()==50);
    runCampaign(true);
    runCampaign(false);
    Player hero;
    Monster slime(12,5,1);
    Entity& enemy = slime;
    enemy.damage(50);
    assert(!enemy.alive() && enemy.hp() == 0);
    hero.damage(5);
    hero.heal(20);
    assert(hero.hp() == 100);
    Game game;
    game.move({-1,0});
    assert(game.player().pos().x == 1);
    Point dir = game.map().open({2,1}) ? Point{1,0} : Point{0,1};
    game.move(dir);
    assert((game.player().pos() == Point{1,1}+dir));
    assert(!game.map().open({2,2}) && !game.map().open({-1,5}));
    Battle battle;
    Monster tank(60,9,2);
    battle.play(hero,tank,false);
    battle.play(hero,tank,false);
    assert(tank.charged(battle.turn()) && hero.hp()==88);
    battle.play(hero,tank,true);
    assert(tank.hp()==40 && hero.hp()==88);
    battle.play(hero,slime,false);
    assert(hero.hp()==88);
    hero.pickup(Item::Chest);
    assert(hero.attack()==15 && hero.inventory().weapon()==1);
    assert(hero.drink() && hero.hp()==100);
    assert(!hero.drink() && hero.inventory().potions()==2);
    hero.damage(99);
    assert(hero.drink() && hero.drink() && !hero.drink());
    Bat bat(2);
    Sentinel sentinel(3);
    assert(!bat.charged(1) && bat.charged(2));
    assert(sentinel.charged(1) && !sentinel.charged(2));
    battle.play(hero,tank,true);
    assert(tank.hp()==40 && hero.hp()==89);
    Boss king;
    Monster& polymorphic = king;
    assert(polymorphic.charged(2) && !polymorphic.charged(3));
    assert(game.level()==1 && game.monsters().size()==2);
    for (int i=1;i<=6;i++) {
        Map maze(i);
        assert(maze.open(Game::gate));
        Point p{1,1};
        assert(maze.path(p,{0,0}).empty() && maze.path(p,p).empty());
        for (Point next : maze.path(p,Game::gate)) {
            assert(maze.open(next) && std::abs(next.x-p.x)+std::abs(next.y-p.y)==1);
            p=next;
        }
        assert(p==Game::gate);
        for (int y=1;y<14;y+=2)
            for (int x=1;x<18;x+=2) assert(maze.open({x,y}));
    }
}
