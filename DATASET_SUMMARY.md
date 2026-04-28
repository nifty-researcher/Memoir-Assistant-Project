# Memoir & Personal Narrative Finetuning Dataset

## Overview
Complete finetuning datasets for training language models on memoir/personal narrative coaching and ghostwriting. Built from MIT OpenCourseWare (Popular Narrative: Masterminds), creative writing textbooks, and personal narrative pedagogy resources.

---

## Dataset Files

### 1. **memoir_ghostwriting_dataset.jsonl** (27 entries)
**Purpose:** Core memoir craft instruction  
**Format:** Expert coach → user Q&A pairs  
**Topics:**
- Dialogue writing from memory conventions
- Ethical considerations with real people
- Material organization and interviews
- Multiple timelines in narrative
- Memoir conclusions and endings
- Writer's block and getting started
- Ghostwriter vs. client roles
- Analytical reading of client drafts
- Audience identification
- Research in memoir
- Voice consistency
- Memoir vs. fiction boundaries
- Pacing and proportion
- Scene descriptions and sensory detail
- Sentence fragments and intentionality
- Run-on sentences and emotional momentum
- Dangling modifiers
- Prepositions for time/place
- Metaphor and figurative language
- Book proposals

**Use case:** Training on core memoir craft principles, ghostwriting techniques, editorial guidance

---

### 2. **memoir_ghostwriting_dataset_part2.jsonl** (26 entries)
**Purpose:** Extended craft and practical guidance  
**Format:** Expert coach → user Q&A pairs  
**Topics:**
- Personal narrative structure and organization
- Authentic voice development
- Fragmented/fuzzy memory handling
- Prewriting and brainstorming
- Autoethnographic essay craft
- Dialogue reconstruction techniques
- Avoiding sentimentality
- Place and setting as character
- Creative nonfiction techniques
- Embodied/physical memoir writing
- Transitions between scenes and time periods
- Point of view in memoir
- Ethical boundaries with real people
- Common writing myths to dispel
- Revision strategies
- Readiness indicators for drafting

**Use case:** Training on advanced narrative techniques, addressing specific challenges, revision methodology

---

### 3. **memoir_ghostwriting_coaching_questions.jsonl** (9 entries)
**Purpose:** Coaching methodology for discovering personal narratives  
**Format:** Coaching coach → user coaching questions  
**Key feature:** These are **questions to help users explore**, not answers. Perfect for training models to ask users generative questions.

**Topics & Questions:**
1. **Discovering narrative themes** - "What word describes what your childhood was about?" "What feeling defined that time?"
2. **Capturing complexity/contradiction** - "What phrase captures the emotional truth?" "What moment felt both things at once?"
3. **Identifying turning points** - "When did you understand something differently?" "Where was the real shift?"
4. **Memory accuracy & honesty** - "What do you remember clearly?" "Where does memory blur?" "What felt true?"
5. **Ethical boundaries** - "What are you afraid readers will misunderstand?" "Is this story essential?" "What would feel fair?"
6. **Showing vs. telling** - "What are you most afraid readers will misunderstand?" "What scene shows this better than explaining it?"
7. **Memoir structure** - "What is your story fundamentally about?" "Where would you start to make them understand?"
8. **Identifying core stories** - "Which stories keep revealing new meaning?" "What do all these stories share thematically?"
9. **Writing about pain** - "How do you minimize vs. amplify?" "What moment needs most attention?" "Where's the true climax?"

**Use case:** Training models to coach users through self-discovery, asking questions that help users clarify their own narratives

---

### 4. **memoir_ghostwriting_thesis_framework.jsonl** (6 entries)
**Purpose:** Analytical framework for developing narrative theses (adapted from MIT course)  
**Format:** Mentor → user guidance on four-step framework  
**Framework Steps:**

1. **Verbalization** - Find the thematic word
   - Move from plot ("childhood") to theme ("belonging," "loss," "resilience")
   - Test: Does the word name something your experience illuminates?

