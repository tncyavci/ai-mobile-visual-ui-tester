import os
import sys
import numpy as np
from PIL import Image, ImageDraw
import streamlit as st

# Add project root to sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from inspector.cv_detector import ComputerVisionUIDetector, BoundingBox
from inspector.vision_agent import MultimodalVisionUIAgent
from reporter.bug_reporter import VisualBugReporter

st.set_page_config(
    page_title="AI Mobile UI Visual Bug Detector",
    page_icon="📱",
    layout="wide"
)

st.title("📱 AI Mobile UI Visual Bug Detector & Regression Agent")
st.markdown("""
**Automated Mobile UI Visual Inspection Engine (Computer Vision + Vision AI)**  
Detects UI overlap bugs, text clipping, contrast failures, and layout regression errors across mobile screens.
""")

st.sidebar.header("⚙️ Test Settings")
test_scenario = st.sidebar.selectbox(
    "Select Test Screen Scenario",
    ["Scenario A: Screen with Overlapping UI Bug", "Scenario B: Clean Compliant Layout"]
)
iou_threshold = st.sidebar.slider("IoU Overlap Sensitivity Threshold", min_value=0.05, max_value=0.50, value=0.15, step=0.05)

detector = ComputerVisionUIDetector(iou_threshold=iou_threshold)
agent = MultimodalVisionUIAgent(iou_threshold=iou_threshold)
reporter = VisualBugReporter()

with_bugs = "Overlapping" in test_scenario
img, boxes = detector.generate_synthetic_mobile_screen(with_bugs=with_bugs)
audit_res = agent.inspect_screen(img, boxes)

tab1, tab2 = st.tabs(["🔍 Visual Inspection & Bounding Boxes", "📋 Audit Report & Export"])

with tab1:
    st.subheader("Visual Bounding Box Overlay")
    col1, col2 = st.columns(2)

    with col1:
        st.write("**Original Screen Render**")
        st.image(img, use_column_width=True)

    with col2:
        st.write("**AI Defect Detection Overlay** (Red = Overlap Bug)")
        annotated_img = img.copy()
        draw = ImageDraw.Draw(annotated_img)

        anom_boxes = [a["bbox"] for a in audit_res["anomalies"]]
        for box in boxes:
            b_coords = (box.x1, box.y1, box.x2, box.y2)
            is_buggy = b_coords in anom_boxes
            outline_col = (255, 0, 0) if is_buggy else (0, 150, 255)
            width_line = 4 if is_buggy else 2
            
            draw.rectangle([box.x1, box.y1, box.x2, box.y2], outline=outline_col, width=width_line)
            draw.text((box.x1 + 5, box.y1 + 5), box.label, fill=outline_col)

        st.image(annotated_img, use_column_width=True)

    st.subheader("Inspection Metrics")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("UI Quality Score", f"{audit_res['quality_score']}/100")
    m2.metric("Overall Status", "🟢 PASSED" if audit_res["passed"] else "🔴 FAILED")
    m3.metric("Critical Overlaps", audit_res["critical_count"])
    m4.metric("Total UI Components", audit_res["total_components"])

with tab2:
    st.subheader("Markdown Bug Audit Report")
    md_report = reporter.generate_markdown_report(audit_res)
    st.markdown(md_report)
    
    st.subheader("JSON Audit Export")
    json_report = reporter.generate_json_report(audit_res)
    st.json(json_report)
