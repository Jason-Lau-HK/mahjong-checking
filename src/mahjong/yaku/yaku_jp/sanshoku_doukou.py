from ..yaku import Yaku

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ...hand import Hand
    from ...ruleset import Ruleset

class SanshokuDoukou(Yaku):

    yakuman: int = 0
    faan: int = 2
    faan_kuisagari: int = 2
    name: str = "三色同刻"

    @staticmethod
    def is_met(hand: "Hand", ruleset: "Ruleset", prevailing_wind: int = 0, seat_wind: int = 0, *, yakuman: int = -1) -> bool:

        if not Yaku.is_met(hand, ruleset, prevailing_wind, seat_wind, yakuman=yakuman): return False
        if yakuman > 0: return False

        counter: dict[int, int] = {}
        for meld in hand.get_all_melds():
            if not meld.is_chow(): 
                tile = meld.get_tiles()[0]
                if 11 <= tile <= 39:
                    suit: int = tile // 10
                    counter[suit] = counter.get(suit, 0) + 1

        return any(v >= 3 for v in counter.values())