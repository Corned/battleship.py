from MapCell import MapCell
from Ship import Ship
from ShipPart import ShipPart
import random

SHIP_DATA = {
    "Carrier":      { "count": 1, "size": 5, },
    "Battleship":   { "count": 2, "size": 4, },
    "Cruiser":      { "count": 3, "size": 3, },
    "Submarine":    { "count": 4, "size": 3, },
    "Destroyer":    { "count": 5, "size": 2, }
}

class State:
    def __init__(self, hidden=False, size=10):
        self.size = size
        self.map = [[MapCell(x, y) for y in range(size)] for x in range(size)]
        self.ships = []
        self.hidden = hidden

        # Place all ships on the board
        for ship_name, ship_data in SHIP_DATA.items():
            ship_count = ship_data["count"]
            ship_size = ship_data["size"]
            placed = False

            while True:
                # Random orientation: 0 = horizontal, 1 = vertical
                orientation = random.choice([0, 1])

                if orientation == 0:  # Horizontal
                    x = random.randint(0, self.size - ship_size)
                    y = random.randint(0, self.size - 1)
                    parts = [ShipPart(x + dx, y) for dx in range(ship_size)]
                else:  # Vertical
                    x = random.randint(0, self.size - 1)
                    y = random.randint(0, self.size - ship_size)
                    parts = [ShipPart(x, y + dy) for dy in range(ship_size)]

                ship = Ship(ship_name, parts)

                # Try to add the ship
                if self.add_ship(ship):
                    break





    def ship_fits(self, ship):
        """
        Cells where the shipparts are and the cells surrounding
        them need to be empty or nonexistent.
        """
        min_x, min_y, max_x, max_y = self.size, self.size, 0, 0
        for part in ship.parts:
            min_x = min(min_x, part.x)
            min_y = min(min_y, part.y)
            max_x = max(max_x, part.x)
            max_y = max(max_y, part.y)

        # Remove -1 and +2 from the range
        # to let ships be next to each other.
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
            #print(f"Failed to add ship: {ship}")
            return False
        self.ships.append(ship)
        # Place parts in MapCells
        for part in ship.parts:
            self.map[part.y][part.x].place_ship_part(part)

        return True

    def all_ships_sunk(self):
        return all(ship.is_sunk() for ship in self.ships)

    def attack(self, x, y):
        self.map[y][x].hit = True
        if self.map[y][x].ship_part:
            self.map[y][x].ship_part.hit = True
            return self.map[y][x].ship_part.ship
        return None

    def __str__(self):
        state_str = "ABCDEFGHIJ".rjust(12, " ") + "\n"
        for index, row in enumerate(self.map, start=1):
            state_str += f"{index:2}"
            for cell in row:
                if cell.has_ship_part():
                    if cell.hit:
                        state_str += "X"
                    else:
                        if not self.hidden:
                            state_str += "#"
                        else:
                            state_str += "."
                elif cell.hit:
                    state_str += "O"
                else:
                    state_str += "."

            state_str += "\n"

        return state_str.rstrip()

    def __repr__(self):
        return f"State(map={self.map}, ships={self.ships})"
