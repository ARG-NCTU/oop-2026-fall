# AOOP 期中觀念選擇題題庫（MIT 6.0001 Lec 5–12）

> 共 314 題，Lec 5–12 每講約 40 題。答案在每講最後。
> 互動版（點選作答、自動對答案、錯題重練）：[AOOP_Midterm_Quiz.html](AOOP_Midterm_Quiz.html)
> 先讀 [複習講義](AOOP_Midterm_Review_Notes.md) 再做題。程式輸出題都用 Python 3.13 跑過。

| 講次 | 主題 | 題數 |
|---|---|---|
| Lec 5 | Tuples, Lists, Aliasing, Mutability, Cloning | 43 |
| Lec 6 | Recursion, Dictionaries | 39 |
| Lec 7 | Testing, Debugging, Exceptions, Assertions | 41 |
| Lec 8 | Object Oriented Programming | 38 |
| Lec 9 | Python Classes and Inheritance | 39 |
| Lec 10 | Understanding Program Efficiency, Part 1 | 38 |
| Lec 11 | Understanding Program Efficiency, Part 2 | 38 |
| Lec 12 | Searching and Sorting | 38 |
| | **合計** | **314** |

---

## Lec 5｜Tuples, Lists, Aliasing, Mutability, Cloning

**5-1.** Which statement about tuples is correct?

(A) A tuple cannot be indexed or sliced  
(B) A tuple can only hold numbers  
(C) A tuple is mutable and can be changed with t[i] = x  
(D) A tuple is an ordered, immutable sequence; its elements can be of different types  

**5-2.** t = (2, "mit", 3). What is t[1:2]?

(A) ('mit', 3)  
(B) ['mit']  
(C) ('mit',)  
(D) 'mit'  

**5-3.** t = (2, "mit", 3). What happens when t[1] = 4 is executed?

(A) t becomes (2, 4, 3)  
(B) TypeError: tuple does not support item assignment  
(C) t becomes (2, 'mit', 3, 4)  
(D) IndexError  

**5-4.** What are type((1)) and type((1,)) respectively?

(A) tuple, int  
(B) int, tuple  
(C) int, int  
(D) tuple, tuple  

**5-5.** What is (2, "a") + (5, 6)?

(A) ((2, 'a'), (5, 6))  
(B) TypeError  
(C) (7, 'a', 6)  
(D) (2, 'a', 5, 6)  

**5-6.** In the lecture slides, how are two variables x and y swapped?

(A) swap(x, y)  
(B) x = y; y = x  
(C) x, y = x, y  
(D) (x, y) = (y, x)  

**5-7.** In the slides, quotient_and_remainder(x, y) ends with return (q, r). What does this show?

(A) It makes the function run faster  
(B) It makes the return value modifiable  
(C) Python functions can only return tuples  
(D) A function can return multiple values at once using a tuple  

**5-8.** After t = (1, [2, 3]); t[1].append(4), what is t?

(A) TypeError, because tuples are immutable  
(B) (1, [2, 3], 4)  
(C) (1, [2, 3])  
(D) (1, [2, 3, 4])  

**5-9.** t = (1, [2, 3]). What happens when t[1] = [5] is executed?

(A) TypeError  
(B) Nothing happens  
(C) t becomes (1, [2, 3, 5])  
(D) t becomes (1, [5])  

**5-10.** In the slides, get_data uses words = words + (t[1],). Why is the comma needed?

(A) The comma makes the tuple mutable  
(B) Without the comma it is a SyntaxError  
(C) It is only a matter of style; it works the same without it  
(D) (t[1]) is just a parenthesized expression, not a tuple, so it cannot be added to a tuple  

**5-11.** Which of the following can be used as a dictionary key?

(A) [1, 2]  
(B) {1: 2}  
(C) (1, 2)  
(D) (1, [2])  

**5-12.** Which statement about lists is FALSE?

(A) A list is mutable  
(B) A list can only hold elements of the same type  
(C) L[i] = v modifies L in place  
(D) A list can contain other lists  

**5-13.** What is len([1, [2, 3], (4, 5)])?

(A) 3  
(B) 5  
(C) 2  
(D) 6  

**5-14.** After L = [2, 1, 3]; L = L.append(5), what is L?

(A) [2, 1, 3, 5]  
(B) AttributeError  
(C) [5]  
(D) None  

**5-15.** L1 = [2, 1, 3]. Which statement is correct?

(A) L1 + [0, 6] returns None  
(B) L1 + [0, 6] mutates L1  
(C) L1.extend([0, 6]) returns a new list and leaves L1 unchanged  
(D) L1.extend([0, 6]) mutates L1 and returns None  

**5-16.** After running the code below, what are L and x?
```python
L = [2, 1, 3, 6, 3, 7, 0]
L.remove(2)
L.remove(3)
del(L[1])
x = L.pop()
```
(A) L = [1, 3, 7, 0], x = 7  
(B) L = [1, 3, 7], x = 0  
(C) L = [1, 6, 7], x = 0  
(D) L = [1, 6, 3], x = 7  

**5-17.** What does L.remove(e) do?

(A) Removes all elements equal to e  
(B) Removes the element at index e  
(C) Does nothing if e is not in L  
(D) Removes the first element equal to e; raises ValueError if e is not in L  

**5-18.** What is the difference between L.pop() and del(L[i])?

(A) del can only remove the last element  
(B) pop() removes the last element by default and returns it; del only removes, returning nothing  
(C) Both return the removed element  
(D) pop does not modify L  

**5-19.** What is list("I<3 cs")?

(A) ['I', '<', '3', ' ', 'c', 's']  
(B) ['I<3 cs']  
(C) ['I', '<3', 'cs']  
(D) ['I', '<', '3', 'c', 's']  

**5-20.** What is "I<3 cs".split('<')?

(A) 'I3 cs'  
(B) ['I', '3 cs']  
(C) ['I', '<', '3 cs']  
(D) ['I<3', 'cs']  

**5-21.** What is '_'.join(['a', 'b', 'c'])?

(A) 'abc'  
(B) '_a_b_c_'  
(C) ['a_b_c']  
(D) 'a_b_c'  

**5-22.** What does ' '.join([1, 2, 3]) do?

(A) Returns [1, 2, 3]  
(B) Returns '123'  
(C) Raises TypeError, because the elements passed to join must be strings  
(D) Returns '1 2 3'  

**5-23.** L = [9, 6, 0, 3]. Which statement about sorted(L) and L.sort() is correct?

(A) sorted(L) returns a new list and leaves L unchanged; L.sort() sorts in place and returns None  
(B) Both return a sorted list and mutate L  
(C) sorted(L) sorts in place; L.sort() returns a new list  
(D) Neither mutates L  

**5-24.** Which operation does NOT mutate L?

(A) L.append(1)  
(B) L.sort()  
(C) L + [1]  
(D) L.extend([1])  

**5-25.** Given the code below, which statement is correct?
```python
warm = ['red', 'yellow', 'orange']
sortedwarm = warm.sort()
```
(A) Both are sorted lists  
(B) sortedwarm is None and warm has been sorted  
(C) Both are None  
(D) sortedwarm is a sorted list and warm is unchanged  

**5-26.** After running the code below, what are cool and sortedcool?
```python
cool = ['grey', 'green', 'blue']
sortedcool = sorted(cool)
```
(A) sortedcool is None  
(B) cool is unchanged; sortedcool = ['blue', 'green', 'grey']  
(C) cool is sorted and sortedcool is unchanged  
(D) Both are sorted  

**5-27.** After running the code below, what is warm?
```python
warm = ['red', 'yellow', 'orange']
hot = warm
hot.append('pink')
```
(A) ['red', 'yellow', 'orange', 'pink']  
(B) ['red', 'yellow', 'orange']  
(C) ['pink']  
(D) NameError  

**5-28.** After a = 1; b = a; a = 2, what is b?

(A) NameError  
(B) 1; ints are immutable, and a = 2 just makes a point to a different object  
(C) None  
(D) 2, because b is an alias of a  

**5-29.** What is the root cause of side effects from aliasing?

(A) Python copies lists automatically  
(B) Several names point to the same mutable object, so a change made through one name is visible through all of them  
(C) The variable names are different  
(D) Lists are immutable  

**5-30.** a = [1, 2]; b = [1, 2]. What are a == b and a is b respectively?

(A) False, True  
(B) True, False  
(C) False, False  
(D) True, True  

**5-31.** After running the code below, what is cool?
```python
cool = ['blue', 'green', 'grey']
chill = cool[:]
chill.append('black')
```
(A) ['blue', 'green', 'grey']  
(B) ['black']  
(C) ['blue', 'green', 'grey', 'black']  
(D) TypeError  

**5-32.** Which of the following does NOT create a new list?

(A) M = list(L)  
(B) M = L  
(C) M = L.copy()  
(D) M = L[:]  

**5-33.** (From the slides) After running the code below, what is brightcolors?
```python
warm = ['yellow', 'orange']
hot = ['red']
brightcolors = [warm]
brightcolors.append(hot)
hot.append('pink')
```
(A) [['yellow', 'orange'], ['red', 'pink']]  
(B) [['yellow', 'orange'], ['red'], 'pink']  
(C) [['yellow', 'orange'], ['red']]  
(D) ['yellow', 'orange', 'red', 'pink']  

**5-34.** After running the code below, what is L?
```python
L = [[1, 2], [3]]
M = L[:]
M[0].append(9)
M.append(5)
```
(A) [[1, 2], [3]]  
(B) [[1, 2], [3], 5]  
(C) [[1, 2, 9], [3]]  
(D) [[1, 2, 9], [3], 5]  

**5-35.** To copy a nested list so that every level is fully independent, you should use:

(A) copy.deepcopy(L)  
(B) L[:]  
(C) M = L  
(D) list(L)  

**5-36.** After running the code below, what is g?
```python
g = [[0] * 3] * 3
g[0][0] = 1
```
(A) [[1, 0, 0], [0, 0, 0], [0, 0, 0]]  
(B) [[1, 0, 0], [1, 0, 0], [1, 0, 0]]  
(C) IndexError  
(D) [[1, 1, 1], [0, 0, 0], [0, 0, 0]]  

**5-37.** (From the slides) After running the code below, what is L1?
```python
def remove_dups(L1, L2):
    for e in L1:
        if e in L2:
            L1.remove(e)
L1 = [1, 2, 3, 4]
L2 = [1, 2, 5, 6]
remove_dups(L1, L2)
```
(A) [2, 3, 4]  
(B) [1, 2, 3, 4]  
(C) [4]  
(D) [3, 4]  

**5-38.** Which of the following does NOT fix the remove_dups bug from the previous question?

(A) Write L1_copy = L1, then for e in L1_copy  
(B) Write L1_copy = L1[:], then for e in L1_copy  
(C) for e in list(L1)  
(D) for e in L1[:]  

**5-39.** After running the code below, what are x and y?
```python
def f(L):
    L.append(1)
def g(L):
    L = [9]
x = []; f(x)
y = [0]; g(y)
```
(A) x = [1], y = [9]  
(B) x = [], y = [0]  
(C) x = [1], y = [0]  
(D) x = [], y = [9]  

**5-40.** After running the code below, what is b in each case?
```python
a = [1]; b = a; a = a + [2]   # case 1
a = [1]; b = a; a += [2]      # case 2
```
(A) Case 1: [1, 2]; Case 2: [1]  
(B) [1, 2] in both cases  
(C) [1] in both cases  
(D) Case 1: [1]; Case 2: [1, 2]  

**5-41.** Which of the following is immutable?

(A) str  
(B) dict  
(C) list  
(D) An object of a user-defined class  

**5-42.** s = "hello". After s.upper() is executed, what is s?

(A) Still 'hello'; upper() returns a new string  
(B) TypeError  
(C) 'HELLO'  
(D) None  

