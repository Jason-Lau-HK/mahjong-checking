from ..yaku import Yaku

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ...hand import Hand
    from ...ruleset import Ruleset

class MenzenchinTsumohou(Yaku):

    yakuman: int = 0
    faan: int = 1
    faan_kuisagari: int = 1
    name: str = "門前清自摸和"

    @staticmethod
    def is_met(hand: "Hand", ruleset: "Ruleset", prevailing_wind: int = 0, seat_wind: int = 0, *, yakuman: int = -1) -> bool:

        if not Yaku.is_met(hand, ruleset, prevailing_wind, seat_wind, yakuman=yakuman): return False
        if yakuman > 0: return False

        return hand.get_agari_kata() == 'tsumo' and not hand.get_open_melds()