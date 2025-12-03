class Ship:
    def __init__(self, name, parts):
        self.name = name
        self.parts = parts

        for part in parts:
            part.ship = self

    def is_sunk(self):
        return all(part.hit for part in self.parts)

    def __str__(self):
        return f"Ship({self.name}, {self.parts})"