**5-43.** Two loops sum a list L: "for i in range(len(L)): total += L[i]" and "for e in L: total += e". Which is correct?

(A) Both give the same result; the second is more Pythonic  
(B) Both are wrong  
(C) Only the first is correct  
(D) Only the second is correct  

### Lec 5 解答

| 題 | 答 | 解析 |
|---|---|---|
| 5-1 | D | tuple 是 immutable 的有序序列，可混型別、可索引切片。 |
| 5-2 | C | 對 tuple 切片得到的仍是 tuple；單一元素的 tuple 顯示時會帶逗號。 |
| 5-3 | B | tuple immutable，'tuple' object does not support item assignment。 |
| 5-4 | B | (1) 只是加了括號的運算式；單元素 tuple 一定要有逗號。 |
| 5-5 | D | tuple 串接會產生一個新的 tuple。 |
| 5-6 | D | x = y; y = x 會讓兩者都變成原本 y 的值；tuple 賦值會先算出右邊整個 tuple。 |
| 5-7 | D | 回傳一個 tuple，呼叫端可寫 (q, r) = quotient_and_remainder(4, 5) 拆開。 |
| 5-8 | D | tuple 不能換掉元素，但元素本身是 list（mutable）時仍可原地修改它。 |
| 5-9 | A | 這是要「換掉」tuple 的第 1 個元素，tuple 不允許。 |
| 5-10 | D | 只有 (x,) 才是 tuple；tuple + str 會 TypeError。 |
| 5-11 | C | key 必須 hashable；tuple 只有在裡面全是 immutable 時才可以。 |
| 5-12 | B | list 可以混合型別。 |
| 5-13 | A | len 只算最外層元素個數。 |
| 5-14 | D | append 原地修改並回傳 None，再把 None 賦給 L，原 list 就找不到了。 |
| 5-15 | D | + 產生新 list；extend 原地修改。 |
| 5-16 | B | [1,3,6,3,7,0] → remove 第一個 3 → [1,6,3,7,0] → del index1 → [1,3,7,0] → pop 回傳 0。 |
| 5-17 | D | remove 依「值」刪除，只刪第一個。 |
| 5-18 | B | pop(i) 也可以指定索引。 |
| 5-19 | A | 字串轉 list 時每個字元（包含空白）都成為一個元素。 |
| 5-20 | B | split 以參數為分隔符切開，分隔符本身不會留下；不給參數則以空白切。 |
| 5-21 | D | join 由分隔字串呼叫，把 list 中的字串接起來。 |
| 5-22 | C | 需先轉成字串：' '.join(str(i) for i in L)。 |
| 5-23 | A | 這是 Lec 5 最常考的對比。 |
| 5-24 | C | + 會產生新 list。 |
| 5-25 | B | 投影片原題：sort() 是 mutate 版本，回傳 None。 |
| 5-26 | B | sorted 不修改原 list。 |
| 5-27 | A | hot = warm 不複製，只是讓 hot 也指向同一個 list（alias）。 |
| 5-28 | B | 只有「修改」mutable 物件時 alias 才會互相影響；重新綁定不會。 |
| 5-29 | B | 名字只是指向物件的標籤。 |
| 5-30 | B | == 比內容；is 比是否為同一個物件。 |
| 5-31 | A | [:] 會複製出新 list（clone），修改 chill 不影響 cool。 |
| 5-32 | B | 直接賦值只產生 alias。 |
| 5-33 | A | brightcolors 存的是 hot 這個 list 物件的參照，hot 改了它也看得到。 |
| 5-34 | C | [:] 是淺拷貝：外層是新的，內層 list 共用。M.append(5) 只改 M 的外層。 |
| 5-35 | A | deepcopy 會遞迴複製每一層。 |
| 5-36 | B | * 3 複製的是同一個內層 list 的參照，三列是同一個物件。 |
| 5-37 | A | 刪掉 1 後 2 移到 index 0，但迴圈內部計數器已前進到 index 1，因此跳過了 2。 |
| 5-38 | A | L1_copy = L1 只是 alias，迭代的仍是正在被修改的同一個 list。 |
| 5-39 | C | f 修改傳進來的物件；g 只是讓區域變數 L 指向新 list，不影響 y。 |
| 5-40 | D | a + [2] 產生新 list；list 的 += 是原地 extend，所以 b 也看得到。 |
| 5-41 | A | int、float、bool、str、tuple 都是 immutable。 |
| 5-42 | A | 字串 immutable，所有字串方法都回傳新字串。 |
| 5-43 | A | 可以用索引迭代，也可以直接迭代元素。 |

---

## Lec 6｜Recursion, Dictionaries

**6-1.** A correct recursive function must have:

(A) At least one base case, and each recursive call must move toward a base case  
(B) A global variable  
(C) A while loop  
(D) A dictionary  

**6-2.** Which statement is correct?

(A) As long as there is a base case, the recursion will always stop  
(B) Each recursive call must make the problem smaller and eventually reach a base case; otherwise it still fails  
(C) Recursion is always faster than a loop  
(D) All recursive calls share the same local variables  

**6-3.** What is the recursive step of the recursive mult(a, b)?

(A) return a * mult(a, b)  
(B) return mult(a - 1, b - 1)  
(C) return b + mult(a, b)  
(D) return a + mult(a, b - 1), with base case return a when b == 1  

**6-4.** What happens each time fact(n - 1) is called?

(A) A new frame/scope is created with its own n  
(B) It overwrites the caller's n  
(C) n is stored as a global variable  
(D) It shares the same n with the caller  

**6-5.** What is the base case of the recursive fact(n)?

(A) return n when n > 1  
(B) return 0 when n == 0  
(C) return 1 when n == 1  
(D) There is no base case  

**6-6.** What happens when f(3) is called?
```python
def f(n):
    if n == 0:
        return 0
    return f(n + 1)
```
(A) Loops forever without an error  
(B) RecursionError (maximum recursion depth exceeded)  
(C) Returns 0  
(D) Returns 3  

**6-7.** Roughly what is Python's default maximum recursion depth?

(A) 1000  
(B) There is no limit  
(C) 10  
(D) 100000  

**6-8.** What is the minimum number of moves for Towers of Hanoi with n disks?

(A) 2ⁿ − 1  
(B) n²  
(C) n  
(D) n log n  

**6-9.** What are the steps of the recursive Towers of Hanoi solution?

(A) Sort the disks first  
(B) Move only the top disk to the target each time  
(C) Move n−1 disks to spare, move the largest disk to the target, then move the n−1 disks from spare to the target  
(D) Move the largest disk first, then the others  

**6-10.** How many base cases does fib(x) in the slides have?

(A) 0  
(B) 2 (x == 0 and x == 1)  
(C) 3  
(D) 1  

**6-11.** With the recursive fib where fib(0) = fib(1) = 1 (no memo), how many calls to fib does fib(5) make in total, including the first call?

(A) 5  
(B) 8  
(C) 15  
(D) 31  

**6-12.** How does memoization with a dictionary speed up fib?

(A) It stores results already computed and looks them up when needed again, avoiding repeated work  
(B) It reduces the recursion depth to 1  
(C) Dictionaries sort automatically  
(D) It runs the recursion in parallel  

**6-13.** With memoization, roughly what is the time complexity of computing fib(n)?

(A) O(1)  
(B) O(n)  
(C) O(n²)  
(D) O(2ⁿ)  

**6-14.** What preprocessing does isPalindrome in the slides do first?

(A) Sorts the string  
(B) Converts to lowercase and removes non-letter characters, then recursively compares the first and last characters  
(C) Converts it to an integer  
(D) Reverses the string  

**6-15.** What is the recursive step of isPal(s)?

(A) return s[0] == s[1] and isPal(s[2:])  
(B) return s[0] == s[-1] and isPal(s[1:-1])  
(C) return isPal(s[1:])  
(D) return s == s[::-1] and isPal(s)  

**6-16.** Which statement about mathematical induction and recursion is correct?

(A) Induction can only prove loops correct  
(B) Induction only applies to fib  
(C) They are unrelated  
(D) Proving the base case and proving "true for k ⇒ true for k+1" shows the recursive code is correct  

**6-17.** Which statement about iteration and recursion is correct?

(A) Iteration cannot be used for math problems  
(B) Each can be rewritten as the other; recursion is sometimes more intuitive, and iteration avoids function-call overhead  
(C) Recursion is always more efficient  
(D) Iteration cannot solve problems that recursion can  

**6-18.** Which statement about dictionaries is FALSE?

(A) Keys can be duplicated  
(B) Values are looked up by key  
(C) Values can be of any type  
(D) Keys must be immutable (hashable)  

**6-19.** What happens when d = {[1, 2]: 'a'} is executed?

(A) TypeError: unhashable type: 'list'  
(B) The list is automatically converted to a tuple  
(C) KeyError  
(D) The dict is created successfully  

**6-20.** grades = {'Ana': 'B'}. What happens when grades['John'] is executed?

(A) Returns an empty string  
(B) KeyError  
(C) Adds 'John' automatically  
(D) Returns None  

**6-21.** d = {'a': 1}. What are 1 in d and 'a' in d respectively?

(A) True, False  
(B) False, True  
(C) True, True  
(D) False, False  

**6-22.** What happens when you assign to an existing key again, d['Ana'] = 'A'?

(A) The old value is overwritten  
(B) Nothing happens  
(C) A second 'Ana' entry is added  
(D) An error is raised  

**6-23.** How do you delete the entry with key 'Ana' from a dictionary?

(A) grades['Ana'] = None  
(B) del(grades['Ana'])  
(C) grades.remove('Ana')  
(D) grades.pop()  

**6-24.** Which of the following CANNOT be a dict value?

(A) A list  
(B) Another dict  
(C) A function  
(D) All of the above can be values  

**6-25.** What does grades.keys() return?

(A) All the values  
(B) (key, value) pairs  
(C) An iterable of all the keys  
(D) The first key  

**6-26.** Which of the following can be a dict key?

(A) [3.14]  
(B) {3: 14}  
(C) set([3])  
(D) 3.14  

**6-27.** What is the average time complexity of looking up a key in a dict?

(A) O(log n)  
(B) O(n²)  
(C) O(n)  
(D) O(1)  

**6-28.** What does lyrics_to_frequencies(lyrics) in the slides do?

(A) Returns the most frequent word  
(B) Returns a dict mapping each word to how many times it appears  
(C) Sorts the lyrics  
(D) Removes duplicate words  

**6-29.** What does words_often(freqs, minTimes) in the slides do while it runs?

(A) Returns a copy of freqs  
(B) Does not modify freqs  
(C) Mutates freqs: it repeatedly deletes the current most common words  
(D) Only reads the keys of freqs  

**6-30.** For a recursive sum_list(L) = L[0] + sum_list(L[1:]), what is the most sensible base case?

(A) No base case is needed  
(B) Return 0 when L is an empty list  
(C) Return L[0] when L has length 2  
(D) Return 0 when L[0] == 0  

**6-31.** What is the result of d = {}; d[(1, 2)] = 'x'; d[[1, 2]] = 'y'?

(A) Both fail  
(B) The first assignment raises TypeError  
(C) Both succeed  
(D) The second assignment raises TypeError  

**6-32.** d = {'a': [1, 2]}; d['a'].append(3). What is d afterwards?

(A) {'a': [1, 2, 3]}  
(B) TypeError, values cannot be modified  
(C) {'a': [3]}  
(D) {'a': [1, 2]}  

**6-33.** In which situation is a dictionary a better choice than a list?

(A) Accessing items by integer index 0, 1, 2  
(B) Storing a sequence of numbers that will be sorted  
(C) Quickly looking up a grade by student name  
(D) Storing coordinate points in a fixed order  

**6-34.** Recursive fib computes the same values many times. This problem is called:

(A) Infinite recursion  
(B) Overlapping subproblems, which memoization solves  
(C) A dict key collision  
(D) A syntax error  

