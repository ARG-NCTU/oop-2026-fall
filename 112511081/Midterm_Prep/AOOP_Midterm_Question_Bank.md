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

**5-1.** 下列關於 tuple 的敘述何者正確？

(A) tuple 不能被索引或切片  
(B) tuple 只能存放數字  
(C) tuple 是可變的，可以用 t[i] = x 修改  
(D) tuple 是有序、不可變的序列，元素可以是不同型別  

**5-2.** t = (2, "mit", 3)，t[1:2] 的結果是？

(A) ('mit', 3)  
(B) ['mit']  
(C) ('mit',)  
(D) 'mit'  

**5-3.** t = (2, "mit", 3)，執行 t[1] = 4 會？

(A) t 變成 (2, 4, 3)  
(B) TypeError：tuple 不支援元素賦值  
(C) t 變成 (2, 'mit', 3, 4)  
(D) IndexError  

**5-4.** type((1)) 與 type((1,)) 分別是？

(A) tuple、int  
(B) int、tuple  
(C) int、int  
(D) tuple、tuple  

**5-5.** (2, "a") + (5, 6) 的結果是？

(A) ((2, 'a'), (5, 6))  
(B) TypeError  
(C) (7, 'a', 6)  
(D) (2, 'a', 5, 6)  

**5-6.** 投影片中交換兩個變數 x、y 的寫法是？

(A) swap(x, y)  
(B) x = y; y = x  
(C) x, y = x, y  
(D) (x, y) = (y, x)  

**5-7.** 投影片 quotient_and_remainder(x, y) 寫 return (q, r) 的意義是？

(A) 讓函式執行更快  
(B) 讓回傳值可以被修改  
(C) Python 函式只能回傳 tuple  
(D) 函式透過 tuple 一次回傳多個值  

**5-8.** 執行 t = (1, [2, 3]); t[1].append(4) 之後 t 為何？

(A) TypeError，因為 tuple 不可變  
(B) (1, [2, 3], 4)  
(C) (1, [2, 3])  
(D) (1, [2, 3, 4])  

**5-9.** t = (1, [2, 3])，執行 t[1] = [5] 會？

(A) TypeError  
(B) 沒有任何效果  
(C) t 變成 (1, [2, 3, 5])  
(D) t 變成 (1, [5])  

**5-10.** 投影片 get_data 中寫 words = words + (t[1],)，為什麼要加逗號？

(A) 逗號讓 tuple 變成可變  
(B) 不加逗號是 SyntaxError  
(C) 純粹是風格問題，不加也一樣  
(D) (t[1]) 只是括號運算式而不是 tuple，不能和 tuple 相加  

**5-11.** 下列何者可以作為 dictionary 的 key？

(A) [1, 2]  
(B) {1: 2}  
(C) (1, 2)  
(D) (1, [2])  

**5-12.** 下列關於 list 的敘述何者錯誤？

(A) list 是 mutable  
(B) list 只能放同一種型別的元素  
(C) L[i] = v 會原地修改 L  
(D) list 可以包含其他 list  

**5-13.** len([1, [2, 3], (4, 5)]) 的結果是？

(A) 3  
(B) 5  
(C) 2  
(D) 6  

**5-14.** 執行 L = [2, 1, 3]; L = L.append(5) 之後 L 為何？

(A) [2, 1, 3, 5]  
(B) AttributeError  
(C) [5]  
(D) None  

**5-15.** L1 = [2, 1, 3]，下列哪個敘述正確？

(A) L1 + [0, 6] 回傳 None  
(B) L1 + [0, 6] 會修改 L1  
(C) L1.extend([0, 6]) 回傳一個新 list，L1 不變  
(D) L1.extend([0, 6]) 會修改 L1 且回傳 None  

**5-16.** 依序執行後 L 與 x 為何？
```python
L = [2, 1, 3, 6, 3, 7, 0]
L.remove(2)
L.remove(3)
del(L[1])
x = L.pop()
```
(A) L = [1, 3, 7, 0]，x = 7  
(B) L = [1, 3, 7]，x = 0  
(C) L = [1, 6, 7]，x = 0  
(D) L = [1, 6, 3]，x = 7  

**5-17.** L.remove(e) 的行為是？

(A) 刪除所有等於 e 的元素  
(B) 刪除索引為 e 的元素  
(C) e 不存在時不做任何事  
(D) 刪除第一個等於 e 的元素；不存在時 ValueError  

**5-18.** L.pop() 與 del(L[i]) 的差異是？

(A) del 只能刪最後一個元素  
(B) pop() 預設刪最後一個並回傳它；del 只刪除、不回傳值  
(C) 兩者都會回傳被刪除的元素  
(D) pop 不會修改 L  

**5-19.** list("I<3 cs") 的結果是？

(A) ['I', '<', '3', ' ', 'c', 's']  
(B) ['I<3 cs']  
(C) ['I', '<3', 'cs']  
(D) ['I', '<', '3', 'c', 's']  

**5-20.** "I<3 cs".split('<') 的結果是？

(A) 'I3 cs'  
(B) ['I', '3 cs']  
(C) ['I', '<', '3 cs']  
(D) ['I<3', 'cs']  

**5-21.** '_'.join(['a', 'b', 'c']) 的結果是？

(A) 'abc'  
(B) '_a_b_c_'  
(C) ['a_b_c']  
(D) 'a_b_c'  

**5-22.** ' '.join([1, 2, 3]) 會？

(A) 回傳 [1, 2, 3]  
(B) 回傳 '123'  
(C) TypeError，因為 join 的元素必須是字串  
(D) 回傳 '1 2 3'  

**5-23.** L = [9, 6, 0, 3]，下列關於 sorted(L) 與 L.sort() 何者正確？

(A) sorted(L) 回傳新 list、L 不變；L.sort() 原地排序並回傳 None  
(B) 兩者都回傳排序好的 list 並修改 L  
(C) sorted(L) 原地排序；L.sort() 回傳新 list  
(D) 兩者都不會修改 L  

**5-24.** 下列哪一個運算「不會」修改 L？

(A) L.append(1)  
(B) L.sort()  
(C) L + [1]  
(D) L.extend([1])  

**5-25.** 下列敘述何者正確？
```python
warm = ['red', 'yellow', 'orange']
sortedwarm = warm.sort()
```
(A) 兩者都是排好的 list  
(B) sortedwarm 是 None，warm 已被排序  
(C) 兩者都是 None  
(D) sortedwarm 是排好的 list，warm 不變  

**5-26.** 執行後 cool 與 sortedcool 為何？
```python
cool = ['grey', 'green', 'blue']
sortedcool = sorted(cool)
```
(A) sortedcool 是 None  
(B) cool 不變；sortedcool = ['blue', 'green', 'grey']  
(C) cool 被排序，sortedcool 不變  
(D) 兩者都被排序  

**5-27.** 執行後 warm 為何？
```python
warm = ['red', 'yellow', 'orange']
hot = warm
hot.append('pink')
```
(A) ['red', 'yellow', 'orange', 'pink']  
(B) ['red', 'yellow', 'orange']  
(C) ['pink']  
(D) NameError  

**5-28.** a = 1; b = a; a = 2 之後 b 為何？

(A) NameError  
(B) 1，int 不可變，a = 2 只是讓 a 改指向另一個物件  
(C) None  
(D) 2，因為 b 是 a 的 alias  

**5-29.** aliasing 會造成 side effect，根本原因是？

(A) Python 會自動複製 list  
(B) 多個名字指向同一個 mutable 物件，透過任一名字修改，其他名字都看得到  
(C) 變數名稱不同  
(D) list 是 immutable  

**5-30.** a = [1, 2]; b = [1, 2]，a == b 與 a is b 分別為何？

(A) False、True  
(B) True、False  
(C) False、False  
(D) True、True  

**5-31.** 執行後 cool 為何？
```python
cool = ['blue', 'green', 'grey']
chill = cool[:]
chill.append('black')
```
(A) ['blue', 'green', 'grey']  
(B) ['black']  
(C) ['blue', 'green', 'grey', 'black']  
(D) TypeError  

**5-32.** 下列哪一種寫法「不會」產生新的 list？

(A) M = list(L)  
(B) M = L  
(C) M = L.copy()  
(D) M = L[:]  

**5-33.** 投影片題：執行後 brightcolors 為何？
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

**5-34.** 執行後 L 為何？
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

**5-35.** 要讓巢狀 list 的每一層都完全獨立複製，應使用？

