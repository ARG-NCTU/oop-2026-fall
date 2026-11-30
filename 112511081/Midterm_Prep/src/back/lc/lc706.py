class MyHashMap:
    def __init__(self):
        self.b=[None]*1001
    def put(self, key: int, value: int) -> None:
        i,j=divmod(key,1000)
        if self.b[i] is None:
            self.b[i]=[-1]*1000
        self.b[i][j]=value
    def get(self, key: int) -> int:
        i,j=divmod(key,1000)
        return -1 if self.b[i] is None else self.b[i][j]
    def remove(self, key: int) -> None:
        i,j=divmod(key,1000)
        if self.b[i] is not None:
            self.b[i][j]=-1
