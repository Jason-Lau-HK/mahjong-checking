from ...tiles import EAST, SOUTH, WEST, NORTH
from ..yaku import Yaku

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ...hand import Hand
    from ...ruleset import Ruleset

class Shousuushi(Yaku):

    yakuman: int = 1
    faan: int = 13
    faan_kuisagari: int = 13
    name: str = "小四喜"

    @staticmethod
    def is_met(hand: "Hand", ruleset: "Ruleset", prevailing_wind: int = 0, seat_wind: int = 0, *, yakuman: int = -1) -> bool:

        if not Yaku.is_met(hand, ruleset, prevailing_wind, seat_wind, yakuman=yakuman): return False

        has_east, has_south, has_west, has_north = False, False, False, False

        for meld in hand.get_open_melds() + hand.get_hand_melds():
            if meld.is_pung() or meld.is_kong():
                tile = meld.get_tiles()[0]
                if tile == EAST:
                    has_east = True
                elif tile == SOUTH:
                    has_south = True
                elif tile == WEST:
                    has_west = True
                elif tile == NORTH:
                    has_north = True

        eye = hand.get_eye()
        if eye == EAST:
            has_east = True
        elif eye == SOUTH:
            has_south = True
        elif eye == WEST:
            has_west = True
        elif eye == NORTH:
            has_north = True

        return has_east and has_south and has_west and has_north
