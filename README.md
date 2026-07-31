# AI Mobile UI Visual Bug Detector & Regression Agent (`ai-mobile-visual-ui-tester`)

[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![FastMCP](https://img.shields.io/badge/FastMCP-Model_Context_Protocol-purple.svg)](https://modelcontextprotocol.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

An end-to-end **Automated Mobile UI Visual Inspection Engine & Regression Agent** built with Computer Vision, Multimodal Vision AI, and **FastMCP (Model Context Protocol)**.

Designed for automated mobile QA testing across React Native, Expo, Jetpack Compose, and SwiftUI apps, detecting UI component overlaps, text clipping, layout clipping, and WCAG contrast failures across device resolutions.

---

## 🎯 Problem & AI Solution

| Challenge | Manual QA Testing | AI Visual Inspection Agent |
| :--- | :--- | :--- |
| **Multi-Device Testing** | Slow manual inspection across 50+ device resolutions. | Automated IoU bounding box & Vision AI analysis in milliseconds. |
| **Overlap & Clipping** | Easy for human testers to miss subtle component overlaps. | Intersection over Union (IoU) overlap detection algorithms. |
| **Agentic Tooling** | Isolated test scripts. | FastMCP Tool Server allowing LLM agents to inspect screens automatically. |

---

## 🏗️ System Architecture

```
+-----------------------------------------------------------------------------------+
|                        Mobile Screen Render / Frame Ingestion                     |
|                   (React Native, Jetpack Compose, SwiftUI Screenshots)            |
+-----------------------------------------+-----------------------------------------+
                                          |
                                          v
+-----------------------------------------+-----------------------------------------+
|                  Computer Vision & Vision AI Inspection Engine                    |
|                  - ComputerVisionUIDetector (Bounding Box & IoU Overlaps)        |
|                  - MultimodalVisionUIAgent (Quality Score & Severity Ratings)    |
+-----------------------------------------+-----------------------------------------+
                                          |
                                          v
+-----------------------------------------+-----------------------------------------+
|                 FastMCP Model Context Protocol Tool Server                       |
|                 - Tool: inspect_ui_layout(boxes_data)                            |
|                 - Tool: generate_visual_audit(screen_image)                      |
+-----------------------------------------+-----------------------------------------+
                                          |
                                          v
+-----------------------------------------+-----------------------------------------+
|                  Streamlit Interactive Inspection Dashboard                       |
|                  - Red/Blue Bounding Box Defect Overlay                           |
|                  - Quality Score Gauge (0-100) & Exportable Markdown Audit        |
+-----------------------------------------------------------------------------------+
```

---

## 🚀 Quickstart Guide

### 1. Installation

```bash
git clone https://github.com/tncyavci/ai-mobile-visual-ui-tester.git
cd ai-mobile-visual-ui-tester
pip install -r requirements.txt
```

### 2. Run Automated Unit Tests

```bash
python3 -m pytest
```

### 3. Run CLI Inspection Test

```bash
python3 main.py
```

### 4. Launch Streamlit Visual Dashboard

```bash
python3 -m streamlit run dashboard/app.py
```

---

## 📄 License

Distributed under the MIT License.
