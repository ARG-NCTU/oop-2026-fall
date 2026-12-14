#include "Game.h"
#include <algorithm>

Game::Game() { loadFloor(); }

void Game::elapse(long long microseconds) {
    if (lost() || cleared || microseconds<=0) return;
    remainingUs -= int(std::min<long long>(remainingUs,microseconds));
}

void Game::retryFloor() {
    if (!lost() || cleared) return;
    hero=checkpoint;
    loadFloor();
}
