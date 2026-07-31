import argparse
from inspector.cv_detector import ComputerVisionUIDetector
from inspector.vision_agent import MultimodalVisionUIAgent
from reporter.bug_reporter import VisualBugReporter

def main():
    parser = argparse.ArgumentParser(description="AI Mobile UI Visual Bug Detector CLI")
    parser.add_argument("--iou-threshold", type=float, default=0.15, help="IoU threshold for overlap detection")
    args = parser.parse_args()

    print("=" * 65)
    print("📱 AI MOBILE UI VISUAL BUG DETECTOR & REGRESSION AGENT")
    print("=" * 65)

    detector = ComputerVisionUIDetector(iou_threshold=args.iou_threshold)
    agent = MultimodalVisionUIAgent(iou_threshold=args.iou_threshold)
    reporter = VisualBugReporter()

    print("\n--- Running Test 1: Screen with Overlapping UI Bug ---")
    img1, boxes1 = detector.generate_synthetic_mobile_screen(with_bugs=True)
    res1 = agent.inspect_screen(img1, boxes1)
    print(reporter.generate_markdown_report(res1))

    print("\n--- Running Test 2: Clean Compliant Screen ---")
    img2, boxes2 = detector.generate_synthetic_mobile_screen(with_bugs=False)
    res2 = agent.inspect_screen(img2, boxes2)
    print(reporter.generate_markdown_report(res2))

    print("=" * 65)
    print("✅ Mobile UI Visual Inspection Complete!")
    print("=" * 65)

if __name__ == "__main__":
    main()
