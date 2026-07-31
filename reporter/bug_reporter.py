import json
from typing import Dict, Any

class VisualBugReporter:
    """Generates structured Markdown and JSON visual bug audit reports for mobile UI testing."""

    def generate_markdown_report(self, audit_result: Dict[str, Any]) -> str:
        """Formats visual audit results into a detailed Markdown report."""
        status_badge = "🟢 PASSED" if audit_result["passed"] else "🔴 FAILED"
        
        md = []
        md.append("# 📱 Mobile UI Visual Audit Report")
        md.append(f"**Status:** {status_badge} | **Quality Score:** {audit_result['quality_score']}/100\n")
        
        md.append("## 📊 Summary Metrics")
        md.append(f"- **Screen Dimensions:** {audit_result['image_size'][0]}x{audit_result['image_size'][1]} px")
        md.append(f"- **Total UI Components Tested:** {audit_result['total_components']}")
        md.append(f"- **Total Visual Anomalies:** {audit_result['total_anomalies']}")
        md.append(f"- **Critical Defects:** {audit_result['critical_count']}")
        md.append(f"- **Major Defects:** {audit_result['major_count']}")
        md.append(f"- **Minor Defects:** {audit_result['minor_count']}\n")

        md.append("## 🚨 Detected Visual Anomalies")
        if not audit_result["anomalies"]:
            md.append("✅ No visual overlaps, text clipping, or contrast defects detected.")
        else:
            for idx, anomaly in enumerate(audit_result["anomalies"], 1):
                severity_icon = "🔴" if anomaly["severity"] == "CRITICAL" else "🟡"
                md.append(f"### {idx}. {severity_icon} [{anomaly['severity']}] {anomaly['type']}")
                md.append(f"- **Description:** {anomaly['description']}")
                md.append(f"- **Bounding Box (x1, y1, x2, y2):** `{anomaly['bbox']}`\n")

        return "\n".join(md)

    def generate_json_report(self, audit_result: Dict[str, Any]) -> str:
        """Returns JSON formatted audit string."""
        return json.dumps(audit_result, indent=2)
