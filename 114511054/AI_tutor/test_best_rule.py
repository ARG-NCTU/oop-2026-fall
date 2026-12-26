# W9 Part B 測試：由 AI Tutor (Claude Code) 撰寫，受測程式由使用者提供。
import random
import time
import unittest

from best_rule import best_rule

TASKS = [("A", 50, 60), ("B", 40, 30), ("C", 35, 30), ("D", 10, 5)]
GAIN = ("gain", lambda t: t[1])
SHORT = ("short", lambda t: -t[2])
RATE = ("rate", lambda t: t[1] / t[2])
RULES = [GAIN, SHORT, RATE]


def reference(tasks, minutes, slots, rules):
    """獨立對照：每次掃描挑出 key 最大且最早的任務，不使用 sorted。"""
    results = []
    for rule_name, key in rules:
        remaining = list(tasks)
        left, chosen, total = minutes, [], 0
        while remaining:
            pick = 0
            for i in range(1, len(remaining)):
                if key(remaining[i]) > key(remaining[pick]):
                    pick = i
            name, gain, cost = remaining.pop(pick)
            if len(chosen) < slots and cost <= left:
                chosen.append(name)
                left -= cost
                total += gain
        results.append((rule_name, total, chosen))
    if not results:
        return None
    top = max(r[1] for r in results)
    return next(r for r in results if r[1] == top)


class TestBestRule(unittest.TestCase):
    def check(self, tasks, minutes, slots, rules, expected):
        t_before, r_before = tasks[:], rules[:]
        self.assertEqual(best_rule(tasks, minutes, slots, rules), expected)
        self.assertEqual((tasks, rules), (t_before, r_before))

    def test_example_1(self):
        self.check(TASKS, 65, 3, RULES, ("short", 85, ["D", "B", "C"]))

    def test_example_2_tie_between_rules(self):
        self.check(TASKS, 60, 2, RULES, ("gain", 50, ["A"]))

    def test_example_3(self):
        self.check(TASKS, 60, 1, RULES, ("gain", 50, ["A"]))

    def test_no_rules(self):
        self.check(TASKS, 60, 2, [], None)

    def test_no_tasks(self):
        self.check([], 60, 2, RULES, ("gain", 0, []))

    def test_zero_minutes(self):
        self.check(TASKS, 0, 2, RULES, ("gain", 0, []))

    def test_zero_slots(self):
        self.check(TASKS, 60, 0, RULES, ("gain", 0, []))

    def test_equal_keys_keep_order(self):
        tasks = [("X", 10, 5), ("Y", 10, 5), ("Z", 10, 5)]
        self.check(tasks, 10, 5, [GAIN], ("gain", 20, ["X", "Y"]))

    def test_skip_then_continue(self):
        tasks = [("big", 90, 80), ("mid", 50, 30), ("small", 5, 10)]
        self.check(tasks, 40, 3, [GAIN], ("gain", 55, ["mid", "small"]))

    def test_exact_fit(self):
        self.check([("P", 7, 10)], 10, 1, [RATE], ("rate", 7, ["P"]))

    def test_rules_order_reversed_on_tie(self):
        self.check(TASKS, 60, 2, [RATE, SHORT, GAIN], ("rate", 50, ["D", "B"]))

    def test_random_against_reference(self):
        rng = random.Random(114511054)
        for _ in range(3000):
            tasks = [(f"T{i}", rng.randint(0, 6), rng.randint(1, 6))
                     for i in range(rng.randint(0, 9))]
            rules = rng.sample(RULES, rng.randint(0, 3))
            minutes, slots = rng.randint(0, 25), rng.randint(0, 10)
            with self.subTest(tasks=tasks, minutes=minutes, slots=slots):
                self.check(tasks, minutes, slots, rules,
                           reference(tasks, minutes, slots, rules))

    def test_large(self):
        rng = random.Random(9)
        tasks = [(f"T{i}", rng.randint(0, 1000), rng.randint(1, 1000))
                 for i in range(2000)]
        rules = [(f"r{k}", lambda t, k=k: t[1] - k * t[2]) for k in range(20)]
        start = time.perf_counter()
        result = best_rule(tasks, 100000, 2000, rules)
        print(f"\nlarge: {time.perf_counter() - start:.3f} s")
        cost = {name: c for name, _, c in tasks}
        gain = {name: g for name, g, _ in tasks}
        self.assertLessEqual(sum(cost[n] for n in result[2]), 100000)
        self.assertEqual(sum(gain[n] for n in result[2]), result[1])


if __name__ == "__main__":
    unittest.main(verbosity=2)
