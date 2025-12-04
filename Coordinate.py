class Coordinate:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Coordinate(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Coordinate(self.x - other.x, self.y - other.y)

    def __repr__(self):
        return f"<Coordinate x={self.x}, y={self.y}>"

    def __str__(self):
        return f"{chr(ord("A") + self.x)}{self.y + 1}"

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y
