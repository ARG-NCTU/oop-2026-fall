def wormhole_walk_simulation(moves: str, portals: list[tuple[int, int, int, int]]) -> int:
    """ """
    # create a dict of portals for quick lookup
    portal_dict = {(x1, y1): (x2, y2) for x1, y1, x2, y2 in portals}

    x, y = 0, 0
    max_distance = 0

    for move in moves:
        if move == "N":
            y += 1
        elif move == "S":
            y -= 1
        elif move == "W":
            x -= 1
        elif move == "E":
            x += 1

        # Check for wormhole portals
        if portal := portal_dict.get((x, y)):
            x, y = portal

        distance = x**2 + y**2
        max_distance = max(max_distance, distance)

    return max_distance
