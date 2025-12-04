import sys
from Game import Game

def main():
    print("\nWelcome to Battleship!")

    #playerState = Game(hidden=False)
    cpuState = Game(hidden=True)

    while not cpuState.is_game_over():
        print(f"\n{cpuState}")
        str = input("\nEnter coordinates to attack (or 'q' to quit): ")

        if str == "q":
            sys.exit(1)

        try:
            attack_coordinate = cpuState.parse_coordinate_input(str)
        except ValueError:
            print("Invalid coordinate input")
            continue

        if cpuState.has_been_attacked_at(attack_coordinate):
            print("You have already attacked this coordinate")
            continue

        hit_ship = cpuState.receive_attack_at(attack_coordinate)
        print("")

        if hit_ship:
            if hit_ship.is_sunk():
                print(f"Sunk {hit_ship.name} at {attack_coordinate}")
                # Get ship's surrounding coordinates and "attack" them
                # to reveal them
                surrounding_coordinates = hit_ship.padded_coordinates()
                for coordinate in surrounding_coordinates:
                    if not cpuState.has_been_attacked_at(coordinate):
                        cpuState.receive_attack_at(coordinate)
            else:
                print(f"Hit a ship at {attack_coordinate}")
        else:
            print(f"Missed at {attack_coordinate}")

    print("You win!")



if __name__ == "__main__":
    main()
