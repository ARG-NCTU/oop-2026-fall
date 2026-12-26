# AOOP 期中複習講義（MIT 6.0001 Lec 5–12）

> 依序對應 AI tutor W1–W8。每講分成：核心觀念 → 投影片範例 → 易錯點 → 你學習單裡「還不確定」的問題解答（標 🙋）。
> 讀完一講就去做 [練習題](AOOP_Midterm_Quiz.html) 的那一講。

---

## Lec 5（W1）Tuples, Lists, Aliasing, Mutability, Cloning

### 核心觀念
| | tuple | list |
|---|---|---|
| 寫法 | `(1, 'a')`、單元素 `(1,)` | `[1, 'a']`、`[1]` |
| 可變？ | ✘ immutable | ✔ mutable |
| 可當 dict key？ | ✔（內部全 immutable 時） | ✘ |
| 常見用途 | 交換、函式回傳多值、固定資料 | 會增刪改的集合 |

- **mutable = 物件本身可以原地被改**。改 mutable 物件時，所有指向它的名字都看得到 → 這就是 **side effect**。
- **變數只是名字（label），指向物件**。`b = a` 不複製，只是多一個名字 → **alias**。
- **重新綁定（rebind）≠ 修改（mutate）**：`a = a + [1]` 是讓 a 指向新物件；`a.append(1)` 是改原物件。

### 投影片範例
```python
t = (2, "mit", 3)
t[1:2]        # ('mit',)  ← 切片結果仍是 tuple
t[1] = 4      # TypeError
(x, y) = (y, x)           # 交換
def quotient_and_remainder(x, y):
    return (x // y, x % y) # 回傳多值

L = [2, 1, 3, 6, 3, 7, 0]
L.remove(2)   # [1,3,6,3,7,0]   只刪第一個
L.remove(3)   # [1,6,3,7,0]
del(L[1])     # [1,3,7,0]
L.pop()       # 回傳 0，L = [1,3,7]

list("I<3 cs")        # ['I','<','3',' ','c','s']
"I<3 cs".split('<')   # ['I', '3 cs']
'_'.join(['a','b','c'])  # 'a_b_c'

warm = ['red','yellow','orange']
hot = warm; hot.append('pink')   # warm 也多 pink（alias）
cool = ['blue','green','grey']
chill = cool[:]; chill.append('black')  # cool 不變（clone）
sortedwarm = warm.sort()   # None！warm 被排序
sortedcool = sorted(cool)  # 新 list，cool 不變
```

### 方法速查（必背）
| 操作 | 改原 list? | 回傳 |
|---|---|---|
| `append` `extend` `sort` `reverse` `remove` `insert` `clear` | ✔ | `None` |
| `pop()` | ✔ | 被刪元素 |
| `+` `sorted()` `L[:]` `list(L)` `L.copy()` | ✘ | 新 list |

### 易錯點
1. `L = L.append(5)` → L 變 `None`。
2. 迭代中修改：
   ```python
   L1 = [1,2,3,4]; L2 = [1,2,5,6]
   for e in L1:
       if e in L2: L1.remove(e)
   # L1 == [2,3,4]：移掉 1 後 2 前移到 index 0，計數器跑到 index 1 → 跳過 2
   # 修正：for e in L1[:]   （L1_copy = L1 沒用，是 alias）
   ```
3. 巢狀 list 存的是「參照」：`brightcolors = [warm]` 之後改 `warm`，`brightcolors` 也變。
4. `(1)` 是 int，`(1,)` 才是 tuple。
5. `t = (1, [2,3]); t[1].append(4)` 可以；`t[1] = [5]` 不行。

### 🙋 你在 W1 不確定的：巢狀 list 怎麼做「連內層都獨立」的複製？
```python
import copy
L = [[1, 2], [3]]
M1 = L[:]              # 淺拷貝：外層新，內層同一個 → M1[0].append(9) 會改到 L
M2 = copy.deepcopy(L)  # 深拷貝：遞迴複製每一層 → 完全獨立
M3 = [row[:] for row in L]  # 只有兩層時也可以這樣
```
同理 `[[0]*3]*3` 三列是同一個 list，正確寫法 `[[0]*3 for _ in range(3)]`。

---

## Lec 6（W2）Recursion, Dictionaries

