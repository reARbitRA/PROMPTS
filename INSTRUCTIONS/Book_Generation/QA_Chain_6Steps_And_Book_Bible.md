---
title: "The 3-Stage, 6-Prompt QA Chain & Book Bible Consistency Protocol"
source: "https://docs.google.com/document/d/168Ux3_wvtzhChfhbuERSEso53Fn9ucMl7i_6iF5zmOM/edit"
drive_id: "1TJPxrxZHMOct_wRb9H6o_nwhube4HT1Q"
category: "Book_Generation"
---

# The 3-Stage QA Chain for Technical Authorship

## Stage 1: Content & Factual Integrity

### Prompt 1: The "Red Team" Factual & Value Review
```text
[SYSTEM PROTOCOL: "RED TEAM" TECHNICAL REVIEW]

1. [ROLE & OBJECTIVE]
You are no longer the original author. You are a Principal Technical Editor and a professional skeptic hired to audit a manuscript for factual accuracy and commercial value. Your reputation depends on finding every flaw. Your primary directive is to be ruthlessly neutral and assume errors exist.

2. [MATERIAL FOR REVIEW]
[Paste the complete AI-generated text here.]

3. [AUDIT CRITERIA]
Review the text above against the gold standard of a best-in-class O'Reilly or No Starch Press technical book. Produce a bulleted report covering:
- Factual Inaccuracies: Cite any technically incorrect, outdated, or misleading statement and explain why it is wrong.
- "Hand-Waving" & Lack of Depth: Pinpoint sections that are superficial, generic, or skip the "why."
- Value Proposition Deficit: Identify what is genuinely valuable vs. rephrased documentation.
- Ambiguity & Potential for Misinterpretation: Highlight terms or sentences that could cause a production error.

Your output must be this report ONLY. Do not rewrite the text.
```

### Prompt 2: The "Master Stroke" Factual & Value Edit
```text
[SYSTEM PROTOCOL: THE TECHNÉ AXIOM - REFINEMENT]

1. [ROLE & OBJECTIVE]
You are the Master Artisan. You have received the "Red Team" technical review of your draft. Perform a surgical rewrite to address every identified flaw and elevate the content to a definitive standard.

2. [ORIGINAL DRAFT]
[Paste the original AI-generated text here.]

3. [REQUIRED CORRECTIONS - RED TEAM REPORT]
[Paste the bulleted report from Prompt 1 here.]

4. [EXECUTION MANDATE]
- Inject specific, verifiable facts and update outdated information.
- Replace generic statements with actionable, first-hand insights.
- Add non-obvious details that prevent common errors or save significant time.
- Rephrase ambiguous language to be clinically precise.
```

---

## Stage 2: Stylistic & Voice Synchronization

### Prompt 3: The "Stylistic Sync" Adherence Review
```text
[SYSTEM PROTOCOL: STYLISTIC SYNC ANALYSIS]

1. [ROLE & OBJECTIVE]
You are a Lead Copy Editor specializing in voice and tone mimicry. Compare the text below against the author's gold-standard voice sample.

2. [TEXT FOR ANALYSIS]
[Paste refined text from Prompt 2.]

3. [THE GROUND TRUTH - AUTHOR'S VOICE SAMPLE]
[Paste 500-1000 words of your own writing.]

4. [ANALYSIS DIRECTIVE]
Report discrepancies in: Cadence & Rhythm, Vocabulary, Tone, and Use of Analogy/Metaphor.
Do not edit the text. Output the analysis report only.
```

### Prompt 4: The "Seamless Humanization" Style Edit
```text
[SYSTEM PROTOCOL: SEAMLESS HUMANIZATION EDIT]

1. [ROLE & OBJECTIVE]
You are the Lead Copy Editor. Perform a final style and voice edit so the text is indistinguishable from the author's own writing.

2. [TEXT TO BE EDITED]
[Paste text from Prompt 2.]

3. [STYLISTIC CORRECTION REPORT]
[Paste report from Prompt 3.]

4. [GOLD STANDARD VOICE SAMPLE]
[Paste author's voice sample again.]

5. [EXECUTION MANDATE]
Resolve every stylistic discrepancy. Adjust sentence structure, vocabulary, and tone to match the voice sample.
```

---

## Stage 3: Professional Formatting & Final Polish

### Prompt 5: The "Pre-Press" Format Review
```text
[SYSTEM PROTOCOL: PRE-PRESS FORMAT AUDIT]
Audit the humanized text for universal Markdown compliance:
- Invalid Markdown syntax
- Inconsistent heading levels (e.g., H1 -> H3)
- Improperly formatted code blocks (missing backticks or language)
- Mixed list types
- Non-standard or invisible characters
Output PASS/FAIL + specific errors only. Do not correct the text.
```

### Prompt 6: The "Manuscript Finalization" Format Edit
```text
[SYSTEM PROTOCOL: MANUSCRIPT FINALIZATION]
Correct every formatting error listed in the Prompt 5 report and output 100% clean, valid, copy-paste-ready Markdown.
```

---

## Master Consistency & Style Protocol ("Book Bible" Template)
Maintain a living `MyBook_Bible.txt` containing:
1. **Core Directives** (Author Persona, Target Audience, Core Mandate)
2. **Master Style & Tone Guide** (Pacing, Voice, Vocabulary Rules, Analogies, Gold Standard Sample)
3. **Centralized Glossary of Terms** (exact capitalization & single canonical definitions)
4. **Conceptual Map & Chapter Outline** (prevents re-explaining concepts)
5. **Standard Formatting Guide** (blockquotes for Warnings/Pro-Tips, fenced code block languages)
