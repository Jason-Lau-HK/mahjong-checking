from ..yaku import Yaku

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ...hand import Hand
    from ...ruleset import Ruleset

class Chiniisou(Yaku):

    yakuman: int = 0
    faan: int = 6
    faan_kuisagari: int = 5
    name: str = "清一色"

    @staticmethod
    def is_met(hand: "Hand", ruleset: "Ruleset", prevailing_wind: int = 0, seat_wind: int = 0, *, yakuman: int = -1) -> bool:

        if not Yaku.is_met(hand, ruleset, prevailing_wind, seat_wind, yakuman=yakuman): return False
        if yakuman > 0: return False

        all_melds = hand.get_all_melds()

        match (hand.get_eye() // 10):
            case 1:
                return all(meld.is_pinzu() for meld in all_melds)
            case 2:
                return all(meld.is_sohzu() for meld in all_melds)
            case 3:
                return all(meld.is_manzu() for meld in all_melds)
            case _:
                return False