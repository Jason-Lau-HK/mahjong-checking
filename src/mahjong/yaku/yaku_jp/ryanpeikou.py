from ..yaku import Yaku

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ...hand import Hand
    from ...ruleset import Ruleset
    from ...meld import Meld

class Ryanpeikou(Yaku):

    yakuman: int = 0
    faan: int = 3
    faan_kuisagari: int = 3
    name: str = "二盃口"

    @staticmethod
    def is_met(hand: "Hand", ruleset: "Ruleset", prevailing_wind: int = 0, seat_wind: int = 0, *, yakuman: int = -1) -> bool:

        if not Yaku.is_met(hand, ruleset, prevailing_wind, seat_wind, yakuman=yakuman): return False
        if yakuman > 0: return False

        counter: dict["Meld", int] = {}
        for meld in hand.get_hand_melds():
            if meld in counter:
                counter[meld] += 1
            else:
                counter[meld] = 1
        
        return sum(int(v >= 2) for v in counter.values()) >= 2