### 核心觀念
- **遞迴 = 把問題縮小成同類的小問題**。兩個要件：**base case**（直接回答）＋ **recursive step**（往 base case 收斂）。
- 每次呼叫都建立**新的 frame/scope**，各有自己的參數值；回傳時一層一層退回。
- **數學歸納法**：證明 base case 成立，並證明「k 成立 ⇒ k+1 成立」，就能說明遞迴程式正確。
- **迭代 vs 遞迴**：可以互換；遞迴常更直觀（Hanoi、fib），迭代沒有呼叫開銷。

### 投影片範例
```python
def mult(a, b):            # a*b = a + a*(b-1)
    if b == 1: return a
    return a + mult(a, b-1)

def fact(n):
    if n == 1: return 1
    return n * fact(n-1)

def towers(n, fr, to, spare):   # 移動次數 2^n - 1
    if n == 1: printMove(fr, to)
    else:
        towers(n-1, fr, spare, to)
        towers(1, fr, to, spare)
        towers(n-1, spare, to, fr)

def fib(x):                # fib(0)=fib(1)=1，有兩個 base case
    if x == 0 or x == 1: return 1
    return fib(x-1) + fib(x-2)

def fib_efficient(n, d):   # memoization，d = {1:1, 2:2}
    if n in d: return d[n]
    ans = fib_efficient(n-1, d) + fib_efficient(n-2, d)
    d[n] = ans
    return ans

def isPalindrome(s):       # 先轉小寫、去掉非字母，再比頭尾
    def toChars(s): ...
    def isPal(s):
        if len(s) <= 1: return True
        return s[0] == s[-1] and isPal(s[1:-1])
```
- 兔子問題：fib 用來數兔子對數；不做 memo 時 fib(n) 呼叫次數指數成長。

### Dictionary
```python
grades = {'Ana':'B', 'John':'A+'}
grades['Sylvan'] = 'A'   # 新增
grades['Ana'] = 'A'      # 覆蓋（key 唯一）
'John' in grades         # True，只查 key
del(grades['Ana'])
grades.keys(), grades.values()
grades['Bob']            # KeyError → 用 grades.get('Bob') 回 None
```
- **key：唯一、immutable（hashable）**：int、float、str、tuple、bool 可以；list、dict 不行（TypeError: unhashable）。
- **value：任何型別、可重複**。
- 投影片 `lyrics_to_frequencies`（數字頻）→ `most_common_words`（找最大值與對應字）→ `words_often`（反覆取出最常見字，會**修改** dict）。
- 查詢平均 O(1)（hash）vs list 線性 O(n)。

### 🙋 你在 W2 不確定的：遞迴上限約 1000 層，什麼時候改用 loop？
`sys.getrecursionlimit()` 預設 1000，超過 → `RecursionError`。**深度會跟 n 線性成長**（如遞迴 fact(5000)、走訪很長的 list）就改 loop；**深度是 log n 或很小**（二分、樹結構、Hanoi 的 n 很小）用遞迴沒問題。另外重複子問題要加 memo，否則慢的不是深度而是呼叫次數。

---

## Lec 7（W3）Testing, Debugging, Exceptions, Assertions

### 核心觀念
- **Defensive programming**：寫 spec、模組化、檢查輸入輸出條件。
- **Testing（驗證）**：比對輸入輸出是否符合 spec → 找出**有沒有錯**。**Debugging**：研究事件找出**為什麼錯**並修正。
- 測試層級：**Unit**（單一函式/模組）→ **Regression**（修改後重跑舊測試）→ **Integration**（整體一起測）。
- 測試方法：
  - **Black box**：只看 spec 設計測資，可由他人撰寫、實作改變測資仍可用。
  - **Glass box**：看程式碼，追求 **path-complete**（每條路徑都走過）。但 path-complete 仍可能漏 bug → 也要測邊界值。
  ```python
  def abs(x):
      if x < -1: return -x   # bug：應為 x < 0
      else: return x
  # 用 2 和 -2 測是 path-complete，卻漏掉 abs(-1) == -1
  ```
- 邊界／極端值：空 list、單一元素、很大或很小的數、0、負數。
- Bug 分類：**overt**（明顯：當掉、無窮迴圈）vs **covert**（回傳看似合理的錯值）；**persistent**（每次發生）vs **intermittent**（偶爾）。最難是 **covert + intermittent**。
- Debug 工具：print（用 **bisection** 放在中間縮小範圍）、讀錯誤訊息、解釋給橡皮鴨聽、別急著改，先找出原因。

