from Coordinate import Coordinate
class Ship:
    def __init__(self, name: str, position: Coordinate, size: Coordinate):
        self.name: str = name
        self.position: Coordinate = position
        self.hits: list[Coordinate] = []
        self.size: Coordinate = size

    @property
    def coordinates(self):
        return [
            self.position + Coordinate(x, y)
            for x in range(self.size.x)
            for y in range(self.size.y)
        ]

    def padded_coordinates(self, padding: int = 1):
        return [
            self.position + Coordinate(x, y)
            for x in range(-padding, self.size.x + padding)
            for y in range(-padding, self.size.y + padding)
        ]

    def overlaps_with(self, other: Ship, padding: int = 0):
        return any(
            coordinate in other.padded_coordinates(padding)
            for coordinate in self.coordinates
        )

    def is_sunk(self, received_attacks: list[Coordinate]):
        return all(self.position + Coordinate(x, y) in received_attacks for x in range(self.size.x) for y in range(self.size.y))

    def __str__(self):
        return f"Ship({self.name}, {self.position}, {self.size}, {self.hits})"
