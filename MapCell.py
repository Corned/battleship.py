class MapCell:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.ship_part = None
        self.hit = False

    def is_hit(self):
        return self.hit

    def has_ship_part(self):
        return self.ship_part is not None

    def place_ship_part(self, ship_part):
        self.ship_part = ship_part

    def __repr__(self):
        return f"<MapCell x={self.x}, y={self.y}, ship_part={self.ship_part}, hit={self.hit}>"

    def __str__(self):
        if self.has_ship_part():
            if self.hit:
                return "×" # ship has been hit
            else:
                return "#" # ship has no been hit

        if self.hit:
            return "o" # water has been hit

        return " " # water has not been hit
