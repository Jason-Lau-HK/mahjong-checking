from ..yaku import Yaku

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ...hand import Hand
    from ...ruleset import Ruleset

class Sanankou(Yaku):

    yakuman: int = 0
    faan: int = 2
    faan_kuisagari: int = 2
    name: str = "三暗刻"

    @staticmethod
    def is_met(hand: "Hand", ruleset: "Ruleset", prevailing_wind: int = 0, seat_wind: int = 0, *, yakuman: int = -1) -> bool:

        if not Yaku.is_met(hand, ruleset, prevailing_wind, seat_wind, yakuman=yakuman): return False
        if yakuman > 0: return False

        return sum(meld.is_kong() for meld in hand.get_hand_melds()) >= 3
