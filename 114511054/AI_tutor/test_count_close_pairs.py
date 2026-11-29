# W8 Part B 測試：由 AI Tutor (Claude Code) 撰寫，受測程式由使用者提供。
import random
import time
import unittest

from count_close_pairs import count_close_pairs, lower_bound, merge_sort, upper_bound


def brute_force(a, b, d):
    return sum(1 for x in a for y in b if abs(x - y) <= d)


class TestCountClosePairs(unittest.TestCase):
    def check(self, a, b, d, expected):
        a_before, b_before = a[:], b[:]
        self.assertEqual(count_close_pairs(a, b, d), expected)
        self.assertEqual((a, b), (a_before, b_before))

    def test_example_1(self):
        self.check([10, 3, 7], [8, 1, 4], 1, 2)

    def test_example_2_duplicates(self):
        self.check([5, 5], [5, 5, 9], 0, 4)

    def test_example_3_empty_a(self):
        self.check([], [1, 2], 3, 0)

    def test_empty_b(self):
        self.check([1, 2, 3], [], 3, 0)

    def test_both_empty(self):
        self.check([], [], 0, 0)

    def test_negative_and_inclusive_boundary(self):
        self.check([-5, 0], [-2, 5], 5, 3)

    def test_just_outside_boundary(self):
        self.check([0], [4, -4, 3, -3], 3, 2)

    def test_no_pairs(self):
        self.check([1], [10], 3, 0)

    def test_single_equal(self):
        self.check([7], [7], 0, 1)

    def test_extreme_values(self):
        self.check([-1000000, 1000000], [1000000, -1000000], 1000000, 2)

    def test_same_list_object(self):
        a = [3, 1, 2]
        self.check(a, a, 1, 7)

    def test_random_against_brute_force(self):
        rng = random.Random(114511054)
        for _ in range(5000):
            a = [rng.randint(-12, 12) for _ in range(rng.randint(0, 15))]
            b = [rng.randint(-12, 12) for _ in range(rng.randint(0, 15))]
            d = rng.randint(0, 8)
            with self.subTest(a=a, b=b, d=d):
                expected = brute_force(a, b, d)
                self.check(a, b, d, expected)
                self.assertEqual(count_close_pairs(b, a, d), expected)

    def test_helpers(self):
        rng = random.Random(8)
        for _ in range(1000):
            values = [rng.randint(-5, 5) for _ in range(rng.randint(0, 12))]
            ordered = merge_sort(values)
            self.assertEqual(ordered, sorted(values))
            for t in range(-7, 8):
                self.assertEqual(lower_bound(ordered, t), sum(v < t for v in values))
                self.assertEqual(upper_bound(ordered, t), sum(v <= t for v in values))

    def test_large_all_equal(self):
        n = 50000
        self.check([1] * n, [1] * n, 0, n * n)

    def test_large_random(self):
        rng = random.Random(12)
        n = 50000
        a = [rng.randint(-1000000, 1000000) for _ in range(n)]
        b = [rng.randint(-1000000, 1000000) for _ in range(n)]
        start = time.perf_counter()
        result = count_close_pairs(a, b, 1000)
        elapsed = time.perf_counter() - start
        print(f"\nlarge random: {elapsed:.2f} s")
        # 獨立對照：排序後雙指標
        sa, sb = sorted(a), sorted(b)
        lo = hi = expected = 0
        for x in sa:
            while lo < n and sb[lo] < x - 1000:
                lo += 1
            while hi < n and sb[hi] <= x + 1000:
                hi += 1
            expected += hi - lo
        self.assertEqual(result, expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
