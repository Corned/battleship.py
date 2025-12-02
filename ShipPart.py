class ShipPart:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.is_hit = False

    def hit(self):
        self.is_hit = True

    def is_sunk(self):
        return self.is_hit

    def __repr__(self):
        return f"ShipPart(x={self.x}, y={self.y})"

    def __str__(self):
        return f"ShipPart(x={self.x}, y={self.y})"