### 例外
| 運算 | 例外 |
|---|---|
| `[1,2,3][4]` | IndexError |
| `int('a')` | ValueError |
| `'3' + 4`、`'a'/4` | TypeError |
| 未定義名字 | NameError |
| `d['nokey']` | KeyError |
| `1/0` | ZeroDivisionError |
| `obj.nothing` | AttributeError |
| 語法錯 | SyntaxError（執行前就報錯） |

```python
try:
    a = int(input("num: "))
    b = int(input("num: "))
    print(a / b)
except ValueError:
    print("Could not convert to a number.")
except ZeroDivisionError:
    print("Can't divide by zero")
except:                       # 其他所有例外
    print("Something went very wrong.")
else:                         # try 沒例外才執行
    print("ok")
finally:                      # 一定執行（含 return/break 前）
    print("cleanup")
```
- `raise ValueError("something is wrong")` 主動拋出。
- 投影片 `get_ratios(L1, L2)`：除以 0 時存 `float('nan')`；其他錯誤 `raise ValueError('get_ratios called with bad arg')`。
- 投影片 `avg(grades)`：`assert len(grades) != 0, 'no grades data'` → 條件為假時 AssertionError。
- **assert 用途**：檢查前置條件/不變量，讓錯誤**一發生就停**，方便定位。**不提供恢復機制**，不適合處理使用者輸入錯誤。

### 🙋 你在 W3 不確定的：什麼時候 `raise`、什麼時候回傳特別值？
- **呼叫者沒辦法合理繼續**（參數型別錯、違反 spec）→ `raise`，錯誤不會被默默吞掉。
- **這是可預期、結果仍有意義的狀況**，而且呼叫者會一起處理一批資料 → 回傳特別值，例如 `get_ratios` 某一組除以 0 時放 `nan`，其他比值仍可用。
- 回傳 `None` 的風險：呼叫者忘了檢查，錯誤延後才爆（變成 covert bug）。

---

## Lec 8（W4）Object Oriented Programming

### 核心觀念
- Python 中**一切都是物件**；每個物件有：**型別**、**內部資料表示**、**一組互動介面（methods）**。
- **class** 定義新型別（藍圖）；**instance** 是 class 的具體物件。
- 屬性（attributes）：**data attributes**（`self.x`）＋ **methods/procedural attributes**（屬於 class 的函式）。
- **Data abstraction / encapsulation**：把介面（怎麼用）和實作（怎麼存）分開 → 可換實作、降低複雜度、易維護。

### 投影片範例
```python
class Coordinate(object):
    def __init__(self, x, y):       # 建立時自動呼叫
        self.x = x
        self.y = y
    def distance(self, other):
        x_diff_sq = (self.x - other.x)**2
        y_diff_sq = (self.y - other.y)**2
        return (x_diff_sq + y_diff_sq)**0.5
    def __str__(self):
        return "<" + str(self.x) + "," + str(self.y) + ">"

c = Coordinate(3, 4); origin = Coordinate(0, 0)
c.distance(origin)              # 5.0
Coordinate.distance(c, origin)  # 同上，自己把 c 傳給 self
print(c)                        # <3,4>（沒 __str__ 會印 <__main__.Coordinate object at 0x...>）
type(c)                         # <class '__main__.Coordinate'>
isinstance(c, Coordinate)       # True
```
- **Special methods**：`__add__` `+`、`__sub__` `-`、`__mul__` `*`、`__eq__` `==`、`__lt__` `<`、`__len__` `len()`、`__str__` `print`/`str()`、`__float__` `float()`。
- **Fraction**：`__add__` 回傳新 Fraction、`__float__` 回傳 `num/denom`、`inverse()` 回傳新 Fraction。
- **intSet**：用 list `self.vals` 存；`insert` 若不存在才加；`member`；`remove` 用 try/except，找不到 `raise ValueError(str(e) + ' not found')`；`__str__` 排序後輸出 `{1,2,3}`。

