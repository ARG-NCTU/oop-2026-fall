from collections import deque


def fewest_moves(n, roads, chargers):
    rev_adj = [[] for _ in range(n)]
    for src, dest in roads:
        rev_adj[dest].append(src)

    dist = [-1] * n
    queue = deque()
    for c in chargers:
        if dist[c] == -1:
            dist[c] = 0
            queue.append(c)

    while queue:
        curr = queue.popleft()
        next_dist = dist[curr] + 1
        for prev in rev_adj[curr]:
            if dist[prev] == -1:
                dist[prev] = next_dist
                queue.append(prev)

    return dist
