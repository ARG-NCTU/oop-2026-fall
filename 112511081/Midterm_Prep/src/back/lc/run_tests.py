import os, random, sys, importlib.util
from collections import deque
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))


class Employee:
    def __init__(self, id, importance, subordinates):
        self.id, self.importance, self.subordinates = id, importance, subordinates


def load(n):
    spec = importlib.util.spec_from_file_location(f"lc{n}", os.path.join(HERE, f"lc{n}.py"))
    m = importlib.util.module_from_spec(spec)
    m.Employee = Employee
    spec.loader.exec_module(m)
    return m


def ops(cls, names, args):
    out, obj = [], None
    for name, a in zip(names, args):
        if obj is None:
            obj = cls(*a); out.append(None)
        else:
            out.append(getattr(obj, name)(*a))
    return out


results = {}
def check(n, got, want, label="example"):
    ok = got == want
    results.setdefault(n, []).append((label, ok))
    if not ok:
        print(f"FAIL {n} {label}: got {got} want {want}")

R = random.Random(1)

# 1603
m = load(1603)
check(1603, ops(m.ParkingSystem, ["P", "addCar", "addCar", "addCar", "addCar"], [[1, 1, 0], [1], [2], [3], [1]]), [None, True, True, False, False])

# 1656
m = load(1656)
check(1656, ops(m.OrderedStream, ["O", "insert", "insert", "insert", "insert", "insert"],
                [[5], [3, "ccccc"], [1, "aaaaa"], [2, "bbbbb"], [5, "eeeee"], [4, "ddddd"]]),
      [None, [], ["aaaaa"], ["bbbbb", "ccccc"], [], ["ddddd", "eeeee"]])
for trial in range(200):
    n = R.randint(1, 30); perm = list(range(1, n + 1)); R.shuffle(perm)
    s = m.OrderedStream(n); have = set(); ptr = 1; ok = True
    for k in perm:
        got = s.insert(k, "v%d" % k); have.add(k); want = []
        while ptr in have:
            want.append("v%d" % ptr); ptr += 1
        ok &= got == want
    check(1656, ok, True, "random")

# 933
m = load(933)
check(933, ops(m.RecentCounter, ["R", "ping", "ping", "ping", "ping"], [[], [1], [100], [3001], [3002]]), [None, 1, 2, 3, 3])
for trial in range(100):
    ts = sorted(R.sample(range(1, 20000), 50)); c = m.RecentCounter(); ok = True
    for i, t in enumerate(ts):
        ok &= c.ping(t) == sum(1 for x in ts[:i + 1] if t - 3000 <= x <= t)
    check(933, ok, True, "random")

# 303
m = load(303)
check(303, ops(m.NumArray, ["N", "sumRange", "sumRange", "sumRange"], [[[-2, 0, 3, -5, 2, -1]], [0, 2], [2, 5], [0, 5]]), [None, 1, -1, -3])

# 232
m = load(232)
check(232, ops(m.MyQueue, ["Q", "push", "push", "peek", "pop", "empty"], [[], [1], [2], [], [], []]), [None, None, None, 1, 1, False])
for trial in range(200):
    q = m.MyQueue(); ref = deque(); ok = True
    for _ in range(60):
        op = R.choice(["push", "push", "pop", "peek", "empty"])
        if op == "push":
            x = R.randint(1, 9); q.push(x); ref.append(x)
        elif op == "pop" and ref:
            ok &= q.pop() == ref.popleft()
        elif op == "peek" and ref:
            ok &= q.peek() == ref[0]
        elif op == "empty":
            ok &= q.empty() == (not ref)
    check(232, ok, True, "random")

# 225
m = load(225)
check(225, ops(m.MyStack, ["S", "push", "push", "top", "pop", "empty"], [[], [1], [2], [], [], []]), [None, None, None, 2, 2, False])
for trial in range(200):
    st = m.MyStack(); ref = []; ok = True
    for _ in range(60):
        op = R.choice(["push", "push", "pop", "top", "empty"])
        if op == "push":
            x = R.randint(1, 9); st.push(x); ref.append(x)
        elif op == "pop" and ref:
            ok &= st.pop() == ref.pop()
        elif op == "top" and ref:
            ok &= st.top() == ref[-1]
        elif op == "empty":
            ok &= st.empty() == (not ref)
    check(225, ok, True, "random")

# 705
m = load(705)
check(705, ops(m.MyHashSet, ["H", "add", "add", "contains", "contains", "add", "contains", "remove", "contains"],
               [[], [1], [2], [1], [3], [2], [2], [2], [2]]), [None, None, None, True, False, None, True, None, False])
hs = m.MyHashSet(); hs.add(0); hs.add(10 ** 6)
check(705, (hs.contains(0), hs.contains(10 ** 6), hs.contains(999999)), (True, True, False), "keys 0 and 10^6")

# 706
m = load(706)
check(706, ops(m.MyHashMap, ["H", "put", "put", "get", "get", "put", "get", "remove", "get"],
               [[], [1, 1], [2, 2], [1], [3], [2, 1], [2], [2], [2]]), [None, None, None, 1, -1, None, 1, None, -1])
