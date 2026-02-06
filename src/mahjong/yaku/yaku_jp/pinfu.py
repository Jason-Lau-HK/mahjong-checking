from ...tiles import DRAGONS, ALL_TILES
from ...hand import Hand
from ..yaku import Yaku

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ...ruleset import Ruleset

class Pinfu(Yaku):

    yakuman: int = 0
    faan: int = 1
    faan_kuisagari: int = 1
    name: str = "平和"

    @staticmethod
    def is_met(hand: "Hand", ruleset: "Ruleset", prevailing_wind: int = 0, seat_wind: int = 0, *, yakuman: int = -1) -> bool:

        if not Yaku.is_met(hand, ruleset, prevailing_wind, seat_wind, yakuman=yakuman): return False
        if yakuman > 0: return False

        if hand.get_open_melds(): 
            return False
        if any(not meld.is_chow() for meld in hand.get_hand_melds()): 
            return False

        eye = hand.get_eye()
        if eye in DRAGONS or eye == prevailing_wind or eye == seat_wind:
            return False

        if hand.get_agari_tile() == -1:
            return False
        
        tiles = hand.get_all_tiles().copy()
        tiles.remove(hand.get_agari_tile())
        pre_hand = Hand()
        pre_hand.set_hand([], tiles, agari_kata=hand.get_agari_kata(), agari_tile=hand.get_agari_tile())
        calling: list[int] = []

        for tile in ALL_TILES: # Check waiting which tiles to ron/tsumo
            pre_hand_tiles = pre_hand.get_all_tiles()
            pre_hand_tiles.append(tile)

            repeated_tiles: set[int] = { t for t in pre_hand_tiles if pre_hand_tiles.count(t) > 1 }
            for eye in repeated_tiles:
                for _ in range(2): pre_hand_tiles.remove(eye)
                temp = Hand()
                temp.set_hand([], pre_hand_tiles.copy(), agari_kata=hand.get_agari_kata(), agari_tile=hand.get_agari_tile())
                if any(not hand.get_remaining_tiles() for hand in ruleset.convert_melds(temp, eye)):
                    calling.append(tile)
                for _ in range(2): pre_hand_tiles.append(eye)
            pre_hand_tiles.remove(tile)

        if len(calling) != 2:
            return False
        a, b = calling[0], calling[1]
        if a > b: a, b = b, a
        if a + 3 != b: return False

        for meld in hand.get_all_melds():
            if a == meld.get_tiles()[0] and b == meld.get_tiles()[2] + 1:
                return True
            elif b == meld.get_tiles()[1] and a == meld.get_tiles()[0] - 1:
                return True

        return False
