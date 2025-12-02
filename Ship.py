class Ship:
    def __init__(self, parts):
        self.parts = parts

    def hit(self, x, y):
        for part in self.parts:
            if part.x == x and part.y == y:
                part.hit()
                return True
        return False

    def is_sunk(self):
        return all(part.is_hit for part in self.parts)

    def __str__(self):
        return f"Ship({self.parts})"
