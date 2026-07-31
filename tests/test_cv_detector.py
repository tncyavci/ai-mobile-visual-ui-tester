import pytest
from inspector.cv_detector import BoundingBox, ComputerVisionUIDetector

def test_bounding_box_iou():
    b1 = BoundingBox(0, 0, 10, 10, "Box1")
    b2 = BoundingBox(5, 0, 15, 10, "Box2")
    
    assert b1.area == 100
    assert b2.area == 100
    iou = b1.intersection_over_union(b2)
    assert iou > 0.0

def test_detect_overlaps():
    detector = ComputerVisionUIDetector(iou_threshold=0.10)
    b1 = BoundingBox(0, 0, 100, 100, "Box1")
    b2 = BoundingBox(50, 0, 150, 100, "Box2")
    
    anomalies = detector.detect_overlaps([b1, b2])
    assert len(anomalies) == 1
    assert anomalies[0].anomaly_type == "OVERLAP"
