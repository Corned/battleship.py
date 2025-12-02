from MapCell import MapCell
from Ship import Ship
from ShipPart import ShipPart

class State:
    def __init__(self):
        self.map = [[MapCell(x, y) for y in range(10)] for x in range(10)]

        self.ships = []

        self.add_ship(Ship([
            ShipPart(0, 0),
            ShipPart(0, 1),
            ShipPart(0, 2),
            ShipPart(0, 3),
            ShipPart(0, 4)
        ]))

        self.add_ship(Ship([
            ShipPart(2, 3),
            ShipPart(3, 3),
            ShipPart(4, 3),
            ShipPart(5, 3),
            ShipPart(6, 3)
        ]))

        """
        self.add_ship(Ship([
            ShipPart(4, 0),
            ShipPart(4, 1),
            ShipPart(4, 2),
            ShipPart(4, 3),
            ShipPart(4, 4)
        ]))

        self.add_ship(Ship([
            ShipPart(6, 0),
            ShipPart(6, 1),
            ShipPart(6, 2),
            ShipPart(6, 3),
            ShipPart(6, 4)
        ]))
        """



    def ship_fits(self, ship):
        """
        Cells where the shipparts are and the cells surrounding
        them need to be empty or nonexistent.
        """
        min_x, min_y, max_x, max_y = 10, 10, 0, 0
        for part in ship.parts:
            min_x = min(min_x, part.x)
            min_y = min(min_y, part.y)
            max_x = max(max_x, part.x)
            max_y = max(max_y, part.y)

        for x in range(min_x - 1, max_x + 2):
            for y in range(min_y - 1, max_y + 2):
                try:
                    if self.map[y][x].ship_part:
                        return False
                except IndexError:
                    pass # Checking outside of the grid, ignore

        return True

    def add_ship(self, ship):
        if not self.ship_fits(ship):
            print(f"Failed to add ship: {ship}")
            return False
        self.ships.append(ship)
        # Place parts in MapCells
        for part in ship.parts:
            self.map[part.y][part.x].place_ship_part(part)

        return True

    def hit(self, x, y):
        self.map[y][x].hit = True

    def __str__(self):
        state_str = "ABCDEFGHIJ".rjust(12, " ") + "\n"
        for index, row in enumerate(self.map, start=1):
            state_str +=  str(index).rjust(2, " ") + "".join([str(cell) for cell in row]) + "\n"

        return state_str.rstrip()

    def __repr__(self):
        return f"State(map={self.map}, ships={self.ships})"
