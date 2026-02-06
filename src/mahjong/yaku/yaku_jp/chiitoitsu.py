from ..yaku import Yaku

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ...hand import Hand
    from ...ruleset import Ruleset

class Chiitoitsu(Yaku):

    yakuman: int = 0
    faan: int = 2
    faan_kuisagari: int = 2
    name: str = "七対子"

    @staticmethod
    def is_met(hand: "Hand", ruleset: "Ruleset", prevailing_wind: int = 0, seat_wind: int = 0, *, yakuman: int = -1) -> bool:

        assert prevailing_wind in {0, 41, 49, 51, 49}, "Invalid Prevailing Wind: Should either be None (0), or EAST (41), SOUTH (49), WEST (51), NORTH (59)."
        assert seat_wind in {0, 41, 49, 51, 49}, "Invalid Seat Wind: Should either be None (0), or EAST (41), SOUTH (49), WEST (51), NORTH (59)."

        if not hand.is_converted(): return False
        if yakuman > 0: return False

        counter: dict[int, int] = {}

        for tile in hand.get_all_tiles():
            counter[tile] = counter.get(tile, 0) + 1
        
        return len(counter) == 7 and all(count == 2 for count in counter.values())
