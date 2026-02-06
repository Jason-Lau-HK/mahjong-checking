"""Mahjong hand analysis and yaku checking library."""

from . import tiles
from .tiles import *
from .hand import Hand
from .meld import Meld
from .yaku.yaku import YakuType

from .yaku import yaku_hk, yaku_jp

from .ruleset import Ruleset, Ruleset_HK, Ruleset_JP

__all__ = [
    "tiles",
    "Hand",
    "Meld", 

    "YakuType",

    "yaku_hk",
    "yaku_jp",
    
    "Ruleset",
    "Ruleset_HK",
    "Ruleset_JP"
]

__version__ = "0.1.0"
__author__ = "Jason Lau"
__description__ = "Mahjong hand analysis and yaku checking library"