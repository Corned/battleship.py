from Coordinate import Coordinate
class Ship:
    def __init__(self, name: str, position: Coordinate, size: Coordinate):
        self.name: str = name
        self.position: Coordinate = position
        self.hits: list[Coordinate] = []
        self.size: Coordinate = size

    @property
    def coordinates(self) -> list[Coordinate]:
        return [
            self.position + Coordinate(x, y)
            for x in range(self.size.x)
            for y in range(self.size.y)
        ]

    def padded_coordinates(self, padding: int = 1) -> list[Coordinate]:
        return filter(
            # Don't return any coordinates that are out of bounds
            # 10 is hardcoded currently, TODO: make this dynamic
            lambda coordinate: 0 <= coordinate.x < 10 and 0 <= coordinate.y < 10,
            [
                self.position + Coordinate(x, y)
                for x in range(-padding, self.size.x + padding)
                for y in range(-padding, self.size.y + padding)
            ]
        )

    def is_hit(self, coordinate: Coordinate) -> bool:
        return coordinate in self.hits

    def is_sunk(self) -> bool:
        return all(self.is_hit(coordinate) for coordinate in self.coordinates)

    def overlaps_with(self, other: Ship, padding: int = 0) -> bool:
        return any(
            coordinate in other.padded_coordinates(padding)
            for coordinate in self.coordinates
        )

    def __str__(self) -> str:
        return f"Ship({self.name}, {self.position}, {self.size}, {self.hits})"
