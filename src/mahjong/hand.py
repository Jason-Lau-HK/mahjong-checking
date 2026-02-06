from .tiles import name

from typing import TYPE_CHECKING, Literal
if TYPE_CHECKING:
    from .meld import Meld
    from .yaku.yaku import YakuType

class Hand:
    def __init__(self) -> None:
        self._open_melds: list["Meld"] = []
        self._hand_tiles: list[int] = []

        self._converted: bool = False
        self._agari_kata: Literal["tsumo"] | Literal["ron"] | Literal[''] = ''
        self._agari_tile: int = -1

        # For after-conversion
        self._eye: int = -1
        self._hand_melds: list["Meld"] = []
        self._remaining_tiles: list[int] = []

        self._yakus: list["YakuType"] = []
        self._faan: int = -1
        self._fu: int = -1
        self._point: int = -1
    
    def __eq__(self, other) -> bool: # type: ignore
        if not isinstance(other, Hand): 
            return False
        
        if (not self._converted):
            # Check open melds are same
            other_meld = other.get_open_melds().copy()
            for meld in self._open_melds:
                if meld in other_meld:
                    other_meld.remove(meld)
                else:
                    return False
            if other_meld: return False
            return sorted(self._hand_tiles) == sorted(other.get_all_tiles())
        
        else:
            if self._eye != other.get_eye(): return False
            
            other_meld = other.get_open_melds().copy()
            for meld in self._open_melds:
                if meld in other_meld:
                    other_meld.remove(meld)
                else:
                    return False
            if other_meld: return False

            other_meld = other.get_hand_melds().copy()
            for meld in self._hand_melds:
                if meld in other_meld:
                    other_meld.remove(meld)
                else:
                    return False
            if other_meld: return False

            return sorted(self._remaining_tiles) == sorted(other.get_remaining_tiles())

    def set_hand(self, open_melds: list["Meld"], hand_tiles: list[int], 
                 *, agari_kata: Literal["tsumo"] | Literal["ron"] | Literal[''] = '', agari_tile: int = -1) -> None:
        self._converted = False
        self._open_melds = open_melds
        self._hand_tiles = hand_tiles
        self._agari_kata = agari_kata
        self._agari_tile = agari_tile
    
    def set_converted_hand(self, eye: int, open_melds: list["Meld"], hand_melds: list["Meld"], remaining_tiles: list[int], 
                           *, agari_kata: Literal["tsumo"] | Literal["ron"] | Literal[''] = '', agari_tile: int = -1) -> None:
        self._converted = True
        self._eye = eye
        self._open_melds = open_melds
        self._hand_melds = hand_melds
        self._remaining_tiles = remaining_tiles
        self._agari_kata = agari_kata
        self._agari_tile = agari_tile
    
    def set_yakus_faan(self, yakus: list["YakuType"], faan: int) -> None:
        assert self._converted, "Yaku should be converted in order to set yakus and faan."
        self._yakus = yakus
        self._faan = faan
    
    def set_fu(self, fu: int) -> None:
        assert self._converted, "Yaku should be converted in order to set fu."
        self._fu = fu

    def num_of_tiles(self) -> int:
        return len(self._hand_tiles) + sum(len(meld.get_tiles()) for meld in self._open_melds)
    
    def get_open_melds(self) -> list["Meld"]:
        return self._open_melds
    
    def get_all_tiles(self) -> list[int]:
        if not self._converted:
            return self._hand_tiles
        else:
            return [ tile for meld in self._open_melds for tile in meld.get_tiles() ] \
                    + [ tile for meld in self._hand_melds for tile in meld.get_tiles() ] \
                    + self._remaining_tiles.copy() + [ self._eye ] * 2   

    def get_hand_melds(self) -> list["Meld"]:
        return self._hand_melds
    
    def get_remaining_tiles(self) -> list[int]:
        return self._remaining_tiles
    
    def get_eye(self) -> int:
        return self._eye
    
    def get_agari_kata(self) -> Literal["tsumo"] | Literal["ron"] | Literal['']:
        return self._agari_kata
    
    def get_agari_tile(self) -> int:
        return self._agari_tile

    def get_all_melds(self) -> list["Meld"]:
        return self._open_melds + self._hand_melds

    def get_yakus(self) -> list["YakuType"]:
        assert self._converted, "Yaku should be converted in order to get yakus."
        return self._yakus
    
    def get_faan(self) -> int:
        # assert self._converted, "Yaku should be converted in order to get faan."
        return self._faan
    
    get_han = get_faan
    
    def get_fu(self) -> int:
        assert self._converted, "Yaku should be converted in order to get fu."
        return self._fu

    def is_converted(self) -> bool:
        return self._converted
    
    def overview(self) -> str:
        if self._converted:
            overview: str = f"{self._faan} 飜 "
            if self._fu != -1:
                overview += f"{self._fu} 符 "
            if self._point != -1:
                overview += f"{self._point} 點 "
            overview += '; '
            overview += f"{'、'.join([y.name for y in self._yakus]) or 'N/A'} ; "
            if self._agari_kata == "tsumo":
                overview += "自摸 " + name(self._agari_tile)
            elif self._agari_kata == "ron":
                overview += "榮和 " + name(self._agari_tile)
            overview += '\n'

            overview += " ".join(str(meld) for meld in self._open_melds)
            overview += " | "
            overview += " ".join(str(meld) for meld in self._hand_melds)
            overview += f" ({name(self._eye)}, {name(self._eye)})"
            if (self._remaining_tiles): overview += " ... "
            overview += " ".join(name(tile) for tile in sorted(self._remaining_tiles))
        else:
            overview = '未整理：\n'
            overview += " ".join(str(meld) for meld in self._open_melds)
            overview += " | "
            overview += " ".join(name(tile) for tile in sorted(self._hand_tiles))
        return overview + '\n'