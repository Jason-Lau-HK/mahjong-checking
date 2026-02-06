from ..yaku import Yaku

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ...hand import Hand
    from ...ruleset import Ruleset

class Honiisou(Yaku):

    yakuman: int = 0
    faan: int = 3
    faan_kuisagari: int = 2
    name: str = "混一色"

    @staticmethod
    def is_met(hand: "Hand", ruleset: "Ruleset", prevailing_wind: int = 0, seat_wind: int = 0, *, yakuman: int = -1) -> bool:

        if not Yaku.is_met(hand, ruleset, prevailing_wind, seat_wind, yakuman=yakuman): return False
        if yakuman > 0: return False

        suit: int = 0

        if (11 <= hand.get_eye() <= 39): # the eye is not honors
            suit = hand.get_eye() // 10
        
        for meld in hand.get_all_melds():
            if meld.is_honors():
                continue
            match (suit):
                case 0:
                    suit = meld.get_suit()
                case 1:
                    if not meld.is_pinzu():
                        return False
                case 2:
                    if not meld.is_sohzu():
                        return False
                case 3:
                    if not meld.is_manzu():
                        return False
                case _:
                    raise ValueError(f"HalfFlush::is_met(): variable `suit` has invalid value: {suit}")
        
        return suit != 0