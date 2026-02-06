from ...tiles import ORPHANS
from ..yaku import Yaku

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ...hand import Hand
    from ...ruleset import Ruleset

class HonchanTaiyaochuu(Yaku):

    yakuman: int = 0
    faan: int = 2
    faan_kuisagari: int = 1
    name: str = "混全帯么九"

    @staticmethod
    def is_met(hand: "Hand", ruleset: "Ruleset", prevailing_wind: int = 0, seat_wind: int = 0, *, yakuman: int = -1) -> bool:

        if not Yaku.is_met(hand, ruleset, prevailing_wind, seat_wind, yakuman=yakuman): return False
        if yakuman > 0: return False

        for meld in hand.get_all_melds():
            if all(tile not in meld.get_tiles() for tile in ORPHANS):
                return False
            
        return hand.get_eye() in ORPHANS