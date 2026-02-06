from ..yaku import Yaku

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ...hand import Hand
    from ...ruleset import Ruleset

class SuuankouTanki(Yaku):

    yakuman: int = 2
    faan: int = 26
    faan_kuisagari: int = 26
    name: str = "四暗刻単騎"

    @staticmethod
    def is_met(hand: "Hand", ruleset: "Ruleset", prevailing_wind: int = 0, seat_wind: int = 0, *, yakuman: int = -1) -> bool:

        if not Yaku.is_met(hand, ruleset, prevailing_wind, seat_wind, yakuman=yakuman): return False

        if hand.get_open_melds(): return False
        for meld in hand.get_hand_melds():
            if meld.is_chow(): # pungs and kongs are accepted
                return False
        return hand.get_agari_tile() == hand.get_eye()
