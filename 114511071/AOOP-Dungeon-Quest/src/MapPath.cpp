#include "Map.h"
#include <queue>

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