(A) copy.deepcopy(L)  
(B) L[:]  
(C) M = L  
(D) list(L)  

**5-36.** 執行後 g 為何？
```python
g = [[0] * 3] * 3
g[0][0] = 1
```
(A) [[1, 0, 0], [0, 0, 0], [0, 0, 0]]  
(B) [[1, 0, 0], [1, 0, 0], [1, 0, 0]]  
(C) IndexError  
(D) [[1, 1, 1], [0, 0, 0], [0, 0, 0]]  

**5-37.** 投影片題：執行後 L1 為何？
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

**5-38.** 上題 remove_dups 的錯誤，下列哪個修正「無效」？

(A) 先寫 L1_copy = L1，再 for e in L1_copy  
(B) 先寫 L1_copy = L1[:]，再 for e in L1_copy  
(C) for e in list(L1)  
(D) for e in L1[:]  

**5-39.** 執行後 x 與 y 為何？
```python
def f(L):
    L.append(1)
def g(L):
    L = [9]
x = []; f(x)
y = [0]; g(y)
```
(A) x = [1]，y = [9]  
(B) x = []，y = [0]  
(C) x = [1]，y = [0]  
(D) x = []，y = [9]  

**5-40.** 執行後 b 分別為何？
```python
a = [1]; b = a; a = a + [2]   # 情況 1
a = [1]; b = a; a += [2]      # 情況 2
```
(A) 情況 1：[1, 2]；情況 2：[1]  
(B) 兩者都是 [1, 2]  
(C) 兩者都是 [1]  
(D) 情況 1：[1]；情況 2：[1, 2]  

**5-41.** 下列何者是 immutable？

(A) str  
(B) dict  
(C) list  
(D) 自訂 class 的物件  

**5-42.** s = "hello"，s.upper() 執行後 s 為何？

(A) 仍是 'hello'，upper() 回傳新字串  
(B) TypeError  
(C) 'HELLO'  
(D) None  

**5-43.** 下列兩種迴圈對 list L 求和：「for i in range(len(L)): total += L[i]」與「for e in L: total += e」，何者正確？

(A) 兩者結果相同，後者較 Pythonic  
(B) 兩者都錯  
(C) 只有第一種正確  
(D) 只有第二種正確  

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

**6-1.** 一個正確的遞迴函式必須具備？

(A) 至少一個 base case，且每次遞迴都往 base case 收斂  
(B) 全域變數  
(C) 一個 while 迴圈  
(D) 一個 dictionary  

**6-2.** 下列敘述何者正確？

(A) 只要寫了 base case，遞迴就一定會停  
(B) 遞迴呼叫必須讓問題變小並最終到達 base case，否則仍會出錯  
(C) 遞迴一定比迴圈快  
(D) 所有遞迴呼叫共用同一組區域變數  

**6-3.** 遞迴版 mult(a, b) 的遞迴步驟是？

(A) return a * mult(a, b)  
(B) return mult(a - 1, b - 1)  
(C) return b + mult(a, b)  
(D) return a + mult(a, b - 1)，base case b == 1 時 return a  

**6-4.** 每次呼叫 fact(n - 1) 時會發生什麼？

(A) 建立新的 frame/scope，有自己的 n  
(B) 覆蓋上一層的 n  
(C) n 被存成全域變數  
(D) 與上一層共用同一個 n  

**6-5.** 遞迴版 fact(n) 的 base case 是？

(A) n > 1 時 return n  
(B) n == 0 時 return 0  
(C) n == 1 時 return 1  
(D) 沒有 base case  

**6-6.** 下列函式呼叫 f(3) 會？
```python
def f(n):
    if n == 0:
        return 0
    return f(n + 1)
```
(A) 無窮迴圈但不會報錯  
(B) RecursionError（超過最大遞迴深度）  
(C) 回傳 0  
(D) 回傳 3  

**6-7.** Python 預設最大遞迴深度大約是？

(A) 1000  
(B) 沒有限制  
(C) 10  
(D) 100000  

**6-8.** n 個盤子的 Towers of Hanoi 最少需要幾次移動？

(A) 2ⁿ − 1  
(B) n²  
(C) n  
(D) n log n  

**6-9.** Towers of Hanoi 的遞迴解法步驟是？

(A) 先排序盤子  
(B) 每次只移最上面一個到 to  
(C) 先把 n−1 個移到 spare，再移最大的到 to，再把 n−1 個從 spare 移到 to  
(D) 先移最大的，再移其他  

**6-10.** 投影片的 fib(x) 有幾個 base case？

(A) 0 個  
(B) 2 個（x == 0 與 x == 1）  
(C) 3 個  
(D) 1 個  

**6-11.** 用 fib(0) = fib(1) = 1 的遞迴（不做 memo），fib(5) 總共呼叫 fib 幾次（含第一次）？

(A) 5  
(B) 8  
(C) 15  
(D) 31  

**6-12.** 用 dictionary 做 memoization 加速 fib 的原理是？

(A) 把算過的結果存起來，再次需要時直接查表，避免重複計算  
(B) 把遞迴深度降為 1  
(C) dictionary 會自動排序  
(D) 把遞迴改成平行執行  

**6-13.** 加了 memo 之後，計算 fib(n) 的時間複雜度約為？

(A) O(1)  
(B) O(n)  
(C) O(n²)  
(D) O(2ⁿ)  

**6-14.** 投影片 isPalindrome 先做什麼前處理？

(A) 先排序字串  
(B) 轉小寫並去掉非字母字元，再遞迴比較頭尾  
(C) 轉成整數  
(D) 先反轉字串  

**6-15.** isPal(s) 的遞迴步驟是？

(A) return s[0] == s[1] and isPal(s[2:])  
(B) return s[0] == s[-1] and isPal(s[1:-1])  
(C) return isPal(s[1:])  
(D) return s == s[::-1] and isPal(s)  

**6-16.** 數學歸納法與遞迴的關係，何者正確？

(A) 歸納法只能證明迴圈  
(B) 歸納法只適用於 fib  
(C) 兩者毫無關聯  
(D) 證明 base case 成立，並證明「k 成立 ⇒ k+1 成立」，即可說明遞迴程式正確  

**6-17.** 關於迭代與遞迴，何者正確？

(A) 迭代不能用在數學問題  
(B) 兩者可以互相改寫；遞迴有時更直觀，迭代沒有函式呼叫開銷  
(C) 遞迴一定比較有效率  
(D) 遞迴能解的問題迭代都不能解  

**6-18.** 下列關於 dictionary 的敘述何者「錯誤」？

(A) key 可以重複  
(B) 透過 key 查找 value  
(C) value 可以是任何型別  
(D) key 必須 immutable（hashable）  

**6-19.** 執行 d = {[1, 2]: 'a'} 會？

(A) TypeError: unhashable type: 'list'  
(B) 自動把 list 轉成 tuple  
(C) KeyError  
(D) 成功建立  

**6-20.** grades = {'Ana': 'B'}，執行 grades['John'] 會？

(A) 回傳空字串  
(B) KeyError  
(C) 自動新增 'John'  
(D) 回傳 None  

**6-21.** d = {'a': 1}，1 in d 與 'a' in d 分別為何？

(A) True、False  
(B) False、True  
(C) True、True  
(D) False、False  

**6-22.** 對已存在的 key 再賦值 d['Ana'] = 'A' 會？

(A) 覆蓋原本的 value  
(B) 不做任何事  
(C) 新增第二個 'Ana'  
(D) 報錯  

**6-23.** 刪除 dictionary 中 key 為 'Ana' 的項目的寫法是？

(A) grades['Ana'] = None  
(B) del(grades['Ana'])  
(C) grades.remove('Ana')  
(D) grades.pop()  

**6-24.** 下列何者「不能」當作 dict 的 value？

(A) list  
(B) 另一個 dict  
(C) 函式  
(D) 以上皆可當作 value  

**6-25.** grades.keys() 回傳的是？

(A) 所有 value  
(B) (key, value) 配對  
(C) 所有 key 的可迭代集合  
(D) 第一個 key  

**6-26.** 下列何者可以作為 dict 的 key？

(A) [3.14]  
(B) {3: 14}  
(C) set([3])  
(D) 3.14  

**6-27.** 在 dict 中查找一個 key 的平均時間複雜度？

(A) O(log n)  
(B) O(n²)  
(C) O(n)  
(D) O(1)  

**6-28.** 投影片 lyrics_to_frequencies(lyrics) 的功能是？