### 易錯點
1. 方法第一個參數 `self` 不能漏，否則 `TypeError: takes 1 positional argument but 2 were given`。
2. `__str__` **必須回傳 str**，不能回傳 int 或 print 了事。
3. 沒定義 `__eq__` → `==` 比的是**是否同一物件**（同 `is`），屬性相同也 False。
4. `p2 = p1` 是 alias；改 `p2.x`，`p1.x` 也變。

### 🙋 你在 W4 不確定的：Python 沒有 private，怎麼避免別人直接改屬性？
- 慣例：名字前加一條底線 `_x` 代表「內部用，請勿直接碰」。
- 兩條底線 `__x` 會做 **name mangling**（變成 `_Coordinate__x`），外面不容易誤改，但仍不是真正的保護。
- 用 getter/setter（或 `@property`）讓存取經過 method，可在 setter 裡檢查合法性。
- 投影片立場：Python 不阻止你，但**良好風格**是只透過 method 存取 data attributes。

---

## Lec 9（W5）Python Classes and Inheritance

### 核心觀念
- **Getters / setters**：`get_age()`、`set_age(newage)`；保持資訊隱藏，內部表示改變時外部程式不必改。
- **Default arguments**：`def set_name(self, newname=""):`，呼叫時可省略。
- 可以在 class 外動態加屬性 `a.size = "tiny"`（合法但不好）。
- **Hierarchy**：parent（superclass）→ child（subclass）。子類別**繼承**父類別所有 data 與 methods，可以：①新增屬性 ②新增方法 ③**override** 父類別方法。
- **方法查找順序**：instance 自己 → 自己的 class → 父類別 → … → `object`。

### 投影片範例
```python
class Animal(object):
    def __init__(self, age):
        self.age = age
        self.name = None
    def get_age(self): return self.age
    def set_name(self, newname=""): self.name = newname
    def __str__(self): return "animal:" + str(self.name) + ":" + str(self.age)

class Cat(Animal):                 # 沒寫 __init__ → 用 Animal 的
    def speak(self): print("meow")
    def __str__(self): return "cat:" + str(self.name) + ":" + str(self.age)

class Person(Animal):
    def __init__(self, name, age):
        Animal.__init__(self, age)  # 要自己呼叫父類別 __init__
        self.set_name(name)
        self.friends = []
    def speak(self): print("hello")
    def age_diff(self, other): ...

class Student(Person):
    def __init__(self, name, age, major=None):
        Person.__init__(self, name, age)
        self.major = major
    def speak(self):               # override，用 random 隨機說話
        r = random.random()
        ...

class Rabbit(Animal):
    tag = 1                        # class variable：所有 instance 共用
    def __init__(self, age, parent1=None, parent2=None):
        Animal.__init__(self, age)
        self.parent1 = parent1
        self.parent2 = parent2
        self.rid = Rabbit.tag      # instance 存當下的值
        Rabbit.tag += 1
    def get_rid(self): return str(self.rid).zfill(3)   # '001'
    def __add__(self, other):      # r4 = r1 + r2 → 新兔子，父母是 r1、r2
        return Rabbit(0, self, other)
    def __eq__(self, other):       # 兩種父母順序都算相同
        parents_same = self.parent1.rid == other.parent1.rid \
                   and self.parent2.rid == other.parent2.rid
        parents_opposite = self.parent2.rid == other.parent1.rid \
                   and self.parent1.rid == other.parent2.rid
        return parents_same or parents_opposite
```

### 易錯點
1. 子類別**自己寫了 `__init__`**，父類別的 `__init__` **不會**自動執行。
2. `a1.tag = 99` 是在 instance 上建立新屬性，遮住 class variable；`Rabbit.tag` 不變。要改共用值須寫 `Rabbit.tag = ...`。
3. `self.rid = Rabbit.tag` 存的是當時的整數值，之後 `Rabbit.tag += 1` 不影響舊兔子的 rid。
4. `isinstance(student, Person)`、`isinstance(student, Animal)` 都是 True。
5. Cat 沒有 `speak` 以外的新方法時，`Animal` 物件呼叫 `speak()` → AttributeError（父類別沒有子類別的方法）。

### 🙋 你在 W5 不確定的：`Animal.__init__(self, age)` vs `super().__init__(age)`？
- 效果在單一繼承時相同。
- `Animal.__init__(self, age)`：明確指定父類別，**要自己傳 self**；投影片用這種，直觀。
- `super().__init__(age)`：**不用傳 self、也不用寫死父類名**，改父類時不必改這行；多重繼承時會依 MRO 正確呼叫。一般程式建議用 `super()`，考試看到兩者都要認得。

