def eventPlanning(events):
    # events[i] = [start, end, reward]
    events.sort(key=lambda x: x[1])
    # dp[i] = [end, best_reward_so_far]
    dp = [[0, 0]]
    for event in events:
        baseline = 0
        for j in dp:
            if event[0] < j[0]:
                break
            baseline = j[1]
        if baseline + event[2] > dp[-1][1]:
            if dp[-1][0] == event[1]:
                dp[-1][1] = baseline + event[2]
            else:
                dp.append([event[1], baseline + event[2]])

    return dp[-1][1]


print(eventPlanning([[1,3,5], [3,5,6], [1,5,10]]))
print(eventPlanning([[4,7,8], [1,4,5], [2,6,9]]))
