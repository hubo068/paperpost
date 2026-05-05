---
name: paperpost
description: Generate one-page academic research posters from papers, abstracts, notes, figures, screenshots, or article metadata. Use when asked to turn a paper into a poster, 学术海报, 论文海报, conference poster, research summary poster, bilingual CN/EN poster, or a visual poster layout based on paper content.
---

# PaperPost

Use this skill to transform a paper or paper-like source into a dense, polished one-page academic poster. Favor an information-design poster over a marketing page: clear hierarchy, compact claims, structured diagrams, and evidence-backed summaries.

## Core Workflow

1. Extract the paper identity: title, translated title if useful, authors, affiliation, venue/journal/conference, date, DOI/ORCID/URL, and keywords.
2. Identify the poster thesis in one sentence. Make it more prominent than the abstract.
3. Select 3-5 content blocks that best explain the paper:
   - problem/background
   - research question or core claim
   - method/framework/model
   - experiment/case/system architecture
   - findings/contributions/implications/risks
4. Convert prose into visual units: diagrams, process layers, comparison tables, evidence cards, numbered impact cards, or callout boxes.
5. Generate the poster in the requested format. If unspecified, choose a practical editable format available in the environment: HTML/CSS for fast rendering, PPTX for presentation workflows, or a high-resolution image if the user asks for image output.
6. Verify the final artifact: readable at poster scale, no overlapping text, strong title hierarchy, consistent bilingual treatment, and traceable claims.

## Poster Pattern From The Reference Image

When the user asks for a poster like the provided example, use this structure:

1. Header identity band
   - Left: simple domain icon or logo.
   - Center: large Chinese title, then italic/smaller English subtitle.
   - Under title: authors and affiliation.
   - Right: venue, publication metadata, issue/date, DOI/ISSN/CN/ORCID if available.
   - Use a thin horizontal rule to separate the header from the body.

2. Upper argument band
   - Left: 3-5 lines of large thesis text. Avoid abstract-length paragraphs.
   - Right: compact conceptual diagram showing the paper's before/after model, framework, taxonomy, or causal relationship.
   - Use arrows, triangles, diamonds, or node-link diagrams to make the conceptual shift visible.

3. Central case or mechanism panel
   - Give this the largest body area.
   - Use a bilingual section title such as `案例剖面 / Case in Action`, `机制拆解 / Mechanism`, or `Method Pipeline`.
   - Split into two subpanels when useful:
     - left: architecture, workflow, layered model, or experimental setup
     - right: concrete example, chat transcript schematic, table, mini result plot, or qualitative vignette
   - Use borders sparingly to contain the case panel and guide reading order.

4. Bottom contribution band
   - Use 3-5 dark cards with numbered labels.
   - Each card contains an icon, a short heading, and 1-2 compact evidence/implication lines.
   - For theoretical papers, cards can be `概念转向`, `机制变化`, `角色重构`, `风险/挑战`.
   - For empirical papers, cards can be `Finding 1`, `Finding 2`, `Effect Size`, `Boundary Condition`.
   - For system papers, cards can be `Architecture`, `Capability`, `Evaluation`, `Deployment Risk`.

5. Footer strip
   - State the takeaway in one strong line.
   - Add keyword chips, identifiers, contact, QR/URL, and ORCID when present.

## Visual Style

Use a restrained academic palette inspired by the reference:

- Background: warm white or ivory.
- Primary text/lines: deep navy.
- Accent: research red for section emphasis, agent/system highlights, or important contrast.
- Secondary accent: muted gold for numbering and dividers.
- Dense card area: dark navy cards with white text and gold/red highlights.

Typography:

- Title should dominate the first viewport/print page.
- Use serif or high-contrast type for paper titles when available; use clean sans-serif for diagrams and small labels.
- Keep bilingual hierarchy consistent: Chinese as primary if the paper or user request is Chinese; English subtitle as secondary. Reverse this for English-first papers.
- Do not shrink dense body text until it becomes decorative. Summarize harder instead.

Layout:

- Prefer a portrait poster unless the user requests landscape.
- Use 3-4 horizontal bands: header, argument/framework, main case/method, findings/footer.
- Align edges rigorously. Use thin rules instead of decorative blobs or gradients.
- Keep card border radius small.
- Use icons only when they clarify section meaning; avoid stock-like decoration.

## Content Transformation Rules

- Replace long abstract text with a thesis paragraph of 40-80 Chinese characters or 25-45 English words.
- Turn paper sections into poster roles, not a literal IMRaD dump.
- Represent theory papers through conceptual shifts, taxonomies, tensions, and implications.
- Represent method/system papers through pipeline, architecture layers, modules, inputs/outputs, and evaluation cards.
- Represent empirical papers through question, data, method, key results, effect size, and limits.
- Preserve important numbers exactly and label their source context.
- If a claim is inferred rather than explicitly present in the paper, mark it as an interpretation or soften the wording.
- Do not fabricate venue metadata, DOI, ORCID, sample sizes, metrics, or publication dates. Use placeholders only when the user wants a draft despite missing data.

## Output Checklist

Before finalizing a poster artifact, check:

- The title, authors, and affiliation are present and legible.
- The poster can be understood in 30 seconds from the section headings alone.
- At least one visual model or diagram explains the paper's main contribution.
- Findings or impacts are numbered and scannable.
- Text does not overlap in desktop/mobile previews or generated images.
- Bilingual text is parallel where it matters, not duplicated everywhere.
- Colors have enough contrast for projection and print.
- The final answer tells the user where the artifact was created and which source details were missing or assumed.
