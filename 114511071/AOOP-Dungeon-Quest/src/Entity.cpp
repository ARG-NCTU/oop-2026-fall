#include "Entity.h"
#include <algorithm>
Entity::Entity(int hp, int atk, int def)
    : health(hp), maximum(hp), power(atk), armor(def) {}
void Entity::damage(int amount) {
    health = std::max(0, health - std::max(0, amount));
}
void Entity::heal(int amount) {
    health = std::min(maximum, health + std::max(0, amount));
}
