#pragma once
#include "Entity.h"
#include <deque>
#include <random>
class Map {
public:
    static constexpr int width=19, height=15;
    explicit Map(int level=1);
    bool open(Point p) const;
    std::deque<Point> path(Point start, Point goal) const;
private:
    void carveMaze(std::mt19937& rng);
    bool floor[height][width]{};
};
