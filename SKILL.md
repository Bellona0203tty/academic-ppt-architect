---
name: academic-ppt-architect
description: Design and generate academic and policy presentation decks, slide outlines, editable vector diagrams, and speaker scripts tailored for Peking Union Medical College (PUMC) style workflows. Use when the user asks to create, structure, or refine PPT slides for course presentations, research group trainings, or thesis proposal/mid-term defenses.
---

# Academic PPT Architect

A specialized workflow for designing rigorous, visually structured academic and health policy presentations with editable vector charts, standardized typography, and scenario-specific narrative structures.

## When to Use

- The user requests a PPT outline, slide deck content, or slide redesign for academic or policy presentations.
- The user specifies or implies one of three presentation contexts: course presentation (课程汇报), research group training (课题组培训), or thesis proposal/mid-term defense (开题/中期答辩).
- The user asks to turn literature reviews, policy documents, or research scripts into structured slides with editable diagrams and speaker notes.

## Step 1: Scenario & Theme Routing

Before drafting slide content, identify the presentation scenario and color theme. If not explicitly specified by the user, briefly ask for their preference (or propose the best default match) alongside the initial structural outline:

1. **Scenario Modes (Structural Focus):**
   - **Course Presentation (课程汇报, 10-15 min):** Focus on problem framing, theoretical/conceptual mechanisms, international or literature comparisons, and critical reflections (3-4 core sections, high conceptual density, minimal body text).
   - **Research Group Training (课题组培训, 45-90 min):** Focus on policy evolution, real-world service challenges, multi-dimensional governance/integration mechanisms, deep-dive domestic and international case studies, and implementation/evaluation pathways (5-6 structured modules).
   - **Proposal / Mid-Term Defense (开题/中期答辩, 15-20 min):** Focus on research background and problem statement, literature review and research gaps, research objectives and technical roadmap, methodology and data cleaning (plus preliminary empirical findings for mid-term), and timeline/expected outputs.

2. **Color Themes (Pure White Background + Accent):**
   - **PUMC Red (协和红):** Deep crimson primary accent (`#990000`) on pure white background. Ideal for formal defenses and institutional reports.
   - **PUMC Green (协和绿):** Classic academic dark green primary accent (`#1B5E20`) on pure white background. Ideal for research group trainings and health policy lectures.
   - **Light Blue (淡蓝色):** Clean, modern sky/slate blue primary accent (`#1E4E8C`) on pure white background. Ideal for course presentations and international comparisons.

## Step 2: Three-Stage Collaborative Workflow

Follow a strict three-stage workflow to avoid wasted effort and ensure structural alignment:

1. **Stage 1 - Slide Blueprint (逐页结构大纲):**
   - Output a page-by-page plan specifying: Slide Number, Section Tag, Conclusion-Style Slide Title, Core Bullet Points, and Planned Visual/Chart Type.
   - Wait for user confirmation or adjustment before generating full slide details.
2. **Stage 2 - Slide Content & Editable Diagrams (逐页文案与可编辑图表):**
   - Generate concise, high-signal slide text (strictly avoiding dense text walls).
   - Provide editable vector chart implementations (`python-pptx` scripts using `scripts/ppt_base_engine.py` or SVG code) so all shapes, nodes, and text labels can be freely moved and edited in PowerPoint.
3. **Stage 3 - Speaker Script (配套口播逐字稿):**
   - Upon request or alongside finalized slides, generate natural, academic speaker notes matched to the target duration and audience tone.

## Step 3: Visual, Typography & Anti-AI-Cliché Rules

Apply these formatting rules consistently across every slide:

- **Typography:** Strictly pair `微软雅黑` (Microsoft YaHei) for all Chinese text with `Times New Roman` for all English text, numbers, and statistical notation (e.g., *N*, *P* < 0.05).
- **Breadcrumb Progress Bar:** Place a clean progress breadcrumb bar in the top-right corner of every content slide, highlighting the active section and muting inactive sections.
- **No AI Takeaway Boxes:** Never add repetitive bottom summary boxes or "Core Insight / Key Takeaway" callout strips at the bottom of slides.
- **Restrained Closing Slide:** Keep the ending slide clean and academic (acknowledgment or discussion prompt only). Never include unrelated group photos or decorative clutter.
- **Zero Overlap & Balanced Proportions:** Ensure all generated diagrams maintain clean margins, aligned shapes, and zero text overlap or clipping.

## Step 4: Mandatory Visualization Mapping (Comparative & Logical)

Every chart or diagram must enforce visual comparison and clear internal logic rather than plain text tables or generic box-and-arrow grids:

- **Time & Evolution (政策演进 / 研究进度 / 历史跨度):** Always use a structured **Timeline (时间轴)** marking exact years, key policy documents/milestones, and stage transitions.
- **Multi-Party or Multi-Dimensional Comparison (多国对比 / 多案例比较 / 指标强弱):** Replace dense text comparison tables with **Heatmaps (热力图)** or **Radar Charts (雷达图)** to highlight comparative strengths, gaps, and pattern differences.
- **Mechanisms & Frameworks (理论机制 / 治理模式 / 整合路径):** Use structured logical diagrams such as **Concentric Circles (同心圆)**, **Radial Networks (辐射网状图)**, **Multi-Layer Axis Models (层轴耦合图)**, or **Swimlane Flowcharts (泳道流程图)** with clear directional causality and hierarchy.
- **Empirical & Literature Screening (文献筛选 / 实证路径 / 数据对比):** Use **PRISMA Flowcharts**, **Path Coefficient Diagrams**, or **Grouped Comparison Charts** with accurate sample sizes and statistical annotations.
