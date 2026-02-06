from ..yaku import Yaku

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ...hand import Hand
    from ...ruleset import Ruleset

class Suukantsu(Yaku):

    yakuman: int = 1
    faan: int = 13
    faan_kuisagari: int = 13
    name: str = "四槓子"

    @staticmethod
    def is_met(hand: "Hand", ruleset: "Ruleset", prevailing_wind: int = 0, seat_wind: int = 0, *, yakuman: int = -1) -> bool:

        if not Yaku.is_met(hand, ruleset, prevailing_wind, seat_wind, yakuman=yakuman): return False
            
        # return all(meld.is_kong() for meld in hand.get_all_melds())
        return sum(int(meld.is_kong()) for meld in hand.get_all_melds()) >= 4