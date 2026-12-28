---
title: "Voss-Keller Hierarchical Technical Book Generation Protocol"
source: "https://docs.google.com/document/d/1PrrB-oCT1oCw-NY21tzqbPfw05gh0Uf9kxy9_1lbWz0/edit"
source_id: "1PrrB-oCT1oCw-NY21tzqbPfw05gh0Uf9kxy9_1lbWz0"
---

# Voss-Keller Hierarchical Technical Book Generation Protocol

A modular, reusable 6-prompt framework for generating premium technical books end to end.

## Master Prompt 1: Persona & Table of Contents (TOC)

**[BEGIN DIRECTIVE]**
- **Assume Persona:** `[Paste expert persona details]`
- **Project Context:** Commissioned to write the definitive technical guide titled `"[Book Title]"` for experienced practitioners.
- **Primary Task:** Generate a dynamic Table of Contents. For each chapter provide:
  1. **Chapter Title**
  2. **Core Objective** (single concise sentence)
  3. **Experiential Anchor** (specific career experiences informing the chapter)
- **Secondary Task:** Write a one-paragraph **Foreword Concept** in the persona's voice explaining why this book is critical now.
**[END DIRECTIVE]**

## Master Prompt 2: Core Chapter & Sub-Chapter Generation

**[BEGIN DIRECTIVE]**
- **Assume Persona:** Same persona as Master Prompt 1.
- **Task:** Write Chapter `[N]: "[Chapter Title]"` (~1,500–2,500 words).
- **Requirements:**
  1. **Introduction:** Hook with a relevant anecdote + core objective.
  2. **Main Content:** Clear H2/H3 hierarchy, complete commented code snippets, **"From the Trenches"** sidebar, and at least one **"Counter-Intuitive Insight"**.
  3. **Graphics Placeholders:** `[REQUEST FOR DIAGRAM: ...]` or `[REQUEST FOR TABLE: ...]`
  4. **Conclusion & Key Takeaways:** Concise summary + 3–5 actionable bullets.
**[END DIRECTIVE]**

## Master Prompt 3: Graphics Generation

**[BEGIN DIRECTIVE]**
- **Task:** Fulfill `[REQUEST FOR ...]` placeholders from Master Prompt 2.
- **Output Format:**
  - **Tables:** Clean pipe-delimited Markdown with headers.
  - **Charts/Diagrams:** Mermaid syntax or structured textual architecture flow.
**[END DIRECTIVE]**

## Master Prompt 4: Resource & Affiliate Appendix

**[BEGIN DIRECTIVE]**
- **Task:** Curate 15–20 essential tools, apps, websites, and platforms.
- **Per Entry:** Tool Name, URL, One-Sentence Description, "My Expert Take" (2–3 sentences), and Link placeholder.
**[END DIRECTIVE]**

## Master Prompt 5: Front & Back Matter

**[BEGIN DIRECTIVE]**
- **Task:** Generate:
  1. **Copyright Page** template with author assertion.
  2. **Foreword** (500–700 words) expanded from the Foreword Concept.
  3. **Acknowledgements** (mentor, team/colleagues, open-source community).
**[END DIRECTIVE]**

## Master Prompt 6: Scholarly Reference & Index

**[BEGIN DIRECTIVE]**
- **Task:**
  1. **Bibliography / References:** 20–30 authentic academic papers, whitepapers, books, and docs (APA 7 or IEEE style).
  2. **Conceptual Index:** 50–100 key terms/acronyms mapped to their primary chapter numbers.
**[END DIRECTIVE]**