**6-35.** What does count(5) return?
```python
def count(n):
    if n <= 0:
        return 0
    return 1 + count(n - 2)
count(5)
```
(A) 2  
(B) 5  
(C) 0  
(D) 3  

**6-36.** What does the code below print?
```python
def f(n):
    if n == 1:
        return [1]
    return f(n - 1) + [n]
print(f(3))
```
(A) [3, 2, 1]  
(B) [3]  
(C) [1, 2, 3]  
(D) 6  

**6-37.** In recursion, how is the return value of each level used?

(A) It is printed to the screen  
(B) It is stored in a global variable  
(C) It is discarded  
(D) It is returned to the caller one level up and used to build that level's result  

**6-38.** d = {'x': 1, 'y': 2}. What is len(d)?

(A) 4  
(B) 2  
(C) 1  
(D) 3  

**6-39.** What does d.get('z') return when 'z' is not a key?

(A) An empty string  
(B) KeyError  
(C) 0  
(D) None  

### Lec 6 解答

| 題 | 答 | 解析 |
|---|---|---|
| 6-1 | A | 缺 base case 或不收斂都會 RecursionError。 |
| 6-2 | B | 常見誤解：有 base case ≠ 到得了 base case（例如 n 每次 +1）。 |
| 6-3 | D | a·b = a + a·(b−1)。 |
| 6-4 | A | 每層呼叫的 n 互相獨立，返回時逐層退回。 |
| 6-5 | C | 投影片寫法 if n == 1: return 1。 |
| 6-6 | B | n 越來越大，永遠到不了 base case。 |
| 6-7 | A | sys.getrecursionlimit() 預設 1000；深度跟 n 線性成長時應考慮改用迴圈。 |
| 6-8 | A | T(n) = 2T(n−1) + 1。 |
| 6-9 | C | towers(n-1, fr, spare, to)、towers(1, fr, to, spare)、towers(n-1, spare, to, fr)。 |
| 6-10 | B | fib 需要前兩項，所以有兩個 base case。 |
| 6-11 | C | calls(n) = 1 + calls(n−1) + calls(n−2)：1, 1, 3, 5, 9, 15。 |
| 6-12 | A | fib_efficient(n, d)：if n in d: return d[n]。 |
| 6-13 | B | 每個 fib(k) 只真正計算一次。 |
| 6-14 | B | 例如 "Able was I, ere I saw Elba" 要先清理才能比。 |
| 6-15 | B | 比較頭尾後，去掉頭尾再遞迴；len(s) <= 1 時回傳 True。 |
| 6-16 | D | 投影片用歸納法說明 mult 與 fact 的正確性。 |
| 6-17 | B | 投影片以 mult/fact 對照兩種寫法。 |
| 6-18 | A | 同一 key 再次賦值會覆蓋。 |
| 6-19 | A | list 是 mutable，不能當 key。 |
| 6-20 | B | 可用 'John' in grades 先檢查，或 grades.get('John') 回傳 None。 |
| 6-21 | B | in 檢查的是 key，不是 value。 |
| 6-22 | A | key 唯一。 |
| 6-23 | B | grades.pop('Ana') 也可以，但 pop() 不給 key 會出錯；設為 None 只是改 value。 |
| 6-24 | D | value 沒有限制，可重複、可為任何型別。 |
| 6-25 | C | values() 回傳 value，items() 回傳配對。 |
| 6-26 | D | int、float、str、tuple、bool 都可以。 |
| 6-27 | D | dict 用 hash table；list 的 in 是 O(n)。 |
| 6-28 | B | 對每個字：在 dict 中就 +1，否則設為 1。 |
| 6-29 | C | 它呼叫 most_common_words 後刪除那些字，因此是有 side effect 的函式。 |
| 6-30 | B | 空 list 的總和是 0，任何長度都能收斂到它。 |
| 6-31 | D | tuple 可當 key，list 不行。 |
| 6-32 | A | value 可以是 mutable 物件並原地修改；只有 key 有 immutable 限制。 |
| 6-33 | C | dict 用 key 直接查找；索引式序列用 list 即可。 |
| 6-34 | B | fib(n−2) 在 fib(n) 和 fib(n−1) 中都會被算到。 |
| 6-35 | D | 5 → 3 → 1 → −1(0)：1+1+1+0 = 3。 |
| 6-36 | C | f(1)=[1]，f(2)=[1,2]，f(3)=[1,2,3]。 |
| 6-37 | D | 例如 fact：上一層拿到 fact(n−1) 的值再乘 n。 |
| 6-38 | B | len 回傳 key 的個數。 |
| 6-39 | D | get(key, default) 可指定其他預設值。 |

---

## Lec 7｜Testing, Debugging, Exceptions, Assertions

**7-1.** What is the difference between testing and debugging?

(A) Debugging is done before writing the code  
(B) They are exactly the same  
(C) Testing is only used for GUI programs  
(D) Testing compares input/output against the spec to find out whether there is a bug; debugging studies what causes the bug and fixes it  

**7-2.** Which of the following is a defensive programming practice?

(A) Write no comments so they never go out of date  
(B) Write clear specs, modularize the code, and check input and output conditions  
(C) Only test the whole program at the end  
(D) Put as much code as possible into one big function  

**7-3.** Black box test cases are designed based on:

(A) The compiler output  
(B) Every path through the code  
(C) The specification (without looking at the code)  
(D) Randomly chosen lines of code  

**7-4.** One advantage of black box testing is:

(A) The tests do not depend on implementation details, so they can be reused if the implementation changes  
(B) It does not need a spec  
(C) It can only be done by the person who wrote the code  
(D) It is guaranteed to test every path through the code  

**7-5.** In glass box testing, what does path-complete mean?

(A) The tests cover every possible input  
(B) The tests cover every possible execution path through the code  
(C) Only the base case is tested  
(D) Only the case where the loop runs 0 times is tested  

**7-6.** In the slides, abs is tested with x = 2 and x = -2. What is the conclusion?
```python
def abs(x):
    if x < -1:
        return -x
    else:
        return x
```
(A) It is not path-complete  
(B) The code has no bug  
(C) It can find every bug  
(D) The test is path-complete, yet it misses the bug that abs(-1) returns -1  

**7-7.** When choosing black box test cases, besides typical values, what do the slides stress testing?

(A) Only the most common inputs  
(B) Only random values  
(C) Only one value  
(D) Boundary and extreme cases, such as an empty list, 0, and very large or very small numbers  

**7-8.** Rerunning all old tests after changing the code, to make sure no new bug was introduced, is called:

(A) Integration testing  
(B) Regression testing  
(C) Black box testing  
(D) Unit testing  

**7-9.** Testing whether a single function is correct is called:

(A) Unit testing  
(B) Integration testing  
(C) System crash testing  
(D) Regression testing  

**7-10.** Putting the modules together and testing the whole program is called:

(A) Unit testing  
(B) Integration testing  
(C) Glass box testing  
(D) Regression testing  

**7-11.** A bug where the program returns a value that looks reasonable but is actually wrong is called:

(A) Persistent bug  
(B) Overt bug  
(C) Syntax error  
(D) Covert bug  

**7-12.** Which combination of bugs is the hardest to deal with?

(A) Overt and intermittent  
(B) Covert and intermittent  
(C) Overt and persistent  
(D) Syntax errors  

**7-13.** What effective print-debugging strategy do the slides suggest?

(A) Bisection: put a print in the middle, decide whether the bug is in the first or second half, and keep narrowing down  
(B) Add a print to every line  
(C) Only look at the final output  
(D) Rewrite the whole program  

**7-14.** What attitude toward a bug do the slides recommend?

(A) Study the error message and program behavior, form a hypothesis about the cause, then change the code  
(B) Ignore intermittent errors  
(C) Immediately make random changes and see if it works  
(D) Delete the function with the error  

**7-15.** What does [1, 2, 3][4] raise?

(A) TypeError  
(B) ValueError  
(C) KeyError  
(D) IndexError  

**7-16.** What does int('a') raise?

(A) SyntaxError  
(B) TypeError  
(C) ValueError  
(D) NameError  

**7-17.** What does '3' + 4 raise?

(A) ValueError  
(B) TypeError  
(C) SyntaxError  
(D) It returns '34'  

**7-18.** Using a variable name that was never defined raises:

(A) IndexError  
(B) AttributeError  
(C) KeyError  
(D) NameError  

**7-19.** Accessing an attribute that does not exist, obj.nothing, raises:

(A) NameError  
(B) AttributeError  
(C) KeyError  
(D) TypeError  

**7-20.** What does the code below print? (The user types a)
```python
try:
    a = int(input("num: "))
    print("ok")
except ValueError:
    print("bad")
```
(A) bad  
(B) ok  
(C) The program crashes with ValueError  
(D) ok, then bad  

**7-21.** In try / except / else / finally, when does else run?

(A) When an exception occurs  
(B) Never  
(C) When the try block raises no exception  
(D) Always  

**7-22.** When does the finally block run?

(A) Only after except runs  
(B) Whether or not an exception occurs, even if try contains a return  
(C) Only when no exception occurs  
(D) Only when an exception occurs  

**7-23.** What does the function below return?
```python
def tf():
    try:
        return 1
    finally:
        return 2
```
(A) 2  
(B) None  
(C) SyntaxError  
(D) 1  

**7-24.** What does tf() below print and return?
```python
def tf():
    try:
        return 1
    finally:
        print("fin")
```
(A) It returns 1 first and never prints fin  
(B) It returns 1 and prints nothing  
(C) It prints fin first, then returns 1  
(D) It prints fin and returns None  

**7-25.** When there are several except clauses, which statement is correct?

(A) They are checked from top to bottom, and the first matching except runs  
(B) Only one except is allowed  
(C) They are checked from bottom to top  
(D) Every matching except runs  

**7-26.** What does a bare except: (with no exception name) do?

(A) Catches only ValueError  
(B) Catches every exception  
(C) Catches no exception  
(D) It is a syntax error  

**7-27.** What is the syntax for raising an exception yourself?

(A) throw ValueError("something is wrong")  
(B) except ValueError("something is wrong")  
(C) error ValueError("something is wrong")  
(D) raise ValueError("something is wrong")  

**7-28.** How does get_ratios(L1, L2) in the slides handle ZeroDivisionError?

(A) It retries the division  
(B) It returns an empty list  
(C) The program ends immediately  
(D) It puts float('nan') in the result and continues with the other elements  

**7-29.** What happens when the condition of an assert statement is False?

(A) It returns False  
(B) It prints a warning and continues  
(C) Nothing happens  
(D) AssertionError is raised  

**7-30.** According to the slides, assertions are best used to:

(A) Check preconditions, postconditions, or invariants so that the program stops as soon as an error happens  
(B) Handle bad user input and let the user try again  
(C) Make the program faster  
(D) Replace every if statement  

**7-31.** In the slides, avg(grades) contains assert len(grades) != 0, 'no grades data'. What happens if grades is empty?

(A) It returns 0  
(B) AssertionError: no grades data  
(C) It returns None  
(D) ZeroDivisionError  

**7-32.** A function receives an argument that violates its spec and the caller cannot reasonably continue. What is the better approach?

(A) Print an error and keep going  
(B) Raise an exception so the caller knows and can decide how to handle it  
(C) Silently return None  
(D) Modify the caller's variables  

**7-33.** What is the main difference between SyntaxError and other exceptions?

(A) SyntaxError is detected before the program runs (at parse time)  
(B) SyntaxError does not stop the program  
(C) SyntaxError only appears when that line is executed  
(D) SyntaxError can be caught by a try in the same code  

**7-34.** What does the code below print?
```python
try:
    x = 1 / 0
except ZeroDivisionError:
    print("A")
else:
    print("B")
finally:
    print("C")
```
(A) C  
(B) B C  
(C) A C  
(D) A B C  

