from ...tiles import PINZU, SOHZU, MANZU, ONE_P, NINE_P, ONE_S, NINE_S, ONE_M, NINE_M
from ..yaku import Yaku

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ...hand import Hand
    from ...ruleset import Ruleset

class Chuurenpoutou(Yaku):

    yakuman: int = 1
    faan: int = 13
    faan_kuisagari: int = 13
    name: str = "九蓮宝燈"

    @staticmethod
    def is_met(hand: "Hand", ruleset: "Ruleset", prevailing_wind: int = 0, seat_wind: int = 0, *, yakuman: int = -1) -> bool:

        if not Yaku.is_met(hand, ruleset, prevailing_wind, seat_wind, yakuman=yakuman): return False

        if len(hand.get_open_melds()) > 0: return False
        if len(hand.get_all_tiles()) != 14: return False
        if len(hand.get_hand_melds()) != 4: return False

        tileset: set[int] = set(hand.get_all_tiles())
        count: dict[int, int] = { k: hand.get_all_tiles().count(k) for k in tileset }
        start, end = -1, -1
        if (tileset == PINZU):
            start, end = ONE_P, NINE_P
        elif (tileset == SOHZU):
            start, end = ONE_S, NINE_S
        elif (tileset == MANZU):
            start, end = ONE_M, NINE_M
        else: return False

        for i in range(start, end+1): 
            if count[i] == 1: count.pop(i)
            else: count[i] -= 1

        one = count.get(start, 0)
        nine = count.get(end, 0)

        if len(count) == 2:
            return ( (one == 2 and nine == 3) or (one == 3 and nine == 2) )
        elif len(count) == 3:
            return one == 2 and nine == 2
        else:
            return False