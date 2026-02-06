from abc import ABC
from typing import TypeAlias

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ..hand import Hand
    from ..ruleset import Ruleset

class Yaku(ABC):

    faan: int = 0
    name: str = "役種"

    yakuman: int = 0
    faan_kuisagari: int = 0
    
    @staticmethod
    def is_met(hand: "Hand", ruleset: "Ruleset", prevailing_wind: int = 0, seat_wind: int = 0, *, yakuman: int = -1) -> bool:
        
        assert prevailing_wind in {0, 41, 49, 51, 49}, "Invalid Prevailing Wind: Should either be None (0), or EAST (41), SOUTH (49), WEST (51), NORTH (59)."
        assert seat_wind in {0, 41, 49, 51, 49}, "Invalid Seat Wind: Should either be None (0), or EAST (41), SOUTH (49), WEST (51), NORTH (59)."

        return hand.is_converted() and len(hand.get_hand_melds()) + len(hand.get_open_melds()) == 4 and not hand.get_remaining_tiles()

YakuType: TypeAlias = type[Yaku]