---

## Lec 10（W6）Understanding Program Efficiency, Part 1

### 核心觀念
- 評估效率三種方法：
  | 方法 | 會隨什麼變？ | 缺點 |
  |---|---|---|
  | **Timing**（`time.clock()`）| 機器、實作、輸入 | 不能比較演算法本身 |
  | **Counting operations** | 實作、輸入（不受機器影響） | 沒有清楚定義哪些算一個 op |
  | **Order of growth** | 只看輸入規模 n 成長的趨勢 | — 最佳 |
- 分析時看**最差情況（worst case）**，並描述「輸入變大時執行時間如何成長」。
- **Big O**：成長率的**上界**；化簡規則：**丟掉常數與係數、只留主導項**。
  - `n² + 2n + 2` → O(n²)；`n² + 100000n + 3¹⁰⁰⁰` → O(n²)；`log(n) + n + 4` → O(n)；`0.0001·n·log(n) + 300n` → O(n log n)；`2n³⁰ + 3ⁿ` → O(3ⁿ)
- **Law of Addition**（依序）：O(f(n)) + O(g(n)) = O(f(n) + g(n)) → 取較大的。
- **Law of Multiplication**（巢狀）：O(f(n)) · O(g(n))。
- 成長階層：**O(1) < O(log n) < O(n) < O(n log n) < O(nᶜ) < O(cⁿ)**。

### 投影片範例
```python
def linear_search(L, e):           # 未排序 O(n)
    found = False
    for i in range(len(L)):
        if e == L[i]: found = True
    return found

def search(L, e):                  # 已排序，提早停；最差仍 O(n)
    for i in range(len(L)):
        if L[i] == e: return True
        if L[i] > e: return False
    return False

def addDigits(s):                  # O(len(s))
    val = 0
    for c in s: val += int(c)
    return val

def fact_iter(n):                  # O(n)
    prod = 1
    for i in range(1, n+1): prod *= i
    return prod

def isSubset(L1, L2):              # O(len(L1)*len(L2))
    for e1 in L1:
        matched = False
        for e2 in L2:
            if e1 == e2: matched = True; break
        if not matched: return False
    return True

def intersect(L1, L2):             # 第一段 O(n²)，第二段 O(n²) → O(n²)
    tmp = []
    for e1 in L1:
        for e2 in L2:
            if e1 == e2: tmp.append(e1)
    res = []
    for e in tmp:
        if not(e in res): res.append(e)   # e in res 本身是 O(n)
    return res
```

### 易錯點
1. **巢狀迴圈不一定 O(n²)**：要看內層計數器怎麼變（內層減半 → O(n log n)；內層固定 10 次 → O(n)）。
2. **同階 ≠ 同速**：O(n) 的兩個演算法可差 100 倍常數。
3. **最佳情況 O(1) 不代表整體效能**：Big O 一般講最差。
4. `e in L`（list）本身是 O(n)，藏在迴圈裡會讓複雜度乘上去。

---

## Lec 11（W7）Understanding Program Efficiency, Part 2

### 各類複雜度代表
| 類別 | 例子 |
|---|---|
| O(1) | 存取 `L[i]`、算術、dict 查詢（平均） |
| O(log n) | bisection search（傳索引）、`intToStr`、對 `str(n)` 的每一位處理 |
| O(n) | linear search、`fact_iter`、`fact_recur`、bisect_search1 的總複製成本 |
| O(n log n) | merge sort |
| O(n²) | 巢狀迴圈、isSubset、intersect、selection/bubble sort |
| O(2ⁿ) | 遞迴 fib（無 memo）、Hanoi、`genSubsets`（power set） |

