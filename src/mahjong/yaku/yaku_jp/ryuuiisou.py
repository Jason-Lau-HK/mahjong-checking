from ...tiles import TWO_S, THREE_S, FOUR_S, SIX_S, EIGHT_S, GREEN
from ..yaku import Yaku

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ...hand import Hand
    from ...ruleset import Ruleset

class Ryuuiisou(Yaku):

    yakuman: int = 1
    faan: int = 13
    faan_kuisagari: int = 13
    name: str = "緑一色"

    @staticmethod
    def is_met(hand: "Hand", ruleset: "Ruleset", prevailing_wind: int = 0, seat_wind: int = 0, *, yakuman: int = -1) -> bool:

        if not Yaku.is_met(hand, ruleset, prevailing_wind, seat_wind, yakuman=yakuman): return False

        greens = { TWO_S, THREE_S, FOUR_S, SIX_S, EIGHT_S, GREEN }

        for meld in hand.get_all_melds():
            for tile in meld.get_tiles():
                if tile not in greens:
                    return False
                
        return hand.get_eye() in greens