**7-35.** What does the code below print?
```python
try:
    x = 1 / 1
except ZeroDivisionError:
    print("A")
else:
    print("B")
finally:
    print("C")
```
(A) B C  
(B) A B C  
(C) B  
(D) A C  

**7-36.** What happens to an exception that no except catches?

(A) It turns into a warning  
(B) It is ignored automatically  
(C) It is passed up to each caller in turn; if none handles it, the program stops and shows a traceback  
(D) The function returns None  

**7-37.** Which of the following is NOT a debugging tool or method suggested in the slides?

(A) print statements  
(B) Using bisection to narrow down the location  
(C) Randomly changing the code until it runs  
(D) Reading the error message (traceback)  

**7-38.** What is the main benefit of writing tests before the code (or designing test cases while writing it)?

(A) The program runs faster  
(B) Bugs are found early, and the spec becomes clearer  
(C) The spec can be skipped  
(D) No more debugging is needed  

**7-39.** Which set of black box test cases for sqrt(x) is best?

(A) Only 4  
(B) Only 4, 9, 16  
(C) 0, 1, perfect squares, numbers less than 1, and very large numbers  
(D) Only negative numbers  

**7-40.** Which of the following is reported before any line of the code runs?

(A) A list index out of range  
(B) Division by 0  
(C) A key not found in a dictionary  
(D) A missing closing parenthesis  

**7-41.** What does the code below print?
```python
def f(L):
    try:
        return L[3]
    except IndexError:
        return -1
print(f([1, 2]))
```
(A) IndexError  
(B) -1  
(C) 2  
(D) None  

### Lec 7 解答

| 題 | 答 | 解析 |
|---|---|---|
| 7-1 | D | 同學常把兩者混為一談。 |
| 7-2 | B | 投影片：從一開始就設計成容易測試和除錯。 |
| 7-3 | C | 黑箱測試可由其他人撰寫，實作改變時測資仍可沿用。 |
| 7-4 | A | 因為只依 spec 設計。 |
| 7-5 | B | 迴圈：不進入、進入一次、多次；遞迴：不遞迴、一次、多次。 |
| 7-6 | D | path-complete 不保證無 bug，還需要測邊界值。 |
| 7-7 | D | 例如 sqrt 要測完全平方數、小於 1、非常大或非常小的數。 |
| 7-8 | B | unit 測單一模組；integration 測整體；regression 是改動後回歸測試。 |
| 7-9 | A | 先 unit，再 integration，改動後 regression。 |
| 7-10 | B |  |
| 7-11 | D | overt 是明顯的（當掉、無窮迴圈）；covert 不容易察覺。 |
| 7-12 | B | 看不出來又不是每次都發生。 |
| 7-13 | A | 與二分搜尋同樣的想法。 |
| 7-14 | A | 例如寫下嘗試過的方法、休息一下、解釋給別人聽。 |
| 7-15 | D | 索引超出範圍。 |
| 7-16 | C | 型別正確（str）但值不能轉換。 |
| 7-17 | B | str 與 int 型別不相容。 |
| 7-18 | D |  |
| 7-19 | B |  |
| 7-20 | A | int('a') 引發 ValueError，被 except 接住；try 內後面的 print 不會執行。 |
| 7-21 | C | else 放「只有成功時才做」的程式。 |
| 7-22 | B | 常用於關檔、釋放資源。 |
| 7-23 | A | finally 一定執行，其中的 return 會蓋掉 try 的 return。 |
| 7-24 | C | 在真正離開函式前會先執行 finally。 |
| 7-25 | A | 所以 except Exception 或空 except 應放最後。 |
| 7-26 | B | 通常放在最後當作「其他所有錯誤」。 |
| 7-27 | D | Python 用 raise。 |
| 7-28 | D | 其他錯誤則 raise ValueError('get_ratios called with bad arg')。 |
| 7-29 | D | 例如 assert len(grades) != 0, 'no grades data'。 |
| 7-30 | A | assert 不提供恢復機制，目的是讓錯誤盡早曝光、方便定位。 |
| 7-31 | B | assert 在除法之前先擋下。 |
| 7-32 | B | 回傳 None 容易被忽略，讓錯誤延後才出現（變成 covert bug）。 |
| 7-33 | A | 程式碼無法被解析，根本無法執行。 |
| 7-34 | C | 發生例外 → except；else 不執行；finally 一定執行。 |
| 7-35 | A | 沒有例外 → else；finally 一定執行。 |
| 7-36 | C |  |
| 7-37 | C | 亂改容易引入新的 bug。 |
| 7-38 | B |  |
| 7-39 | C | 涵蓋一般值與邊界值。 |
| 7-40 | D | 其他都是執行期例外。 |
| 7-41 | B | 索引超出範圍被 except 接住。 |

---

## Lec 8｜Object Oriented Programming

**8-1.** According to the slides, every object in Python has:

(A) Only methods  
(B) Only a value  
(C) A type, an internal data representation, and a set of procedures (methods) for interacting with it  
(D) Only a name  

**8-2.** What is the relationship between a class and an instance?

(A) A class defines a type (the blueprint); an instance is a concrete object created from the class  
(B) An instance defines a class  
(C) A class can only create one instance  
(D) They are the same concept  

**8-3.** What does __init__ do?

(A) It is called automatically when an instance is created, to initialize its data attributes  
(B) Prints the object  
(C) Compares two objects  
(D) Deletes the object  

**8-4.** In a method definition, what does self refer to?

(A) The instance the method is called on  
(B) A keyword that must be named self  
(C) The class itself  
(D) A global variable  

**8-5.** c = Coordinate(3, 4); origin = Coordinate(0, 0). Which is equivalent to c.distance(origin)?

(A) distance(c, origin)  
(B) c.distance(c, origin)  
(C) Coordinate.distance(origin)  
(D) Coordinate.distance(c, origin)  

**8-6.** c = Coordinate(3, 4); origin = Coordinate(0, 0). What is c.distance(origin)?

(A) 5  
(B) 7  
(C) 5.0  
(D) 25  

**8-7.** If __str__ is not defined, what does print(c) print?

(A) None  
(B) <3,4>  
(C) TypeError  
(D) A string like <__main__.Coordinate object at 0x...>  

**8-8.** Which statement about __str__ is correct?

(A) It should print inside instead of returning  
(B) It cannot be customized  
(C) It must return a str; otherwise print raises TypeError  
(D) It can return any type  

**8-9.** To support p1 + p2 for a user-defined class, you must define:

(A) __sum__  
(B) __init__  
(C) __add__  
(D) __plus__  

**8-10.** To support len(obj) for a user-defined class, you must define:

(A) __size__  
(B) __length__  
(C) __len__  
(D) __count__  

**8-11.** To support a < b for a user-defined class, you must define:

(A) __cmp__  
(B) __gt__  
(C) __lt__  
(D) __less__  

**8-12.** Without __eq__, what is a == b for two different objects whose attributes are all the same?

(A) True  
(B) False; by default it checks whether they are the same object  
(C) None  
(D) TypeError  

**8-13.** What is isinstance(c, Coordinate) used for?

(A) Deleting c's attributes  
(B) Checking whether c is an instance of Coordinate (or a subclass of it)  
(C) Creating a new Coordinate  
(D) Copying c  

**8-14.** What is type(c), where c is a Coordinate object?

(A) Coordinate(3, 4)  
(B) <class '__main__.Coordinate'>  
(C) <class 'object'>  
(D) <class 'type'>  

**8-15.** What is the difference between a data attribute and a method?

(A) A method cannot take parameters  
(B) A data attribute stores data (e.g. self.x); a method is a function that belongs to the class (e.g. distance)  
(C) They are the same  
(D) A data attribute cannot be modified  

**8-16.** A method is defined without self: def distance(other):. What happens on c.distance(origin)?

(A) NameError  
(B) It runs normally  
(C) It returns None  
(D) TypeError: takes 1 positional argument but 2 were given  

**8-17.** In the slides, what should Fraction's __add__ return?

(A) None, after modifying self  
(B) A new Fraction object  
(C) A tuple  
(D) A float  

**8-18.** In the slides, after Fraction defines __float__, what does float(f) mean?

(A) It turns f into an object of type float  
(B) TypeError  
(C) It returns num / denom as a float  
(D) It returns the numerator  

**8-19.** What does insert(e) of intSet in the slides do?

(A) Returns a new intSet  
(B) Adds e whether or not it is already there  
(C) Adds e only if e is not already in self.vals  
(D) Sorts first, then adds  

**8-20.** What does remove(e) of intSet in the slides do when e is not present?

(A) Silently does nothing  
(B) Removes every element  
(C) Raises ValueError(str(e) + ' not found')  
(D) Returns False  

**8-21.** What is the main benefit of data abstraction (encapsulation)?

(A) No testing is needed  
(B) The program is always faster  
(C) No methods are needed  
(D) The interface is separated from the implementation, so users need not know the internal representation, and the implementation can change without affecting them  

**8-22.** Which statement about the advantages of OOP is correct?

(A) It can only be used for GUI programs  
(B) It bundles data with the procedures that operate on it, which helps modularity, reuse, and maintenance  
(C) It makes every attribute unmodifiable  
(D) It removes the need for functions  

**8-23.** p = Coordinate(1, 2); q = p; q.x = 10. What is p.x afterwards?

(A) 1  
(B) None  
(C) AttributeError  
(D) 10  

**8-24.** When defining a method in a class, the first parameter is usually named:

(A) obj  
(B) self  
(C) this  
(D) cls  

**8-25.** Which statement is correct?

(A) All instances share self.x  
(B) __init__ is not called when an instance is created  
(C) Instances cannot have data attributes  
(D) One class can create many instances, each with its own data attribute values  

**8-26.** In Python, what happens when outside code directly sets c.x = 100?

(A) TypeError  
(B) AttributeError  
(C) It only works inside the class  
(D) It succeeds; Python has no true private attributes, but good style is to go through methods  

**8-27.** What does an attribute name starting with a single underscore (e.g. self._x) mean?

(A) SyntaxError  
(B) The attribute cannot be accessed  
(C) By convention it is for internal use and should not be accessed from outside (but Python does not enforce this)  
(D) The attribute is a class variable  

**8-28.** What does the code below print?
```python
class P:
    def __init__(self, v):
        self.v = v
    def __str__(self):
        return "P(" + str(self.v) + ")"
print(P(3))
```
(A) TypeError  
(B) 3  
(C) <__main__.P object at 0x...>  
(D) P(3)  

**8-29.** What does the code below do?
```python
class P:
    def __init__(self, v):
        self.v = v
    def __str__(self):
        return self.v
print(P(3))
```
(A) Prints None  
(B) TypeError: __str__ returned non-string  
(C) Prints P(3)  
(D) Prints 3  

**8-30.** What does print(a == b) print for the code below?
```python
class P:
    def __init__(self, v):
        self.v = v
    def __eq__(self, other):
        return self.v == other.v
a = P(1); b = P(1)
```
(A) TypeError  
(B) True  
(C) None  
(D) False  

**8-31.** For the code below, what is len(s)?
```python
class S:
    def __init__(self):
        self.vals = [1, 2, 3]
    def __len__(self):
        return len(self.vals)
s = S()
```
(A) 3  
(B) TypeError  
(C) 0  
(D) 1  

**8-32.** What does object mean in class Coordinate(object):?

(A) It is a parameter of the constructor  
(B) Coordinate inherits from object, the most basic class in Python  
(C) It is required; otherwise SyntaxError  
(D) Coordinate is an object, not a class  

**8-33.** When c = Coordinate(3, 4) is created, where are 3 and 4 passed?

(A) To __str__  
(B) To distance  
(C) To variables of the class itself  
(D) To the x and y parameters of __init__ (self is supplied automatically)  

**8-34.** intSet's __str__ in the slides prints a format like {1,2,3}. What does it do first?

