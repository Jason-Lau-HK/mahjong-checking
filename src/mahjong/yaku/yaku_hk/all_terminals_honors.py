from ...tiles import TERMINALS, HONORS
from ..yaku import Yaku

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ...hand import Hand
    from ...ruleset import Ruleset

class AllTerminalsHonors(Yaku):

    faan: int = 4
    name: str = "花么九"

    @staticmethod
    def is_met(hand: "Hand", ruleset: "Ruleset", prevailing_wind: int = 0, seat_wind: int = 0, *, yakuman: int = -1) -> bool:

        if not Yaku.is_met(hand, ruleset, prevailing_wind, seat_wind, yakuman=yakuman): return False

        for meld in hand.get_all_melds():
            for tile in meld.get_tiles():
                if not (tile in TERMINALS or tile in HONORS):
                    return False
        eye = hand.get_eye()
        return eye in TERMINALS or eye in HONORS