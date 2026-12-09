NOSEC = {'next_sec': 99}

# ======================================================================= 00 README / programme overview
README = r'''*Software Engineering Academy · Programme A: Software Engineering · Curriculum and platform specification*

This folder is the cleaned, deduplicated and ordered version of the academy's curriculum and platform design. Everything is in plain Markdown. Start here, then read the module packs in order.

## Contents

| File | What it covers |
|---|---|
| `00-programme-overview.md` | This file: programme specification, structure, duration, graduation and portfolio |
| `01-module-01-computing-and-programming-foundations.md` | Module 01 instructional design pack |
| `02-module-02-intermediate-programming.md` | Module 02 instructional design pack |
| `03-module-03-web-development-foundations.md` | Module 03 instructional design pack |
| `04-module-04-modern-frontend-engineering.md` | Module 04 curriculum specification |
| `05-module-05-backend-engineering-and-apis.md` | Module 05 curriculum specification |
| `06-module-06-databases-and-data-engineering.md` | Module 06 curriculum specification |
| `07-module-07-professional-software-engineering.md` | Module 07 curriculum specification |
| `08-module-08-deployment-and-production-engineering.md` | Module 08 curriculum specification |
| `09-final-capstone-business-management-platform.md` | Final capstone brief, rubric and competencies |
| `10-00-programme-b-ai-engineering.md` | Programme B: AI Engineering overview, structure and design notes |
| `10-01-ai-01-artificial-intelligence-foundations.md` | AI 01 instructional design pack |
| `10-02-ai-02-mathematics-and-statistics-for-ai.md` | AI 02 instructional design pack |
| `10-03-ai-03-machine-learning-engineering.md` | AI 03 instructional design pack |
| `10-04-ai-04-deep-learning-and-neural-networks.md` | AI 04 instructional design pack |
| `10-05-ai-05-large-language-models-and-transformers.md` | AI 05 instructional design pack |
| `10-06-ai-06-ai-application-engineering-and-apis.md` | AI 06 instructional design pack |
| `10-07-ai-07-rag-vector-databases-and-knowledge-systems.md` | AI 07 instructional design pack |
| `10-08-ai-08-ai-agents-and-multi-agent-systems.md` | AI 08 instructional design pack |
| `10-09-ai-09-ai-evaluation-safety-and-production.md` | AI 09 instructional design pack |
| `10-10-ai-capstone-intelligent-operations-suite.md` | AI final capstone brief, rubric and competencies |
| `11-platform-and-production.md` | Platform architecture, Kajabi-style frontend, AI lecture production with the cloned voice, AI tutor, assessment and competency engines |
| `12-repository-audit-and-early-proposal.md` | Audit of the reference bootcamp repository and the first curriculum proposal |
| `13-archive-blueprint-v1-module-summaries.md` | Superseded v1 blueprint module summaries, kept for reference |
| `99-cleanup-notes.md` | What was fixed, what was superseded and what is still open |

## 1. Programme specification

The objective is to take someone with zero programming experience and develop them into a junior-level software developer who can independently design, build, test, deploy and maintain real software applications.

This is not intended to be a collection of coding tutorials. It is a structured professional learning programme.

| Attribute | Specification |
|---|---|
| Target learner | Absolute beginner to intermediate |
| Delivery | 100% self-paced, online |
| Duration | Approximately 42-52 weeks (about 10-12 months), depending on student pace, revision and assessment attempts |
| Learning approach | Practical, project-based |
| Primary languages | Python, JavaScript, TypeScript |
| Lecturer | AI-produced video lectures narrated in the instructor's cloned voice (no live or recorded lectures) |
| Final outcome | Portfolio-ready developer |

**Core technologies:** Python, HTML, CSS, JavaScript, TypeScript, React, Next.js, Node.js, PostgreSQL, Git, Docker, Linux.

### Graduate competencies

By the end of the programme, a successful student should be able to:

1. Understand fundamental computer science and programming concepts.
2. Write structured, readable and maintainable code.
3. Build responsive websites and interactive interfaces.
4. Develop full-stack applications.
5. Design and interact with relational databases.
6. Build and consume APIs.
7. Implement authentication and basic application security.
8. Test and debug software.
9. Use Git and collaborate through GitHub.
10. Deploy applications to production environments.
11. Understand software architecture and engineering workflows.
12. Use AI coding tools responsibly without becoming dependent on them.

## 2. Programme structure

Eight learning modules and one final capstone.

| # | Module | Duration | Focus | Lessons | Module project |
|---|---|---|---|---|---|
| 01 | Computing and Programming Foundations | 4-5 weeks | Python fundamentals and problem solving | 12 | Personal finance calculator (CLI) |
| 02 | Intermediate Programming and Software Logic | 5-6 weeks | Data structures, OOP, algorithms and Git | 20 | Business management system (CLI) |
| 03 | Web Development Foundations | 5-6 weeks | HTML, CSS, JavaScript and TypeScript | 20 | Responsive business website |
| 04 | Modern Frontend Engineering | 5-6 weeks | React, Next.js and frontend architecture | 20 | Business management dashboard |
| 05 | Backend Engineering and APIs | 5-6 weeks | Node.js, TypeScript and REST APIs | 20 | Business management API |
| 06 | Databases and Data Engineering Foundations | 4 weeks | SQL, PostgreSQL and Drizzle ORM | 20 | Business management database |
| 07 | Professional Software Engineering | 4 weeks | Testing, architecture, security and code quality | 20 | Professional codebase rescue |
| 08 | Deployment and Production Engineering | 4-5 weeks | Linux, Docker, CI/CD and production operations | 20 | Production deployment |
| Capstone | Business Management Platform | 6-8 weeks | Complete full-stack engineering project | n/a | Deployed full-stack platform |

Module durations add up to 36-44 weeks, plus 6-8 weeks for the capstone: 42-52 weeks in total. The course should be self-paced rather than enforcing a rigid completion deadline.

### How the teaching changes across the programme

- Early modules use highly guided coding exercises.
- Intermediate modules use progressively less guidance.
- Advanced modules use realistic engineering problems.
- Final projects require independent design decisions.
- AI assistance becomes a tool students learn to use critically, not a replacement for understanding. AI-assisted development is introduced gradually from Module 02, not withheld until the end.
- Git and GitHub start in Module 02 and are used in every project after that.

### Engineering standard from Module 02 onward

- Every substantial project must have a GitHub repository.
- Students must write a README explaining how to run their application.
- Projects must include basic tests.
- Students must explain important design decisions.
- AI coding tools can assist, but students must be able to independently modify and debug their code.

## 3. Graduation and certification

At the end of the programme, students should receive an internally issued certificate of completion if they satisfy the published graduation requirements.

Graduation requires:

- Passing all eight modules.
- Demonstrating all mandatory module competencies.
- Passing the final capstone.
- Completing the independent technical demonstration.
- Submitting the required project documentation.

The certificate should accurately describe the programme and its learning outcomes. It should not claim SAQA, QCTO, NQF or other formal accreditation unless that status has actually been obtained. Formal accreditation is a future objective, pursued separately when the programme and institution are ready.

## 4. Graduate portfolio

Students should leave with a professional portfolio containing:

1. Python CLI project.
2. Python business management system.
3. Responsive business website.
4. React business dashboard.
5. Backend API.
6. PostgreSQL database project.
7. Professional codebase rescue project.
8. Production deployment project.
9. Final full-stack Business Management Platform.

This portfolio is an important outcome because employers can inspect actual work rather than relying exclusively on a certificate.

## 5. Shared standards across all modules

- **Pass mark:** 70% on module projects and examinations, plus the mandatory minimums listed in each module.
- **Competency states:** each assessed competency is recorded as *Not demonstrated*, *Developing* or *Competent*. Module 01's five-level scale is the student-facing progress display (see the note in Module 01).
- **Assessment:** deterministic tests first, then rubric-based AI evaluation, then a viva or modification task to confirm the student understands their own code. Disputed or high-stakes results go to human review.
- **Publication workflow:** `DRAFT` → `IN_REVIEW` → `APPROVED` → `PUBLISHED`. No lesson moves from AI-generated content to published content automatically.
'''
doc('00-programme-overview.md', 'Programme A: Software Engineering', [README])