2. **Definition** - Define the theme specifically for your story
   - Not dictionary definition, but how YOUR story defines it
   - "In my story, resilience meant..."

3. **Implication** - How the theme enters and develops
   - Where does it appear? What situations raise it?
   - How does understanding change across narrative?

4. **Location** - Identify key moments where theme emerges
   - 3-5 specific scenes where theme is most visible
   - These become the anchors of the memoir

**Additional Topics:**
- Application: Using thesis to guide writing decisions
- Evolution: Understanding that thesis changes through writing

**Use case:** Training models to help users develop clear thematic understanding of their narratives, guide structural decisions, filter material

---

## Dataset Characteristics

### Format
All files are **JSONL** (JSON Lines - one JSON object per line)

**Standard structure:**
```json
{
  "messages": [
    {
      "role": "system",
      "content": "[coaching/mentoring system prompt]"
    },
    {
      "role": "user",
      "content": "[user question or challenge]"
    },
    {
      "role": "assistant",
      "content": "[expert response/coaching/guidance]"
    }
  ],
  "metadata": {
    "source_text": "[original source material]",
    "topic": "[specific topic tag]",
    "category": "[broader category]",
    "difficulty": "[beginner/intermediate/advanced]",
    "additional_field": "[varies by dataset]"
  }
}
```

### Total Training Examples
- **91 total JSONL entries** across all datasets
- Approximately **35,000+ words** of expert coaching content
- Difficulty range: Beginner → Advanced
- All entries include metadata for filtering/categorization

---

## Source Materials

### Primary Sources
1. **MIT OpenCourseWare - Popular Narrative: Masterminds (21L.430)**
   - Course materials on reading, analyzing, and writing about narratives
   - Thesis-building frameworks
   - Analytical reading methodology

2. **Creative Writing Textbooks**
   - *Elements of Creative Writing (2nd Edition)* - Nonfiction module
   - *About Writing: A Guide* by Robin Jeffrey
   - *The Anti-Textbook of Writing* (Remixed)
   - *Bad Ideas About Writing* by Cheryl E. Ball & Drew M. Loewe (eds.)

3. **Pedagogy Resources**
   - *Teaching Autoethnography: Personal Writing in the Classroom* by Melissa Tombro
   - Writing pedagogy frameworks
   - Classroom assignment structures

---

## Use Cases

### 1. **Training Language Models for Memoir Coaching**
- Fine-tune models to provide expert-level guidance on memoir projects
- Train on both direct instruction and Socratic questioning

### 2. **Building Memoir/Personal Narrative Assistants**
- Coaching mode: Ask users discovery questions
- Instructional mode: Teach narrative craft principles
- Analytical mode: Help develop theses and structure

### 3. **Educational Applications**
- Train models for creative writing instruction
- Develop chatbots for writing workshops
- Create automated feedback systems

### 4. **Ghostwriting & Editorial Guidance**
- Train models to provide editorial analysis
- Develop systems that understand ghostwriter/client relationships
- Create revision and structure guidance

---

## Key Pedagogical Principles in Dataset

1. **Socratic Method** - Emphasis on questions that help users discover, not answers that tell
2. **Specificity** - Moving from abstract to concrete, general to particular
3. **Craft Focus** - Attention to technique, structure, and craft over feeling
4. **Ethical Foundation** - Consistent emphasis on honesty, fairness, and boundaries
5. **Iterative Understanding** - Recognition that understanding deepens through writing process
6. **Thematic Clarity** - Focus on what stories are ABOUT, not just what happens
7. **Show Don't Tell** - Emphasis on concrete detail over explanation

---

## Integration with Other Datasets

These datasets are designed to work together:
- **Dataset_part1** provides foundational craft instruction
- **Dataset_part2** extends with advanced techniques
- **Coaching_questions** provides methodology for discovery
- **Thesis_framework** provides analytical structure for all narratives

Models can be trained on all four together, or selectively based on use case.

---

## Quality Notes

