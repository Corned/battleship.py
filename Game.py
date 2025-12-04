import sys
from State import State

class Game:
    def __init__(self):
        self.cpuState = State(hidden=True)

    def run(self):
        print("\nWelcome to Battleship!")

        while not self.cpuState.is_game_over():
            print(f"\n{self.cpuState}")
            command = input("\nEnter coordinates to attack (or 'q' to quit): ")

            if command == "q":
                sys.exit(0)

            try:
                attack_coordinate = self.cpuState.parse_coordinate_input(command)
            except ValueError:
                print("Invalid coordinate input")
                continue

            if self.cpuState.has_been_attacked_at(attack_coordinate):
                print("You have already attacked this coordinate")
                continue

            hit_ship = self.cpuState.receive_attack_at(attack_coordinate)
            print("")

            if hit_ship:
                if hit_ship.is_sunk():
                    print(f"Sunk {hit_ship.name} at {attack_coordinate}")
                    # Get ship's surrounding coordinates and "attack" them
                    # to reveal them
                    surrounding_coordinates = hit_ship.padded_coordinates()
                    for coordinate in surrounding_coordinates:
                        if not self.cpuState.has_been_attacked_at(coordinate):
                            self.cpuState.receive_attack_at(coordinate)
                else:
                    print(f"Hit a ship at {attack_coordinate}")
            else:
                print(f"Missed at {attack_coordinate}")

        print("You win!")
