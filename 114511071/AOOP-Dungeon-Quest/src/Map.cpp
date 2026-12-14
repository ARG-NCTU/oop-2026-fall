#include "Map.h"
#include <algorithm>
#include <random>
#include <vector>

Map::Map(int level) {
    // Minimum walk from start via every guard to exit: 36, 88, 104, 128, 144, 164 tiles.
    constexpr int seeds[]={1701,4592,6513,3154,7665,1856};
    std::mt19937 rng(seeds[level-1]);
    carveMaze(rng);
    // Open a few shortcuts between adjacent rooms.
    for (int i=0; i<(level==1?12:std::max(1,11-2*level)); ++i)
        floor[1+2*(rng()%7)][2+2*(rng()%8)] = true;
}

void Map::carveMaze(std::mt19937& rng) {
    std::vector<Point> stack{{1,1}};
    floor[1][1] = true;
    while (!stack.empty()) {
        Point p = stack.back();
        Point steps[] = {{1,0},{-1,0},{0,1},{0,-1}};
        std::shuffle(steps, steps+4, rng);
        bool advanced = false;
        for (Point step : steps) {
            Point mid = p + step, next = mid + step;
            if (next.x < 1 || next.x >= width-1 || next.y < 1 ||
                next.y >= height-1 || open(next)) continue;
            floor[mid.y][mid.x] = floor[next.y][next.x] = true;
            stack.push_back(next);
            advanced = true;
            break;
        }
        if (!advanced) stack.pop_back();
    }
}
bool Map::open(Point p) const {
    return p.x>=0 && p.x<width && p.y>=0 && p.y<height && floor[p.y][p.x];
}