(A) 回傳最常出現的字  
(B) 回傳 dict：字 → 出現次數  
(C) 排序歌詞  
(D) 刪除重複的字  

**6-29.** 投影片 words_often(freqs, minTimes) 執行過程中會？

(A) 回傳 freqs 的副本  
(B) 不修改 freqs  
(C) 修改 freqs：反覆刪除目前最常見的字  
(D) 只讀取 freqs 的 keys  

**6-30.** 用遞迴計算 sum_list(L) = L[0] + sum_list(L[1:])，base case 最合理的是？

(A) 不需要 base case  
(B) L 為空 list 時回傳 0  
(C) L 長度為 2 時回傳 L[0]  
(D) L[0] == 0 時回傳 0  

**6-31.** 執行 d = {}; d[(1, 2)] = 'x'; d[[1, 2]] = 'y' 的結果？

(A) 兩個都失敗  
(B) 第一個賦值發生 TypeError  
(C) 兩個都成功  
(D) 第二個賦值發生 TypeError  

**6-32.** d = {'a': [1, 2]}; d['a'].append(3) 之後 d 為何？

(A) {'a': [1, 2, 3]}  
(B) TypeError，value 不能修改  
(C) {'a': [3]}  
(D) {'a': [1, 2]}  

**6-33.** 下列哪一個情況最適合用 dictionary 而不是 list？

(A) 需要用整數索引 0、1、2 存取  
(B) 依序存放一串會排序的數字  
(C) 用學生名字快速查詢成績  
(D) 存放固定順序的座標點  

**6-34.** 遞迴計算 fib 時重複計算很多次相同值，這個問題屬於？

(A) 無窮遞迴  
(B) 重疊子問題（overlapping subproblems），可用 memo 解決  
(C) dict 的 key 衝突  
(D) 語法錯誤  

**6-35.** 下列遞迴函式 count(n) 回傳什麼？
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

**6-36.** 下列程式印出什麼？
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

**6-37.** 遞迴中「每一層的 return 值」如何被使用？

(A) 直接印到螢幕  
(B) 存到全域變數  
(C) 被丟棄  
(D) 回傳給呼叫它的上一層，用來組合上一層的結果  

**6-38.** d = {'x': 1, 'y': 2}，len(d) 為何？

(A) 4  
(B) 2  
(C) 1  
(D) 3  

**6-39.** d.get('z') 在 'z' 不存在時回傳？

(A) 空字串  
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

**7-1.** Testing 與 debugging 的差別是？

(A) debugging 在寫程式之前做  
(B) 兩者完全相同  
(C) testing 只用在 GUI 程式  
(D) testing 比對輸入輸出是否符合 spec，找出有沒有錯；debugging 研究導致錯誤的原因並修正  

**7-2.** 下列何者屬於 defensive programming 的做法？

(A) 不寫註解以免過時  
(B) 寫清楚 spec、模組化程式、檢查輸入與輸出條件  
(C) 只在最後測試整個程式  
(D) 盡量把程式寫在同一個大函式裡  

**7-3.** Black box testing 的測資依據是？

(A) 編譯器的輸出  
(B) 程式碼的每一條路徑  
(C) specification（不看程式碼）  
(D) 隨機挑選程式碼行  

**7-4.** Black box testing 的優點之一是？

(A) 測資不受實作細節影響，換實作也能沿用  
(B) 不需要 spec  
(C) 只能由寫程式的人來做  
(D) 一定能測到每一條程式路徑  

**7-5.** Glass box testing 中 path-complete 的意思是？

(A) 測試所有可能的輸入  
(B) 測試涵蓋程式中每一條可能的執行路徑  
(C) 只測 base case  
(D) 只測迴圈執行 0 次  

**7-6.** 投影片 abs 例子用 x = 2 與 x = -2 測試，結論為何？
```python
def abs(x):
    if x < -1:
        return -x
    else:
        return x
```
(A) 不是 path-complete  
(B) 程式沒有 bug  
(C) 能找出所有 bug  
(D) 這是 path-complete 的測試，卻沒發現 abs(-1) 回傳 -1 的 bug  

**7-7.** 選擇黑箱測資時，除了一般值，投影片特別強調要測？

(A) 只測最常見的輸入  
(B) 只測隨機值  
(C) 只測一個值  
(D) 邊界（boundary）與極端情況，例如空 list、0、很大或很小的數  

**7-8.** 修改程式後重新跑所有舊測試，確認沒有引入新 bug，稱為？

(A) Integration testing  
(B) Regression testing  
(C) Black box testing  
(D) Unit testing  

**7-9.** 測試單一函式是否正確，稱為？

(A) Unit testing  
(B) Integration testing  
(C) System crash testing  
(D) Regression testing  

**7-10.** 把各模組合在一起測試整體程式，稱為？

(A) Unit testing  
(B) Integration testing  
(C) Glass box testing  
(D) Regression testing  

**7-11.** 程式回傳一個「看起來合理但其實錯誤」的值，這種 bug 稱為？

(A) Persistent bug  
(B) Overt bug  
(C) Syntax error  
(D) Covert bug  

**7-12.** 最難處理的 bug 組合是？

(A) Overt 且 intermittent  
(B) Covert 且 intermittent  
(C) Overt 且 persistent  
(D) 語法錯誤  

**7-13.** 投影片建議用 print 除錯的有效策略是？

(A) 用 bisection：在中間放 print，判斷錯誤在前半或後半，逐步縮小範圍  
(B) 在每一行都加 print  
(C) 只看最後的輸出  
(D) 直接重寫整個程式  

**7-14.** 遇到 bug 時，投影片建議的心態是？

(A) 先研究錯誤訊息與程式行為，找出原因並形成假設，再修改  
(B) 忽略 intermittent 的錯誤  
(C) 立刻隨便修改程式碼看看會不會好  
(D) 直接刪掉出錯的函式  

**7-15.** [1, 2, 3][4] 會引發？

(A) TypeError  
(B) ValueError  
(C) KeyError  
(D) IndexError  

**7-16.** int('a') 會引發？

(A) SyntaxError  
(B) TypeError  
(C) ValueError  
(D) NameError  

**7-17.** '3' + 4 會引發？

(A) ValueError  
(B) TypeError  
(C) SyntaxError  
(D) 回傳 '34'  

**7-18.** 使用從未定義的變數名稱會引發？

(A) IndexError  
(B) AttributeError  
(C) KeyError  
(D) NameError  

**7-19.** 存取物件不存在的屬性 obj.nothing 會引發？

(A) NameError  
(B) AttributeError  
(C) KeyError  
(D) TypeError  

**7-20.** 下列程式執行後印出什麼？（使用者輸入 a）
```python
try:
    a = int(input("num: "))
    print("ok")
except ValueError:
    print("bad")
```
(A) bad  
(B) ok  
(C) 程式當掉並顯示 ValueError  
(D) ok 然後 bad  

**7-21.** try / except / else / finally 中，else 何時執行？

(A) 發生例外時  
(B) 永遠不會執行  
(C) try 區塊沒有引發例外時  
(D) 一定執行  

**7-22.** finally 區塊何時執行？

(A) 只有 except 執行之後  
(B) 無論是否發生例外都會執行，即使 try 中有 return  
(C) 只有沒發生例外時  
(D) 只有發生例外時  

**7-23.** 下列函式回傳什麼？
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

**7-24.** 下列函式執行 tf() 時印出與回傳什麼？
```python
def tf():
    try:
        return 1
    finally:
        print("fin")
```
(A) 先回傳 1，之後永遠不會印 fin  
(B) 回傳 1，不印任何東西  
(C) 先印 fin，再回傳 1  
(D) 印 fin，回傳 None  

**7-25.** 有多個 except 時，下列敘述何者正確？

(A) 由上而下比對，第一個符合的 except 會被執行  
(B) 只能有一個 except  
(C) 由下而上比對  
(D) 所有符合的 except 都會執行  

**7-26.** 不帶任何例外名稱的 except: 會？

(A) 只捕捉 ValueError  
(B) 捕捉所有例外  
(C) 不捕捉任何例外  
(D) 是語法錯誤  

**7-27.** 主動引發例外的語法是？

(A) throw ValueError("something is wrong")  
(B) except ValueError("something is wrong")  
(C) error ValueError("something is wrong")  
(D) raise ValueError("something is wrong")  

**7-28.** 投影片 get_ratios(L1, L2) 遇到 ZeroDivisionError 時怎麼處理？

