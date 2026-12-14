#include "Map.h"
#include <algorithm>
#include <random>
#include <vector>
#include <queue>

Map::Map(int level) {
    // Minimum walk from start via every guard to exit: 36, 88, 104, 128, 144, 164 tiles.
    constexpr int seeds[]={1701,4592,6513,3154,7665,1856};
    std::mt19937 rng(seeds[level-1]);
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
    // Open a few shortcuts between adjacent rooms.
    for (int i=0; i<(level==1?12:std::max(1,11-2*level)); ++i)
        floor[1+2*(rng()%7)][2+2*(rng()%8)] = true;
}
bool Map::open(Point p) const {
    return p.x>=0 && p.x<width && p.y>=0 && p.y<height && floor[p.y][p.x];
}

// Breadth-first search gives the shortest walk through open cells.
std::deque<Point> Map::path(Point start, Point goal) const {
    if (!open(start) || !open(goal)) return {};
    bool seen[height][width]{};
    Point parent[height][width]{};
    std::queue<Point> pending;
    pending.push(start);
    seen[start.y][start.x]=true;
    while (!pending.empty()) {
        Point p=pending.front();
        pending.pop();
        if (p==goal) {
            std::deque<Point> result;
            while (!(p==start)) {
                result.push_front(p);
                p=parent[p.y][p.x];
            }
            return result;
        }
        for (Point d : {Point{1,0},{0,1},{-1,0},{0,-1}}) {
            Point n=p+d;
            if (!open(n) || seen[n.y][n.x]) continue;
            seen[n.y][n.x]=true;
            parent[n.y][n.x]=p;
            pending.push(n);
        }
    }
    return {};
}
