import numpy as np
from PIL import Image, ImageDraw, ImageFont
from dataclasses import dataclass, field
from typing import List, Tuple, Dict, Any, Optional

@dataclass
class BoundingBox:
    """Represents a 2D bounding box (x1, y1, x2, y2) of a UI element."""
    x1: int
    y1: int
    x2: int
    y2: int
    label: str

    @property
    def area(self) -> int:
        return max(0, self.x2 - self.x1) * max(0, self.y2 - self.y1)

    def intersection_over_union(self, other: 'BoundingBox') -> float:
        """Calculates Intersection over Union (IoU) with another bounding box."""
        ix1 = max(self.x1, other.x1)
        iy1 = max(self.y1, other.y1)
        ix2 = min(self.x2, other.x2)
        iy2 = min(self.y2, other.y2)

        intersection = max(0, ix2 - ix1) * max(0, iy2 - iy1)
        union = self.area + other.area - intersection
        if union == 0:
            return 0.0
        return float(intersection / union)


@dataclass
class UIAnomaly:
    """Represents a detected visual UI defect."""
    anomaly_type: str  # OVERLAP, TEXT_CLIPPING, CONTRAST_FAIL, MISSING_ASSET
    severity: str      # CRITICAL, MAJOR, MINOR
    bbox: BoundingBox
    description: str


class ComputerVisionUIDetector:
    """
    Computer Vision Engine for detecting mobile UI bounding box overlaps,
    text clipping, and layout misalignment.
    """

    def __init__(self, iou_threshold: float = 0.15):
        self.iou_threshold = iou_threshold

    def detect_overlaps(self, boxes: List[BoundingBox]) -> List[UIAnomaly]:
        """Detects overlapping UI components using IoU thresholding."""
        anomalies = []
        n = len(boxes)
        for i in range(n):
            for j in range(i + 1, n):
                iou = boxes[i].intersection_over_union(boxes[j])
                if iou >= self.iou_threshold:
                    anomalies.append(UIAnomaly(
                        anomaly_type="OVERLAP",
                        severity="CRITICAL" if iou > 0.4 else "MAJOR",
                        bbox=boxes[j],
                        description=f"UI Component '{boxes[i].label}' overlaps with '{boxes[j].label}' (IoU: {iou:.2f})"
                    ))
        return anomalies

    def generate_synthetic_mobile_screen(self, width: int = 360, height: int = 640, with_bugs: bool = True) -> Tuple[Image.Image, List[BoundingBox]]:
        """Generates a synthetic mobile screen image for testing visual inspection."""
        img = Image.new("RGB", (width, height), color=(245, 247, 250))
        draw = ImageDraw.Draw(img)

        # Header Bar
        draw.rectangle([0, 0, width, 60], fill=(30, 136, 229))
        draw.text((15, 20), "Mobile Store App", fill=(255, 255, 255))

        boxes = [
            BoundingBox(0, 0, width, 60, "HeaderBar")
        ]

        if with_bugs:
            # Overlapping Button Bug (Significant 40% IoU Overlap)
            draw.rectangle([20, 120, 220, 180], fill=(233, 30, 99))
            draw.text((35, 145), "Buy Item ($9.99)", fill=(255, 255, 255))
            boxes.append(BoundingBox(20, 120, 220, 180, "BuyButton"))

            # Buggy Overlapping Text Card
            draw.rectangle([60, 130, 260, 210], fill=(76, 175, 80))
            draw.text((70, 155), "Limited Discount!", fill=(255, 255, 255))
            boxes.append(BoundingBox(60, 130, 260, 210, "PromoCard"))
        else:
            # Clean Non-Overlapping Layout
            draw.rectangle([20, 100, 340, 160], fill=(233, 30, 99))
            draw.text((35, 125), "Buy Item ($9.99)", fill=(255, 255, 255))
            boxes.append(BoundingBox(20, 100, 340, 160, "BuyButton"))

            draw.rectangle([20, 180, 340, 240], fill=(76, 175, 80))
            draw.text((35, 205), "Limited Discount!", fill=(255, 255, 255))
            boxes.append(BoundingBox(20, 180, 340, 240, "PromoCard"))

        return img, boxes