(A) 重新嘗試除法  
(B) 回傳空 list  
(C) 程式直接結束  
(D) 在結果中放 float('nan')，繼續處理其他元素  

**7-29.** assert 敘述的條件為 False 時會？

(A) 回傳 False  
(B) 印出警告然後繼續  
(C) 什麼也不做  
(D) 引發 AssertionError  

**7-30.** 依投影片，assertion 最適合用來？

(A) 檢查前置條件、後置條件或不變量，讓錯誤一發生就停下來  
(B) 處理使用者輸入錯誤並讓使用者重新輸入  
(C) 提升程式速度  
(D) 取代所有 if 判斷  

**7-31.** 投影片 avg(grades) 中的 assert len(grades) != 0, 'no grades data' 若 grades 為空，結果是？

(A) 回傳 0  
(B) AssertionError: no grades data  
(C) 回傳 None  
(D) ZeroDivisionError  

**7-32.** 函式內遇到違反 spec 的參數（呼叫者無法合理繼續）時，比較好的作法是？

(A) 直接 print 錯誤然後繼續  
(B) raise 一個例外，讓呼叫者知道並決定如何處理  
(C) 默默回傳 None  
(D) 修改呼叫者的變數  

**7-33.** SyntaxError 和其他例外的主要差別是？

(A) SyntaxError 在程式執行之前（解析階段）就會被發現  
(B) SyntaxError 不會讓程式停止  
(C) SyntaxError 只在執行到那一行才出現  
(D) SyntaxError 可以被同一段程式的 try 捕捉  

**7-34.** 下列程式印出什麼？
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

**7-35.** 下列程式印出什麼？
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

**7-36.** 沒有被任何 except 捕捉的例外會？

(A) 轉成警告訊息  
(B) 自動被忽略  
(C) 往呼叫者一層層傳遞，若都沒處理，程式終止並顯示 traceback  
(D) 讓函式回傳 None  

**7-37.** 下列哪一個「不是」投影片建議的除錯工具或方法？

(A) print 敘述  
(B) 用 bisection 縮小範圍  
(C) 隨機修改程式碼直到能跑  
(D) 讀錯誤訊息（traceback）  

**7-38.** 先寫測試再寫程式碼（或寫程式時就設計好測資），主要好處是？

(A) 讓程式跑得更快  
(B) 及早發現錯誤，也讓 spec 更清楚  
(C) 可以省略 spec  
(D) 不需要再除錯  

**7-39.** 要測試 sqrt(x) 的黑箱測資，下列哪組最好？

(A) 只測 4  
(B) 只測 4、9、16  
(C) 0、1、完全平方數、小於 1 的數、非常大的數  
(D) 只測負數  

**7-40.** 下列何者會在程式碼還沒執行任何一行前就被報告？

(A) list 索引超出範圍  
(B) 除以 0  
(C) 字典查不到 key  
(D) 少了右括號  

**7-41.** 下列程式印出什麼？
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

**8-1.** 依投影片，Python 中每個物件都具有？

(A) 只有方法  
(B) 只有值  
(C) 型別、內部資料表示，以及一組與物件互動的介面（methods）  
(D) 只有名字  

**8-2.** class 與 instance 的關係是？

(A) class 定義型別（藍圖）；instance 是用 class 建立的具體物件  
(B) instance 定義 class  
(C) 一個 class 只能建立一個 instance  
(D) 兩者是同一個概念  

**8-3.** __init__ 的作用是？

(A) 建立 instance 時自動呼叫，用來初始化 data attributes  
(B) 印出物件  
(C) 比較兩個物件  
(D) 刪除物件  

**8-4.** 方法定義中的 self 代表？

(A) 呼叫這個方法的那個 instance  
(B) 一定要叫 self 的關鍵字  
(C) class 本身  
(D) 全域變數  

**8-5.** c = Coordinate(3, 4); origin = Coordinate(0, 0)，下列哪一個與 c.distance(origin) 等價？

(A) distance(c, origin)  
(B) c.distance(c, origin)  
(C) Coordinate.distance(origin)  
(D) Coordinate.distance(c, origin)  

**8-6.** c = Coordinate(3, 4); origin = Coordinate(0, 0)，c.distance(origin) 的值？

(A) 5  
(B) 7  
(C) 5.0  
(D) 25  

**8-7.** 沒有定義 __str__ 時 print(c) 會印出？

(A) None  
(B) <3,4>  
(C) TypeError  
(D) 類似 <__main__.Coordinate object at 0x...> 的字串  

**8-8.** 關於 __str__ 何者正確？

(A) 應該在裡面 print 而不 return  
(B) 不能自訂  
(C) 必須回傳 str，否則 print 時會 TypeError  
(D) 可以回傳任何型別  

**8-9.** 要讓自訂類別支援 p1 + p2，需要定義？

(A) __sum__  
(B) __init__  
(C) __add__  
(D) __plus__  

**8-10.** 要讓自訂類別支援 len(obj)，需要定義？

(A) __size__  
(B) __length__  
(C) __len__  
(D) __count__  

**8-11.** 要讓自訂類別支援 a < b，需要定義？

(A) __cmp__  
(B) __gt__  
(C) __lt__  
(D) __less__  

**8-12.** 沒有定義 __eq__ 時，兩個屬性完全相同的不同物件 a == b 的結果是？

(A) True  
(B) False，預設比較的是是否為同一個物件  
(C) None  
(D) TypeError  

**8-13.** isinstance(c, Coordinate) 的用途是？

(A) 刪除 c 的屬性  
(B) 檢查 c 是否為 Coordinate（或其子類別）的 instance  
(C) 建立新的 Coordinate  
(D) 複製 c  

**8-14.** type(c) 的結果（c 是 Coordinate 物件）？

(A) Coordinate(3, 4)  
(B) <class '__main__.Coordinate'>  
(C) <class 'object'>  
(D) <class 'type'>  

**8-15.** data attribute 與 method 的差別是？

(A) method 不能有參數  
(B) data attribute 存資料（如 self.x）；method 是屬於 class 的函式（如 distance）  
(C) 兩者相同  
(D) data attribute 不能被修改  

**8-16.** 方法定義漏寫 self：def distance(other):，呼叫 c.distance(origin) 會？

(A) NameError  
(B) 正常執行  
(C) 回傳 None  
(D) TypeError：takes 1 positional argument but 2 were given  

**8-17.** 投影片 Fraction 的 __add__ 應回傳？

(A) 修改 self 後回傳 None  
(B) 一個新的 Fraction 物件  
(C) 一個 tuple  
(D) 一個 float  

**8-18.** 投影片 Fraction 定義 __float__ 後，float(f) 的意義是？

(A) 把 f 改成 float 型別的物件  
(B) TypeError  
(C) 回傳 num / denom 的浮點數值  
(D) 回傳分子  

**8-19.** 投影片 intSet 的 insert(e) 會？

(A) 回傳新的 intSet  
(B) 不論是否存在都加入  
(C) 只有當 e 不在 self.vals 中時才加入  
(D) 先排序再加入  

**8-20.** 投影片 intSet 的 remove(e) 在 e 不存在時會？

(A) 靜默略過  
(B) 刪除全部元素  
(C) 引發 ValueError（str(e) + ' not found'）  
(D) 回傳 False  

**8-21.** 資料抽象化（data abstraction / encapsulation）的主要好處是？

(A) 不需要測試  
(B) 程式一定比較快  
(C) 不需要寫 method  
(D) 介面與實作分離，使用者不需知道內部表示，可改實作而不影響使用者  

**8-22.** 下列關於 OOP 的優點，何者正確？

(A) 只能用在 GUI 程式  
(B) 把資料和操作資料的程序綁在一起，方便模組化、重用與維護  
(C) 讓所有屬性都無法被修改  
(D) 讓程式不需要函式  

**8-23.** p = Coordinate(1, 2); q = p; q.x = 10，之後 p.x 為何？

(A) 1  
(B) None  
(C) AttributeError  
(D) 10  

**8-24.** 在 class 中定義方法時，第一個參數通常命名為？

(A) obj  
(B) self  
(C) this  
(D) cls  

**8-25.** 下列敘述何者正確？

(A) 所有 instance 共用 self.x  
(B) 建立 instance 時不會呼叫 __init__  
(C) instance 不能有 data attribute  
(D) 同一個 class 可以建立多個 instance，各自有自己的 data attribute 值  

