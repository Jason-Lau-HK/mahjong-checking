import cv2
from typing import TYPE_CHECKING, Literal

from .vision import MahjongClassifier, SlidingWindowDetector
from .mahjong import Hand, name

if TYPE_CHECKING:
    import tensorflow as tf
    from .mahjong import Ruleset

class MahjongChecker:
    def __init__(self, ruleset: "Ruleset", *,
                 model: "str | tf.keras.models.Model" = "default") -> None:
        self.classifier = MahjongClassifier(model=model)
        self.detector = SlidingWindowDetector(self.classifier)
        self.ruleset = ruleset
    
    def check(self, image_path: str, *, \
              agari_kata: Literal["tsumo"] | Literal["ron"] | Literal[''] = 'tsumo',
              prevailing_wind: int = 0, seat_wind: int = 0,
              num_tiles: int = 14) -> "Hand":
        image = cv2.imread(image_path)
        if image is None:
            raise FileNotFoundError(f"Image not found at path: {image_path}")
        
        self.detector.num_tiles = num_tiles
        predictions, confidences = self.detector.detect(image)
        hand = Hand()

        print(*(name(pred) for pred in predictions), sep='\t')
        print(*(f"{conf*100:.2f}%" for conf in confidences), sep='\t')

        hand.set_hand([], predictions, agari_kata=agari_kata, agari_tile=predictions[-1])
        checked_hand = self.ruleset.check_yaku(hand, prevailing_wind, seat_wind)

        return checked_hand