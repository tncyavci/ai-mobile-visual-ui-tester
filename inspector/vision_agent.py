from PIL import Image
from typing import List, Dict, Any
from inspector.cv_detector import ComputerVisionUIDetector, UIAnomaly, BoundingBox

class MultimodalVisionUIAgent:
    """
    Multimodal Vision AI Agent for inspecting mobile app screenshots,
    evaluating visual compliance, and scoring UI quality.
    """

    def __init__(self, iou_threshold: float = 0.15):
        self.cv_detector = ComputerVisionUIDetector(iou_threshold=iou_threshold)

    def inspect_screen(self, image: Image.Image, boxes: List[BoundingBox]) -> Dict[str, Any]:
        """Performs full visual inspection and returns visual audit results."""
        anomalies = self.cv_detector.detect_overlaps(boxes)
        
        critical_count = sum(1 for a in anomalies if a.severity == "CRITICAL")
        major_count = sum(1 for a in anomalies if a.severity == "MAJOR")
        minor_count = sum(1 for a in anomalies if a.severity == "MINOR")

        # Quality score out of 100
        quality_score = max(0, 100 - (critical_count * 30 + major_count * 15 + minor_count * 5))
        passed = critical_count == 0 and major_count == 0

        return {
            "image_size": image.size,
            "total_components": len(boxes),
            "total_anomalies": len(anomalies),
            "critical_count": critical_count,
            "major_count": major_count,
            "minor_count": minor_count,
            "quality_score": quality_score,
            "passed": passed,
            "anomalies": [
                {
                    "type": a.anomaly_type,
                    "severity": a.severity,
                    "description": a.description,
                    "bbox": (a.bbox.x1, a.bbox.y1, a.bbox.x2, a.bbox.y2)
                } for a in anomalies
            ]
        }