**8-26.** Python 中，外部程式碼直接修改 c.x = 100 會？

(A) TypeError  
(B) AttributeError  
(C) 只有在 class 內才能執行  
(D) 可以成功；Python 沒有真正的 private，但良好風格是透過 method 存取  

**8-27.** 屬性名稱以單一底線開頭（如 self._x），代表？

(A) SyntaxError  
(B) 該屬性無法被存取  
(C) 慣例上表示內部使用，外部不應直接存取（但 Python 不強制）  
(D) 該屬性是 class variable  

**8-28.** 下列程式印出什麼？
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

**8-29.** 下列程式會？
```python
class P:
    def __init__(self, v):
        self.v = v
    def __str__(self):
        return self.v
print(P(3))
```
(A) 印出 None  
(B) TypeError：__str__ returned non-string  
(C) 印出 P(3)  
(D) 印出 3  

**8-30.** 下列程式 print(a == b) 印出什麼？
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

**8-31.** 下列程式 len(s) 為何？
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

**8-32.** 定義 class 時寫 class Coordinate(object):，括號中的 object 代表？

(A) 建構子的參數  
(B) Coordinate 繼承自 Python 最基本的 object 類別  
(C) 一定要寫，否則 SyntaxError  
(D) Coordinate 是一個物件而不是類別  

**8-33.** 建立物件 c = Coordinate(3, 4) 時，3 與 4 會傳給？

(A) __str__  
(B) distance  
(C) class 本身的變數  
(D) __init__ 的 x 與 y 參數（self 自動提供）  

**8-34.** 投影片 intSet 的 __str__ 輸出格式例如 {1,2,3}，裡面先做了什麼？

(A) 先把元素轉成 float  
(B) 先刪除重複元素  
(C) 不做任何處理  
(D) 先把 self.vals 排序再組字串  

**8-35.** 下列何者是 special method（dunder method）？

(A) __init__  
(B) get_age  
(C) distance  
(D) insert  

**8-36.** 物件導向中「介面（interface）」指的是？

(A) 外部可以使用的方法與其行為說明  
(B) 檔案名稱  
(C) class 的內部資料結構  
(D) 物件在記憶體中的位址  

**8-37.** intSet 內部用 list 實作，之後改成用 dict 實作，使用者程式需要修改嗎？

(A) 不需要，只要介面（方法名稱與行為）不變  
(B) 只需要改 import  
(C) 需要全部改寫  
(D) 一定會出錯  

**8-38.** 下列程式印出什麼？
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

**9-1.** 使用 getter / setter 而不直接存取 a.age 的主要理由是？

(A) 保持資訊隱藏，內部表示改變時外部程式碼不必修改  
(B) 才能被繼承  
(C) Python 禁止直接存取屬性  
(D) 執行速度較快  

**9-2.** def set_name(self, newname="") 中的 newname="" 稱為？

(A) 必填參數  
(B) class variable  
(C) 預設參數（default argument），呼叫時可省略  
(D) 關鍵字參數錯誤  

**9-3.** 在 class 外執行 a.size = "tiny"（class 中沒有 size）會？

(A) 動態新增一個 instance attribute（合法但風格不好）  
(B) AttributeError  
(C) SyntaxError  
(D) 修改 class 定義  

**9-4.** class Cat(Animal): 中，Animal 是 Cat 的？

(A) 父類別（parent / superclass）  
(B) 方法  
(C) 子類別  
(D) instance  

**9-5.** 子類別可以對父類別做哪些事？

(A) 只能新增屬性  
(B) 只能使用父類別的方法，不能新增  
(C) 只能刪除父類別的方法  
(D) 新增屬性、新增方法、override 父類別的方法  

**9-6.** Cat 繼承 Animal，但 Cat 沒定義 __init__，那麼 Cat(5) 會？

(A) 建立一個沒有任何屬性的物件  
(B) 報錯，Cat 必須自己定義 __init__  
(C) 呼叫 object.__init__ 並忽略 5  
(D) 使用繼承來的 Animal.__init__  

**9-7.** 子類別自己定義了 __init__，父類別的 __init__ 會？

(A) 一定會先自動執行  
(B) 會在子類別 __init__ 結束後自動執行  
(C) 被刪除  
(D) 不會自動執行，需要自己呼叫 Animal.__init__(self, ...) 或 super().__init__(...)  

**9-8.** Person.__init__ 中寫 Animal.__init__(self, age) 的目的是？

(A) 讓 Person 不再繼承 Animal  
(B) 用父類別的初始化設定 age 與 name 等共通屬性  
(C) 建立一個新的 Animal 物件  
(D) 呼叫 Animal 的 __str__  

**9-9.** Animal.__init__(self, age) 與 super().__init__(age) 的差別？

(A) super() 不用傳 self 也不用寫死父類名稱；單一繼承時效果相同  
(B) 兩者完全不能互換  
(C) Animal.__init__ 不需要傳 self  
(D) super() 會建立新的父類別物件  

**9-10.** 呼叫 obj.method() 時，Python 找方法的順序？

(A) 只找父類別  
(B) 先找 instance 與自己的 class，找不到再往父類別一層層找  
(C) 隨機  
(D) 先找父類別，再找子類別  

**9-11.** Student 繼承 Person 並定義自己的 speak()，s.speak() 會執行？

(A) Person.speak  
(B) 兩者都執行  
(C) Student.speak（override）  
(D) 報錯  

**9-12.** Cat 定義了 speak()，但 Animal 沒有。a = Animal(3); a.speak() 會？

(A) 印出 meow  
(B) 呼叫 object.speak  
(C) 回傳 None  
(D) AttributeError  

**9-13.** s 是 Student（Student → Person → Animal），isinstance(s, Animal) 為何？

(A) True  
(B) TypeError  
(C) 取決於 s 的屬性  
(D) False  

**9-14.** Rabbit 中定義在 class 層級的 tag = 1 是？

(A) 區域變數  
(B) instance variable  
(C) 常數，不能修改  
(D) class variable，所有 instance 共用  

**9-15.** 下列程式中，建立 r2 之後 r1.rid 為何？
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

**9-16.** 承上題，建立 r1、r2 之後 Rabbit.tag 為何？

(A) 0  
(B) 1  
(C) 3  
(D) 2  

**9-17.** 執行後 A.tag、a1.tag、A().tag 分別為何？
```python
class A:
    tag = 1
a1 = A()
a1.tag = 99
```
(A) 1、99、1  
(B) 99、99、1  
(C) 1、1、1  
(D) 99、99、99  

**9-18.** 要真正改變所有 instance 共用的 class variable，應該寫？

(A) tag = 新值（在方法內）  
(B) Rabbit.tag = 新值  
(C) r1.tag = 新值  
(D) self.tag = 新值  

**9-19.** str(1).zfill(3) 的結果？

(A) '1'  
(B) 1  
(C) '001'  
(D) '100'  

**9-20.** 投影片 Rabbit 的 __add__：r4 = r1 + r2 的結果是？

(A) 一隻新的 Rabbit，年齡 0，父母為 r1 與 r2  
(B) r1 的年齡加上 r2 的年齡  
(C) TypeError  
(D) 修改 r1 的 parent  

**9-21.** 投影片 Rabbit 的 __eq__ 為什麼要檢查兩種父母順序？

(A) 為了避免無窮遞迴  
(B) 語法規定  
(C) 為了加快比較  
(D) parent1/parent2 順序不同但其實是同一對父母，也應視為相等  

**9-22.** 投影片 Rabbit 的 __eq__ 比較父母時用的是？

(A) 父母的 name  
(B) 父母的 rid  
(C) 父母的 age  
(D) 父母物件的記憶體位址  

**9-23.** r1、r2 是第一代兔子（沒有父母，parent 為 None），r1 == r2 會？

(A) AttributeError，因為 None 沒有 rid  
(B) TypeError  
(C) True  
(D) False  

**9-24.** 投影片 Animal 的 __init__ 設定 self.name = None，代表？

(A) name 屬性不存在  
(B) 不能被修改  
(C) 剛建立時沒有名字，之後可用 set_name 設定  
(D) 名字固定為 'None'  

**9-25.** Student 的 speak() 用 random.random() 決定說什麼，這展示了？

(A) 子類別不能有新的 import  
(B) 父類別必須有 random  
(C) 子類別可以用完全不同的實作 override 父類別的方法  
(D) random 只能在子類別使用  

**9-26.** Person 新增了 self.friends = [] 與 add_friend 方法，這展示了？

