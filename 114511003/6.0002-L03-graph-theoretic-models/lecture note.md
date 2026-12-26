# Lecture 3：Graph-theoretic models

- 課程：MIT 6.0002，Fall 2016
- 講師：Eric Grimson
- [課程影片頁面](https://ocw.mit.edu/courses/6-0002-introduction-to-computational-thinking-and-data-science-fall-2016/resources/lecture-3-graph-theoretic-models/)
- [原始投影片](<C:/Users/YiYu8/Downloads/L_3-Graph theoretic Models.pdf>)，未複製到 repository。
- 頁碼依原始 PDF。本文依投影片整理，並非影片逐字稿；「補充」表示額外的解釋、複雜度分析或練習。

核心觀念：用節點描述實體、用邊描述關係，再透過搜尋回答「能否到達」與「怎樣走最好」。選演算法之前，先定義「最好」是邊數最少，還是權重總和最小。

## 1. 從現實問題建立圖模型

對應第 3–11 頁。

圖寫成 $G=(V,E)$，其中 $V$ 是節點集合，$E$ 是邊集合。

| 名詞 | 意義 | 道路模型的例子 |
|---|---|---|
| Node / vertex，節點 | 被研究的實體，可以帶有屬性 | 路口或道路端點 |
| Edge / arc，邊 | 兩個實體間的關係 | 連接兩個路口的路段 |
| Directed graph / digraph，有向圖 | 邊有起點與終點，方向影響可達性 | 單行道 |
| Undirected graph，無向圖 | 邊可以往兩個方向通行 | 雙向連線 |
| Weight，權重 | 邊的成本或數值 | 距離、時間或費用 |

有向邊 $(u,v)$ 表示可以從 $u$ 到 $v$，不代表可以從 $v$ 回到 $u$。圖中也可以有沒有連到其他節點的孤立節點。

同一個道路網可以有不同權重。如果要找最快路線，權重應代表通行時間；如果要找最短距離，權重應代表距離。平均速度本身不宜直接相加當作總旅行成本。

圖也能表示電腦網路、分子結構、祖先關係與社交關係。建模時先回答：

1. 什麼是一個節點？
2. 什麼關係構成一條邊？是否有方向？
3. 邊是否需要權重？要最佳化的量是什麼？

## 2. 抽象化與七橋問題

對應第 7、12–13 頁。

Königsberg 七橋問題問：能否走一趟路，讓每座橋恰好通過一次？Euler 把陸地區塊抽象成節點，把橋抽象成無向邊。陸地面積、橋長與實際地圖形狀不影響這個問題，因此可以省略。

答案是不能。這個例子說明，好的模型要保留會影響答案的關係。

補充：無向圖存在走過每條邊恰好一次的 Euler trail，需所有非孤立節點位於同一連通部分，且奇數度數的節點數為 0 或 2。七橋模型有 4 個奇數度數節點，因此不符合條件。兩塊陸地間可以有多座橋，模型必須保留平行邊。

### Tree 與一般 graph

投影片以搜尋樹作為圖的特殊情況。更精確地說，無向樹是連通且沒有環的圖，任意兩個節點之間恰有一條簡單路徑。有根樹可以再把邊定向為父節點指向子節點。

注意：定向之後，未必每一對節點間都有符合方向的路徑。例如兩個兄弟節點之間通常不能沿父到子的方向互相到達。一般圖則可能有環、多條路徑或不連通的部分。

## 3. 如何儲存圖

對應第 14–19 頁。

### Adjacency matrix，鄰接矩陣

對無權重圖，$A[i,j]=1$ 表示有從 $i$ 到 $j$ 的邊，否則為 0。

- 列代表來源，欄代表目的地。
- 無向圖的矩陣對稱；有向圖不一定對稱。
- 補充：有向圖也可能剛好對稱，例如每條邊都有反向邊。

### Adjacency list，鄰接串列

每個節點記錄自己能直接到達的節點。講義用 dictionary 搭配 list：

```python
edges = {
    "A": ["B", "C"],
    "B": ["C"],
    "C": [],
}
```

`C: []` 表示 C 沒有向外的邊，不代表沒有人可以到 C。

補充：令 $n=|V|$、$m=|E|$，常見成本如下。

| 操作 | 鄰接矩陣 | 鄰接串列，以 list 儲存鄰居 |
|---|---|---|
| 儲存空間 | $O(n^2)$ | $O(n+m)$ |
| 查詢是否有 $u\to v$ | $O(1)$ | $O(\deg^+(u))$ |
| 列舉 $u$ 的所有向外鄰居 | $O(n)$ | $O(\deg^+(u))$ |

$\deg^+(u)$ 是 u 的出度。稀疏圖通常適合鄰接串列。若用矩陣儲存權重，必須區分「沒有邊」與「權重為 0 的邊」。

## 4. 物件導向實作

對應第 15–20 頁。以下保留投影片的類別與方法名稱，修正排版、引號與縮排，方便直接執行。

```python
class Node(object):
    def __init__(self, name):
        self.name = name

    def getName(self):
        return self.name

    def __str__(self):
        return self.name


class Edge(object):
    def __init__(self, src, dest):
        self.src = src
        self.dest = dest

    def getSource(self):
        return self.src

    def getDestination(self):
        return self.dest

    def __str__(self):
        return self.src.getName() + '->' + self.dest.getName()


class Digraph(object):
    def __init__(self):
        self.edges = {}

    def addNode(self, node):
        if node in self.edges:
            raise ValueError('Duplicate node')
        self.edges[node] = []

    def addEdge(self, edge):
        src = edge.getSource()
        dest = edge.getDestination()
        if not (src in self.edges and dest in self.edges):
            raise ValueError('Node not in graph')
        self.edges[src].append(dest)

    def childrenOf(self, node):
        return self.edges[node]

    def hasNode(self, node):
        return node in self.edges

    def getNode(self, name):
        for node in self.edges:
            if node.getName() == name:
                return node
        raise NameError(name)

    def __str__(self):
        return '\n'.join(
            src.getName() + '->' + dest.getName()
            for src in self.edges
            for dest in self.edges[src]
        )


class Graph(Digraph):
    def addEdge(self, edge):
        Digraph.addEdge(self, edge)
        reverse = Edge(edge.getDestination(), edge.getSource())
        Digraph.addEdge(self, reverse)
```

`Digraph.edges` 的 key 是 Node 物件，value 是鄰居 Node 物件的 list。`Edge` 用來傳入連線資訊，但 `addEdge` 最後只儲存目的節點，所以此版本沒有保留權重。

`Graph.addEdge` 同時新增 $u\to v$ 與 $v\to u$，以兩條有向邊表示一條無向邊。繼承讓它重用新增節點、查詢鄰居等功能。這是講義用來說明 substitution rule 的設計；若呼叫端額外假設只有單向邊，就不能期待替換後仍有相同語意。

補充：這個 Node 沒有定義 `__eq__`，所以同名的兩個 Node 仍是不同物件。應先建立節點，再用 `getNode(name)` 取得圖內的物件。重複新增「同一個物件」會出錯，新增「同名的新物件」不會被這個版本阻止。`getNode` 依名稱線性搜尋，成本為 $O(n)$。

## 5. 最短路徑到底在最小化什麼

對應第 21–24 頁。

路徑可以記成 $[v_0,v_1,\ldots,v_k]$，每個相鄰節點都必須有符合方向的邊。

- 無權重最短路徑最小化邊數 $k$。
- 加權最短路徑最小化 $\sum_{i=0}^{k-1}w(v_i,v_{i+1})$。

Python 路徑 list 的 `len(path)` 是節點數，所以邊數是 `len(path) - 1`。對同一起終點，比較節點數和比較邊數會得到相同的長短順序。

### 講義的城市圖

依第 23–24 頁，以下每一列只列出向外的邊；鄰居順序也決定搜尋順序。

| 城市 | 可以直接到達 |
|---|---|
| Boston | Providence、New York |
| Providence | Boston、New York |
| New York | Chicago |
| Chicago | Denver、Phoenix |
| Denver | Phoenix、New York |
| Los Angeles | Boston |
| Phoenix | 無 |

```python
def buildCityGraph(graphType):
    g = graphType()
    for name in ('Boston', 'Providence', 'New York', 'Chicago',
                 'Denver', 'Phoenix', 'Los Angeles'):
        g.addNode(Node(name))
    routes = (
        ('Boston', 'Providence'), ('Boston', 'New York'),
        ('Providence', 'Boston'), ('Providence', 'New York'),
        ('New York', 'Chicago'), ('Chicago', 'Denver'),
        ('Chicago', 'Phoenix'), ('Denver', 'Phoenix'),
        ('Denver', 'New York'), ('Los Angeles', 'Boston'),
    )
    for src, dest in routes:
        g.addEdge(Edge(g.getNode(src), g.getNode(dest)))
    return g


def printPath(path):
    return '->'.join(str(node) for node in path)
```

用 `buildCityGraph(Digraph)` 建立有向圖。若傳入 `Graph`，所有路線都會增加反向連線，得到不同的可達性。

## 6. Depth-first search，深度優先搜尋

對應第 25–31 頁。

DFS 先沿著一個分支深入，沒有路可走才回溯，改試下一個分支。一般 DFS 找到的第一條路徑不保證最短。

講義中的 DFS 會繼續探索其他候選路徑，並用 `shortest` 保存目前最短的結果：

```python
def DFS(graph, start, end, path, shortest, toPrint=False):
    path = path + [start]
    if toPrint:
        print('Current DFS path:', printPath(path))
    if start == end:
        return path
    for node in graph.childrenOf(start):
        if node not in path:
            if shortest is None or len(path) < len(shortest):
                newPath = DFS(graph, node, end, path, shortest, toPrint)
                if newPath is not None:
                    shortest = newPath
        elif toPrint:
            print('Already visited', node)
    return shortest


def shortestPath(graph, start, end, toPrint=False):
    return DFS(graph, start, end, [], None, toPrint)
```

### 遞迴狀態怎麼追蹤

- `path` 是目前這個分支已走過的路徑。
- `shortest` 是目前已找到的最佳完整路徑，尚未找到時為 `None`。
- `path + [start]` 建立新 list，避免不同遞迴分支共用並修改同一份路徑。
- `node not in path` 防止同一條路徑重複經過節點，避免在環中無限遞迴。
- 已有最佳解時，若目前路徑長度已不小於它，繼續增加邊不會改善答案，因此可以剪枝。

這裡的「Already visited」只表示節點已出現在目前路徑，不是說整次搜尋永遠不能再走到該節點。另一個分支仍可能透過不同路線抵達它。

### 手動追蹤 Boston 到 Phoenix

依鄰居順序，先找到：

```text
Boston -> Providence -> New York -> Chicago -> Denver -> Phoenix
```

這條路有 5 條邊。繼續回溯，會找到 4 條邊的路，最後找到：

```text
Boston -> New York -> Chicago -> Phoenix
```

最短路徑有 3 條邊。相同最短長度可能有多個答案；本程式不承諾特定的同長度路徑。

Chicago 到 Boston 則沒有路徑。圖上即使有線連到 Boston，也必須檢查箭頭方向。

## 7. Breadth-first search，廣度優先搜尋

對應第 32–35 頁。

BFS 依序探索距離起點 0 條、1 條、2 條邊的候選路徑。它使用 FIFO queue，先放進去的先取出來。

以下是講義的「佇列中存整條路徑」版本：

```python
def BFS(graph, start, end, toPrint=False):
    pathQueue = [[start]]
    while pathQueue:
        tmpPath = pathQueue.pop(0)
        if toPrint:
            print('Current BFS path:', printPath(tmpPath))
        lastNode = tmpPath[-1]
        if lastNode == end:
            return tmpPath
        for nextNode in graph.childrenOf(lastNode):
            if nextNode not in tmpPath:
                pathQueue.append(tmpPath + [nextNode])
    return None
```

Boston 到 Phoenix 的最少邊數層次如下。此表把同一節點的重複候選合併，方便理解；講義程式實際仍可能保存多條通往同一節點的路徑。

| 與 Boston 的最少邊數 | 首次可到達的節點 |
|---|---|
| 0 | Boston |
| 1 | Providence、New York |
| 2 | Chicago |
| 3 | Denver、Phoenix |

BFS 第一次從佇列取出以終點結尾的路徑時，所有邊數更少的候選都已處理，所以可以立刻回傳最短路徑。這個保證適用於無權重圖，或每條邊成本相同的情況。

## 8. DFS 與 BFS 的複雜度要看實作

補充。下表的 $n$ 是節點數、$m$ 是邊數；搜尋額外空間不含原圖。

| 版本 | 保證無權重最短路徑？ | 時間與額外空間 |
|---|---|---|
| 一般 DFS，使用全域 visited，每個節點只展開一次 | 否 | 時間 $O(n+m)$，空間 $O(n)$ |
| 標準 BFS，使用 visited、deque 與 predecessor | 是 | 時間 $O(n+m)$，空間 $O(n)$ |
| 講義 DFS，探索簡單路徑並剪枝 | 是 | 最壞可能探索階乘數量的路徑前綴；路徑複製使空間可達 $O(n^2)$ |
| 講義 BFS，佇列儲存整條路徑 | 是 | 可能保存大量不同路徑，時間與空間都不能直接套用 $O(n+m)$、$O(n)$ |

講義的兩個版本只檢查「目前路徑是否重複節點」，沒有全域去重。稠密圖中的簡單路徑數可達階乘規模。DFS 的遞迴深度雖是 $O(n)$，但每層都保存複製後的 list，不能只算呼叫堆疊。

BFS 的 `list.pop(0)` 還會搬移後方元素，成本與當下 queue 長度成正比。單換成 `deque` 能改善取出操作，但要同時避免重複展開節點，才能得到標準 BFS 的線性時間。

### 補充：用 predecessor 寫標準 BFS

```python
from collections import deque


def bfsShortestPath(graph, start, end):
    if not graph.hasNode(start) or not graph.hasNode(end):
        raise ValueError('Node not in graph')
    queue = deque([start])
    predecessor = {start: None}
    while queue:
        node = queue.popleft()
        if node == end:
            path = []
            while node is not None:
                path.append(node)
                node = predecessor[node]
            return path[::-1]
        for child in graph.childrenOf(node):
            if child not in predecessor:
                predecessor[child] = node
                queue.append(child)
    return None
```

`predecessor` 同時記錄「已發現」與「從哪裡走來」。節點入列時就標記，可避免同一節點被多次入列。無權重 BFS 首次發現節點時已找到最少邊數，因此可以放心保留第一次的前驅。

## 9. 加權最短路徑

對應第 36 頁。

假設有以下兩條路線：

```text
A -> B           成本 100
A -> C -> B      成本 1 + 1 = 2
```

BFS 會偏好只有一條邊的 A 到 B，但最小總成本是經過 C 的路線。把權重存進圖裡，不會自動讓原本的 BFS 變成加權最短路徑演算法。

講義指出可以修改 DFS，改用總成本比較候選路徑。補充：若以「目前成本已不小於最佳成本」剪枝，必須確認未來成本不會下降，例如所有權重非負。負權重會破壞這個推論。

補充延伸：非負權重常用 Dijkstra；若允許負權重，可考慮 Bellman–Ford。若存在起點可達、且走完後仍能抵達終點的負環，允許重複走邊時就沒有有限的最小總成本。這些演算法不是本講的實作重點。

## 10. 可執行檢查

補充。依序執行前面的 Python 區塊後，再執行以下測試。涵蓋正常路徑、不可達、起終點相同、有環，以及預期的錯誤。

```python
g = buildCityGraph(Digraph)
boston = g.getNode('Boston')
phoenix = g.getNode('Phoenix')
chicago = g.getNode('Chicago')
expected = ['Boston', 'New York', 'Chicago', 'Phoenix']

for search in (shortestPath, BFS, bfsShortestPath):
    result = search(g, boston, phoenix)
    assert [node.getName() for node in result] == expected
    assert search(g, chicago, boston) is None
    assert search(g, boston, boston) == [boston]
    assert search(g, phoenix, boston) is None


def expectError(errorType, action):
    try:
        action()
    except errorType:
        return
    raise AssertionError('Expected ' + errorType.__name__)


expectError(ValueError, lambda: g.addNode(boston))
expectError(ValueError, lambda: g.addEdge(Edge(boston, Node('Missing'))))
expectError(NameError, lambda: g.getNode('Missing'))
expectError(ValueError, lambda: bfsShortestPath(g, Node('Boston'), phoenix))

# 同名不代表同一個 Node。
assert not g.hasNode(Node('Boston'))

# 無向圖應同時保存正反向連線。
u = Graph()
a, b = Node('A'), Node('B')
u.addNode(a)
u.addNode(b)
u.addEdge(Edge(a, b))
assert b in u.childrenOf(a)
assert a in u.childrenOf(b)

# 空圖沒有節點；補充版 BFS 會拒絕不存在的起終點。
expectError(ValueError, lambda: bfsShortestPath(Digraph(), a, b))
print('All lecture-note checks passed.')
```

## 11. 自我檢查題

先不執行程式，自己寫出答案。

1. 為什麼 `Los Angeles -> Boston` 不能推出 Boston 能到 Los Angeles？
2. DFS 第一條找到的 Boston 到 Phoenix 路徑有幾條邊？最短的有幾條？
3. `node not in path` 和全域 `visited` 的差別是什麼？
4. 為什麼無權重 BFS 可以在首次取出終點時回傳？
5. 為什麼把 `pop(0)` 改成 `popleft()`，仍不能直接宣稱講義 BFS 是 $O(n+m)$？
6. 若要找最快的通勤路線，節點、邊與權重各應代表什麼？

<details>
<summary>參考答案</summary>

1. 有向邊只保證箭頭方向的通行能力。
2. 第一條有 5 條邊；最短的有 3 條。
3. 前者只禁止同一路徑中的重複節點；後者跨所有分支記錄，通常避免節點重複展開。
4. FIFO 讓候選按邊數由少到多處理，首次取出的終點路徑不可能比尚未處理的候選更長。
5. 它仍可能保存和展開多條抵達同一節點的路徑，也仍有路徑複製與成員查詢成本。
6. 可把路口當節點、可通行路段當有向邊、預期通行時間當權重，再最小化時間總和。

</details>
