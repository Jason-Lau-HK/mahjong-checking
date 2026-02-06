from ...tiles import RED, GREEN, WHITE
from ..yaku import Yaku

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ...hand import Hand
    from ...ruleset import Ruleset

class Shousangen(Yaku):

    yakuman: int = 0
    faan: int = 2
    faan_kuisagari: int = 2
    name: str = "小三元"

    @staticmethod
    def is_met(hand: "Hand", ruleset: "Ruleset", prevailing_wind: int = 0, seat_wind: int = 0, *, yakuman: int = -1) -> bool:

        if not Yaku.is_met(hand, ruleset, prevailing_wind, seat_wind, yakuman=yakuman): return False
        if yakuman > 0: return False

        has_red, has_green, has_white = False, False, False

        for meld in hand.get_all_melds():
            if meld.is_chow(): continue
            tile = meld.get_tiles()[0]
            if tile == RED:
                has_red = True
            elif tile == GREEN:
                has_green = True
            elif tile == WHITE:
                has_white = True
        
        eye = hand.get_eye()
        if eye == RED:
            has_red = True
        elif eye == GREEN:
            has_green = True
        elif eye == WHITE:
            has_white = True
                
        return has_red and has_green and has_white