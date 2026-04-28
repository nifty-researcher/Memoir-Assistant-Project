# Memoir Assistant Fine-tuning Project

A comprehensive fine-tuning dataset for training language models to serve as expert memoir coaches, ghostwriters, and personal narrative guides.

## Overview

This project provides curated, hand-written training data for fine-tuning Claude or other language models to understand and teach memoir writing, personal narrative craft, and ghostwriting techniques. The datasets draw from MIT OpenCourseWare courses, peer-reviewed creative writing textbooks, archival research materials, and therapeutic writing research.

**Total training material:** 184 JSONL entries across 17 files

## What's Included

### Core Datasets (JSONL format)

1. **memoir_ghostwriting_dataset.jsonl** (27 entries)  
   Foundational memoir craft instruction: dialogue writing, ethical boundaries, voice consistency, narrative structure, editing principles

2. **memoir_ghostwriting_dataset_part2.jsonl** (49 entries)  
   Advanced techniques: memory handling, scene transitions, point of view, revision strategies, avoiding sentimentality

3. **memoir_ghostwriting_comprehensive.jsonl** (9 entries)  
   Comprehensive guidance covering full memoir development lifecycle

4. **memoir_ghostwriting_coaching_questions.jsonl** (9 entries)  
   Socratic coaching methodology: discovery questions to help writers explore their own narratives

5. **memoir_ghostwriting_thesis_framework.jsonl** (6 entries)  
   Analytical framework for developing narrative theses (verbalization → definition → implication → location)

### Narrative & Craft Datasets

6. **memoir_personal_narrative_coaching.jsonl** (6 entries)  
   Personal narrative coaching and development strategies

7. **memoir_bestsellers_analysis.jsonl** (6 entries)  
   Analysis of bestselling memoirs and what makes them successful

8. **composing_your_life_self_exploration.jsonl** (5 entries)  
   Self-exploration and life composition techniques

9. **creative_writing_fundamentals.jsonl** (5 entries)  
   Foundation-level creative writing principles

10. **storytelling_essentials.jsonl** (2 entries)  
    Core storytelling techniques and approaches

11. **literary_analysis_craft.jsonl** (2 entries)  
    Literary analysis methods for memoir and narrative

12. **specific_memoir_types.jsonl** (1 entry)  
    Guidance for specific memoir genre variations

### Specialized Context & Historical Datasets

13. **lac_gamble_diary_context.jsonl** (13 entries)  
    Training on complex multi-volume primary sources, WWI diary-scrapbook hybrids, historical voice preservation

14. **lac_canadian_memoir_context.jsonl** (10 entries)  
    Canadian historical context, archival research methods, immigration narratives, military memoir

15. **ia_canadian_pioneer_context.jsonl** (13 entries)  
    19th-century travel writing, settler-era memoir voice, primary source integration, colonial-context ethics

16. **ocw_autobiography_memoir.jsonl** (12 entries)  
    MIT course-based instruction on genre distinctions, bestseller memoir craft, graphic memoir, diaspora narratives

17. **therapeutic_writing_guides.jsonl** (9 entries)  
    Trauma-informed coaching, psychological mechanisms of writing about difficult experiences, containment strategies

### Supporting Materials

