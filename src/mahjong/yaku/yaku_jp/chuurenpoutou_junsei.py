from ...tiles import ONE_P, NINE_P, ONE_S, NINE_S, ONE_M, NINE_M
from ..yaku import Yaku

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ...hand import Hand
    from ...ruleset import Ruleset

class ChuurenpoutouJunsei(Yaku):

    yakuman: int = 2
    faan: int = 26
    faan_kuisagari: int = 26
    name: str = "純正九蓮宝燈"

    @staticmethod
    def is_met(hand: "Hand", ruleset: "Ruleset", prevailing_wind: int = 0, seat_wind: int = 0, *, yakuman: int = -1) -> bool:

        if not Yaku.is_met(hand, ruleset, prevailing_wind, seat_wind, yakuman=yakuman): return False

        if len(hand.get_open_melds()) > 0: return False
        if len(hand.get_all_tiles()) != 14: return False
        if len(hand.get_hand_melds()) != 4: return False
        
        eye = hand.get_eye()
        hand_tiles = hand.get_all_tiles()
        hand_count = {}
        if ONE_P <= eye <= NINE_P:
            hand_count = { tile - ONE_P: hand_tiles.count(tile) for tile in hand_tiles }
        elif ONE_S <= eye <= NINE_S:
            hand_count = { tile - ONE_S: hand_tiles.count(tile) for tile in hand_tiles }
        elif ONE_M <= eye <= NINE_M:
            hand_count = { tile - ONE_M: hand_tiles.count(tile) for tile in hand_tiles }
        else:
            return False

        return hand_count == { 0: 3, 1: 1, 2: 1, 3: 1, 4: 1, 5: 1, 6: 1, 7: 1, 8: 3 }
