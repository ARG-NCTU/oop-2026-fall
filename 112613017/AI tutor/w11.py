def minBuses(routes, source, destination):
    if source == destination:
        return 0
    route_sets = [set(i) for i in filter(lambda x: len(x) > 1, routes)]
    
    frontier = [set(), set()]
    # remember to return current+1 when done
    current = 0
    
    _src, _dest = False, False
    for route in route_sets:
        if source in route:
            _src = True
            frontier[0].update(route)
        if destination in route:
            _dest = True

    if not (_src and _dest):
        return -1


    while True:
        print(current, frontier)
        if destination in frontier[current % 2]:
            return current + 1
        
        for stop in frontier[current % 2]:
            for route in route_sets:
                if stop in route:
                    frontier[(current + 1) % 2].update(route)
        if destination in frontier[(current + 1) % 2]:
            return current + 2
        current += 1
        if len(frontier[0]) == len(frontier[1]):
            return -1


print(minBuses([[1,2],[2,3],[3,4],[4,5],[5,6,7],[6,8,9]], 1, 9))