# ======================================================================= 10 AI engineering
AI = r'''*Specialisation · Builds on Programme A · Status: all nine module packs and the capstone brief written*

## 1. Purpose

AI Engineering is a separate programme that builds on the Software Engineering foundation. Its purpose is to teach students how to engineer AI-powered applications and systems, not merely how to use AI tools.

Graduates of Programme A should be able to build conventional software applications. Graduates of the AI specialisation should be able to build, evaluate and deploy systems that incorporate AI capabilities.

**Entry requirement:** Programme A, or equivalent programming foundations.

## 2. Programme structure

| Module | Subject | Level | Duration | Module project | File |
|---|---|---|---|---|---|
| AI 01 | Artificial Intelligence Foundations | Intermediate | 4-5 weeks | AI opportunity assessment and working prototype for a small business | `10-01-ai-01-artificial-intelligence-foundations.md` |
| AI 02 | Mathematics and Statistics for AI | Intermediate | 5-6 weeks | Mathematics toolkit with regression from scratch and an A/B test analysis | `10-02-ai-02-mathematics-and-statistics-for-ai.md` |
| AI 03 | Machine Learning Engineering | Intermediate | 5-6 weeks | Customer churn prediction service | `10-03-ai-03-machine-learning-engineering.md` |
| AI 04 | Deep Learning and Neural Networks | Intermediate to advanced | 5-6 weeks | Product image classifier served with ONNX | `10-04-ai-04-deep-learning-and-neural-networks.md` |
| AI 05 | Large Language Models and Transformers | Advanced | 5-6 weeks | Document intelligence tool for a bookkeeping practice | `10-05-ai-05-large-language-models-and-transformers.md` |
| AI 06 | AI Application Engineering and APIs | Advanced | 5-6 weeks | AI support assistant in the Business Management Platform | `10-06-ai-06-ai-application-engineering-and-apis.md` |
| AI 07 | RAG, Vector Databases and Knowledge Systems | Advanced | 5-6 weeks | Multi-tenant business knowledge assistant | `10-07-ai-07-rag-vector-databases-and-knowledge-systems.md` |
| AI 08 | AI Agents and Multi-Agent Systems | Advanced | 5-6 weeks | Back-office operations agent with MCP server and approvals | `10-08-ai-08-ai-agents-and-multi-agent-systems.md` |
| AI 09 | AI Evaluation, Safety and Production | Advanced | 5-6 weeks | Production readiness review of an earlier project | `10-09-ai-09-ai-evaluation-safety-and-production.md` |
| Final Capstone | Intelligent Operations Suite | Advanced | 8-10 weeks | Predictive model, assistant, knowledge system and agent, production-ready | `10-10-ai-capstone-intelligent-operations-suite.md` |

**Total duration:** about 52-63 weeks (44-53 weeks of modules plus the capstone), at 6-8 hours per week in AI 01 and AI 02, 7-9 in AI 03 to AI 05 and 8-10 from AI 06 onwards. Each module has 20 lessons; the twentieth is always a project workshop.

## 3. Topic pool from earlier drafts

An earlier six-module draft has been replaced by the nine-module structure above. Its topics are listed here so none are lost when the module packs are written.

| Earlier draft module | Topics | Now covered by |
|---|---|---|
| AI foundations | What artificial intelligence is; machine learning fundamentals; neural networks; generative AI; large language models | AI 01, AI 03, AI 04, AI 05 |
| Python for AI | Python for data processing; working with datasets; NumPy and Pandas; data visualisation; basic statistical concepts | AI 02, AI 03 |
| LLM application development | How LLMs work; prompt engineering; structured outputs; tool calling; AI application architecture | AI 05, AI 06 |
| Retrieval-Augmented Generation | Embeddings; vector databases; document processing; semantic search; knowledge-based AI systems | AI 07 |
| AI agents | Agent architecture; tools and capabilities; planning and execution; multi-agent systems; memory and state management | AI 08 |
| AI product engineering | Building AI-powered applications; evaluation and testing; guardrails and reliability; cost and latency optimisation; deployment and monitoring | AI 06, AI 09 |

The first platform concept also listed "AI-assisted software development" as a pathway topic. It is now AI 06 Lesson 18, and the capstone requires a log of significant AI-assisted changes.

## 4. Design notes for the AI packs

- **Format.** Every pack follows the Programme A format: overview, learning outcomes, lesson plan, 20 lessons (objectives, narration, visual direction, demonstration, practical exercise, knowledge check with answer key, evidence and competency), module project, rubric, automated tests, examination, competency map, AI tutor notes, production notes and completion criteria.
- **One running product.** From AI 06 onwards every project extends the Business Management Platform from the Programme A capstone, so the capstone assembles work students have already built and evaluated.
- **Competency identifiers.** Each module uses its own prefix (for example `AI_APP_`, `AI_RAG_`, `AI_AGENT_`, `AI_EVAL_`, `AI_SAFETY_`, `AI_PROD_`), and the competency map in each pack is generated from the lessons, so the two cannot drift apart.
- **Checked code.** Self-contained Python demonstrations are run by `tools/curriculum-build/check_code.py` on every build. Demonstrations that call external services (the model API, databases, embedding models) are reviewed by hand.
- **Model API.** Code examples use the Anthropic Python SDK with the model identifier held in configuration. Model identifiers, prices and API parameters change; the packs mark the lessons to review each quarter.
- **Source.** The packs are written in `tools/curriculum-build/ai/*.src.md` and generated by `ai_build.py`. Edit the source, not the generated files.
'''
doc('10-00-programme-b-ai-engineering.md', 'Programme B: AI Engineering', [AI])

