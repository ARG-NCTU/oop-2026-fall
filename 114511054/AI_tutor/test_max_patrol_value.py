# W10 Part B 測試：由 AI Tutor (Claude Code) 撰寫，受測程式由使用者提供。
import random
import time
import unittest
from itertools import combinations

from max_patrol_value import max_patrol_value

STATIONS = [(6, 3), (10, 4), (7, 3), (5, 2)]


def brute_force(stations, energy, rest):
    n = len(stations)
    best = 0
    for r in range(n + 1):
        for pick in combinations(range(n), r):
            if any(b - a <= rest for a, b in zip(pick, pick[1:])):
                continue
            if sum(stations[i][1] for i in pick) <= energy:
                best = max(best, sum(stations[i][0] for i in pick))
    return best


def bottom_up(stations, energy, rest):
    n = len(stations)
    table = [[0] * (energy + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        value, cost = stations[i]
        after = table[min(n, i + 1 + rest)]
        for e in range(energy + 1):
            best = table[i + 1][e]
            if cost <= e:
                best = max(best, value + after[e - cost])
            table[i][e] = best
    return table[0][energy]


class TestMaxPatrolValue(unittest.TestCase):
    def check(self, stations, energy, rest, expected):
        before = stations[:]
        self.assertEqual(max_patrol_value(stations, energy, rest), expected)
        self.assertEqual(stations, before)

    def test_example_1(self):
        self.check(STATIONS, 7, 0, 17)

    def test_example_2(self):
        self.check(STATIONS, 7, 1, 15)

    def test_example_3(self):
        self.check(STATIONS, 100, 3, 10)

    def test_no_stations(self):
        self.check([], 5, 1, 0)

    def test_zero_energy(self):
        self.check(STATIONS, 0, 1, 0)

    def test_not_enough_energy(self):
        self.check(STATIONS, 1, 0, 0)

    def test_exact_energy(self):
        self.check([(9, 5)], 5, 0, 9)

    def test_rest_larger_than_stations(self):
        self.check(STATIONS, 100, 200, 10)

    def test_greedy_first_stop_is_wrong(self):
        self.check([(5, 1), (9, 1), (5, 1)], 10, 1, 10)

    def test_consecutive_calls_are_independent(self):
        self.check(STATIONS, 7, 1, 15)
        self.check([(1, 1)], 7, 1, 1)
        self.check(STATIONS, 7, 0, 17)
        self.check(STATIONS, 7, 1, 15)

    def test_random_against_brute_force(self):
        rng = random.Random(114511054)
        for _ in range(3000):
            stations = [(rng.randint(0, 9), rng.randint(1, 6))
                        for _ in range(rng.randint(0, 9))]
            energy, rest = rng.randint(0, 20), rng.randint(0, 5)
            with self.subTest(stations=stations, energy=energy, rest=rest):
                self.check(stations, energy, rest,
                           brute_force(stations, energy, rest))

    def test_large(self):
        rng = random.Random(10)
        for rest in (0, 1, 5, 200):
            stations = [(rng.randint(0, 1000), rng.randint(1, 100))
                        for _ in range(200)]
            start = time.perf_counter()
            result = max_patrol_value(stations, 1000, rest)
            print(f"\nlarge rest={rest}: {time.perf_counter() - start:.3f} s")
            self.assertEqual(result, bottom_up(stations, 1000, rest))

    def test_large_all_cost_one(self):
        stations = [(1, 1)] * 200
        self.check(stations, 1000, 0, 200)
        self.check(stations, 1000, 1, 100)


if __name__ == "__main__":
    unittest.main(verbosity=2)
