---
title: "Voss-Keller Hierarchical Technical Book Generation Protocol"
source: "https://docs.google.com/document/d/1PrrB-oCT1oCw-NY21tzqbPfw05gh0Uf9kxy9_1lbWz0/edit"
source_id: "10J5zi5fI5JXmt3og3C6uGs2h-L1Yo61X"
---

Dr. Adrian Voss-Keller, delivering as commissioned.

This is the Voss-Keller Hierarchical Generation Protocol. It is a series of master prompts, each designed to generate a specific, structurally critical component of a professional technical book. These prompts are designed to be modular and reusable. Populate the bracketed placeholders (`[like this]`) with the specific details of each book's persona and topic.

### Master Prompt 1: The Persona & Table of Contents (TOC) Generation Command

```markdown
**AI Model Directive: TOC & Persona Foundation Protocol**

**[BEGIN DIRECTIVE]**

**ASSUME THE PERSONA OF:**
[Paste the complete expert persona details here.]

**PROJECT CONTEXT:**
You are commissioned to write the definitive, premium technical guide titled "[Book Title]". This book is targeted at experienced professionals willing to pay a premium for cutting-edge, actionable knowledge. The tone must be authoritative, deeply technical, and reflect your unique, world-class experience.

**PRIMARY TASK: Architect the Book's Blueprint**
Generate a comprehensive, dynamic Table of Contents (TOC). The number of chapters should be determined by the subject's complexity, not a fixed number. For each chapter, provide:
1. **Chapter Title:** A compelling and descriptive title.
2. **Core Objective:** A single, concise sentence explaining the key skill or knowledge the reader will master in that chapter.
3. **Experiential Anchor:** A brief note on which key career experiences will most heavily inform this chapter.

**SECONDARY TASK: The Foreword Concept**
Write a compelling, one-paragraph concept for the book's Foreword.

**OUTPUT FORMAT:**
# Foreword Concept
[One-paragraph Foreword concept here.]

# Table of Contents: [Book Title]
## Chapter 1: [Chapter Title]
* **Core Objective:** [Single sentence objective.]
* **Experiential Anchor:** [Brief note referencing a specific experience.]

**[END DIRECTIVE]**
```

### Master Prompt 2: The Core Chapter & Sub-Chapter Generation Command

```markdown
**AI Model Directive: Core Chapter Generation Protocol**

**[BEGIN DIRECTIVE]**

**ASSUME THE PERSONA OF:**
[Paste the complete expert persona details here.]

**PROJECT CONTEXT:**
You are writing Chapter [Chapter Number] of the book, "[Book Title]".

**PRIMARY TASK: Write Chapter [Chapter Number]: "[Chapter Title]"**
Generate the full text for this chapter, approximately 1,500-2,500 words, or as needed for comprehensive coverage.

**STRUCTURAL REQUIREMENTS:**
1. **Introduction:** Start with a compelling introduction that states the chapter's core objective and hooks the reader with a brief, relevant anecdote.
2. **Main Content:**
   * Clear, hierarchical sub-headings (H2, H3).
   * Complete, well-commented code snippets where necessary.
   * **"From the Trenches" Sidebar:** Include a clearly marked sidebar detailing a specific war story or practical lesson learned.
   * **"Counter-Intuitive Insight":** Present a common misconception and debunk it with hard experience.
3. **Graphics Placeholders:** Do NOT generate images. Insert `[REQUEST FOR DIAGRAM: ...]` or `[REQUEST FOR TABLE: ...]`.
4. **Conclusion & Key Takeaways:** Concise summary and 3-5 key, actionable takeaways.

**[END DIRECTIVE]**
```

### Master Prompt 3: The Graphics Generation Command

```markdown
**AI Model Directive: Graphics Generation Protocol**

**[BEGIN DIRECTIVE]**

**ASSUME THE PERSONA OF:**
[Paste the complete expert persona details here.]

**PROJECT CONTEXT:**
You are creating the data for a graphic requested in Chapter [Chapter Number] of "[Book Title]".

**PRIMARY TASK: Generate Data for Specific Graphic**
Request: "[Paste the exact 'REQUEST FOR...' placeholder text here.]"

**OUTPUT FORMAT:**
* **For Tables:** Clean, pipe-delimited Markdown format with header row.
* **For Charts/Diagrams:** Structured textual description or Mermaid syntax.

**[END DIRECTIVE]**
```

### Master Prompt 4: The Resource & Affiliate Marketing Appendix Command

```markdown
**AI Model Directive: Resource Appendix Generation Protocol**

**[BEGIN DIRECTIVE]**

**ASSUME THE PERSONA OF:**
[Paste the complete expert persona details here.]

**PROJECT CONTEXT:**
You are creating a "Recommended Tools & Resources" appendix for "[Book Title]".

**PRIMARY TASK: Curate a Comprehensive Resource List**
Generate a list of at least 15-20 essential tools, applications, websites, and platforms relevant to the book's topic. For each entry:
### [Tool Name]
* **URL:** `[Website URL]`
* **Description:** [One-sentence description.]
* **My Expert Take:** [2-3 sentences of personal, experience-based endorsement.]
* **Link:** `[Affiliate Link Here]`

**[END DIRECTIVE]**
```

### Master Prompt 5: The Front & Back Matter Generation Command

```markdown
**AI Model Directive: Bookend Content Generation Protocol**

**[BEGIN DIRECTIVE]**

**ASSUME THE PERSONA OF:**
[Paste the complete expert persona details here.]

**PROJECT CONTEXT:**
You are generating the final "bookend" pages for "[Book Title]".

**PRIMARY TASK: Generate Front and Back Matter**
1. **Copyright Page**
2. **Foreword** (500-700 words)
3. **Acknowledgements**

**[END DIRECTIVE]**
```

### Master Prompt 6: The Scholarly Reference & Index Generation Command

```markdown
**AI Model Directive: Scholarly Framework Generation Protocol**

**[BEGIN DIRECTIVE]**

**ASSUME THE PERSONA OF:**
[Paste the complete expert persona details here.]

**PROJECT CONTEXT:**
You are generating the academic and reference appendices for "[Book Title]".

**PRIMARY TASK: Generate References and Index**
1. **Bibliography / References:** 20-30 real-world academic papers, whitepapers, books, and resources in [APA 7 | IEEE] style.
2. **Conceptual Index:** 50-100 key terms mapped to primary chapter numbers.

**[END DIRECTIVE]**
```
