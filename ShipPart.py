class ShipPart:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.hit = False
        self.ship = None

    def is_sunk(self):
        return self.hit

    def __repr__(self):
        return f"ShipPart(x={self.x}, y={self.y}, is_hit={self.hit})"

    def __str__(self):
        return f"ShipPart(x={self.x}, y={self.y})"