(A) Converts the elements to float  
(B) Removes duplicate elements  
(C) Nothing  
(D) Sorts self.vals, then builds the string  

**8-35.** Which of the following is a special (dunder) method?

(A) __init__  
(B) get_age  
(C) distance  
(D) insert  

**8-36.** In object-oriented programming, what is the "interface"?

(A) The methods that outside code can use, and descriptions of how they behave  
(B) The file name  
(C) The class's internal data structure  
(D) The object's address in memory  

**8-37.** intSet is implemented with a list internally and later changed to use a dict. Does user code need to change?

(A) No, as long as the interface (method names and behavior) stays the same  
(B) Only the import needs to change  
(C) Yes, it must all be rewritten  
(D) It will always break  

**8-38.** What does the code below print?
```python
class C:
    def __init__(self):
        self.n = 0
    def inc(self):
        self.n += 1
        return self
c = C()
c.inc().inc()
print(c.n)
```
(A) 1  
(B) 0  
(C) AttributeError  
(D) 2  

### Lec 8 解答

| 題 | 答 | 解析 |
|---|---|---|
| 8-1 | C | Python 中一切都是物件。 |
| 8-2 | A |  |
| 8-3 | A |  |
| 8-4 | A | self 只是慣例名稱，但第一個參數一定是 instance。 |
| 8-5 | D | 透過 instance 呼叫時，Python 自動把 c 傳給 self。 |
| 8-6 | C | √(3² + 4²) = 5.0，** 0.5 得到 float。 |
| 8-7 | D | 預設顯示型別與記憶體位址。 |
| 8-8 | C | __str__ returned non-string (type int)。 |
| 8-9 | C |  |
| 8-10 | C |  |
| 8-11 | C | __eq__ 對 ==，__lt__ 對 <。 |
| 8-12 | B | 要比內容須自行定義 __eq__。 |
| 8-13 | B |  |
| 8-14 | B | type(Coordinate) 才是 <class 'type'>。 |
| 8-15 | B | method 又稱 procedural attribute。 |
| 8-16 | D | Python 自動把 c 當第一個參數，加上 origin 共 2 個。 |
| 8-17 | B | 例如 Fraction(top, bott)。 |
| 8-18 | C |  |
| 8-19 | C | 集合不重複。 |
| 8-20 | C | 內部用 try/except 包住 list.remove，再 raise ValueError。 |
| 8-21 | D |  |
| 8-22 | B |  |
| 8-23 | D | 自訂物件是 mutable，q = p 只是 alias。 |
| 8-24 | B | cls 用在 classmethod。 |
| 8-25 | D | self.x 屬於各個 instance；class 層級的變數才共用。 |
| 8-26 | D | 慣例上用 _x 表示內部使用。 |
| 8-27 | C | 兩個底線 __x 會做 name mangling。 |
| 8-28 | D | print 會呼叫 __str__。 |
| 8-29 | B | __str__ 必須回傳字串。 |
| 8-30 | B | 有定義 __eq__ 就依內容比較；但 a is b 仍為 False。 |
| 8-31 | A | len(s) 會呼叫 s.__len__()。 |
| 8-32 | B | Python 3 中省略也會自動繼承 object。 |
| 8-33 | D |  |
| 8-34 | D | self.vals.sort()，再用 ',' 串接。 |
| 8-35 | A | 前後各兩條底線，由 Python 在特定情況自動呼叫。 |
| 8-36 | A |  |
| 8-37 | A | 這就是封裝的好處。 |
| 8-38 | D | inc 回傳 self，因此可以連續呼叫。 |

---

## Lec 9｜Python Classes and Inheritance

**9-1.** What is the main reason to use getters/setters instead of accessing a.age directly?

(A) Information hiding: outside code does not need to change when the internal representation changes  
(B) It is required for inheritance  
(C) Python forbids direct attribute access  
(D) It runs faster  

**9-2.** In def set_name(self, newname=""), what is newname="" called?

(A) A required argument  
(B) A class variable  
(C) A default argument; it can be omitted in the call  
(D) A keyword argument error  

**9-3.** Outside the class, a.size = "tiny" is executed (the class has no size). What happens?

(A) A new instance attribute is added dynamically (legal, but bad style)  
(B) AttributeError  
(C) SyntaxError  
(D) The class definition is modified  

**9-4.** In class Cat(Animal):, what is Animal to Cat?

(A) The parent class (superclass)  
(B) A method  
(C) A subclass  
(D) An instance  

**9-5.** What can a subclass do relative to its parent class?

(A) Only add attributes  
(B) Only use the parent's methods, without adding any  
(C) Only delete the parent's methods  
(D) Add new attributes, add new methods, and override the parent's methods  

**9-6.** Cat inherits from Animal but does not define __init__. What does Cat(5) do?

(A) Creates an object with no attributes  
(B) Raises an error; Cat must define its own __init__  
(C) Calls object.__init__ and ignores 5  
(D) Uses the inherited Animal.__init__  

**9-7.** If a subclass defines its own __init__, what happens to the parent's __init__?

(A) It always runs automatically first  
(B) It runs automatically after the subclass __init__ finishes  
(C) It is deleted  
(D) It does not run automatically; you must call Animal.__init__(self, ...) or super().__init__(...) yourself  

**9-8.** What is the purpose of writing Animal.__init__(self, age) inside Person.__init__?

(A) To make Person stop inheriting from Animal  
(B) To use the parent's initialization to set common attributes such as age and name  
(C) To create a new Animal object  
(D) To call Animal's __str__  

**9-9.** What is the difference between Animal.__init__(self, age) and super().__init__(age)?

(A) super() does not need self or a hard-coded parent class name; with single inheritance they have the same effect  
(B) They can never be swapped  
(C) Animal.__init__ does not need self  
(D) super() creates a new parent object  

**9-10.** When obj.method() is called, in what order does Python look for the method?

(A) Only the parent class  
(B) First the instance and its own class, then up through the parent classes one level at a time  
(C) Random  
(D) First the parent class, then the subclass  

**9-11.** Student inherits from Person and defines its own speak(). What does s.speak() run?

(A) Person.speak  
(B) Both  
(C) Student.speak (it overrides)  
(D) An error  

**9-12.** Cat defines speak(), but Animal does not. a = Animal(3); a.speak() does what?

(A) Prints meow  
(B) Calls object.speak  
(C) Returns None  
(D) AttributeError  

**9-13.** s is a Student (Student → Person → Animal). What is isinstance(s, Animal)?

(A) True  
(B) TypeError  
(C) It depends on s's attributes  
(D) False  

**9-14.** In Rabbit, tag = 1 is defined at class level. What is it?

(A) A local variable  
(B) An instance variable  
(C) A constant that cannot be changed  
(D) A class variable, shared by all instances  

**9-15.** For the code below, what is r1.rid after r2 is created?
```python
class Rabbit:
    tag = 1
    def __init__(self):
        self.rid = Rabbit.tag
        Rabbit.tag += 1
r1 = Rabbit()
r2 = Rabbit()
```
(A) 3  
(B) 1  
(C) AttributeError  
(D) 2  

**9-16.** Continuing the previous question, what is Rabbit.tag after r1 and r2 are created?

(A) 0  
(B) 1  
(C) 3  
(D) 2  

**9-17.** After running the code below, what are A.tag, a1.tag, and A().tag respectively?
```python
class A:
    tag = 1
a1 = A()
a1.tag = 99
```
(A) 1, 99, 1  
(B) 99, 99, 1  
(C) 1, 1, 1  
(D) 99, 99, 99  

**9-18.** To really change a class variable shared by all instances, you should write:

(A) tag = new_value (inside a method)  
(B) Rabbit.tag = new_value  
(C) r1.tag = new_value  
(D) self.tag = new_value  

**9-19.** What is str(1).zfill(3)?

(A) '1'  
(B) 1  
(C) '001'  
(D) '100'  

**9-20.** With Rabbit's __add__ from the slides, what is r4 = r1 + r2?

(A) A new Rabbit of age 0 whose parents are r1 and r2  
(B) r1's age plus r2's age  
(C) TypeError  
(D) r1's parent is modified  

**9-21.** Why does Rabbit's __eq__ in the slides check both orders of the parents?

(A) To avoid infinite recursion  
(B) The syntax requires it  
(C) To make the comparison faster  
(D) If parent1/parent2 are in a different order but are really the same pair, the rabbits should still be equal  

**9-22.** What does Rabbit's __eq__ in the slides compare for the parents?

(A) The parents' name  
(B) The parents' rid  
(C) The parents' age  
(D) The parents' memory addresses  

**9-23.** r1 and r2 are first-generation rabbits (no parents; parent is None). What does r1 == r2 do?

(A) AttributeError, because None has no rid  
(B) TypeError  
(C) True  
(D) False  

**9-24.** Animal's __init__ in the slides sets self.name = None. What does this mean?

(A) The name attribute does not exist  
(B) It cannot be modified  
(C) It has no name when first created; set_name can set one later  
(D) The name is always 'None'  

**9-25.** Student's speak() uses random.random() to decide what to say. What does this show?

(A) A subclass cannot have new imports  
(B) The parent class must have random  
(C) A subclass can override a parent's method with a completely different implementation  
(D) random can only be used in subclasses  

**9-26.** Person adds self.friends = [] and an add_friend method. What does this show?

(A) A subclass can only override  
(B) A subclass can add attributes and methods that the parent does not have  
(C) The parent class also gets friends  
(D) friends is a class variable  

**9-27.** What happens if friends = [] is written at class level (a class variable) instead of inside __init__?

(A) friends is always empty  
(B) All Persons share one friends list, so when one adds a friend, everyone sees it  
(C) Each Person has its own list  
(D) SyntaxError  

**9-28.** What does the code below print?
```python
class Animal:
    def speak(self):
        return "..."
class Dog(Animal):
    def speak(self):
        return "woof"
pets = [Animal(), Dog()]
print([p.speak() for p in pets])
```
(A) ['...', 'woof']  
(B) ['woof', 'woof']  
(C) AttributeError  
(D) ['...', '...']  

**9-29.** What does the code below print?
```python
class A:
    def f(self):
        return "A"
    def g(self):
        return self.f()
class B(A):
    def f(self):
        return "B"
print(B().g())
```
(A) AttributeError  
(B) B  
(C) A  
(D) AB  

**9-30.** What does the code below print?
```python
class A:
    def __init__(self):
        self.x = 1
class B(A):
    def __init__(self):
        self.y = 2
b = B()
print(b.x)
```
(A) 2  
(B) AttributeError  
(C) 1  
(D) None  

**9-31.** What does the code below print?
```python
class A:
    def __init__(self):
        self.x = 1
class B(A):
    def __init__(self):
        A.__init__(self)
        self.y = 2
b = B()
print(b.x + b.y)
```
(A) 3  
(B) 1  
(C) AttributeError  
(D) 2  

**9-32.** What does the code below print?
```python
class Animal:
    def __init__(self, age):
        self.age = age
    def __str__(self):
        return "animal:" + str(self.age)
class Cat(Animal):
    pass
print(Cat(3))
```
(A) TypeError  
(B) <__main__.Cat object at 0x...>  
(C) cat:3  
(D) animal:3  

**9-33.** What is the main benefit of inheritance?

(A) Reusing the parent's code and writing only what is different in the subclass  
(B) Avoiding classes  
(C) The program runs faster  
(D) Making every attribute private  

**9-34.** The relationship "a Student is a Person" is best modeled with:

(A) A global variable  
(B) A dictionary  
(C) Storing Person as a string attribute of Student  
(D) Inheritance  

**9-35.** In Person's age_diff(self, other) in the slides, what is other?

(A) A string  
(B) Another Person object  
(C) The Person class itself  
(D) An integer  

**9-36.** In the slides, Animal has get_age and Rabbit has its own get_rid. Which statement is correct?

