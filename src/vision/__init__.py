"""Mahjong detector and classifier"""

from .classifier import MahjongClassifier
from .detector import SlidingWindowDetector

__all__ = [
    "MahjongClassifier",
    
    "SlidingWindowDetector"
]