(A) 子類別只能 override  
(B) 子類別可以新增父類別沒有的屬性和方法  
(C) 父類別也會有 friends  
(D) friends 是 class variable  

**9-27.** 若 friends = [] 寫在 class 層級（class variable）而不是 __init__ 內，會發生？

(A) friends 永遠是空的  
(B) 所有 Person 共用同一個 friends list，一人加朋友大家都看得到  
(C) 每個 Person 有自己的 list  
(D) SyntaxError  

**9-28.** 下列程式印出什麼？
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

**9-29.** 下列程式印出什麼？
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

**9-30.** 下列程式印出什麼？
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

**9-31.** 下列程式印出什麼？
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

**9-32.** 下列程式印出什麼？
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

**9-33.** 繼承（inheritance）的主要好處是？

(A) 重用父類別的程式碼，只撰寫子類別不同的部分  
(B) 避免使用 class  
(C) 讓程式執行更快  
(D) 讓所有屬性變 private  

**9-34.** 「Student is a Person」這種關係最適合用？

(A) 全域變數  
(B) dictionary  
(C) 把 Person 存成 Student 的一個字串屬性  
(D) 繼承  

**9-35.** 投影片 Person 的 age_diff(self, other) 中 other 是？

(A) 一個字串  
(B) 另一個 Person 物件  
(C) Person class 本身  
(D) 一個整數  

**9-36.** 投影片 Animal 有 get_age 但 Rabbit 也有自己的 get_rid，下列敘述何者正確？

(A) Rabbit 可同時使用繼承來的 get_age 與自己的 get_rid  
(B) get_rid 會覆蓋 get_age  
(C) Rabbit 不能使用 get_age  
(D) Rabbit 只能使用 get_rid  

**9-37.** 每建立一隻 Rabbit 都會得到唯一的 rid，這是靠？

(A) 共用的 class variable tag 每次 +1  
(B) 記憶體位址  
(C) random 產生  
(D) 使用者輸入  

**9-38.** 下列哪個是 getter 的例子？

(A) def __init__(self, age): self.age = age  
(B) def __str__(self): return str(self.age)  
(C) def set_age(self, newage): self.age = newage  
(D) def get_age(self): return self.age  

**9-39.** 下列程式印出什麼？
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

**10-1.** 投影片比較 timing、counting operations、order of growth，哪一種最適合抽象地比較演算法？

(A) Counting operations  
(B) 三者一樣好  
(C) Order of growth  
(D) Timing  

**10-2.** 用 timing（量執行時間）評估效率的缺點是？

(A) 沒有缺點  
(B) 無法量測  
(C) 只能用在遞迴  
(D) 結果會隨機器、實作與輸入而變，無法單純比較演算法  

**10-3.** Counting operations 的優點與缺點？

(A) 只適用於 sort  
(B) 不受機器影響，但仍受實作影響，且沒有明確定義哪些算一個 operation  
(C) 受機器影響，但不受實作影響  
(D) 完全沒有缺點  

**10-4.** 分析 order of growth 時，主要關注？

(A) 程式碼行數  
(B) 記憶體位址  
(C) 輸入規模 n 變大時，最差情況下執行時間如何成長  
(D) 最佳情況的精確秒數  

**10-5.** Big O 表示法描述的是？

(A) 最佳情況下界  
(B) 記憶體大小  
(C) 成長率的上界（通常用於最差情況）  
(D) 精確的執行秒數  

**10-6.** n² + 2n + 2 的 Big O 是？

(A) O(1)  
(B) O(2n)  
(C) O(n²)  
(D) O(n² + n)  

**10-7.** n² + 100000n + 3¹⁰⁰⁰ 的 Big O 是？

(A) O(3¹⁰⁰⁰)  
(B) O(n)  
(C) O(n²)  
(D) O(100000n)  

**10-8.** log(n) + n + 4 的 Big O 是？

(A) O(n)  
(B) O(n log n)  
(C) O(log n)  
(D) O(4)  

**10-9.** 0.0001·n·log(n) + 300n 的 Big O 是？

(A) O(log n)  
(B) O(n)  
(C) O(300n)  
(D) O(n log n)  

**10-10.** 2n³⁰ + 3ⁿ 的 Big O 是？

(A) O(n)  
(B) O(2n³⁰)  
(C) O(3ⁿ)  
(D) O(n³⁰)  

**10-11.** 由小到大正確的成長順序是？

(A) O(log n) < O(1) < O(n) < O(n²) < O(n log n) < O(2ⁿ)  
(B) O(1) < O(log n) < O(n log n) < O(n) < O(n²) < O(2ⁿ)  
(C) O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(2ⁿ)  
(D) O(1) < O(n) < O(log n) < O(n log n) < O(2ⁿ) < O(n²)  

**10-12.** 兩段程式依序執行，複雜度分別為 O(n) 與 O(n²)，整體是？（Law of Addition）

(A) O(n³)  
(B) O(2n)  
(C) O(n²)  
(D) O(n)  

**10-13.** 外層迴圈 n 次、內層每次 n 次，整體是？（Law of Multiplication）

(A) O(log n)  
(B) O(2n)  
(C) O(n²)  
(D) O(n)  

**10-14.** 下列程式的複雜度？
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

**10-15.** 下列程式的複雜度？
```python
for i in range(n):
    for j in range(10):
        print(i, j)
```
(A) O(n)  
(B) O(n²)  
(C) O(10)  
(D) O(log n)  

**10-16.** 下列程式的複雜度？
```python
i = n
while i > 0:
    i = i // 2
```
(A) O(n²)  
(B) O(log n)  
(C) O(n)  
(D) O(1)  

**10-17.** 下列程式的複雜度？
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

**10-18.** 投影片 linear_search（未排序 list，走完整個 list）的複雜度？

(A) O(n²)  
(B) O(log n)  
(C) O(n)  
(D) O(1)  

**10-19.** 在「已排序」list 上做線性搜尋，遇到比目標大的元素就提早回傳 False，最差情況是？

(A) O(n)  
(B) O(log n)  
(C) O(n²)  
(D) O(1)  

**10-20.** 投影片 addDigits(s)（對字串 s 每個字元轉 int 相加）的複雜度？

(A) O(len(s))  
(B) O(len(s)²)  
(C) O(1)  
(D) O(log len(s))  

**10-21.** 投影片 fact_iter(n) 的複雜度？

(A) O(log n)  
(B) O(n)  
(C) O(1)  
(D) O(n²)  

**10-22.** 投影片 isSubset(L1, L2) 的複雜度？

(A) O(len(L1) × len(L2))  
(B) O(1)  
(C) O(log n)  
(D) O(len(L1) + len(L2))  

**10-23.** 投影片 intersect(L1, L2) 的複雜度？

(A) O(n³)  
(B) O(n)  
(C) O(n²)  
(D) O(n log n)  

**10-24.** 下列程式的複雜度（L 長度為 n）？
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

**10-25.** 兩個演算法都是 O(n)，下列何者正確？

(A) 無法比較  
(B) 成長趨勢相同，但常數因子不同，實際執行速度可能差很多  
(C) 其中一個一定是 O(n²)  
(D) 執行時間一定相同  

**10-26.** 某函式最佳情況 O(1)、最差情況 O(n)，通常說它是？

(A) O(n/2)  
(B) O(1)  
(C) O(n)  
(D) O(log n)  

**10-27.** 下列程式的複雜度？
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

**10-28.** 下列程式的複雜度？
```python
def g(L):
    return L[0] + L[-1]
```
(A) O(log n)  
(B) O(n²)  
(C) O(1)  
(D) O(n)  

**10-29.** 下列程式的複雜度？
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

**10-30.** 若輸入變為兩倍，O(n²) 演算法的執行時間大約變成？

(A) 8 倍  
(B) 4 倍  
(C) 2 倍  
(D) 不變  

**10-31.** 若輸入變為兩倍，O(n) 演算法的執行時間大約變成？

(A) 4 倍  
(B) 不變  
(C) 1.5 倍  
(D) 2 倍  

**10-32.** 若輸入變為兩倍，O(log n) 演算法的執行時間大約？

(A) 變成 4 倍  
(B) 只多一個常數量的工作（例如多一次迭代）  
(C) 減半  
(D) 變成 2 倍  

**10-33.** 下列敘述何者錯誤？

