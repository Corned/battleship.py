from Ship import Ship
from Coordinate import Coordinate
import random

SHIP_DATA = {
    "Carrier": 5,
    "Battleship": 4,
    "Cruiser": 3,
    "Submarine": 3,
    "Destroyer": 2,
}

DEBUG = False

class State:
    def __init__(self, hidden=False, size=10):
        self.size = size
        self.ships = []
        self.hidden = hidden
        self.received_attacks = []

        # Place all ships on the board
        for ship_name, ship_size in SHIP_DATA.items():
            while True:
                direction = random.choice(["horizontal", "vertical"])
                if direction == "horizontal":
                    position = Coordinate(random.randint(0, self.size - ship_size), random.randint(0, self.size - 1))
                    size = Coordinate(ship_size, 1)
                else:
                    position = Coordinate(random.randint(0, self.size - 1), random.randint(0, self.size - ship_size))
                    size = Coordinate(1, ship_size)
                
                # Check if ship overlaps with an existing ship
                potential_ship = Ship(ship_name, position, size)
                collision = any(potential_ship.overlaps_with(existing_ship, 1) for existing_ship in self.ships)
                if (collision):
                    continue

                self.ships.append(potential_ship)
                break

        # Add lines of received attacks for debug purposes
        if DEBUG:
            y = 4
            for x in range(0, self.size, 2):
                coordinate = self.parse_coordinate_input(f"E{x+1}")
                if not self.has_been_attacked_at(coordinate):
                    self.receive_attack_at(coordinate)

            for x in range(1, self.size, 2):
                coordinate = self.parse_coordinate_input(f"F{x+1}")
                if not self.has_been_attacked_at(coordinate):
                    self.receive_attack_at(coordinate)

    def is_game_over(self) -> bool:
        """
        Returns True if the game is over, False otherwise
        """
        return all(
            ship_coordinate in ship.hits
            for ship in self.ships
            for ship_coordinate in ship.coordinates
        )

    def parse_coordinate_input(self, input: str) -> Coordinate:
        """
        Parses a coordinate input string into a Coordinate object
        """
        input = input.strip()

        if not input:
            raise ValueError("Invalid coordinate input")

        if len(input) < 2:
            raise ValueError("Invalid coordinate input")

        if not input[0].isalpha() or not input[1:].isdigit():
            raise ValueError("Invalid coordinate input")

        x = ord(input[0].upper()) - ord("A")
        y = int(input[1:]) - 1

        if not (0 <= x < self.size and 0 <= y < self.size):
            raise ValueError("Invalid coordinate input")

        return Coordinate(x, y)

    def has_been_attacked_at(self, coordinate: Coordinate) -> bool:
        """
        Returns True if the coordinate has been attacked, False otherwise
        """
        return coordinate in self.received_attacks

    def receive_attack_at(self, coordinate: Coordinate) -> None | Ship:
        """
        Returns the ship that was hit, or None if no ship was hit
        """
        self.received_attacks.append(coordinate)
        for ship in self.ships:
            if coordinate in ship.coordinates and not coordinate in ship.hits:
                ship.hits.append(coordinate)
                return ship

        return None

    def __str__(self):
        # Create the column header ABC etc.
        state_str = ""
        for i in range(self.size):
            state_str += chr(i + ord("A"))

        state_str = state_str.rjust(self.size + 2, " ") + "\n"

        # Create a grid to manipulate and stringify
        grid = [ ["·" for row in range(self.size)] for col in range(self.size) ]

        # Put ships in grid
        if not self.hidden:
            for ship in self.ships:
                for y in range(ship.size.y):
                    for x in range(ship.size.x):
                        grid[ship.position.y + y][ship.position.x + x] = "#"

        for attack_coordinate in self.received_attacks:
            if any(attack_coordinate in ship.coordinates for ship in self.ships):
                grid[attack_coordinate.y][attack_coordinate.x] = "X"
            else:
                grid[attack_coordinate.y][attack_coordinate.x] = "o"


        # Turn grid into a string
        for y in range(self.size):
            state_str += f"{y+1:2} "
            for x in range(self.size):
                state_str += grid[y][x]
            state_str += "\n"

        return state_str

    def __repr__(self):
        return f"State(map={self.map}, ships={self.ships})"
