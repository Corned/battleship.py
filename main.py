from State import State

def main():
    print("Welcome to Battleship!\n\n")

    playerState = State()
    cpuState = State(hidden=False)

    while True:
        print("Enemy's Board")
        print(cpuState)
        coordinate = input("\nEnter a coordinate (e.g., A1): ")

        # Validate the coordinate
        if not coordinate:
            print("Invalid coordinate")
            continue

        # Convert the coordinate to row and column indices
        row = ord(coordinate[0].upper()) - ord('A')
        col = int(coordinate[1:]) - 1

        # Check if the coordinate is within the board bounds
        if row < 0 or row >= cpuState.size or col < 0 or col >= cpuState.size:
            print("Invalid coordinate")
            continue

        # Check if the coordinate has already been attacked
        if cpuState.map[col][row].hit:
            print("Coordinate already attacked")
            continue

        # Attack the coordinate
        ship = cpuState.attack(row, col)
        if ship:
            print(f"Player's shot to {coordinate} is a Hit!")
            if ship.is_sunk():
                print(f"Player's shot to {coordinate} sunk a ship!")
        else:
            print(f"Player's shot to {coordinate} is a Miss!")

        print("\n")

        # Add cpu's turn blehh

        # Check if the game is over
        if cpuState.all_ships_sunk():
            print("Game over!")
            break




if __name__ == "__main__":
    main()
