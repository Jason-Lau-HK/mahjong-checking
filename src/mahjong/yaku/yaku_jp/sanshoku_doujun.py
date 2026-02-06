from ..yaku import Yaku

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ...hand import Hand
    from ...ruleset import Ruleset

class SanshokuDoujun(Yaku):

    yakuman: int = 0
    faan: int = 2
    faan_kuisagari: int = 1
    name: str = "三色同順"

    @staticmethod
    def is_met(hand: "Hand", ruleset: "Ruleset", prevailing_wind: int = 0, seat_wind: int = 0, *, yakuman: int = -1) -> bool:

        if not Yaku.is_met(hand, ruleset, prevailing_wind, seat_wind, yakuman=yakuman): return False
        if yakuman > 0: return False

        counter: dict[int, tuple[bool, bool, bool]] = {}

        for meld in hand.get_all_melds():
            if meld.is_chow():
                tile = meld.get_tiles()[0]
                if 11 <= tile <= 39:
                    suit = tile // 10
                    number = tile % 10
                    b1, b2, b3 = counter.get(number, (False, False, False))
                    if suit == 1:
                        counter[number] = (True, b2, b3)
                    elif suit == 2:
                        counter[number] = (b1, True, b3)
                    elif suit == 3:
                        counter[number] = (b1, b2, True)

        return any(v == (True, True, True) for v in counter.values())