def planRelease(tasks, availableHours: int):
    tasks.sort(key=lambda x: x[1]/x[2], reverse=True)
    taken = []
    impact_score = 0
    for i in tasks:
        if availableHours >= i[2]:
            impact_score += i[1]
            taken.append(i[0])
            availableHours -= i[2]
        if availableHours == 0:
            break

    return taken, impact_score  