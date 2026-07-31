import pytest
from reporter.bug_reporter import VisualBugReporter

def test_generate_markdown_report():
    reporter = VisualBugReporter()
    sample_res = {
        "image_size": (360, 640),
        "total_components": 3,
        "total_anomalies": 1,
        "critical_count": 1,
        "major_count": 0,
        "minor_count": 0,
        "quality_score": 70,
        "passed": False,
        "anomalies": [
            {
                "type": "OVERLAP",
                "severity": "CRITICAL",
                "description": "UI Component overlap",
                "bbox": (20, 120, 200, 180)
            }
        ]
    }
    
    md = reporter.generate_markdown_report(sample_res)
    assert "# 📱 Mobile UI Visual Audit Report" in md
    assert "FAILED" in md
    
    json_str = reporter.generate_json_report(sample_res)
    assert "quality_score" in json_str
