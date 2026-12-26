def best_rule(tasks, minutes, slots, rules):
    if not rules:
        return None

    best = None
    for rule_name, key_fn in rules:
        ordered = sorted(tasks, key=key_fn, reverse=True)
        total_gain = 0
        used_minutes = 0
        chosen = []

        for name, gain, cost in ordered:
            if len(chosen) >= slots:
                break
            if used_minutes + cost <= minutes:
                chosen.append(name)
                total_gain += gain
                used_minutes += cost

        if best is None or total_gain > best[1]:
            best = (rule_name, total_gain, chosen)

    return best