# ======================================================================= 11 platform
R(15206, 15225, '''#### How grading works

Consider a student completing a JavaScript assignment.

1. **Student submits code.** The platform receives their source code and assignment.
2. **Automated testing.** A sandbox executes the code against predefined test cases.
3. **AI code evaluation.** The assessment agent examines correctness, structure, readability, logic and adherence to requirements.
4. **Grading.** The system generates a score against a predefined marking rubric.
5. **Personalised feedback.** The student receives explanations of mistakes, suggested improvements and relevant lessons to revisit.
6. **Competency tracking.** The student's academic profile updates based on demonstrated performance.''')
R(15269, 15293, '''For example (illustrative):

| Area | Progress |
|---|---|
| Overall | 72% (intermediate progress) |
| Programming fundamentals | 95% |
| HTML and CSS | 88% |
| JavaScript | 76% |
| React | 61% |
| Backend development | 45% |
| Database management | 68% |

**Agent recommendation:** The student should strengthen backend development before progressing to more advanced full-stack projects.''')
R(15971, 15996, '''For example (illustrative student progress):

| Area | Progress |
|---|---|
| Programming fundamentals | 92% |
| Python programming | 81% |
| Problem solving | 73% |
| HTML and CSS | 66% |
| JavaScript | 42% |
| Database management | 18% |

**AI tutor recommendation:** The student should revise JavaScript fundamentals before progressing into React. Database management remains a future learning requirement.

The percentages above are illustrative. In the real system, they should be calculated from demonstrated performance, not video completion or time spent on a lesson.''')
R(15929, 15965, '''Example lesson: *Understanding variables in Python* (Module 01, Lesson 08).

| Part | Stage | What happens |
|---|---|---|
| 1 | Learning objectives | Students learn what variables are, why they exist and how to use them. |
| 2 | Narrated visual lecture | An AI-produced video lesson, narrated in the instructor's cloned voice, explains variables using animated diagrams, examples and code demonstrations. |
| 3 | Guided coding | The student follows a demonstration and writes their first variable declarations. |
| 4 | Interactive exercise | Knowledge check (example below). |
| 5 | Independent practical exercise | Build a programme that stores a customer's name, age and email address, then displays the information. |
| 6 | Assessment | The student submits their code for automated tests and AI-assisted feedback. |
| 7 | Competency update | The system records whether the student has demonstrated the ability to declare and use variables correctly. |

Example knowledge check: *What does this Python code do?*

```python
customer_name = "Ashley"
```

- Creates a function called customer_name.
- Stores the text "Ashley" in a variable. **(correct: the variable `customer_name` stores a string value)**
- Prints Ashley on the screen.
- Creates a database table.

This structure repeats throughout the academy. More advanced lessons will have longer projects, more complex exercises and deeper assessments.''')
RAW[16061 - 1] = "Lecturer\tThe instructor's cloned voice (no live or recorded lectures)"
RAW[16060 - 1] = "Teaching method\tAI-produced narrated visual lessons"