(A) Rabbit can use both the inherited get_age and its own get_rid  
(B) get_rid overrides get_age  
(C) Rabbit cannot use get_age  
(D) Rabbit can only use get_rid  

**9-37.** Each new Rabbit gets a unique rid. How is this done?

(A) The shared class variable tag is incremented by 1 each time  
(B) It is the memory address  
(C) It is generated with random  
(D) The user types it in  

**9-38.** Which of the following is an example of a getter?

(A) def __init__(self, age): self.age = age  
(B) def __str__(self): return str(self.age)  
(C) def set_age(self, newage): self.age = newage  
(D) def get_age(self): return self.age  

**9-39.** What does the code below print?
```python
class Counter:
    count = 0
    def __init__(self):
        Counter.count += 1
a = Counter(); b = Counter(); c = Counter()
print(Counter.count, a.count)
```
(A) 3 3  
(B) 1 1  
(C) 0 0  
(D) 3 1  

### Lec 9 解答

| 題 | 答 | 解析 |
|---|---|---|
| 9-1 | A |  |
| 9-2 | C | a.set_name() 會把 name 設為 ""。 |
| 9-3 | A |  |
| 9-4 | A |  |
| 9-5 | D |  |
| 9-6 | D |  |
| 9-7 | D | 常見誤解。 |
| 9-8 | B | 傳入的是同一個 self，不會產生新物件。 |
| 9-9 | A | 投影片用前者；一般程式常用後者。 |
| 9-10 | B |  |
| 9-11 | C |  |
| 9-12 | D | 父類別不會擁有子類別新增的方法。 |
| 9-13 | A | 子類別的 instance 也是祖先類別的 instance。 |
| 9-14 | D |  |
| 9-15 | B | self.rid 存的是當時的整數值，之後 class 計數器增加不影響。 |
| 9-16 | C | 每建立一隻 +1。 |
| 9-17 | A | 透過 instance 賦值會在 instance 上建立新屬性，遮住 class variable。 |
| 9-18 | B |  |
| 9-19 | C | zfill 在左邊補 0 到指定長度。 |
| 9-20 | A | return Rabbit(0, self, other)。 |
| 9-21 | D |  |
| 9-22 | B | 比 rid 而不是直接比物件，可避免遞迴呼叫 __eq__。 |
| 9-23 | A | self.parent1.rid 在 parent1 是 None 時出錯；投影片只比較有父母的兔子。 |
| 9-24 | C |  |
| 9-25 | C |  |
| 9-26 | B |  |
| 9-27 | B | mutable 的 class variable 是共用的同一個物件（aliasing）。 |
| 9-28 | A | 每個物件依自己的 class 找方法（多型）。 |
| 9-29 | B | g 繼承自 A，但 self 是 B 的 instance，self.f() 會找到 B.f。 |
| 9-30 | B | B 的 __init__ 沒呼叫 A.__init__，所以 self.x 從未被設定。 |
| 9-31 | A | 有呼叫父類別 __init__ 就有 x。 |
| 9-32 | D | Cat 沒 override __str__，用繼承來的版本。 |
| 9-33 | A |  |
| 9-34 | D | is-a 關係用繼承。 |
| 9-35 | B | diff = self.age - other.age。 |
| 9-36 | A | 名稱不同，不是 override。 |
| 9-37 | A |  |
| 9-38 | D | setter 是用來修改。 |
| 9-39 | A | a 沒有自己的 count，讀取時找到 class variable。 |

---

## Lec 10｜Understanding Program Efficiency, Part 1

**10-1.** The slides compare timing, counting operations, and order of growth. Which is best for comparing algorithms abstractly?

(A) Counting operations  
(B) All three are equally good  
(C) Order of growth  
(D) Timing  

**10-2.** What is the drawback of evaluating efficiency by timing (measuring run time)?

(A) There is no drawback  
(B) It cannot be measured  
(C) It only works for recursion  
(D) Results vary with the machine, the implementation, and the input, so they do not compare algorithms alone  

**10-3.** What are the pros and cons of counting operations?

(A) It only works for sorting  
(B) It does not depend on the machine, but it still depends on the implementation, and there is no clear definition of what counts as one operation  
(C) It depends on the machine but not on the implementation  
(D) It has no drawbacks at all  

**10-4.** When analyzing order of growth, the main focus is:

(A) The number of lines of code  
(B) Memory addresses  
(C) How the running time grows in the worst case as the input size n gets large  
(D) The exact number of seconds in the best case  

**10-5.** Big O notation describes:

(A) A lower bound for the best case  
(B) The memory size  
(C) An upper bound on the growth rate (usually for the worst case)  
(D) The exact running time in seconds  

**10-6.** What is the Big O of n² + 2n + 2?

(A) O(1)  
(B) O(2n)  
(C) O(n²)  
(D) O(n² + n)  

**10-7.** What is the Big O of n² + 100000n + 3¹⁰⁰⁰?

(A) O(3¹⁰⁰⁰)  
(B) O(n)  
(C) O(n²)  
(D) O(100000n)  

**10-8.** What is the Big O of log(n) + n + 4?

(A) O(n)  
(B) O(n log n)  
(C) O(log n)  
(D) O(4)  

**10-9.** What is the Big O of 0.0001·n·log(n) + 300n?

(A) O(log n)  
(B) O(n)  
(C) O(300n)  
(D) O(n log n)  

**10-10.** What is the Big O of 2n³⁰ + 3ⁿ?

(A) O(n)  
(B) O(2n³⁰)  
(C) O(3ⁿ)  
(D) O(n³⁰)  

**10-11.** Which order of growth is correct, from slowest-growing to fastest-growing?

(A) O(log n) < O(1) < O(n) < O(n²) < O(n log n) < O(2ⁿ)  
(B) O(1) < O(log n) < O(n log n) < O(n) < O(n²) < O(2ⁿ)  
(C) O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(2ⁿ)  
(D) O(1) < O(n) < O(log n) < O(n log n) < O(2ⁿ) < O(n²)  

**10-12.** Two pieces of code run one after the other, with complexities O(n) and O(n²). What is the overall complexity? (Law of Addition)

(A) O(n³)  
(B) O(2n)  
(C) O(n²)  
(D) O(n)  

**10-13.** An outer loop runs n times and the inner loop runs n times each time. What is the overall complexity? (Law of Multiplication)

(A) O(log n)  
(B) O(2n)  
(C) O(n²)  
(D) O(n)  

**10-14.** What is the complexity of the code below?
```python
for i in range(n):
    j = n
    while j > 1:
        j = j // 2
```
(A) O(log n)  
(B) O(n)  
(C) O(n²)  
(D) O(n log n)  

**10-15.** What is the complexity of the code below?
```python
for i in range(n):
    for j in range(10):
        print(i, j)
```
(A) O(n)  
(B) O(n²)  
(C) O(10)  
(D) O(log n)  

**10-16.** What is the complexity of the code below?
```python
i = n
while i > 0:
    i = i // 2
```
(A) O(n²)  
(B) O(log n)  
(C) O(n)  
(D) O(1)  

**10-17.** What is the complexity of the code below?
```python
for i in range(n):
    print(i)
for j in range(n):
    print(j)
```
(A) O(n²)  
(B) O(log n)  
(C) O(2ⁿ)  
(D) O(n)  

**10-18.** What is the complexity of linear_search in the slides (unsorted list, walks the whole list)?

(A) O(n²)  
(B) O(log n)  
(C) O(n)  
(D) O(1)  

**10-19.** Linear search on a sorted list returns False early once it sees an element larger than the target. What is the worst case?

(A) O(n)  
(B) O(log n)  
(C) O(n²)  
(D) O(1)  

**10-20.** What is the complexity of addDigits(s) in the slides (convert each character of s to int and add them)?

(A) O(len(s))  
(B) O(len(s)²)  
(C) O(1)  
(D) O(log len(s))  

**10-21.** What is the complexity of fact_iter(n) in the slides?

(A) O(log n)  
(B) O(n)  
(C) O(1)  
(D) O(n²)  

**10-22.** What is the complexity of isSubset(L1, L2) in the slides?

(A) O(len(L1) × len(L2))  
(B) O(1)  
(C) O(log n)  
(D) O(len(L1) + len(L2))  

**10-23.** What is the complexity of intersect(L1, L2) in the slides?

(A) O(n³)  
(B) O(n)  
(C) O(n²)  
(D) O(n log n)  

**10-24.** What is the complexity of the code below (L has length n)?
```python
res = []
for e in L:
    if e not in res:
        res.append(e)
```
(A) O(n)  
(B) O(log n)  
(C) O(1)  
(D) O(n²)  

**10-25.** Two algorithms are both O(n). Which statement is correct?

(A) They cannot be compared  
(B) They grow the same way, but the constant factors differ, so their actual speed can differ a lot  
(C) One of them must be O(n²)  
(D) Their running times must be the same  

**10-26.** A function is O(1) in the best case and O(n) in the worst case. We usually say it is:

(A) O(n/2)  
(B) O(1)  
(C) O(n)  
(D) O(log n)  

**10-27.** What is the complexity of the code below?
```python
def f(n):
    total = 0
    for i in range(n):
        for j in range(i):
            total += 1
    return total
```
(A) O(n²)  
(B) O(log n)  
(C) O(n log n)  
(D) O(n)  

**10-28.** What is the complexity of the code below?
```python
def g(L):
    return L[0] + L[-1]
```
(A) O(log n)  
(B) O(n²)  
(C) O(1)  
(D) O(n)  

**10-29.** What is the complexity of the code below?
```python
for i in range(n):
    for j in range(n):
        for k in range(n):
            pass
```
(A) O(n²)  
(B) O(3n)  
(C) O(n)  
(D) O(n³)  

**10-30.** If the input size doubles, roughly how does the running time of an O(n²) algorithm change?

(A) 8 times  
(B) 4 times  
(C) 2 times  
(D) Unchanged  

**10-31.** If the input size doubles, roughly how does the running time of an O(n) algorithm change?

(A) 4 times  
(B) Unchanged  
(C) 1.5 times  
(D) 2 times  

**10-32.** If the input size doubles, roughly how does the running time of an O(log n) algorithm change?

(A) It becomes 4 times  
(B) Only a constant amount of extra work (e.g. one more iteration)  
(C) It halves  
(D) It doubles  

**10-33.** Which statement is FALSE?

(A) For code run in sequence, take the larger complexity  
(B) O(log n) grows more slowly than O(n)  
(C) Big O ignores constant factors  
(D) Nested loops are always O(n²)  

**10-34.** What is the complexity of the code below?
```python
def h(n):
    for i in range(1000000):
        print(i)
```
(A) O(1)  
(B) O(log n)  
(C) O(n)  
(D) O(1000000n)  

**10-35.** linear_search in the slides keeps looping even after finding the target. If it is changed to return as soon as it finds the target, what is the worst-case complexity?

(A) It becomes O(1)  
(B) Still O(n)  
(C) It becomes O(log n)  
(D) It becomes O(n²)  

**10-36.** When computing complexity, what does "n" usually stand for?

(A) The size of the input (e.g. the list length, or the number of digits or value of a number)  
(B) The CPU clock speed  
(C) The number of nested loops  
(D) The number of lines of code  

**10-37.** Which change is most likely to bring an algorithm down from O(n²) to O(n)?

(A) Replacing a repeated list search inside a loop (e in L) with a dict or set lookup  
(B) Using shorter variable names  
(C) Changing for to while  
(D) Adding more prints  

**10-38.** What is the complexity of the code below (s is a string of length n)?
```python
count = 0
for c in s:
    if c in 'aeiou':
        count += 1
```
(A) O(n)  
(B) O(n²)  
(C) O(5n²)  
(D) O(log n)  

### Lec 10 解答