(A) 依序的程式段取複雜度較大者  
(B) O(log n) 比 O(n) 成長慢  
(C) Big O 會忽略常數係數  
(D) 巢狀迴圈一定是 O(n²)  

**10-34.** 下列程式的複雜度？
```python
def h(n):
    for i in range(1000000):
        print(i)
```
(A) O(1)  
(B) O(log n)  
(C) O(n)  
(D) O(1000000n)  

**10-35.** 投影片 linear_search 即使找到目標也繼續走完迴圈，若改成找到就 return，最差情況複雜度？

(A) 變成 O(1)  
(B) 仍是 O(n)  
(C) 變成 O(log n)  
(D) 變成 O(n²)  

**10-36.** 計算複雜度時「n」通常代表？

(A) 輸入的大小（例如 list 長度、數字的位數或數值）  
(B) CPU 時脈  
(C) 迴圈的層數  
(D) 程式碼的行數  

**10-37.** 下列哪一種寫法最可能讓演算法從 O(n²) 降為 O(n)？

(A) 把在迴圈中重複的 list 搜尋（e in L）改用 dict 或 set 查詢  
(B) 把變數名稱改短  
(C) 把 for 改成 while  
(D) 多加幾個 print  

**10-38.** 下列程式的複雜度（s 是長度 n 的字串）？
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

**11-1.** 下列哪一種操作是 O(1)？

(A) 排序一個 list  
(B) 用索引存取 list 元素 L[i]  
(C) 產生一個 list 的所有子集  
(D) 在 list 中線性搜尋 e in L  

**11-2.** fact_iter(n) 與遞迴版 fact_recur(n) 的複雜度？

(A) 兩者都是 O(n)  
(B) 兩者都是 O(log n)  
(C) 迭代 O(1)，遞迴 O(n)  
(D) 迭代 O(n)，遞迴 O(2ⁿ)  

**11-3.** bisection search（傳索引、不切片）的複雜度？

(A) O(n)  
(B) O(1)  
(C) O(log n)  
(D) O(n log n)  

**11-4.** bisect_search1 每次遞迴用 L[:half] 切片傳下去，依投影片分析其複雜度為？

(A) O(log n)，因為只遞迴 log n 次  
(B) O(2ⁿ)  
(C) O(1)  
(D) O(n)：呼叫 log n 次，但切片複製長度每次減半，總和約 2n  

**11-5.** bisect_search2 改用 low、high 索引而不切片，改善了什麼？

(A) 遞迴深度變成 1  
(B) 不需要 list 已排序  
(C) 變成 O(1)  
(D) 不再複製 list，每層只做常數工作，總共 O(log n)  

**11-6.** 分析遞迴函式的複雜度時，正確做法是？

(A) 同時考慮遞迴呼叫次數與每次呼叫內部的工作量  
(B) 遞迴一律是 O(n)  
(C) 只看遞迴深度  
(D) 只看 base case  

**11-7.** 下列敘述何者錯誤？

(A) 切片複製的成本也要算進複雜度  
(B) 只要每次把輸入減半，整體一定是 O(log n)  
(C) merge sort 每次減半但整體是 O(n log n)  
(D) bisection search（傳索引）是 O(log n)  

**11-8.** bisection search 的前提是？

(A) list 長度為偶數  
(B) list 已排序  
(C) list 元素不重複  
(D) list 長度是 2 的次方  

**11-9.** 投影片 intToStr(i)（每次 i = i // 10）的複雜度，相對於 i 的值？

(A) O(i)  
(B) O(i²)  
(C) O(log i)  
(D) O(1)  

**11-10.** 下列程式的複雜度（以 n 的數值為輸入大小）？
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

**11-11.** 沒有 memo 的遞迴 fib(n) 的複雜度約為？

(A) O(2ⁿ)（指數）  
(B) O(n)  
(C) O(n²)  
(D) O(log n)  

**11-12.** 投影片 genSubsets(L) 產生 power set，複雜度？

(A) O(log n)  
(B) O(n)  
(C) O(2ⁿ)，因為要產生 2ⁿ 個子集  
(D) O(n²)  

**11-13.** genSubsets([1, 2, 3]) 回傳幾個子集？

(A) 6  
(B) 7  
(C) 8  
(D) 3  

**11-14.** genSubsets 的遞迴想法是？

(A) 先排序再切半  
(B) 先求不含最後一個元素的所有子集，再把最後一個元素加到每個子集上，兩者合併  
(C) 每次刪掉第一個元素  
(D) 用兩層迴圈列出所有配對  

**11-15.** Towers of Hanoi 的複雜度？

(A) O(n)  
(B) O(2ⁿ)  
(C) O(log n)  
(D) O(n²)  

**11-16.** 下列何者屬於指數複雜度？

(A) merge sort  
(B) bisection search、intToStr  
(C) linear search、fact_iter  
(D) Towers of Hanoi、power set、沒 memo 的 fib  

**11-17.** 下列何者屬於 O(log n)？

(A) bisection search（傳索引）  
(B) selection sort  
(C) linear search  
(D) merge sort  

**11-18.** 下列何者屬於 O(n log n)？

(A) linear search  
(B) bisection search  
(C) bubble sort  
(D) merge sort  

**11-19.** 下列程式的複雜度？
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

**11-20.** 下列程式的複雜度？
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

**11-21.** 下列程式的複雜度？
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

**11-22.** 下列程式的複雜度？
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

**11-23.** fib 加上 memoization 後的複雜度約為？

(A) O(2ⁿ)  
(B) O(1)  
(C) O(n²)  
(D) O(n)  

**11-24.** 下列敘述何者正確？

(A) 遞迴與迭代實作同一演算法時，複雜度可能相同  
(B) 遞迴一定是指數  
(C) 遞迴一定比迭代慢一個階  
(D) 迭代一定是 O(n)  

**11-25.** 對「長度為 n 的 list」做 k 次 linear search 的總成本？

(A) O(k·n)  
(B) O(n log n)  
(C) O(log n)  
(D) O(k + n)  

**11-26.** 下列程式的複雜度？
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

**11-27.** 下列程式的複雜度？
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

**11-28.** 為什麼 bisection 的遞迴深度是 log n？

(A) 因為有 log n 個 base case  
(B) 因為每次呼叫 log n 次  
(C) 因為 list 有 log n 個元素  
(D) 每次遞迴範圍減半，減半 log₂ n 次就剩 1 個元素  

**11-29.** 某演算法在 n = 1000 時花 1 秒，n = 2000 時花約 2 秒，最可能是？

(A) O(n)  
(B) O(n²)  
(C) O(2ⁿ)  
(D) O(1)  

**11-30.** 某演算法在 n = 1000 時花 1 秒，n = 2000 時花約 4 秒，最可能是？

(A) O(n log n)  
(B) O(log n)  
(C) O(n)  
(D) O(n²)  

**11-31.** 下列哪一項會讓 bisect_search1 的成本高於 O(log n)？

(A) 計算 half = len(L) // 2  
(B) 比較 L[half] 與 e  
(C) 回傳 True  
(D) 每次遞迴的切片 L[:half] 會複製元素  

**11-32.** intToStr 的迴圈對 i = 12345 執行幾次？

(A) 5  
(B) 12345  
(C) 14  
(D) 1  

**11-33.** 下列程式的複雜度？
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

**11-34.** 指數複雜度問題通常的意義是？

(A) 總是可以快速解完  
(B) 輸入稍微變大時，執行時間急遽增加，只能處理小的 n 或需要近似解  
(C) 跟 O(n) 差不多  
(D) 只出現在排序  

**11-35.** 下列程式的複雜度？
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

**11-36.** genSubsets 中「smaller + new」的長度是 smaller 的幾倍？

(A) 多 1 個  
(B) n 倍  
(C) 相同  
(D) 2 倍  

**11-37.** 下列哪一種情況下，O(n²) 演算法可能比 O(n log n) 演算法跑得快？

(A) n 很小、而 O(n log n) 演算法的常數因子很大時  
(B) n 非常大時  
(C) 只有在 list 已排序時  
(D) 永遠不可能  

**11-38.** 下列程式的複雜度（L 長度 n）？
```python
def f(L):
    L2 = L[:]
    L2.sort()
    return L2[0]
```
(A) O(1)，因為只回傳 L2[0]  
(B) 取決於 sort 的複雜度，Python 的 sort 是 O(n log n)  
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

**12-1.** Bisection search 的前提條件是？

(A) 沒有前提  
(B) list 元素必須是整數  
(C) list 長度必須是 2 的次方  
(D) list 必須已排序  