- **DATASET_SUMMARY.md** — Detailed breakdown of all datasets, topics, sources, and use cases
- **generate_jsonl_extended.py** — Scripts for dataset generation (reference for custom extensions)
- **Open Textbooks/** — Source texts (Creative Writing, Autoethnography, Writing Pedagogy)
- **Canadian Resources/** — Archival transcripts and research materials

## Key Features

✓ **Expert-written content** — Hand-curated coaching guidance, not auto-generated  
✓ **Balanced approach** — Mix of direct instruction, Socratic questioning, and analytical frameworks  
✓ **Ethical foundation** — Consistent emphasis on honesty, fairness, and boundaries with real people  
✓ **Multiple modes** — Train for coaching, instruction, editorial analysis, or discovery questions  
✓ **Historical depth** — Includes archival memoir work and primary source integration  
✓ **Trauma-informed** — Grounded in clinical research on therapeutic writing  
✓ **Metadata-rich** — All entries tagged by difficulty, topic, category, and source  

## Quick Start

### 1. Use datasets as-is
All JSONL files are ready for direct fine-tuning with OpenAI's API, Anthropic models, or other fine-tuning frameworks:

```bash
# OpenAI fine-tuning
openai api fine_tunes.create -t memoir_ghostwriting_dataset.jsonl

# Or load multiple files
cat memoir_ghostwriting_dataset.jsonl memoir_ghostwriting_dataset_part2.jsonl > combined_dataset.jsonl
```

### 2. Understand the structure
Each entry follows the standard format:
```json
{
  "messages": [
    {"role": "system", "content": "[coaching system prompt]"},
    {"role": "user", "content": "[user question]"},
    {"role": "assistant", "content": "[expert response]"}
  ],
  "metadata": {
    "source_text": "[original source material]",
    "topic": "[specific topic]",
    "category": "[broader category]",
    "difficulty": "[beginner/intermediate/advanced]"
  }
}
```

### 3. Choose your training focus
- **Core memoir craft only** → Start with Part 1 + Part 2
- **Full coaching capability** → All 9 datasets combined
- **Historical/archival memoir** → Add LAC and IA datasets
- **Trauma-informed coaching** → Add therapeutic_writing_guides.jsonl

### 4. Customize for your model
See **DATASET_SUMMARY.md** section "Recommended Fine-tuning Approach" for suggested training parameters.

## Use Cases

**Train an AI mentor who can:**
- Coach writers through memoir discovery with generative questions
- Provide expert editorial feedback on memoir drafts
- Help writers develop thematic clarity and narrative structure
- Guide ethical decision-making in writing about real people
- Work with primary sources and archival material
- Support writers working with traumatic or difficult content
- Teach craft principles (dialogue, voice, pacing, scene-building)

## Data Quality & Sources

- **Sourced from:** MIT OpenCourseWare, peer-reviewed textbooks, Library and Archives Canada, Internet Archive, VA National Center for PTSD
- **Licensed for use:** CC BY-NC-SA 4.0 (OCW), public domain (IA, VA), institutional archives (LAC)
- **Metadata:** Rich tagging for filtering by difficulty, topic, and category

## Project Structure

```
Memoir Assistant Project/
├── README.md                                    # This file
├── DATASET_SUMMARY.md                           # Detailed dataset documentation
├── datasets/
│   ├── memoir_ghostwriting_dataset.jsonl       # Core craft (27 entries)
│   ├── memoir_ghostwriting_dataset_part2.jsonl # Advanced techniques (26 entries)
│   ├── memoir_ghostwriting_coaching_questions.jsonl
│   ├── memoir_ghostwriting_thesis_framework.jsonl
│   ├── lac_gamble_diary_context.jsonl
│   ├── lac_canadian_memoir_context.jsonl
│   ├── ia_canadian_pioneer_context.jsonl
│   ├── ocw_autobiography_memoir.jsonl
│   └── therapeutic_writing_guides.jsonl
└── generate_jsonl_*.py                          # Dataset generation scripts
```

## Training Recommendations

**Starting point (foundational):**
- memoir_ghostwriting_dataset.jsonl (27 entries)
- memoir_ghostwriting_dataset_part2.jsonl (49 entries)
- memoir_ghostwriting_thesis_framework.jsonl (6 entries)

**Complete coaching model:**
- All 17 JSONL files combined (184 entries)
- Epochs: 3–5
- Learning rate: Adjust based on base model
- Batch size: 4–8

**Specialized use:**
- Add LAC/IA datasets for historical memoir expertise
- Add therapeutic_writing_guides.jsonl for trauma-informed coaching

## Key Pedagogical Principles

The datasets embed these coaching approaches:

1. **Socratic method** — Questions that help writers discover, not answers that tell
2. **Specificity** — Moving from abstract to concrete, general to particular
3. **Craft focus** — Technique and structure over vague feeling-based feedback
4. **Ethical foundation** — Consistent emphasis on honesty and fairness
5. **Iterative understanding** — Recognition that clarity deepens through writing
6. **Thematic clarity** — Focus on what stories are ABOUT, not just what happens
7. **Show, don't tell** — Emphasis on concrete detail over explanation

## Next Steps

1. Read **DATASET_SUMMARY.md** for detailed breakdown of each dataset
2. Review sample entries in `datasets/memoir_ghostwriting_dataset.jsonl`
3. Choose your fine-tuning approach based on your use case
4. Combine datasets as needed and fine-tune your model
5. For custom extensions, review `generate_jsonl_extended.py` as a template

## Contact & Attribution

**Dataset compiled:** April 2026  
**Format:** JSONL (industry standard)  
**Total size:** ~278KB  
**Entries:** 106 complete training examples  

**Sources:** Open Educational Resources (CC-licensed)
- MIT OpenCourseWare
- Open Oregon Educational Resources  
- Open SUNY Textbooks
- LibreTexts OpenStax

---

## License

All source materials are open-licensed. These derived datasets are appropriate for training machine learning models under the same open-license frameworks.

**Recommended citation:**
```
Woodland, M., Memoir & Personal Narrative Finetuning Datasets (2026)
Compiled from MIT OpenCourseWare and Open Educational Resources
Format: JSONL, 106 examples, ~40,000 words
```

---

**Ready to use. Start training.**
