class Vector2D():
    def __init__(self, x=0, y=0) -> None:
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector2D(self.x+other.x, self.y+other.y)

    def __sub__(self, other):
        return Vector2D(self.x-other.x, self.y-other.y)

    def __eq__(self, other) -> bool:
        return self.x == other.x and self.y == other.y

    def __str__(self) -> str:
        return str((self.x, self.y))

a = Vector2D(1, 2)
b = Vector2D(2, 3)

print(a+b)
print(a-b)
print(a == Vector2D(1,12))
print(a)