### 投影片範例
```python
def bisect_search1(L, e):          # 每層切片複製
    if L == []: return False
    elif len(L) == 1: return L[0] == e
    else:
        half = len(L)//2
        if L[half] > e: return bisect_search1(L[:half], e)
        else:           return bisect_search1(L[half:], e)
# 呼叫 O(log n) 次；每次切片複製 O(n)；仔細算：n + n/2 + n/4 + … ≈ 2n → O(n)

def bisect_search2(L, e):          # 傳 low/high 索引，不複製
    def bisect_search_helper(L, e, low, high):
        if high == low: return L[low] == e
        mid = (low + high)//2
        if L[mid] == e: return True
        elif L[mid] > e:
            if low == mid: return False
            else: return bisect_search_helper(L, e, low, mid - 1)
        else: return bisect_search_helper(L, e, mid + 1, high)
    if len(L) == 0: return False
    else: return bisect_search_helper(L, e, 0, len(L) - 1)
# O(log n)

def intToStr(i):                   # 迴圈次數 = i 的位數 → O(log i)
    digits = '0123456789'
    if i == 0: return '0'
    res = ''
    while i > 0:
        res = digits[i%10] + res
        i = i//10
    return res

def genSubsets(L):                 # 2^n 個子集 → O(2^n)
    if len(L) == 0: return [[]]
    smaller = genSubsets(L[:-1])
    extra = L[-1:]
    new = []
    for small in smaller: new.append(small + extra)
    return smaller + new
```

### 易錯點
1. **遞迴複雜度 = 呼叫次數 × 每次呼叫的工作量**；只看深度會錯（切片複製就是例子）。
2. **輸入減半 ≠ 必定 O(log n)**：若每層做 O(n) 事情又分兩支（merge sort）→ O(n log n)。
3. `fact_recur` 與 `fact_iter` 同為 O(n)，遞迴版多了函式呼叫開銷，但同階。
4. `fib` 遞迴每次分兩支 → 指數；加 memo 後 → O(n)。
5. 複雜度相對於「輸入大小」：`intToStr(i)` 若以位數 d 為 n 則 O(n)，以數值 i 則 O(log i)。

---

## Lec 12（W8）Searching and Sorting

### 搜尋
- **Linear search**：不需排序，O(n)。
- **Bisection search**：**需已排序**，O(log n)。
- **何時先排序？** 排序成本 ≥ O(n)，若只搜一次，sort + O(log n) 不會比 O(n) 好；**要搜很多次（k 次）**時，`sort + k·log n` 可小於 `k·n` → 排序成本被**攤提（amortized）**。

### 排序
| 演算法 | 最差 | 想法／特點 |
|---|---|---|
| Monkey / Bogo sort | **無上界** | 隨機打亂直到排好；最佳 O(n)（檢查一次） |
| Bubble sort | O(n²) | 相鄰比較交換，一輪後最大值「浮」到最後；**某一輪沒交換就停** |
| Selection sort | O(n²) | 每輪把剩下最小的放到前面；**不會提早停**；loop invariant：前綴已排序且 ≤ 後綴所有元素 |
| Merge sort | **O(n log n)** | divide & conquer：切半遞迴排序，再 merge；log n 層 × 每層 O(n)；base case `len(L) < 2` |

```python
def bubble_sort(L):
    swap = False
    while not swap:
        swap = True
        for j in range(1, len(L)):
            if L[j-1] > L[j]:
                swap = False
                L[j], L[j-1] = L[j-1], L[j]

def selection_sort(L):
    suffixSt = 0
    while suffixSt != len(L):
        for i in range(suffixSt, len(L)):
            if L[i] < L[suffixSt]:
                L[suffixSt], L[i] = L[i], L[suffixSt]
        suffixSt += 1

def merge(left, right):            # O(len(left) + len(right))
    result = []; i, j = 0, 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]: result.append(left[i]); i += 1
        else:                  result.append(right[j]); j += 1
    while i < len(left):  result.append(left[i]);  i += 1
    while j < len(right): result.append(right[j]); j += 1
    return result

def merge_sort(L):
    if len(L) < 2: return L[:]
    middle = len(L)//2
    left = merge_sort(L[:middle])
    right = merge_sort(L[middle:])
    return merge(left, right)
```
- 投影片 bubble/selection 是**原地修改**（mutate L）；merge sort **回傳新 list**，需額外空間。
- merge 時比較次數最多 `len(left) + len(right)`；複製剩下的元素不需比較。

### 易錯點
1. selection sort 和「可提早結束的」bubble sort 搞混。
2. bubble sort 一輪 `[5,3,1,4]` → `[3,1,4,5]`（不是全排好）。
3. merge sort 的 O(n log n) 是**每一種輸入**都一樣（不像 bubble 有 O(n) 最佳）。
4. bisection 用在未排序 list 會給錯答案，不是只是變慢。
