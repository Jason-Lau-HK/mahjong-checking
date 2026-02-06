from ...tiles import ORPHANS
from ..yaku import Yaku

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ...hand import Hand
    from ...ruleset import Ruleset

class Kokushimusou13Machi(Yaku):

    yakuman: int = 2
    faan: int = 26
    faan_kuisagari: int = 26
    name: str = "国士無双十三面待ち"

    @staticmethod
    def is_met(hand: "Hand", ruleset: "Ruleset", prevailing_wind: int = 0, seat_wind: int = 0, *, yakuman: int = -1) -> bool:

        # if not Yaku.is_met(hand, ruleset, prevailing_wind, seat_wind, yakuman=yakuman): return False
        assert prevailing_wind in {0, 41, 49, 51, 49}, "Invalid Prevailing Wind: Should either be None (0), or EAST (41), SOUTH (49), WEST (51), NORTH (59)."
        assert seat_wind in {0, 41, 49, 51, 49}, "Invalid Seat Wind: Should either be None (0), or EAST (41), SOUTH (49), WEST (51), NORTH (59)."

        if not hand.is_converted(): return False

        if len(hand.get_open_melds()) != 0: return False
        if len(hand.get_hand_melds()) != 0: return False
        if len(hand.get_all_tiles()) != 14: return False

        tileset: set[int] = set(hand.get_all_tiles())

        return tileset == ORPHANS