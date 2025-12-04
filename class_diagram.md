# Battleship Class Diagram

```mermaid
classDiagram
    class Main {
        +main()
    }
    class Game {
        +State cpuState
        +run()
    }
    class State {
        +int size
        +list ships
        +bool hidden
        +list received_attacks
        +is_game_over() bool
        +parse_coordinate_input(str) Coordinate
        +has_been_attacked_at(Coordinate) bool
        +receive_attack_at(Coordinate) Ship|None
    }
    class Ship {
        +str name
        +Coordinate position
        +Coordinate size
        +list hits
        +coordinates() list[Coordinate]
        +padded_coordinates(int) list[Coordinate]
        +is_hit(Coordinate) bool
        +is_sunk() bool
        +overlaps_with(Ship, int) bool
    }
    class Coordinate {
        +int x
        +int y
        +__add__(Coordinate)
        +__sub__(Coordinate)
        +__eq__(Coordinate)
    }

    Main ..> Game : instantiates
    Game *-- State : contains
    State o-- Ship : contains
    State ..> Coordinate : uses
    Ship *-- Coordinate : has
```
