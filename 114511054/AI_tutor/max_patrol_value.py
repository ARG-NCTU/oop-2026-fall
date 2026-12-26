def max_patrol_value(stations, energy, rest):
    n = len(stations)
    memo = {}

    def solve(i, rem_energy):
        if i >= n or rem_energy <= 0:
            return 0

        state = (i, rem_energy)
        if state in memo:
            return memo[state]

        # 不停靠第 i 站
        best = solve(i + 1, rem_energy)

        # 若能量足夠，考慮停靠第 i 站並跳過接下來 rest 站
        value, cost = stations[i]
        if cost <= rem_energy:
            take = value + solve(i + 1 + rest, rem_energy - cost)
            if take > best:
                best = take

        memo[state] = best
        return best

    return solve(0, energy)