| 題 | 答 | 解析 |
|---|---|---|
| 10-1 | C |  |
| 10-2 | D |  |
| 10-3 | B |  |
| 10-4 | C |  |
| 10-5 | C |  |
| 10-6 | C | 只留主導項、去掉係數。 |
| 10-7 | C | 3¹⁰⁰⁰ 是常數。 |
| 10-8 | A |  |
| 10-9 | D | n log n 終究會超過 300n。 |
| 10-10 | C | 指數成長大於任何多項式。 |
| 10-11 | C |  |
| 10-12 | C | O(n) + O(n²) = O(n + n²) = O(n²)。 |
| 10-13 | C |  |
| 10-14 | D | 巢狀迴圈不一定 O(n²)，內層每次減半 → log n。 |
| 10-15 | A | 內層是常數 10 次。 |
| 10-16 | B | 每次減半。 |
| 10-17 | D | 依序執行：O(n) + O(n) = O(n)。 |
| 10-18 | C |  |
| 10-19 | A | 提早停只改善平均情況，最差仍要看完整個 list。 |
| 10-20 | A |  |
| 10-21 | B | 迴圈 n 次，每次常數工作。 |
| 10-22 | A | 外層走 L1，內層線性搜尋 L2。 |
| 10-23 | C | 第一段巢狀 O(n²)；第二段 e in res 也是 O(n)，在迴圈中 → O(n²)；相加仍 O(n²)。 |
| 10-24 | D | e not in res 對 list 是 O(n)，藏在迴圈裡。 |
| 10-25 | B | 常見誤解：同階 ≠ 同速。 |
| 10-26 | C | Big O 一般描述最差情況。 |
| 10-27 | A | 0 + 1 + … + (n−1) = n(n−1)/2。 |
| 10-28 | C | list 索引存取是常數時間。 |
| 10-29 | D |  |
| 10-30 | B | (2n)² = 4n²。 |
| 10-31 | D |  |
| 10-32 | B | log(2n) = log n + 1。 |
| 10-33 | D | 要看內層計數器怎麼變化。 |
| 10-34 | A | 迴圈次數與 n 無關，是常數。 |
| 10-35 | B | 目標在最後或不存在時仍要全部走完。 |
| 10-36 | A | 要先講清楚 n 指的是什麼。 |
| 10-37 | A | dict/set 查詢平均 O(1)。 |
| 10-38 | A | 'aeiou' 長度固定為 5，c in 'aeiou' 是常數時間。 |

---

## Lec 11｜Understanding Program Efficiency, Part 2

**11-1.** Which of the following operations is O(1)?

(A) Sorting a list  
(B) Accessing a list element by index, L[i]  
(C) Generating all subsets of a list  
(D) Linear search in a list, e in L  

**11-2.** What are the complexities of fact_iter(n) and the recursive fact_recur(n)?

(A) Both are O(n)  
(B) Both are O(log n)  
(C) Iterative O(1), recursive O(n)  
(D) Iterative O(n), recursive O(2ⁿ)  

**11-3.** What is the complexity of bisection search (passing indices, no slicing)?

(A) O(n)  
(B) O(1)  
(C) O(log n)  
(D) O(n log n)  

**11-4.** bisect_search1 passes the slice L[:half] down in each recursive call. According to the slides, what is its complexity?

(A) O(log n), because it recurses only log n times  
(B) O(2ⁿ)  
(C) O(1)  
(D) O(n): it makes log n calls, but the copied slice halves each time, adding up to about 2n  

**11-5.** What does bisect_search2 improve by using low and high indices instead of slicing?

(A) The recursion depth becomes 1  
(B) The list no longer needs to be sorted  
(C) It becomes O(1)  
(D) It no longer copies the list; each level does constant work, for O(log n) in total  

**11-6.** What is the correct way to analyze the complexity of a recursive function?

(A) Consider both the number of recursive calls and the work done inside each call  
(B) Recursion is always O(n)  
(C) Look only at the recursion depth  
(D) Look only at the base case  

**11-7.** Which statement is FALSE?

(A) The cost of copying slices must be included in the complexity  
(B) If the input is halved each time, the whole thing is always O(log n)  
(C) Merge sort halves each time but is O(n log n) overall  
(D) Bisection search (passing indices) is O(log n)  

**11-8.** What is the precondition for bisection search?

(A) The list has even length  
(B) The list is sorted  
(C) The list has no duplicates  
(D) The list length is a power of 2  

