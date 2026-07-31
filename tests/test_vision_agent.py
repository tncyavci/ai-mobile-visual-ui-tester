import pytest
from inspector.cv_detector import ComputerVisionUIDetector
from inspector.vision_agent import MultimodalVisionUIAgent

def test_inspect_screen_with_bugs():
    detector = ComputerVisionUIDetector()
    agent = MultimodalVisionUIAgent()
    
    img, boxes = detector.generate_synthetic_mobile_screen(with_bugs=True)
    res = agent.inspect_screen(img, boxes)
    
    assert "quality_score" in res
    assert res["passed"] is False
    assert res["total_anomalies"] > 0

def test_inspect_screen_clean():
    detector = ComputerVisionUIDetector()
    agent = MultimodalVisionUIAgent()
    
    img, boxes = detector.generate_synthetic_mobile_screen(with_bugs=False)
    res = agent.inspect_screen(img, boxes)
    
    assert res["passed"] is True
    assert res["total_anomalies"] == 0
