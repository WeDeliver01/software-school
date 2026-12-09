# Cleanup Notes, Changes and Open Decisions

*What was done to turn the pasted conversation into this document set, and what still needs a decision.*

## 1. Structural clean-up

- Put everything in programme order: overview, Modules 01-08, capstone, AI programme, platform, audit, archive. In the paste, Module 01 came last and the platform material was mixed in between the modules.
- Removed duplicates: the "What our academy should improve" list, the first curriculum proposal and the Curriculum Blueprint each appeared twice. The second copies were incomplete and have been dropped.
- Rebuilt every table. The paste had flattened them to one cell per line.
- Restored all code to fenced, language-tagged blocks with indentation. Module 01's code samples had been collapsed onto single lines and were rebuilt line by line without changing the code.
- Removed interface leftovers: scraped image captions and article titles, "Check answer" buttons, the assessment marking simulators (the real marks were kept), the CSS playground widget, programme-progress widgets, "Loading older messages", "Go", "Continue", "Okay go", "Next deliverable" lines and other chat fragments.
- Replaced every en dash and em dash with hyphens, colons or restructured sentences.

## 2. Corrections

| Where | Problem | Fix |
|---|---|---|
| Module 02, project | "database concepts introduced in Module 03" | Changed to Module 06 |
| Module 04, Lesson 08 | App Router example listed `customers/` twice and needed a note to explain it | Replaced with one correct tree: `customers/page.tsx` and `customers/[id]/page.tsx` |
| Module 01 | Blueprint lesson list (12 lessons) did not match the detailed pack | Used the detailed pack's lesson list, which matches the lesson directory structure |
| Programme duration | Blueprint said 9-12 months; final structure said 42-52 weeks | Standardised on 42-52 weeks (about 10-12 months); module estimates add up to this |
| Capstone | Its feature sections were called "Module A" to "Module H", easily confused with Modules 01-08 | Renamed to "Feature area A" to "Feature area H" |
| Module exams | Exam format lived in widgets ("60 / Total marks / 90 min") | Rewritten as "Format: 60 marks, 90 minutes" |

## 3. Superseded material

| Superseded | Replaced by | Kept where |
|---|---|---|
| Blueprint v1 lesson lists and counts (M02 17, M03 18, M04 17, M05 17, M06 14, M07 15, M08 15 lessons) | 20-lesson module packs | `13-archive-blueprint-v1-module-summaries.md` |
| Blueprint capstone rubric (percentage weights) | 100-mark capstone rubric with mandatory minimums | Archive file |
| Six-module AI Engineering draft and the early "Pathway 02" list | Nine-module AI Engineering structure | Topic pool in `10-programme-b-ai-engineering.md` |
| First curriculum proposal and "Pathway 01" list | Programme A module packs | `12-repository-audit-and-early-proposal.md` |
| Recorded narration ("Record your voice", "Your recorded voice") | Narration generated from the instructor's cloned voice, then refined | Updated in Modules 04, 05, 07, 08 and the platform document |

## 4. Direction changes applied (December 2026)

- **Kajabi-style frontend:** a storefront, member area, course player and creator tools are specified in `11-platform-and-production.md` section 2. The design is original; Kajabi is the reference for structure and user experience, not branding.
- **AI-produced video lectures:** screen-based visual lessons (code, diagrams, terminal, app demonstrations), not avatar-led. Tool stack, pipeline and pilot plan are in section 3. No lecture is filmed or recorded.
- **Cloned voice:** narration comes from a clone of the instructor's real voice (Chatterbox first), refined after generation (section 3.3). The AI tutor can optionally answer in the same voice (section 5).

## 5. Still missing

- **Module 01, Lessons 01-04:** the detailed design was not in the paste. Outline only; they need full narration scripts, visual direction, demonstrations, knowledge checks and exercises.
- **Module 01, original sections 1-4:** rebuilt from the blueprint and competency map. Module-level learning outcomes for Module 01 should be written to match the other packs.
- **Knowledge check answers:** most knowledge checks list questions or options without marked answers. Answer keys are needed before the assessment engine can grade them.
- **AI Engineering programme:** structure only. No module packs yet.
- **Visual storyboards:** several lessons say only "Visual direction" or "Visual storyboard" with an image reference that was a scraped web image. Those images were removed; the lessons need original visual direction written for the AI visual pipeline.

## 6. Decisions needed

1. **Voice engine:** Chatterbox is the first choice (local, open-source, no commercial API). Confirm its quality on a full Module 01 lesson; the fallback is a Piper voice fine-tuned on your dataset.
2. **Voice dataset:** record a short clean reference for Chatterbox now; record 1-3 hours only if a fine-tuned voice is needed. This is training data, not lecture recording.
3. **AI presenter:** limited to welcome, module-introduction and sales videos (HeyGen or Synthesia, paid plan). Decide whether that is worth paying for at launch.
4. **Production pilot:** produce Module 01 with the manual tools first, then move to Remotion templates for Modules 02-08.
5. **Competency scale:** confirm the mapping between Module 01's five progress levels and the three assessment states.
6. **Build or buy the frontend:** recommendation is to build our own Kajabi-style site so the code sandbox, AI tutor and competency engine are integrated.
7. **Payments and pricing:** payment providers, once-off vs instalments vs subscription.