PLAT_1 = r'''*Software Engineering Academy · Product and platform specification*

> **Direction update (December 2026).** Three decisions replace earlier plans in this document and in the module packs:
>
> 1. **Frontend:** the student-facing site should work like a Kajabi-style course platform (section 2). The design is our own; Kajabi is the reference for structure and user experience, not for branding or visual identity.
> 2. **Video lectures:** lectures are screen-based visual lessons produced with AI tools from the written lesson scripts: code, diagrams, terminal sessions and app demonstrations, not an avatar reading text. Nothing is filmed or recorded live (section 3).
> 3. **Voice:** the instructor will not record lectures. Narration is generated from a clone of the instructor's real voice, then refined (section 3).
>
> Earlier text that assumed recorded narration ("Record your voice", "Your recorded voice") has been updated in every module.

## 1. Core platform

| System | Responsibility |
|---|---|
| Learning engine | Courses, modules, lessons and learning paths. |
| Lecture engine | Cloned-voice narration, AI-generated visuals, animations and video production. |
| Assessment agent | Assignments, grading, feedback and progress. |
| Practical lab | Code editor, exercises and projects. |
| Student intelligence and progress system | Tracks competency, weaknesses, mastery and progression. |

### Independently managed systems

| System | Responsibility |
|---|---|
| LMS | Students, courses, enrolments and progress |
| Storefront and member site | Public sales pages, checkout, student dashboard and course player (section 2) |
| Lecture Studio | Script-to-video production with the cloned voice |
| AI Tutor | Student questions and explanations |
| Assessment Engine | Testing, grading and feedback |
| Code Sandbox | Secure execution of student code |
| Competency Engine | Skills, mastery and progression |
| Certificate Engine | Issuing completion certificates |
| Administration | Curriculum, users, analytics and publishing |

The AI Tutor and assessment agent can use OpenAI or Claude. The voice and video production pipeline is the academy's own, built around the instructor's cloned voice.

**Technology:** TypeScript throughout the platform, with Python reserved for specialised AI, audio and machine-learning components where necessary.

**Security:** student code must execute in isolated environments with strict resource limits, network restrictions and no access to other students' data or platform secrets.

## 2. Frontend experience: Kajabi-style course platform

The student-facing product should feel like a polished creator course platform rather than a university LMS. The patterns below are the ones to reproduce; the visual design, layout details, copy and branding are our own.

### 2.1 Public storefront

- **Home page:** what the academy teaches, who it is for, outcomes, sample lesson, instructor introduction, testimonials (real ones only, added once students exist) and a clear call to action.
- **Programme sales pages:** one per programme (Software Engineering, AI Engineering), with curriculum outline by module, projects students will build, duration, pricing, FAQ and an honest certification statement (academy certificate, not accredited).
- **Free preview lessons:** the first lesson of each module playable without an account.
- **Pricing and checkout:** one-off payment, instalments and subscription options; coupon codes; South African payment providers (for example PayFast, Yoco or Paystack) plus card payments.
- **Account creation:** email and password or social sign-in, email verification.

### 2.2 Member area

- **Library / dashboard:** programme cards with progress bars, "Continue where you left off", next recommended lesson from the competency engine, upcoming assessments.
- **Course player:** video on the main panel; collapsible module and lesson outline in a sidebar with completion ticks; lesson tabs for *Overview*, *Resources* (starter code, slides, transcript), *Exercise* and *Discussion*; "Mark complete" and "Next lesson" buttons; playback speed, captions and transcript search.
- **Embedded practice:** knowledge checks and the in-browser code editor sit directly under or beside the video, so students never leave the lesson.
- **AI tutor panel:** a slide-out panel available on every lesson, pre-loaded with that lesson's context (section 5).
- **Competency profile:** per-competency status and progress, with recommended revision lessons.
- **Community:** discussion threads per lesson and per module, moderated.
- **Certificates:** downloadable and verifiable certificate page per graduate.

### 2.3 Admin and creator tools

- **Course builder:** drag-and-drop modules and lessons; attach video, scripts, exercises, rubrics and competencies; content status (`DRAFT` → `IN_REVIEW` → `APPROVED` → `PUBLISHED`).
- **Page builder:** editable sales and landing pages from a small set of templates.
- **Offers and pricing:** products, bundles, coupons and payment plans.
- **Email:** welcome sequence, progress nudges, abandoned-checkout reminders.
- **Analytics:** sales, enrolments, completion, drop-off by lesson and competency results.

### 2.4 Design rules

- Clean, flat interface: no gradients; no pink or purple.
- Mobile-first: the course player must work on a phone, because many students will learn on mobile data.
- Accessibility: captions and transcripts on every video, keyboard navigation, sufficient contrast.
- Fast: video served through adaptive streaming (HLS) from a CDN; lessons should start quickly on slow connections.

### 2.5 Build or buy

Two routes are possible:

| Route | Pros | Cons |
|---|---|---|
| Build our own (Next.js storefront and member area on our LMS) | Full control; tutor, sandbox, competency engine and assessments integrated natively; no per-sale platform fees | More engineering before launch |
| Host courses on a course platform and link out to our own tools | Fastest launch | Code sandbox, AI tutor and competency tracking cannot be integrated properly; platform fees |

**Recommendation:** build our own. The academy's main differences (in-lesson coding, AI tutor, automated assessment, competency tracking) need deep integration that a hosted course platform cannot provide.

## 3. AI lecture production

The school is not built around an AI avatar reading text. Software engineering students need to see code being written, diagrams, terminal commands, running applications and real demonstrations. Every lecture is therefore a screen-based visual lesson narrated in the instructor's cloned voice. An on-screen presenter is used only where it adds something (section 3.6).

Nothing is filmed and no lecture narration is recorded. The only recording is a one-off voice dataset used to build the clone (section 3.3).

Production has three components:

| Component | What it produces | Primary tools | Alternatives |
|---|---|---|---|
| AI video production | Finished lecture videos assembled from narration, visuals and demonstrations | Remotion (programmatic composition), FFmpeg | DaVinci Resolve or Kdenlive for manual assembly and polish; CapCut for quick edits and subtitles |
| AI voice production | Narration in the instructor's cloned voice | Chatterbox (open-source voice cloning, runs locally) | Piper (fine-tuned custom voice, fallback); Audacity for cleaning the voice dataset and final audio |
| AI visual production | Slides, diagrams, animations, code and terminal demonstrations, app walkthroughs | Excalidraw (diagrams), Canva (slides), Remotion components (animated diagrams and code), Playwright and VHS (scripted browser and terminal demonstrations) | OBS Studio for screen capture; Google Flow for occasional illustrative scenes |

### 3.1 Production pipeline

| Step | Stage | Tools | Output |
|---|---|---|---|
| 1 | Lesson content | Academy content assistant (Claude or OpenAI), instructor review | Script, learning objectives, examples, exercises (already in each module pack) |
| 2 | Script preparation | Lecture Studio | Script split into scenes; pronunciation dictionary for technical terms, code and acronyms |
| 3 | Narration generation | Chatterbox with the instructor's voice reference | Narration audio per scene |
| 4 | Narration refinement | Lecture Studio, Audacity | Problem sentences regenerated; pacing, emphasis and loudness corrected |
| 5 | Slides and diagrams | Canva, Excalidraw, Remotion components | Slides, architecture diagrams, ER diagrams, flowcharts |
| 6 | Code and terminal demonstrations | Playwright (browser), VHS (terminal), Monaco editor animations; OBS for anything that cannot be scripted | Screen-based demonstrations, captured without voice |
| 7 | Illustrative scenes (optional) | Google Flow | Short concept visuals for lesson introductions |
| 8 | Video composition | Remotion; DaVinci Resolve or Kdenlive for manual fixes | Narration, visuals, demonstrations, captions and transitions synchronised |
| 9 | Encoding | FFmpeg | Adaptive streaming files (HLS), captions, transcript |
| 10 | Review | Instructor and technical reviewer | Technical accuracy, narration quality, accessibility |
| 11 | Publish | Course builder | Lesson live in the course player |

### 3.2 Pilot first, then automate

There are roughly 150 lessons across Programme A. Building each one by hand in Canva and a video editor does not scale, and every change to a code example would mean re-editing a video. Production therefore runs in two phases:

- **Phase 1: pilot (Module 01, 12 lessons).** Use the manual tools (Canva, Excalidraw, OBS, DaVinci Resolve or Kdenlive) with Chatterbox narration. This settles the visual style, the narration quality and how long a lesson takes to produce.
- **Phase 2: scale (Modules 02-08).** Move the settled style into Remotion templates so lessons render from the lesson package (script, storyboard, code, narration). Code and terminal demonstrations are scripted with Playwright and VHS, so a corrected example is re-rendered instead of re-recorded.

### 3.3 Cloning the instructor's voice

Voice cloning still needs clean reference audio of the instructor speaking. This is a one-off voice dataset, not lecture recording:

- **Zero-shot clone (Chatterbox):** a short, clean reference clip (well under a minute) is enough to start; a few minutes of varied speech gives more consistent results.
- **Fine-tuned voice (Piper or similar):** roughly 1-3 hours of clean, varied speech read from prepared scripts, including technical vocabulary.
- Record the dataset in a quiet room with one good microphone and the same setup throughout. Clean it in Audacity (noise reduction, consistent levels) before use.

**Voice tool assessment:**

| Tool | Clones your voice | Fit |
|---|---|---|
| Chatterbox | Yes, from a voice reference | First choice. Runs locally, no per-minute charges, open-source licence. Its audio carries an inaudible watermark identifying it as generated. |
| Piper | Only by training a custom voice on your dataset | Fallback if Chatterbox quality is not good enough for long lectures. The current repository is GPL-licensed. |
| Kokoro | No (preset voices only) | Not suitable: it cannot speak in your voice. |
| Audacity | Not a TTS tool | Cleaning the voice dataset and final narration audio. |
| Commercial cloning services | Yes | Excluded by the earlier "no commercial voice API" decision. |

Chatterbox keeps that decision intact: no commercial voice API is needed.

**Safeguards:**

- Store the voice reference, any fine-tuned model and the dataset privately; only the Lecture Studio may use them.
- State on the course pages that lectures are narrated with an AI-generated version of the instructor's voice.
- Log every generated narration (script version, model version, reviewer).

### 3.4 Screen demonstrations without recording yourself

The instructor does not appear on camera and does not narrate live. Demonstrations are captured as silent screen footage and narrated afterwards with the cloned voice:

- **Browser and application walkthroughs:** Playwright scripts drive the app at a readable pace and record the screen.
- **Terminal sessions:** VHS renders a terminal session from a script file, so commands, typing speed and output are exactly reproducible.
- **Code being written:** animated in Remotion or a Monaco-based player from the lesson's code files.
- **Anything that cannot be scripted:** captured with OBS Studio as screen-only footage, no microphone.

### 3.5 Licences to confirm before commercial use

Free does not mean unrestricted commercial use. Confirm each of these against the current terms before launch:

| Tool | What to check |
|---|---|
| Chatterbox | Licence of the code and model weights for commercial narration |
| Piper | GPL terms (affect distributing the software, not the audio it generates) and the licence of any base voice used |
| Remotion | Free for individuals and very small companies; a company licence is needed once the team grows past the free threshold |
| Canva | Licence terms for template elements used in a paid course |
| CapCut | Terms covering commercial use of exported videos and uploaded content |
| Google Flow | Commercial use of generated clips, and credit limits |
| HeyGen, Synthesia | Free tiers add watermarks and limit length; paid plan needed for any published use |

### 3.6 AI presenter (limited use)

HeyGen or Synthesia can produce a talking presenter using a digital version of the instructor. Use it only for short pieces where a face helps: the programme welcome video, module introductions and the sales page. Never use it for technical teaching content. Free tiers are watermarked and length-limited, so this needs a paid plan or can wait until after launch.

### 3.7 Lesson length standards

| Content type | Recommended standard |
|---|---|
| Short lesson | 5-12 minutes |
| Complex lesson | 12-20 minutes |
| Practical exercise | 10-30 minutes |
| Module project | 3-10 hours |
| Knowledge checks | 3-8 per lesson |
| Assessment | At least one per lesson or lesson group |
| Module revision | Summary, practice test and review |

### 3.8 Lesson content package

Each lesson is stored as a structured package so the Lecture Studio, course player, AI tutor and assessment engine all read the same source:

```text
lesson/
├── lesson.json
├── script.md
├── narration/
│   ├── audio.wav
│   └── transcript.md
├── visuals/
│   ├── diagrams/
│   └── animations/
├── code/
│   ├── starter/
│   └── solution/
├── exercises/
│   ├── questions.json
│   └── tests/
├── assessment/
│   ├── rubric.json
│   └── grading-guidelines.md
└── metadata/
    └── competencies.json
```

`narration/audio.wav` is the refined cloned-voice output, not a recording.

## 4. How each lesson is taught

Every lesson follows a consistent instructional structure.
'''
PLAT_5 = r'''## 5. The AI tutor

The tutor is available in every lesson through the course player. It behaves like a patient software engineering instructor, not a general chatbot: it explains, gives progressive hints and checks understanding, but does not hand out answers to active assessments. Module 01 section 7 holds the full tutor specification and the context package format; each module pack adds module-specific capabilities.

**How it works:**

- **Context:** each request carries the student's programme, current lesson, completed lessons, demonstrated competencies and the instructional policy (progressive hints, no assessment answers, adapt to ability).
- **Knowledge:** the tutor retrieves the lesson scripts, exercises and rules from the academy's own curriculum store. The model's general knowledge is never the only source of truth.
- **Model:** OpenAI or Claude.
- **Voice (optional):** tutor answers can be read aloud in the instructor's cloned voice, so the tutor sounds like the lecturer. Label it clearly as AI.
- **Privacy:** the tutor sees the current student's code and history only, never other students' data.

The tutor should teach rather than simply give students answers. It should encourage problem-solving and independent thinking.

## 6. The autonomous assessment agent
'''
PLAT_7 = r'''## 7. The student competency engine
'''
PLAT_8 = r'''## 8. Assessment architecture

Every lesson and assessment is linked to specific competencies.
'''
PLAT_9 = r'''## 9. Learning experience

The target audience:

- Absolute beginners with no programming experience.
- People who understand basic programming but cannot independently build applications.
- Intermediate developers wanting to become full-stack developers.
- Developers wanting to learn AI engineering and AI-assisted software development.

A student's learning journey:

1. **Narrated visual lecture:** an AI-produced lesson in the instructor's cloned voice, with diagrams, animations and code demonstrations.
2. **Interactive learning:** students answer questions, manipulate examples, complete coding exercises and receive immediate feedback.
3. **AI tutor:** students can ask questions at any point. The tutor explains concepts, gives hints and adapts to the student.
4. **Practical assignment:** students complete exercises and build actual applications using an integrated coding environment.
5. **Automated assessment:** a grading agent evaluates submissions against predefined rubrics, supported by deterministic tests.
6. **Competency tracking:** the system updates the student's demonstrated skills, identifies weaknesses and recommends next steps.

There will be no dependency on live lecturers. Human review can still be introduced for disputed or high-stakes assessments.

## 10. Platform systems derived from the curriculum
'''
PLAT_11 = r'''## 11. Build order

Keep two workstreams distinct:
'''
PLAT_12 = r'''## 12. Decisions

### Locked in for the first version

'''
PLAT_END = r'''### Recorded in the planning conversation

- **Certification:** the academy issues its own certificates of completion first, clearly distinguished from nationally accredited qualifications. Formal accreditation in South Africa is a later objective.
- **Teaching format:** AI-produced narrated visual lectures, interactive exercises, practical projects and an AI tutor available throughout.
- **Reference material:** the instructor's previous bootcamp repository is used only to identify knowledge areas. Its content is not reproduced or redistributed (see `12-repository-audit-and-early-proposal.md`).
- **Earlier idea reused:** software that converts written learning material into audio, optionally video, with simplified explanations. The Lecture Studio is the full version of that idea.

### Open

- Confirm Chatterbox narration quality on a full Module 01 lesson; fall back to a fine-tuned Piper voice if needed (section 3.3).
- Confirm tool licences for commercial use (section 3.5).
- Whether to pay for an AI presenter for welcome and introduction videos (section 3.6).
- Payment providers and pricing model (section 2.1).
- Mapping between Module 01's five-level progress scale and the three competency states (Module 01, section 8).
'''
doc('11-platform-and-production.md', 'Platform, Lecture Production and AI Tutor', [
    PLAT_1, (15929, 15965, NOSEC),
    PLAT_5, (15196, 15226, NOSEC),
    PLAT_7, (15263, 15294, NOSEC),
    PLAT_8, (15998, 16003, NOSEC),
    PLAT_9, (16039, 16055, NOSEC),
    PLAT_11, (15560, 15567, NOSEC),
    PLAT_12, (16058, 16072, NOSEC), PLAT_END])

