#pragma once
struct Point {
    int x, y;
    bool operator==(Point p) const { return x == p.x && y == p.y; }
    Point operator+(Point p) const { return {x+p.x, y+p.y}; }
};

class Entity {
    int health, maximum;
protected:
    int power, armor;
    Entity(int hp, int atk, int def);
public:
    virtual ~Entity() = default;
    virtual const char* name() const = 0;
    int hp() const { return health; }
    int maxHp() const { return maximum; }
    int attack() const { return power; }
    int defense() const { return armor; }
    bool alive() const { return health > 0; }
    void damage(int amount);
    void heal(int amount);
};

#include "Inventory.h"
class Player : public Entity {
    Inventory bag;
    Point position{1,1};
public:
    const Inventory& inventory() const { return bag; }
    void pickup(Item item) {
        bag.collect(item);
        if (item == Item::Chest) power += 3;
    }
    bool drink() {
        if (!alive() || hp() == maxHp() || !bag.consume()) return false;
        heal(45);
        return true;
    }
    void advance() { ++armor; heal(25); moveTo({1,1}); }
    Player() : Entity(100, 12, 3) {}
    const char* name() const override { return "Knight"; }
    Point pos() const { return position; }
    void moveTo(Point p) { position = p; }
};

class Monster : public Entity {
public:
    Monster(int hp, int atk, int def) : Entity(hp, atk, def) {}
    const char* name() const override { return "Slime"; }
    virtual bool charged(int turn) const { return turn % 3 == 0; }
};

class Bat final : public Monster {
public:
    explicit Bat(int level) : Monster(18+5*level,9+2*level,level) {}
    const char* name() const override { return "Night Bat"; }
    bool charged(int turn) const override { return turn%2==0; }
};

class Sentinel final : public Monster {
public:
    explicit Sentinel(int level) : Monster(26+6*level,8+2*level,level+2) {}
    const char* name() const override { return "Iron Guard"; }
    bool charged(int turn) const override { return turn%3==1; }
};

class Boss final : public Monster {
public:
    Boss() : Monster(160,24,7) {}
    const char* name() const override { return "Void King"; }
    bool charged(int turn) const override { return turn % 2 == 0; }
};
