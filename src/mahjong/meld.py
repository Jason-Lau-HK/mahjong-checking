from .tiles import name


class Meld:

    @staticmethod
    def to_meld(tiles: list[int], open: bool = False) -> "Meld | None":
        new_meld: "Meld" = Meld(tiles, open)
        if new_meld.is_chow() or new_meld.is_pung() or new_meld.is_kong():
            return new_meld
        return None

    def __init__(self, tiles: list[int], open: bool = False) -> None:
        self._tiles = tiles
        self._open = open

        
    def __str__(self) -> str:
        return "[" + " ".join(name(i) for i in sorted(self._tiles)) +"]"
    
    def __hash__(self) -> int:
        return hash((tuple(sorted(self._tiles)), self._open))
    
    def __eq__(self, other) -> bool: # type: ignore
        if not isinstance(other, Meld):
            return False
        return self._tiles == other._tiles and self._open == other._open

    def is_open(self) -> bool:
        return self._open

    def get_tiles(self) -> list[int]:
        return self._tiles
    
    def is_chow(self) -> bool:
        if len(self._tiles) != 3:
            return False
        sorted_tiles = sorted(self._tiles)
        return (sorted_tiles[1] == sorted_tiles[0] + 1 and
                sorted_tiles[2] == sorted_tiles[0] + 2)

    def is_pung(self) -> bool:
        return len(self._tiles) == 3 and len(set(self._tiles)) == 1
    
    def is_kong(self) -> bool:
        return len(self._tiles) == 4 and len(set(self._tiles)) == 1
    
    def is_pinzu(self) -> bool:
        return all(11 <= tile <= 19 for tile in self._tiles)
    
    def is_sohzu(self) -> bool:
        return all(21 <= tile <= 29 for tile in self._tiles)
    
    def is_manzu(self) -> bool:
        return all(31 <= tile <= 39 for tile in self._tiles)
    
    def get_suit(self) -> int:
        if self.is_pinzu():
            return 1
        elif self.is_sohzu():
            return 2
        elif self.is_manzu():
            return 3
        else:
            return 0
    
    def is_winds(self) -> bool:
        return all(tile in {41, 49, 51, 59} for tile in self._tiles)
    
    def is_dragons(self) -> bool:
        return all(tile in {61, 69, 71} for tile in self._tiles)
    
    def is_honors(self) -> bool:
        return self.is_winds() or self.is_dragons()
    