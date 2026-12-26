# 0/1 KP style question

def activityPlan(durations, target):
    if sum(durations) < target:
        return 0
    dp = [0] * (target + 1)
    dp[0] = 1
    current_sum = 0
    for activity in durations:
        current_sum += activity
        for i in range(min(current_sum, target+1), -1, -1):
            if i + activity <= target:
                dp[i+activity] += dp[i]

    return dp[target]

print(activityPlan([0,0,0,0,0,1], 1))