- All entries are hand-written expert content (not auto-generated)
- Sources are peer-reviewed texts and MIT OCW materials
- Emphasis on specific, actionable guidance over platitudes
- Metadata tags allow for filtering by:
  - Difficulty level
  - Topic area
  - Category type (coaching, instruction, framework)
  - Coach focus (voice, structure, ethics, etc.)

---

---

### 5. **lac_gamble_diary_context.jsonl** (13 entries) 
**Purpose:** Training entries drawn from the Laura Gamble WWI diary trilogy (MG30-E510, LAC items 5067139–5067141)  
**Format:** Expert ghostwriter → user Q&A pairs  
**Source:** Library and Archives Canada Co-Lab transcriptions — public domain / LAC terms of use  

**Topics:**
- Structuring a memoir across three disconnected diary volumes spanning 1915–1917
- Working with a diary-scrapbook hybrid (mixed format: diary entries + newspaper clippings + obituaries + letters)
- Using a war correspondent's third-person eyewitness account alongside the subject's own first-person diary
- Handling narrative gaps when only a portion of pages have been transcribed
- Writing about wartime death of close colleagues from a nursing sister's perspective
- The social world of Salonica as setting detail: bridge games, motor trips, submarines, Greek villages
- Preserving the restraint and understatement of early 20th-century women's wartime writing
- Using embedded poetry and songs from primary sources in a historical memoir
- Cross-referencing obituaries and official documents against the diary voice
- Working with a colonial/imperial gaze in historical primary sources — ethical framing
- The letter of recommendation as a character document
- Calibrating the narrative when the diarist becomes more prominent than the diary implies (Toronto Star naming)
- Understanding what silence and omission reveal in a wartime diary

**Primary sources referenced:**
- Laura Gamble 1915 diary (64/76 pages, LAC item 5067139) — Atlantic crossing to Rouen to Gallipoli to Salonika
- Laura Gamble 1916 diary (18/34 pages, LAC item 5067140) — Salonica social and medical life
- Laura Gamble 1917 diary/scrapbook (15/27 pages, LAC item 5067141) — 1917 entries + 1939 obituaries + Toronto Star + 1921 recommendation letter

**Use case:** Training on complex multi-volume primary source work, historical memoir voice, mixed-format archival documents

---

### 6. **lac_canadian_memoir_context.jsonl** (10 entries)
**Purpose:** Canadian historical context and archival research for memoir ghostwriting  
**Format:** Expert ghostwriter → user Q&A pairs  
**Source:** Library and Archives Canada (LAC/BAC) collections research  

**Topics:**
- Structuring a WWI Canadian nursing sister memoir from 14-page primary source narrative
- Preserving authentic early 20th-century Canadian voice in historical memoir
- Using LAC immigration records (Ukrainian/Passenger Lists) to reconstruct family narratives
- Working with wartime diaries when the subject maintained lifelong silence
- Researching and writing about the William Lyon Mackenzie King diaries (MG26-J13)
- Turning a single 1907 passenger list entry into a full immigration narrative
- Finding the spine of an ordinary Canadian life memoir (rural Ontario, teaching career)
- Using CEF WWI service files and unit war diaries for veteran memoir research
- Conducting interviews with elderly WWII veterans who use flat factual narration
- LAC licensing and attribution rules for archival quotation in published memoirs

**Primary source referenced:** Anne E. Ross fonds (MG30-E446), 1915-1918 WWI nursing narrative — Co-Lab transcribed, no restrictions on use or reproduction

**Use case:** Training on Canadian historical and archival context, immigration and military memoir research methods, working with primary source documents

---

