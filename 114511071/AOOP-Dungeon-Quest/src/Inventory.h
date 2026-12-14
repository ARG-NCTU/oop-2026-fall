#pragma once
enum class Item { Potion, Chest };
class Inventory {
    int bottles = 2, tier = 0;
public:
    int potions() const { return bottles; }
    int weapon() const { return tier; }
    void collect(Item item) {
        if (item == Item::Chest) ++tier;
        ++bottles;
    }
    bool consume() {
        if (!bottles) return false;
        --bottles;
        return true;
    }
};