# ======================================================================= 12 audit
R(15416, 15416, '### Programme A: Software Engineering')
R(15469, 15469, '### Programme B: AI Engineering')
R(15358, 15400, '''**Status:** repository accessible · first-pass audit of the complete directory tree on the main branch.

| Item | Count | Notes |
|---|---|---|
| Learning module folders | 51 | 26 in Level 1 (Python), 20 in Level 2 (Software engineering), 5 in Level 3 (Deployment) |
| PDF files | 61 | Learning materials and readings |
| Python files | 118 | Examples and exercises |
| JavaScript files | 171 | Includes bundled/vendor files |
| HTML files | 28 | Examples and application files |

### Existing curriculum coverage

| Area | Existing coverage |
|---|---|
| Programming fundamentals | Python, variables, data types, logic |
| Problem solving | Pseudocode, algorithms, recursion |
| Intermediate Python | Functions, lists, dictionaries, OOP |
| Software development | Debugging, exception handling, Git |
| Databases | Relational databases, SQL, SQLite |
| Web development | HTML, semantic HTML, CSS, Bootstrap |
| Backend development | Django applications |
| Software quality | Software design, unit testing |
| Deployment | Git workflows, Docker, static deployment |
| Documentation | Software documentation |

This broadly aligns with HyperionDev's publicly described progression from Python fundamentals through databases and Django to deployment and Docker.''')
AUDIT_HEAD = r'''*Reference record. The curriculum in files 00-09 supersedes the proposal in section 3.*

> The repository audited here is the instructor's private bootcamp repository. It is used only as a reference for identifying knowledge areas, not as content to reproduce or redistribute without permission.

## 1. Repository audit: first findings
'''
AUDIT_2 = '## 2. What our academy should improve\n'
AUDIT_3 = '''## 3. First curriculum proposal (superseded)

This was the first proposal. Programme A was then expanded into the eight detailed module packs (files 01-08), and Programme B was replaced by the nine-module AI Engineering structure (file 10).
'''
doc('12-repository-audit-and-early-proposal.md', 'Repository Audit and Early Curriculum Proposal', [
    AUDIT_HEAD, (15358, 15403, NOSEC), AUDIT_2, (15405, 15413, NOSEC), AUDIT_3, (15415, 15509, NOSEC)])