**11-9.** What is the complexity of intToStr(i) in the slides (i = i // 10 each time), relative to the value of i?

(A) O(i)  
(B) O(i²)  
(C) O(log i)  
(D) O(1)  

**11-10.** What is the complexity of the code below (taking the value of n as the input size)?
```python
def h(n):
    answer = 0
    s = str(n)
    for c in s:
        answer += int(c)
    return answer
```
(A) O(n²)  
(B) O(log n)  
(C) O(n)  
(D) O(1)  

**11-11.** Roughly what is the complexity of recursive fib(n) without memo?

(A) O(2ⁿ) (exponential)  
(B) O(n)  
(C) O(n²)  
(D) O(log n)  

**11-12.** genSubsets(L) in the slides generates the power set. What is its complexity?

(A) O(log n)  
(B) O(n)  
(C) O(2ⁿ), because it must generate 2ⁿ subsets  
(D) O(n²)  

**11-13.** How many subsets does genSubsets([1, 2, 3]) return?

(A) 6  
(B) 7  
(C) 8  
(D) 3  

**11-14.** What is the recursive idea behind genSubsets?

(A) Sort first, then split in half  
(B) Find all subsets without the last element, then add the last element to each of them, and combine both groups  
(C) Remove the first element each time  
(D) List all pairs with two nested loops  

**11-15.** What is the complexity of Towers of Hanoi?

(A) O(n)  
(B) O(2ⁿ)  
(C) O(log n)  
(D) O(n²)  

**11-16.** Which of the following have exponential complexity?

(A) merge sort  
(B) bisection search, intToStr  
(C) linear search, fact_iter  
(D) Towers of Hanoi, power set, fib without memo  

**11-17.** Which of the following is O(log n)?

(A) bisection search (passing indices)  
(B) selection sort  
(C) linear search  
(D) merge sort  

**11-18.** Which of the following is O(n log n)?

(A) linear search  
(B) bisection search  
(C) bubble sort  
(D) merge sort  

**11-19.** What is the complexity of the code below?
```python
def fact_recur(n):
    if n <= 1:
        return 1
    return n * fact_recur(n - 1)
```
(A) O(2ⁿ)  
(B) O(n)  
(C) O(n²)  
(D) O(log n)  

**11-20.** What is the complexity of the code below?
```python
def f(n):
    if n <= 1:
        return 1
    return f(n - 1) + f(n - 1)
```
(A) O(2ⁿ)  
(B) O(n)  
(C) O(n²)  
(D) O(log n)  

**11-21.** What is the complexity of the code below?
```python
def f(n):
    if n <= 1:
        return 1
    return f(n // 2) + 1
```
(A) O(n)  
(B) O(log n)  
(C) O(2ⁿ)  
(D) O(1)  

**11-22.** What is the complexity of the code below?
```python
def f(L):
    if len(L) <= 1:
        return 0
    return 1 + f(L[1:])
```
(A) O(n²)  
(B) O(1)  
(C) O(log n)  
(D) O(n)  

**11-23.** Roughly what is the complexity of fib with memoization?

(A) O(2ⁿ)  
(B) O(1)  
(C) O(n²)  
(D) O(n)  

**11-24.** Which statement is correct?

(A) Recursive and iterative implementations of the same algorithm can have the same complexity  
(B) Recursion is always exponential  
(C) Recursion is always one order slower than iteration  
(D) Iteration is always O(n)  

**11-25.** What is the total cost of doing k linear searches on a list of length n?

(A) O(k·n)  
(B) O(n log n)  
(C) O(log n)  
(D) O(k + n)  

**11-26.** What is the complexity of the code below?
```python
def is_unique(L):
    for i in range(len(L)):
        for j in range(i + 1, len(L)):
            if L[i] == L[j]:
                return False
    return True
```
(A) O(log n)  
(B) O(n)  
(C) O(n²)  
(D) O(n log n)  

**11-27.** What is the complexity of the code below?
```python
def is_unique(L):
    seen = {}
    for e in L:
        if e in seen:
            return False
        seen[e] = True
    return True
```
(A) O(log n)  
(B) O(1)  
(C) O(n²)  
(D) O(n)  

**11-28.** Why is the recursion depth of bisection log n?

(A) Because there are log n base cases  
(B) Because each call makes log n calls  
(C) Because the list has log n elements  
(D) The range halves on each call, and after halving log₂ n times only 1 element is left  

**11-29.** An algorithm takes 1 second for n = 1000 and about 2 seconds for n = 2000. It is most likely:

(A) O(n)  
(B) O(n²)  
(C) O(2ⁿ)  
(D) O(1)  

**11-30.** An algorithm takes 1 second for n = 1000 and about 4 seconds for n = 2000. It is most likely:

(A) O(n log n)  
(B) O(log n)  
(C) O(n)  
(D) O(n²)  

**11-31.** What makes bisect_search1 cost more than O(log n)?

(A) Computing half = len(L) // 2  
(B) Comparing L[half] with e  
(C) Returning True  
(D) The slice L[:half] in each recursive call copies elements  

**11-32.** How many times does the loop in intToStr run for i = 12345?

(A) 5  
(B) 12345  
(C) 14  
(D) 1  

**11-33.** What is the complexity of the code below?
```python
def f(n):
    i = 1
    while i < n:
        i = i * 2
```
(A) O(n²)  
(B) O(n)  
(C) O(log n)  
(D) O(1)  

**11-34.** What does exponential complexity usually mean for a problem?

(A) It can always be solved quickly  
(B) Running time explodes as the input grows a little, so only small n can be handled, or an approximate solution is needed  
(C) It is about the same as O(n)  
(D) It only appears in sorting  

**11-35.** What is the complexity of the code below?
```python
def f(n):
    for i in range(n):
        j = 1
        while j < n:
            j = j * 2
```
(A) O(n log n)  
(B) O(n)  
(C) O(log n)  
(D) O(n²)  

**11-36.** In genSubsets, how long is "smaller + new" compared with smaller?

(A) One element longer  
(B) n times as long  
(C) The same  
(D) Twice as long  

**11-37.** When might an O(n²) algorithm run faster than an O(n log n) algorithm?

(A) When n is small and the O(n log n) algorithm has a large constant factor  
(B) When n is very large  
(C) Only when the list is already sorted  
(D) Never  

**11-38.** What is the complexity of the code below (L has length n)?
```python
def f(L):
    L2 = L[:]
    L2.sort()
    return L2[0]
```
(A) O(1), because it only returns L2[0]  
(B) It depends on the complexity of sort; Python's sort is O(n log n)  
(C) O(log n)  
(D) O(2ⁿ)  

### Lec 11 解答

| 題 | 答 | 解析 |
|---|---|---|
| 11-1 | B |  |
| 11-2 | A | 遞迴版有函式呼叫開銷，但同階。 |
| 11-3 | C | 每次把搜尋範圍減半，每層常數工作。 |
| 11-4 | D | 常見誤解：只看遞迴深度。若粗略估計「log n 次 × 每次 O(n)」會得到 O(n log n)。 |
| 11-5 | D |  |
| 11-6 | A |  |
| 11-7 | B | 還要看每一層做了多少工作、分出幾支。 |
| 11-8 | B |  |
| 11-9 | C | 迴圈次數等於 i 的十進位位數。 |
| 11-10 | B | 迴圈次數等於 n 的位數。 |
| 11-11 | A | 每次呼叫分成兩支。 |
| 11-12 | C |  |
| 11-13 | C | 2³ = 8，包含空集合。 |
| 11-14 | B | smaller + new。 |
| 11-15 | B |  |
| 11-16 | D |  |
| 11-17 | A |  |
| 11-18 | D |  |
| 11-19 | B | n 次呼叫，每次常數工作。 |
| 11-20 | A | 每次分成兩支、深度 n。 |
| 11-21 | B | 只有一支、每次減半、常數工作。 |
| 11-22 | A | 呼叫 n 次，每次 L[1:] 複製 O(n)：n + (n−1) + … = O(n²)。 |
| 11-23 | D | 每個值只算一次。 |
| 11-24 | A | 例如 fact。 |
| 11-25 | A |  |
| 11-26 | C | 最差情況比較 n(n−1)/2 次。 |
| 11-27 | D | dict 查詢平均 O(1)。 |
| 11-28 | D |  |
| 11-29 | A | 輸入加倍、時間加倍。 |
| 11-30 | D |  |
| 11-31 | D | 後三者都是常數時間。 |
| 11-32 | A | 位數。 |
| 11-33 | C | i 每次倍增。 |
| 11-34 | B |  |
| 11-35 | A | 外層 n 次，內層 j 倍增 log n 次。 |
| 11-36 | D | 每多一個元素，子集數量加倍，因此是 2ⁿ。 |
| 11-37 | A | Big O 描述 n 很大時的趨勢。 |
| 11-38 | B | 複製 O(n) + 排序 O(n log n)；若只要最小值，用 min(L) 只需 O(n)。 |

---

## Lec 12｜Searching and Sorting

**12-1.** What is the precondition for bisection search?

(A) There is no precondition  
(B) The elements must be integers  
(C) The list length must be a power of 2  
(D) The list must be sorted  

**12-2.** What happens if bisection search is run on an unsorted list?

(A) It is just slower, but the answer is still correct  
(B) It sorts the list automatically first  
(C) It always raises IndexError  
(D) It may return a wrong answer  

**12-3.** When searching only once, why is "sort first, then bisection" not faster than plain linear search?

(A) Sorting takes at least O(n) (every element must be looked at once), which is already no better than O(n) linear search  
(B) Bisection search is O(n²)  
(C) Sorting is O(1)  
(D) It is faster  

**12-4.** When is "sort first, then search" worth it?

(A) When the same list is searched many times, so the sorting cost is amortized  
(B) Always  
(C) When searching only once  
(D) When the list is small  

**12-5.** How does monkey sort / bogo sort work, and what is its worst case?

(A) Split in half recursively; O(n log n)  
(B) Shuffle randomly until sorted; the worst case is unbounded  
(C) Compare and swap neighbors; O(n²)  
(D) Pick the smallest each time; O(n²)  

**12-6.** How does bubble sort work?

(A) Each time, pick the minimum and put it at the front  
(B) Repeatedly compare adjacent elements and swap them if out of order, until a pass makes no swaps  
(C) Shuffle randomly  
(D) Split the list in half recursively, then merge  

**12-7.** What is the worst-case complexity of bubble sort?

(A) O(n²)  
(B) O(n)  
(C) O(n log n)  
(D) O(log n)  

**12-8.** What is the best case of bubble sort on an already sorted list?

(A) O(n²)  
(B) O(1)  
(C) O(log n)  
(D) O(n): the first pass makes no swaps, so it stops  

**12-9.** After the FIRST pass of bubble sort on [5, 3, 1, 4], the list is:

(A) [3, 1, 4, 5]  
(B) [1, 3, 4, 5]  
(C) [3, 5, 1, 4]  
(D) [1, 5, 3, 4]  

**12-10.** After each pass of bubble sort, what is always true?

(A) The largest value in the unsorted part has moved to the end of that part  
(B) The median is in place  
(C) The smallest value has moved to the front  
(D) Everything is sorted  

**12-11.** How does selection sort work?

(A) In each pass, find the smallest remaining element and put it at the front of the unsorted part  
(B) Compare and swap adjacent elements  
(C) Split in half recursively, then merge  
(D) Shuffle randomly  

**12-12.** What is the complexity of selection sort?

(A) O(n) when already sorted  
(B) O(n²) regardless of the input  
(C) O(n log n)  
(D) O(log n)  

**12-13.** What is the loop invariant of selection sort?

(A) There is no invariant  
(B) The prefix is sorted, and no element in it is larger than any element in the suffix  
(C) The suffix is sorted  
(D) The middle is sorted  

**12-14.** After the first pass (suffixSt = 0) of selection_sort from the slides on [5, 3, 1, 4], what is L[0]?

(A) 5  
(B) 1  
(C) 3  
(D) 4  

**12-15.** What is the basic strategy of merge sort?

(A) Compare and swap neighbors  
(B) Pick the smallest each time  
(C) Divide and conquer: split into two halves, sort each recursively, then merge the two sorted lists  
(D) Shuffle randomly  

**12-16.** What is the complexity of merge sort?

(A) O(n)  
(B) O(n log n)  
(C) O(n²)  
(D) O(log n)  

**12-17.** Why is merge sort O(n log n)?

(A) It handles only one element at a time  
(B) Because it uses bisection search  
(C) There are n levels, each O(log n)  
(D) There are log n levels of splitting, and the total merge work at each level is O(n)  

**12-18.** What is the complexity of merging two sorted lists of length n/2 each?

(A) O(log n)  
(B) O(n²)  
(C) O(1)  
(D) O(n)  

**12-19.** What is the base case of merge_sort in the slides?

(A) There is no base case  
(B) len(L) == 3  
(C) When len(L) < 2, return a copy of L  
(D) When L is already sorted  

**12-20.** What is merge([1, 4, 6], [2, 3, 8])?

(A) [1, 2, 3, 4, 6, 8]  
(B) [1, 4, 6, 2, 3, 8]  
(C) [2, 3, 8, 1, 4, 6]  
(D) [1, 2, 4, 3, 6, 8]  

**12-21.** During merge, one side runs out first. What happens to the remaining elements?

(A) They are sorted again and then appended  
(B) They are appended to the result in order, with no more comparisons  
(C) They are thrown away  
(D) merge_sort is called on them again  

**12-22.** Which sort is O(n log n) for every input?

(A) Monkey sort  
(B) Merge sort  
(C) Bubble sort  
(D) Selection sort  

**12-23.** What do bubble_sort and selection_sort in the slides do?

(A) Return a new list and leave the original unchanged  
(B) Modify the list passed in, in place (mutate)  
(C) Turn the list into a tuple  
(D) Return None and modify nothing  

**12-24.** What does merge_sort in the slides do?

(A) Returns None  
(B) Only sorts numbers  
(C) Modifies the list passed in, in place  
(D) Returns a new sorted list, using extra space  

**12-25.** For merge sort on a list of length n, roughly how deep does the recursive splitting go?

(A) log₂ n  
(B) n²  
(C) 1  
(D) n  

**12-26.** Which comparison is correct (for large n)?

(A) Selection sort is the fastest  
(B) Merge sort is faster than bubble sort and selection sort  
(C) All three are the same  
(D) Bubble sort is always the fastest  

**12-27.** Comparing search algorithms: what are the complexities of linear search and bisection search respectively?

(A) O(n), O(log n)  
(B) O(log n), O(n)  
(C) O(n²), O(n)  
(D) O(1), O(log n)  

**12-28.** In the code below (bubble_sort from the slides), what does the variable swap do?
```python
def bubble_sort(L):
    swap = False
    while not swap:
        swap = True
        for j in range(1, len(L)):
            if L[j-1] > L[j]:
                swap = False
                L[j], L[j-1] = L[j-1], L[j]
```
(A) It records the position of the maximum  
(B) It counts the number of swaps  
(C) It records whether this pass made NO swaps; if no swap happened, swap stays True and the loop ends  
(D) It does nothing  

**12-29.** Bubble sort on [4, 3, 2, 1] (each pass compares from start to end): at least how many passes that make swaps are needed?

(A) 1  
(B) 3  
(C) 2  
(D) 4  

**12-30.** How many comparisons does selection sort make on an already sorted list?

(A) Still about n²/2, the same as on an unsorted list  
(B) log n  
(C) 0  
(D) n  

**12-31.** What is the complexity of merge sort on an already sorted list?

(A) O(n²)  
(B) O(n)  
(C) O(1)  
(D) Still O(n log n)  

**12-32.** Which statement is FALSE?

(A) Bubble sort can stop after a pass with no swaps  
(B) Merge sort needs extra space  
(C) Selection sort stops early on an already sorted list  
(D) Bisection search needs a sorted list  

**12-33.** To search a very large list 1000 times, which strategy is better?

(A) Use linear search every time  
(B) Sort with monkey sort, then search  
(C) Re-sort before every search  
(D) Sort once with merge sort, then use bisection search each time  

**12-34.** In the merge step of merge sort, after comparing left[i] and right[j], what happens?

(A) The smaller one is added to the result, and that side's index moves forward by one  
(B) The two are swapped  
(C) Both are added to the result  
(D) The larger one is deleted  

**12-35.** Which of the sorting algorithms in the slides is recursive?

(A) merge sort  
(B) bubble sort  
(C) None of the above  
(D) selection sort  

**12-36.** If n = 1,000,000, roughly what fraction of n² is n log₂ n?

(A) About 2/100,000 (n log n is about 2×10⁷, n² is 10¹²)  
(B) The same  
(C) Ten times  
(D) Half  

**12-37.** Which describes the improvement of linear search on a sorted list?

(A) It becomes O(1)  
(B) It stops early when it sees an element larger than the target; faster on average, but the worst case is still O(n)  
(C) It cannot be used on a sorted list  
(D) It becomes O(log n)  

**12-38.** Which sorting algorithm uses divide and conquer?

(A) Merge sort  
(B) Selection sort  
(C) Bubble sort  
(D) Monkey sort  

### Lec 12 解答

| 題 | 答 | 解析 |
|---|---|---|
| 12-1 | D |  |
| 12-2 | D | 它依賴「左邊都比較小」的性質排除一半。 |
| 12-3 | A |  |
| 12-4 | A | sort + k·log n < k·n，當 k 夠大。 |
| 12-5 | B | 最佳情況 O(n)（已排序，檢查一次）。 |
| 12-6 | B |  |
| 12-7 | A |  |
| 12-8 | D |  |
| 12-9 | A | 5↔3 → [3,5,1,4]；5↔1 → [3,1,5,4]；5↔4 → [3,1,4,5]。 |
| 12-10 | A |  |
| 12-11 | A |  |
| 12-12 | B | 常見誤解：selection sort 不會提早結束。 |
| 12-13 | B |  |
| 12-14 | B | 第一輪結束時最小值必定在 index 0（投影片版本過程中可能多次交換）。 |
| 12-15 | C |  |
| 12-16 | B |  |
| 12-17 | D |  |
| 12-18 | D | 每個元素只被複製一次，比較次數 ≤ len(left) + len(right)。 |
| 12-19 | C | return L[:]。 |
| 12-20 | A | 每次取兩邊開頭較小者。 |
| 12-21 | B | 剩下的本來就已排序且都比較大。 |
| 12-22 | B |  |
| 12-23 | B |  |
| 12-24 | D |  |
| 12-25 | A |  |
| 12-26 | B | O(n log n) < O(n²)。 |
| 12-27 | A |  |
| 12-28 | C | 名稱有點反直覺：swap = True 代表已經排好。 |
| 12-29 | B | 逆序時每輪把一個最大值送到最後：3 輪交換後排好，第 4 輪確認沒交換。 |
| 12-30 | A | 不會提早停止。 |
| 12-31 | D |  |
| 12-32 | C |  |
| 12-33 | D | n log n + 1000·log n 遠小於 1000·n。 |
| 12-34 | A |  |
| 12-35 | A |  |
| 12-36 | A | log₂(10⁶) ≈ 20。 |
| 12-37 | B |  |
| 12-38 | A | 切成小問題、分別解決、再合併答案。 |
