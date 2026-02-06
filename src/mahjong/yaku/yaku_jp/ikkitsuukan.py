from ..yaku import Yaku
from ...meld import Meld

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ...hand import Hand
    from ...ruleset import Ruleset

class Ikkitsuukan(Yaku):

    yakuman: int = 0
    faan: int = 2
    faan_kuisagari: int = 1
    name: str = "一気通貫"

    @staticmethod
    def is_met(hand: "Hand", ruleset: "Ruleset", prevailing_wind: int = 0, seat_wind: int = 0, *, yakuman: int = -1) -> bool:

        if not Yaku.is_met(hand, ruleset, prevailing_wind, seat_wind, yakuman=yakuman): return False
        if yakuman > 0: return False

        pinzu = Meld([11, 12, 13]) in hand.get_all_melds() \
                and Meld([14, 15, 16]) in hand.get_all_melds() \
                and Meld([17, 18, 19]) in hand.get_all_melds()
        sohzu = Meld([21, 22, 23]) in hand.get_all_melds() \
                and Meld([24, 25, 26]) in hand.get_all_melds() \
                and Meld([27, 28, 29]) in hand.get_all_melds()
        manzu = Meld([31, 32, 33]) in hand.get_all_melds() \
                and Meld([34, 35, 36]) in hand.get_all_melds() \
                and Meld([37, 38, 39]) in hand.get_all_melds()

        return pinzu or sohzu or manzu