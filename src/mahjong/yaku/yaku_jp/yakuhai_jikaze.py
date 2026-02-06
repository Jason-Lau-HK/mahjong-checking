from ..yaku import Yaku

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ...hand import Hand
    from ...ruleset import Ruleset

class YakuhaiJikaze(Yaku):

    yakuman: int = 0
    faan: int = 1
    faan_kuisagari: int = 1
    name: str = "役牌（自風）"

    @staticmethod
    def is_met(hand: "Hand", ruleset: "Ruleset", prevailing_wind: int = 0, seat_wind: int = 0, *, yakuman: int = -1) -> bool:

        if not Yaku.is_met(hand, ruleset, prevailing_wind, seat_wind, yakuman=yakuman): return False
        if yakuman > 0: return False

        if (seat_wind == 0):
            return False
        else:
            for meld in hand.get_all_melds():
                if meld.is_pung() or meld.is_kong():
                    if meld.get_tiles()[0] == seat_wind:
                        return True
        return False