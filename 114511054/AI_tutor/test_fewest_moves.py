# W11 Part B 測試：由 AI Tutor (Claude Code) 撰寫，受測程式由使用者提供。
import random
import time
import unittest

from fewest_moves import fewest_moves


def reference(n, roads, chargers):
    """獨立對照：反覆鬆弛到不再變動，不使用 queue 或反向圖。"""
    inf = n + 1
    dist = [inf] * n
    for c in chargers:
        dist[c] = 0
    changed = True
    while changed:
        changed = False
        for src, dest in roads:
            if dist[dest] + 1 < dist[src]:
                dist[src] = dist[dest] + 1
                changed = True
    return [-1 if d >= inf else d for d in dist]


class TestFewestMoves(unittest.TestCase):
    def check(self, n, roads, chargers, expected):
        r_before, c_before = roads[:], chargers[:]
        self.assertEqual(fewest_moves(n, roads, chargers), expected)
        self.assertEqual((roads, chargers), (r_before, c_before))

    def test_example_1(self):
        self.check(5, [(0, 1), (1, 2), (2, 3), (3, 1), (4, 0)], [3], [3, 2, 1, 0, 4])

    def test_example_2(self):
        self.check(4, [(0, 1), (1, 2), (2, 3)], [0, 2], [0, 1, 0, -1])

    def test_example_3_no_chargers(self):
        self.check(3, [(0, 1), (1, 2)], [], [-1, -1, -1])

    def test_single_location(self):
        self.check(1, [], [0], [0])
        self.check(1, [], [], [-1])

    def test_no_roads(self):
        self.check(3, [], [1], [-1, 0, -1])

    def test_all_chargers(self):
        self.check(3, [(0, 1), (1, 2)], [2, 0, 1], [0, 0, 0])

    def test_self_loop_and_duplicate_roads(self):
        self.check(3, [(0, 0), (0, 1), (0, 1), (1, 1), (2, 2)], [1], [1, 0, -1])

    def test_one_way_direction(self):
        self.check(2, [(0, 1)], [0], [0, -1])

    def test_cycle(self):
        self.check(4, [(0, 1), (1, 2), (2, 3), (3, 0)], [0], [0, 3, 2, 1])

    def test_nearest_of_two_chargers(self):
        self.check(5, [(0, 1), (1, 2), (0, 3), (3, 4)], [2, 3], [1, 1, 0, 0, -1])

    def test_random_against_reference(self):
        rng = random.Random(114511054)
        for _ in range(4000):
            n = rng.randint(1, 9)
            roads = [(rng.randrange(n), rng.randrange(n))
                     for _ in range(rng.randint(0, 18))]
            chargers = rng.sample(range(n), rng.randint(0, n))
            with self.subTest(n=n, roads=roads, chargers=chargers):
                self.check(n, roads, chargers, reference(n, roads, chargers))

    def test_large_chain(self):
        n = 20000
        self.check(n, [(i, i + 1) for i in range(n - 1)], [n - 1],
                   list(range(n - 1, -1, -1)))

    def test_large_random(self):
        rng = random.Random(11)
        n = 20000
        roads = [(rng.randrange(n), rng.randrange(n)) for _ in range(50000)]
        for k in (1, 10000):
            chargers = rng.sample(range(n), k)
            start = time.perf_counter()
            result = fewest_moves(n, roads, chargers)
            print(f"\nlarge chargers={k}: {time.perf_counter() - start:.3f} s")
            self.assertEqual(result, reference(n, roads, chargers))


if __name__ == "__main__":
    unittest.main(verbosity=2)