**12-2.** 在未排序的 list 上執行 bisection search 會？

(A) 只是變慢，答案仍正確  
(B) 自動先排序  
(C) 一定 IndexError  
(D) 可能回傳錯誤答案  

**12-3.** 只搜尋一次時，「先排序再 bisection」為何不會比直接 linear search 快？

(A) 排序至少要 O(n)（每個元素至少看一次），已不比 O(n) 線性搜尋好  
(B) 二分搜尋是 O(n²)  
(C) 排序是 O(1)  
(D) 會比較快  

**12-4.** 何時「先排序再搜尋」划算？

(A) 對同一個 list 要搜尋很多次，排序成本可被攤提（amortize）  
(B) 永遠划算  
(C) 只搜尋一次  
(D) list 很小時  

**12-5.** Monkey sort / bogo sort 的做法與最差情況？

(A) 切半遞迴；O(n log n)  
(B) 隨機打亂直到排好；最差情況無上界（unbounded）  
(C) 相鄰比較交換；O(n²)  
(D) 每次選最小；O(n²)  

**12-6.** Bubble sort 的做法是？

(A) 每次選出最小值放到前面  
(B) 反覆比較相鄰兩個元素，順序錯就交換，直到某一輪沒有交換  
(C) 隨機打亂  
(D) 把 list 切半遞迴再合併  

**12-7.** Bubble sort 的最差複雜度？

(A) O(n²)  
(B) O(n)  
(C) O(n log n)  
(D) O(log n)  

**12-8.** Bubble sort 對「已排序」的 list，最佳情況是？

(A) O(n²)  
(B) O(1)  
(C) O(log n)  
(D) O(n)，第一輪沒有交換就結束  

**12-9.** 對 [5, 3, 1, 4] 做 bubble sort 的「第一輪」後，結果為？

(A) [3, 1, 4, 5]  
(B) [1, 3, 4, 5]  
(C) [3, 5, 1, 4]  
(D) [1, 5, 3, 4]  

**12-10.** Bubble sort 每完成一輪，必定成立的是？

(A) 尚未排序部分中的最大值被移到該部分的最後  
(B) 中位數就定位  
(C) 最小值移到最前面  
(D) 全部排好  

**12-11.** Selection sort 的做法是？

(A) 每一輪找出剩下元素中最小的，放到未排序部分的最前面  
(B) 相鄰元素比較交換  
(C) 切半遞迴後合併  
(D) 隨機打亂  

**12-12.** Selection sort 的複雜度？

(A) 已排序時 O(n)  
(B) 不論輸入，都是 O(n²)  
(C) O(n log n)  
(D) O(log n)  

**12-13.** Selection sort 的 loop invariant 是？

(A) 沒有不變量  
(B) 前綴（prefix）已排序，且其中每個元素都不大於後綴中的任何元素  
(C) 後綴已排序  
(D) 中間已排序  

**12-14.** 投影片 selection_sort 對 [5, 3, 1, 4] 執行第一輪（suffixSt = 0）後，L[0] 為何？

(A) 5  
(B) 1  
(C) 3  
(D) 4  

**12-15.** Merge sort 的基本策略是？

(A) 相鄰比較交換  
(B) 每次選最小  
(C) Divide and conquer：切成兩半分別遞迴排序，再把兩個已排序的 list 合併  
(D) 隨機打亂  

**12-16.** Merge sort 的複雜度？

(A) O(n)  
(B) O(n log n)  
(C) O(n²)  
(D) O(log n)  

**12-17.** Merge sort 為什麼是 O(n log n)？

(A) 每次只處理一個元素  
(B) 因為用了 bisection search  
(C) 有 n 層，每層 O(log n)  
(D) 共有 log n 層切分，每一層 merge 的總工作量是 O(n)  

**12-18.** 合併兩個長度各為 n/2 的已排序 list，複雜度？

(A) O(log n)  
(B) O(n²)  
(C) O(1)  
(D) O(n)  

**12-19.** 投影片 merge_sort 的 base case 是？

(A) 沒有 base case  
(B) len(L) == 3  
(C) len(L) < 2 時直接回傳 L 的複本  
(D) L 已排序時  

**12-20.** merge([1, 4, 6], [2, 3, 8]) 的結果？

(A) [1, 2, 3, 4, 6, 8]  
(B) [1, 4, 6, 2, 3, 8]  
(C) [2, 3, 8, 1, 4, 6]  
(D) [1, 2, 4, 3, 6, 8]  

**12-21.** merge 時一邊先用完了，剩下的元素怎麼處理？

(A) 重新排序後接上  
(B) 直接依序全部接到結果後面，不需再比較  
(C) 丟掉  
(D) 再遞迴呼叫 merge_sort  

**12-22.** 下列哪一種排序在任何輸入下都是 O(n log n)？

(A) Monkey sort  
(B) Merge sort  
(C) Bubble sort  
(D) Selection sort  

**12-23.** 投影片的 bubble_sort 與 selection_sort 會？

(A) 回傳新的 list，不修改原 list  
(B) 原地修改傳入的 list（mutate）  
(C) 把 list 轉成 tuple  
(D) 回傳 None 且不修改  

**12-24.** 投影片的 merge_sort 會？

(A) 回傳 None  
(B) 只能排數字  
(C) 原地修改傳入的 list  
(D) 回傳新的已排序 list，需要額外空間  

**12-25.** 對長度 n 的 list 做 merge sort，遞迴切分的深度約為？

(A) log₂ n  
(B) n²  
(C) 1  
(D) n  

**12-26.** 下列複雜度比較何者正確（n 很大時）？

(A) selection sort 最快  
(B) merge sort 比 bubble sort 和 selection sort 快  
(C) 三者都一樣  
(D) bubble sort 一定最快  

**12-27.** 搜尋演算法比較：linear search 與 bisection search 的複雜度分別是？

(A) O(n)、O(log n)  
(B) O(log n)、O(n)  
(C) O(n²)、O(n)  
(D) O(1)、O(log n)  

**12-28.** 下列程式（投影片 bubble_sort）中，swap 變數的作用是？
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
(A) 記錄最大值的位置  
(B) 記錄交換的次數  
(C) 記錄這一輪是否「沒有」發生交換；沒交換時 swap 保持 True，迴圈結束  
(D) 沒有作用  

**12-29.** 對 [4, 3, 2, 1] 做 bubble sort（每輪從頭比到尾），最少需要幾輪「有交換」的掃描？

(A) 1  
(B) 3  
(C) 2  
(D) 4  

**12-30.** 對已排序的 list，selection sort 的比較次數？

(A) 仍然約 n²/2，與未排序相同  
(B) log n  
(C) 0  
(D) n  

**12-31.** 對已排序的 list，merge sort 的複雜度？

(A) O(n²)  
(B) O(n)  
(C) O(1)  
(D) 仍是 O(n log n)  

**12-32.** 下列敘述何者錯誤？

(A) bubble sort 一輪無交換就可結束  
(B) merge sort 需要額外空間  
(C) selection sort 遇到已排序的 list 會提早結束  
(D) bisection search 需要已排序的 list  

**12-33.** 若要在一個很大的 list 中搜尋 1000 次，比較好的策略是？

(A) 每次都用 linear search  
(B) 用 monkey sort 排序後搜尋  
(C) 每次搜尋前都重新排序  
(D) 先用 merge sort 排序一次，之後每次用 bisection search  

**12-34.** merge sort 的「merge」步驟中，比較 left[i] 與 right[j] 後？

(A) 把較小者加入結果，並把該邊的索引往後移一格  
(B) 交換兩者  
(C) 兩者都加入結果  
(D) 刪除較大者  

**12-35.** 投影片的排序演算法中，哪一個是遞迴的？

(A) merge sort  
(B) bubble sort  
(C) 以上都不是  
(D) selection sort  

**12-36.** 若 n = 1,000,000，n log₂ n 約為 n² 的多少？

(A) 約 2/100,000（n log n 約 2×10⁷，n² 為 10¹²）  
(B) 一樣大  
(C) 十倍  
(D) 一半  

**12-37.** 下列哪一項描述 linear search 在已排序 list 上的改良？

(A) 變成 O(1)  
(B) 遇到比目標大的元素就提早停止，平均變快但最差仍 O(n)  
(C) 不能用在已排序 list  
(D) 變成 O(log n)  

**12-38.** 下列哪一個排序演算法屬於 divide and conquer？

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