hm = m.MyHashMap(); ref = {}; ok = True
for _ in range(5000):
    k = R.choice([0, 999, 1000, 10 ** 6, R.randint(0, 10 ** 6)]); op = R.random()
    if op < 0.5:
        v = R.randint(0, 10 ** 6); hm.put(k, v); ref[k] = v
    elif op < 0.7:
        hm.remove(k); ref.pop(k, None)
    else:
        ok &= hm.get(k) == ref.get(k, -1)
check(706, ok, True, "random incl. 0, 1000, 10^6")

# 690
m = load(690)
E = Employee
check(690, m.Solution().getImportance([E(1, 5, [2, 3]), E(2, 3, []), E(3, 3, [])], 1), 11)
check(690, m.Solution().getImportance([E(1, 2, [5]), E(5, -3, [])], 5), -3, "example 2")

# 1598
m = load(1598)
check(1598, m.Solution().minOperations(["d1/", "d2/", "../", "d21/", "./"]), 2)
check(1598, m.Solution().minOperations(["d1/", "d2/", "./", "d3/", "../", "d31/"]), 3, "example 2")
check(1598, m.Solution().minOperations(["d1/", "../", "../", "../"]), 0, "example 3")

# 1700
m = load(1700)
def sim1700(st, sw):
    q = deque(st); sw = list(sw); stuck = 0
    while sw and stuck < len(q):
        if q[0] == sw[0]:
            q.popleft(); sw.pop(0); stuck = 0
        else:
            q.append(q.popleft()); stuck += 1
    return len(q)
check(1700, m.Solution().countStudents([1, 1, 0, 0], [0, 1, 0, 1]), 0)
check(1700, m.Solution().countStudents([1, 1, 1, 0, 0, 1], [1, 0, 0, 0, 1, 1]), 3, "example 2")
ok = True
for _ in range(500):
    n = R.randint(1, 10); st = [R.randint(0, 1) for _ in range(n)]; sw = [R.randint(0, 1) for _ in range(n)]
    ok &= m.Solution().countStudents(st[:], sw[:]) == sim1700(st, sw)
check(1700, ok, True, "random vs simulation")

# 2073
m = load(2073)
def sim2073(t, k):
    t = t[:]; q = deque(range(len(t))); time = 0
    while True:
        i = q.popleft(); t[i] -= 1; time += 1
        if t[i] == 0:
            if i == k:
                return time
        else:
            q.append(i)
check(2073, m.Solution().timeRequiredToBuy([2, 3, 2], 2), 6)
check(2073, m.Solution().timeRequiredToBuy([5, 1, 1, 1], 0), 8, "example 2")
ok = True
for _ in range(500):
    n = R.randint(1, 8); t = [R.randint(1, 6) for _ in range(n)]; k = R.randrange(n)
    ok &= m.Solution().timeRequiredToBuy(t, k) == sim2073(t, k)
check(2073, ok, True, "random vs simulation")

# 703
m = load(703)
check(703, ops(m.KthLargest, ["K", "add", "add", "add", "add", "add"], [[3, [4, 5, 8, 2]], [3], [5], [10], [9], [4]]), [None, 4, 5, 5, 8, 8])
check(703, ops(m.KthLargest, ["K", "add", "add", "add", "add"], [[4, [7, 7, 7, 7, 8, 3]], [2], [10], [9], [9]]), [None, 7, 7, 7, 8], "example 2")
check(703, ops(m.KthLargest, ["K", "add", "add"], [[1, []], [-3], [-2]]), [None, -3, -2], "empty nums")

# 1396
m = load(1396)
u = m.UndergroundSystem()
for a in [(45, "Leyton", 3), (32, "Paradise", 8), (27, "Leyton", 10)]: u.checkIn(*a)
for a in [(45, "Waterloo", 15), (27, "Waterloo", 20), (32, "Cambridge", 22)]: u.checkOut(*a)
r1 = u.getAverageTime("Paradise", "Cambridge"); r2 = u.getAverageTime("Leyton", "Waterloo")
u.checkIn(10, "Leyton", 24); r3 = u.getAverageTime("Leyton", "Waterloo")
u.checkOut(10, "Waterloo", 38); r4 = u.getAverageTime("Leyton", "Waterloo")
check(1396, [r1, r2, r3, r4], [14.0, 11.0, 11.0, 12.0])

# 2043
m = load(2043)
check(2043, ops(m.Bank, ["B", "withdraw", "transfer", "deposit", "transfer", "withdraw"],
                [[[10, 100, 20, 50, 30]], [3, 10], [5, 1, 20], [5, 20], [3, 4, 15], [10, 50]]),
      [None, True, True, True, False, False])

print()
for n in [1603, 1656, 933, 303, 232, 225, 705, 706, 690, 1598, 1700, 2073, 703, 1396, 2043]:
    rs = results.get(n, [])
    print(f"{n:>5}: {'PASS' if rs and all(ok for _, ok in rs) else 'FAIL'}  ({len(rs)} checks)")