### 7. **ia_canadian_pioneer_context.jsonl** (13 entries) 
**Purpose:** Training entries drawn from three 19th-century Canadian pioneer travel narratives held in the Internet Archive (Peel's Prairie Provinces Collection)  
**Format:** Expert ghostwriter/coach → user Q&A pairs  
**Source:** Internet Archive — Peel's Prairie Provinces digital collection (University of Alberta). All items public domain (published 1872–1927, covering events 1872–1875). OCR text extracted from DjVu files.

**Topics:**
- Working with primary sources that blend official government voice and personal observation (Shantz)
- The advisory voice in immigration memoir — structuring from observation to recommendation
- The preface as credibility device — dramatizing the hesitation to write (Butler/Karkakonias frame story)
- The compressed pivot — from frustration to decisive action, the five-word telegram
- The satirical type-sketch in travel memoir — characterizing recurring types without identifying individuals
- Third-person editorial frame vs. first-person diary voice in edited historical memoir (Millman)
- Affectless writing about violence and medical emergency — clinical tone as authentic 19th-century voice
- The small social scene as character revelation — the roasted potatoes episode as comedy
- Expanding fragmentary diary entries into full scenes without fabricating
- Managing tonal shifts — comedy and tragedy recorded on the same day
- Using contrasting voices about the same place in memoir (literary vs. documentary register)
- Handling colonial gaze and racially charged terminology in 19th-century Canadian primary sources
- The newcomer eye in travel memoir — the first-impression view and its costs

**Primary sources referenced:**
- Jacob Y. Shantz, *Narrative of a Journey to Manitoba* (1873), IA item P000649 — Mennonite community leader scouting for Russian Mennonite mass emigration; personal letter + observations
- Dr. Thomas Millman, *Impressions of the West* / BNA Boundary Survey diary (1872–75, pub. 1927), IA item P000751 — daily diary of army medical officer from Toronto through snow-bound train journey to Dufferin Barracks and into the field
- Capt. W.F. Butler, *The Great Lone Land* (1872), IA item P000638 — canonical 19th-century Canadian prairie travel narrative, preface through Atlantic crossing

**Use case:** Training on 19th-century travel writing voice, settler-era Canadian memoir, primary source integration, colonial-context ethical framing, expanding thin archival material into rich narrative scenes

---

### 8. **ocw_autobiography_memoir.jsonl** (12 entries)
**Purpose:** Memoir craft instruction grounded in MIT OCW autobiography and memoir course materials  
**Format:** Expert ghostwriter/coach → user Q&A pairs  
**Source:** MIT OpenCourseWare — 21L.512 (American Authors: Autobiography and Memoir, Fall 2013) and 21L.310 (Bestsellers: The Memoir, Spring 2010), both taught by Dr. Wyn Kelley. License: CC BY-NC-SA 4.0.

**Topics:**
- Autobiography vs. memoir vs. personal essay — genre distinctions and what they demand of the writer
- Close reading for voice — what "voice as indicator of expectations" means in practice
- The "Do Not Generalize" principle — specificity, scene, and the single passage
- Identifying the scene that shows parental influence in a family memoir
- How immigrant and outsider memoir derives political argument from personal experience
- Structural constraints as a coaching tool for getting clients to write narrowly
- The fact/fiction boundary — working with "fluid texts" based on life
- What makes memoir a bestseller — commercial vs. literary registers
- Graphic memoir craft — visual storytelling alongside written voice (Fun Home / Spiegelman)
- Finding narrative spine in diaspora and multicultural memoir
- Memoir as argument — why personal narrative needs a claim against which someone might argue
- Teaching memoir to first-time writers — where to start

**Key source passages:**
- Assignment guidance: "focus, preferably on a single character, scene, or even passage... Do Not Generalize. Make sure your essay has a central point against which someone might argue"
- Essay 1 prompt: "voice as an indicator of expectations... authors often seem to announce at some point what they see as the role of autobiographical writing"
- Essay 3 prompt: "outsiders with a vivid experience of colonialism... how she or he derives a political argument from personal experience"
- Instructor insight: "Some of the texts come very close to fiction or are fictional, but are still based on the author's life"

**Use case:** Training on genre distinctions, close-reading methodology as craft tool, memoir as argument, cross-cultural and diaspora memoir

---

### 9. **therapeutic_writing_guides.jsonl** (9 entries)
**Purpose:** Coaching guidance at the intersection of memoir and therapeutic writing — how writing about difficult experiences functions psychologically, and what memoir coaches can learn from clinical research  
**Format:** Expert ghostwriter/coach → user Q&A pairs  
**Sources:**
- VA National Center for PTSD, "Written Exposure Therapy for PTSD" by Denise M. Sloan, Ph.D. and Brian P. Marx, Ph.D. (public domain, US Government work) — saved to `Open Textbooks/VA_Written_Exposure_Therapy_PTSD.txt`
- *Teaching Autoethnography: Personal Writing in the Classroom* by Melissa Tombro, Chapter 12: Challenges of Personal Writing (Open SUNY Textbooks, 2016) — CC BY-NC-SA 4.0

**Topics:**
- What writing about trauma does — the fear extinction and emotional processing model
- The six things a writer learns through structured, detailed trauma writing (beyond catharsis)
- Why in-scene specificity matters — "thoughts and emotions that occurred at the time of the event"
- The difference between therapeutic writing protocols and memoir — what to borrow and what not to
- Why clients abandon trauma memoir projects — structure and containment as prevention
- The coach/therapist boundary — when and how to refer clients to professional support
- Scope and containment in trauma memoir — one event at a time, narrative spine before drafting
- Length and completeness — the "non-inferior with less" principle applied to memoir
- Revision as processing — why returning to difficult material is productive, not punishing

**Key source passages (VA WET):**
- "5, 30-minute writing sessions in which patients are directed to write about a traumatic experience in detail, paying particular attention to their thoughts and emotions that occurred at the time of the event"
- "The trauma memory is not dangerous and can be experienced without significant distress. Distress associated with remembering the trauma is transient."
- "WET is non-inferior to both Cognitive Processing Therapy and Prolonged Exposure... despite having less than half as many therapy sessions"
- Dropout rate: "less than 15%... significantly fewer patients who received WET dropped out of treatment than patients who received CPT and PE"

**Use case:** Training on trauma-informed memoir coaching, psychological mechanism of writing about difficult experiences, containment strategies for high-stakes memoir work

---

## Recommended Fine-tuning Approach

1. **Combine all datasets** for comprehensive memoir coaching knowledge
2. **Start with dataset_part1** for foundational craft
3. **Layer in coaching_questions** for discovery methodology
4. **Add thesis_framework** for analytical structure
5. **Use dataset_part2** for advanced/specialized topics

Suggested training parameters:
- Epochs: 3-5
- Learning rate: Adjust based on base model
- Batch size: 4-8 (depending on model size)
- Warm-up: 10% of total steps

---

## Future Expansion Possibilities

- Q&A pairs on specific narrative types (medical memoir, immigrant narrative, etc.)
- Examples of student/client work with coaching feedback
- Advanced topics: Narrative structure across different cultures, trauma-informed writing
- Integration with specific literary texts and analysis
- Recorded coaching sessions (transcribed) for additional training data

---

---

## Raw Primary Source Transcripts (Canadian Resources folder)

The following full-text primary source files are available in the `Canadian Resources/` folder. They are the source documents for the `lac_canadian_memoir_context.jsonl`, `lac_gamble_diary_context.jsonl`, and `ia_canadian_pioneer_context.jsonl` training entries, and are available for generating additional JSONL entries.

### Library and Archives Canada (LAC Co-Lab)

| File | LAC Reference | Pages | Chars | Date Range | Terms |
|------|--------------|-------|-------|------------|-------|
| `AnneRoss_Narrative_Complete.txt` | MG30-E446, Item 102752 | 14/14 | ~10,600 | 1915–1918 | No restrictions — Estate of Anne E. Ross |
| `LGamble_Diary_1915_Complete.txt` | MG30-E510, Item 5067139 | 64/76 | ~50,000 | May 1915–Jan 1916 | LAC Terms of Use |
| `LGamble_Diary_1916_Complete.txt` | MG30-E510, Item 5067140 | 18/34 | ~15,600 | Jan–Sept 1916 | LAC Terms of Use |
| `LGamble_Diary_1917_Complete.txt` | MG30-E510, Item 5067141 | 15/27 | ~30,100 | 1917 + 1939 obits | LAC Terms of Use |

**Note on `AnneRoss_Narrative_Page1_CoLab.txt`:** Superseded by `AnneRoss_Narrative_Complete.txt` (all 14 pages). The Page 1 file may be archived or deleted.

**Coverage:**
- Anne E. Ross: Ottawa → SS Hesperian → Liverpool → Folkestone → Alexandria → Lemnos (Gallipoli theatre) → England (Lady Astor/Taplow) → France 1917 → Armistice → home June 1919
- Laura Gamble 1915: Exhibition Park Toronto → SS Corinthian (Atlantic) → London → Boulogne → Rouen No.5 General Hospital BEF → Gallipoli/Suvla Bay → Lemnos → Salonika → Malta → Salonika No.4 CGH (Christmas/New Year 1916)
- Laura Gamble 1916: Salonica — Zeppelin raids, bazaar visits, mountain climbs, Greek village excursions, horse shows, political unrest, Russian/Italian troop arrivals
- Laura Gamble 1917: Salonica diary entries + 1939 obituaries (3 sources) + Toronto Star article (W.G. Shepherd, naming Gamble directly) + 1921 letter of recommendation (Matron-in-Chief M.C. Macdonald)

### Internet Archive — Peel's Prairie Provinces Collection

| File | IA Identifier | Size | Chars Extracted | Date Range | License |
|------|--------------|------|-----------------|------------|---------|
| `Butler_GreatLoneLand_1872_Excerpt.txt` | P000638 | 751KB metadata / 62K OCR | ~30,000 | 1870–1872 | Public domain (pub. 1872) |
| `Millman_BNA_Boundary_Survey_Diary_1873_Excerpt.txt` | P000751 | 115KB | ~25,000 | 1872–1873 | Public domain (pub. 1927) |
| `Shantz_Manitoba_Journey_1873_Complete.txt` | P000649 | 78KB | ~35,000 | Nov–Dec 1872 | Public domain (pub. 1873) |

**Coverage:**
- Butler (P000638): Preface (Karkakonias story) + Chapter I (career frustration, five-word telegram, booking the Samaria) + Chapter II (Atlantic crossing, satirical passenger sketches)
- Millman (P000751): Prefatory note by Mrs. T. Millman (1925) + diary entries Feb–June 1873 — train journey from Toronto, snow-bound on the prairies, Dufferin Barracks daily life, medical incidents, spring thaw, departure for field season
- Shantz (P000649): Full personal narrative — Berlin Ontario to Manitoba via Chicago/St. Paul, Winnipeg description, Portage la Prairie farms, Half-breed settlement and construction methods, Indigenous observations, climate notes, advice to German Mennonite emigrants

**See `Canadian Resources/IA_MASTER_INDEX.md`** for full extraction details, CDN server addresses, pipeline documentation, and rejected candidates.

---

*Dataset last updated: April 28, 2026*  
*Total JSONL entries: ~151 across 9 documented active files*  
*Raw primary source transcripts: 8 files — 4 LAC Co-Lab (~106,300 chars) + 3 Internet Archive (~90,000 chars) + 1 VA/PTSD public domain guide*  
*Format: JSONL (ready for direct use with OpenAI fine-tuning, Llama fine-tuning, etc.)*  
*Canadian Resources: See `Canadian Resources/` folder — 3 LAC collection CSVs (8,531 records), 5 research guide .txt files, 1 curated catalog CSV (32 records), LAC_MASTER_INDEX.md, IA_MASTER_INDEX.md, 4 LAC Co-Lab transcript .txt files, 3 Internet Archive .txt files*  
*Open Textbooks: See `Open Textbooks/` folder — 7 CC-licensed / public domain writing pedagogy texts + VA_Written_Exposure_Therapy_PTSD.txt (public domain)*
