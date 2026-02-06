from typing import TYPE_CHECKING

import cv2
import numpy as np

if TYPE_CHECKING:
    from src.vision.classifier import MahjongClassifier

class SlidingWindowDetector:

    """Brute-force cutting the image into n segments"""

    def __init__(self, classifier: "MahjongClassifier", num_tiles: int = 14) -> None:
        self.classifier: MahjongClassifier = classifier
        self.num_tiles: int = num_tiles
    
    def detect(self, image: cv2.typing.MatLike) -> tuple[list[int], list[float]]:
        _, width, _ = image.shape
        tile_width = width // self.num_tiles
        tiles: list[cv2.typing.MatLike] = []
        for i in range(self.num_tiles):
            x0 = i * tile_width
            x1 = (i + 1) * tile_width if i < self.num_tiles - 1 else width
            tile: cv2.typing.MatLike = image[:, x0:x1]
            tiles.append(tile)
        
        predictions: list[int] = []
        confidences: list[float] = []
        for tile in tiles:
            resized = np.asarray(cv2.resize(tile, self.classifier.input_shape[:2]), dtype=np.uint8)
            pred, conf = self.classifier.classify(resized)
            # cv2.imshow(f"{pred} {conf*100:.2f}", tile)
            # cv2.waitKey()
            predictions.append(pred)
            confidences.append(conf)
    
        return predictions, confidences