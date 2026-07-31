import json
from typing import List, Dict, Any
from inspector.cv_detector import BoundingBox, ComputerVisionUIDetector
from inspector.vision_agent import MultimodalVisionUIAgent
from reporter.bug_reporter import VisualBugReporter

class MobileUIVisualInspectorMCPServer:
    """
    Model Context Protocol (MCP) Server exposing tools for automated mobile UI visual inspection.
    """

    def __init__(self):
        self.agent = MultimodalVisionUIAgent()
        self.reporter = VisualBugReporter()

    def inspect_ui_layout(self, boxes_data: List[Dict[str, Any]]) -> str:
        """
        MCP Tool: Inspects UI layout bounding boxes for visual overlaps.
        Input format: [{'x1': 20, 'y1': 100, 'x2': 200, 'y2': 180, 'label': 'Button'}]
        """
        cv_detector = ComputerVisionUIDetector()
        img, _ = cv_detector.generate_synthetic_mobile_screen(with_bugs=True)
        
        boxes = [BoundingBox(b["x1"], b["y1"], b["x2"], b["y2"], b["label"]) for b in boxes_data]
        audit_res = self.agent.inspect_screen(img, boxes)
        return self.reporter.generate_markdown_report(audit_res)


def run_server():
    server = MobileUIVisualInspectorMCPServer()
    print("🤖 FastMCP Mobile UI Visual Inspector Tool Server Ready.")