# ======================================================================= 13 archive
ARCH = r'''> **Superseded.** These are the v1 Academy Curriculum Blueprint module summaries. The detailed module packs (files 01-08) and the final capstone (file 09) replace them: lesson lists, lesson counts and the capstone rubric here are out of date. They are kept because the practical exercise ideas and competency gates may still be useful when writing extra exercises.
>
> Lesson counts here vs the detailed packs: M01 12 (unchanged), M02 17 → 20, M03 18 → 20, M04 17 → 20, M05 17 → 20, M06 14 → 20, M07 15 → 20, M08 15 → 20. The capstone rubric here uses percentage weights; file 09 uses a 100-mark rubric with mandatory minimums.
'''
for _n in [15645, 15672, 15706, 15739, 15769, 15801, 15828, 15856]:
    R(_n, _n + 2, '## ' + undash(L(_n).strip()) + '\n\n*' + undash(L(_n + 1).strip()) + ' · ' + undash(L(_n + 2).strip().replace('Estimated: ', '')) + '*')
R(15885, 15885, '## Final capstone project (superseded by file 09)')
JUNK.add(15892)
doc('13-archive-blueprint-v1-module-summaries.md', 'Archive: Blueprint v1 Module Summaries', [ARCH, (15645, 15926, NOSEC)])

