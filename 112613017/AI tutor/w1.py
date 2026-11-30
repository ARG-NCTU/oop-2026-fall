def clean_activity_logs(logs, blocked):
    ans = [[] for _ in logs]
    for i in range(len(logs)):
        for j in logs[i]:
            if j not in blocked and j not in ans[i]:
                ans[i].append(j)
    return ans

print(clean_activity_logs([[3, 1, 3, 2], [], [2, 2]], [1]))