NOTES = r'''*What was done to turn the pasted conversation into this document set, and what still needs a decision.*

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
| Six-module AI Engineering draft and the early "Pathway 02" list | Nine-module AI Engineering structure | Topic pool in `10-00-programme-b-ai-engineering.md` |
| First curriculum proposal and "Pathway 01" list | Programme A module packs | `12-repository-audit-and-early-proposal.md` |
| Recorded narration ("Record your voice", "Your recorded voice") | Narration generated from the instructor's cloned voice, then refined | Updated in Modules 04, 05, 07, 08 and the platform document |

## 4. Direction changes applied (December 2026)

- **Kajabi-style frontend:** a storefront, member area, course player and creator tools are specified in `11-platform-and-production.md` section 2. The design is original; Kajabi is the reference for structure and user experience, not branding.
- **AI-produced video lectures:** screen-based visual lessons (code, diagrams, terminal, app demonstrations), not avatar-led. Tool stack, pipeline and pilot plan are in section 3. No lecture is filmed or recorded.
- **Cloned voice:** narration comes from a clone of the instructor's real voice (Chatterbox first), refined after generation (section 3.3). The AI tutor can optionally answer in the same voice (section 5).

## 5. Completed since the first clean-up

- **Module 01, Lessons 01-04:** written in full (narration, visual direction, demonstrations, knowledge checks with answers, exercises), and Module 01 now has module-level learning outcomes.
- **Answer keys:** every taught lesson in Modules 01-08 has a knowledge check with an answer key, marked as hidden from students until submission. Lessons that had no knowledge check were given one.
- **Visual direction:** every lesson in Modules 01-08 has original visual direction for the AI visual pipeline, replacing the removed scraped images.
- **AI Engineering programme:** all nine module packs (180 lessons) and the capstone brief are written, each lesson with answer key and visual direction.
- **Repository:** the curriculum and its build tools live in the `software-school` GitHub repository. The private reference bootcamp's address and identifier were removed from the committed source text because the repository is public.
- **Checks:** `validate.py` checks dashes, code fences and tables; `check_code.py` runs every self-contained Python demonstration in the AI packs (it needs NumPy, pandas, scikit-learn, SciPy and PyTorch installed).

## 6. Still missing

- **Full-length narration for the AI packs:** AI lessons carry concise narration paragraphs. Expand them to full spoken scripts before voice generation, as was done for Module 01.
- **Starter repositories and datasets:** every module project and both capstones refer to starter kits, seed data, hidden evaluation sets and hidden test suites. None of these are built yet.
- **Examination question banks:** each pack specifies the examination format and sections; the questions themselves still need writing, in several versions per examination.
- **Demonstrations that need services:** code that calls the model API, databases or embedding models is reviewed by hand, not executed by the build. Run each once against real services before recording.

## 6. Decisions needed

1. **Voice engine:** Chatterbox is the first choice (local, open-source, no commercial API). Confirm its quality on a full Module 01 lesson; the fallback is a Piper voice fine-tuned on your dataset.
2. **Voice dataset:** record a short clean reference for Chatterbox now; record 1-3 hours only if a fine-tuned voice is needed. This is training data, not lecture recording.
3. **AI presenter:** limited to welcome, module-introduction and sales videos (HeyGen or Synthesia, paid plan). Decide whether that is worth paying for at launch.
4. **Production pilot:** produce Module 01 with the manual tools first, then move to Remotion templates for Modules 02-08.
5. **Competency scale:** confirm the mapping between Module 01's five progress levels and the three assessment states.
6. **Build or buy the frontend:** recommendation is to build our own Kajabi-style site so the code sandbox, AI tutor and competency engine are integrated.
7. **Payments and pricing:** payment providers, once-off vs instalments vs subscription.
8. **Programme B entry and pricing:** whether AI Engineering is sold separately, as a follow-on discount or as a combined track, and whether the 52-63 week length should be split into two certificates.
9. **Model API review:** AI code examples name current model identifiers. Assign an owner to review identifiers, prices and API parameters each quarter.
10. **Reference bootcamp in file 12:** the audit names the reference bootcamp and summarises its structure. The repository is public; decide whether to keep that file, anonymise it or move it to a private repository.
'''
doc('99-cleanup-notes.md', 'Cleanup Notes, Changes and Open Decisions', [NOTES])
