# Platform, Lecture Production and AI Tutor

*Software Engineering Academy · Product and platform specification*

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

Example lesson: *Understanding variables in Python* (Module 01, Lesson 08).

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

This structure repeats throughout the academy. More advanced lessons will have longer projects, more complex exercises and deeper assessments.

## 5. The AI tutor

The tutor is available in every lesson through the course player. It behaves like a patient software engineering instructor, not a general chatbot: it explains, gives progressive hints and checks understanding, but does not hand out answers to active assessments. Module 01 section 7 holds the full tutor specification and the context package format; each module pack adds module-specific capabilities.

**How it works:**

- **Context:** each request carries the student's programme, current lesson, completed lessons, demonstrated competencies and the instructional policy (progressive hints, no assessment answers, adapt to ability).
- **Knowledge:** the tutor retrieves the lesson scripts, exercises and rules from the academy's own curriculum store. The model's general knowledge is never the only source of truth.
- **Model:** OpenAI or Claude.
- **Voice (optional):** tutor answers can be read aloud in the instructor's cloned voice, so the tutor sounds like the lecturer. Label it clearly as AI.
- **Privacy:** the tutor sees the current student's code and history only, never other students' data.

The tutor should teach rather than simply give students answers. It should encourage problem-solving and independent thinking.

## 6. The autonomous assessment agent

This should be one of the platform's most important capabilities.

Every student should have an AI academic agent that understands:

- Their enrolled programme.
- Lessons completed.
- Assessment history.
- Programming weaknesses.
- Projects submitted.
- Demonstrated competencies.
- Current learning level.

#### How grading works

Consider a student completing a JavaScript assignment.

1. **Student submits code.** The platform receives their source code and assignment.
2. **Automated testing.** A sandbox executes the code against predefined test cases.
3. **AI code evaluation.** The assessment agent examines correctness, structure, readability, logic and adherence to requirements.
4. **Grading.** The system generates a score against a predefined marking rubric.
5. **Personalised feedback.** The student receives explanations of mistakes, suggested improvements and relevant lessons to revisit.
6. **Competency tracking.** The student's academic profile updates based on demonstrated performance.

I would not let an LLM independently decide every grade. Use deterministic tests wherever possible, a structured rubric for qualitative assessment, and human review for disputed or high-stakes assessments.

## 7. The student competency engine

I would go beyond conventional course completion percentages.

A student should not graduate simply because they watched all the videos.

The platform should maintain a competency profile.

For example (illustrative):

| Area | Progress |
|---|---|
| Overall | 72% (intermediate progress) |
| Programming fundamentals | 95% |
| HTML and CSS | 88% |
| JavaScript | 76% |
| React | 61% |
| Backend development | 45% |
| Database management | 68% |

**Agent recommendation:** The student should strengthen backend development before progressing to more advanced full-stack projects.

This makes the learning experience adaptive rather than simply sequential.

## 8. Assessment architecture

Every lesson and assessment is linked to specific competencies.

Every coding submission should pass through four evaluation stages:

1. Automated execution: Run the student's code in an isolated environment.
2. Deterministic tests: Check whether the expected outputs and requirements are satisfied.
3. AI rubric assessment: Evaluate code quality, reasoning, structure and the student's explanation.
4. Competency update: Record demonstrated skills and identify gaps.

We should also allow students to challenge a grade and request reassessment.

## 9. Learning experience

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

We should now treat the curriculum as a product specification.

The platform needs these core systems:

| System | Primary responsibility |
|---|---|
| Learning Management System | Courses, lessons, enrolments and progress |
| Lecture Studio | Producing and managing narrated lessons |
| Video Composition Engine | Combining audio, visuals and animations |
| Interactive Exercise Engine | Running knowledge checks and exercises |
| AI Tutor | Explaining concepts and helping students |
| Code Sandbox | Safely executing student code |
| Assessment Engine | Testing and grading submissions |
| Competency Engine | Tracking demonstrated skills |
| Project Workspace | Managing practical projects |
| Certificate Engine | Issuing completion certificates |
| Admin Console | Managing courses, content and students |
| Analytics Engine | Measuring learning performance |

A crucial security requirement: student code must execute in isolated environments with strict resource limits, network restrictions and no access to other students' data or platform secrets.

## 11. Build order

Keep two workstreams distinct:

| Curriculum workstream | Platform workstream |
|---|---|
| Full curriculum map | Learning management system |
| Learning objectives | Student dashboard |
| Lesson scripts | Lecture Studio |
| Practical assignments | Coding environment |
| Assessment rubrics | Assessment engine |
| Competency framework | AI tutor and competency tracking |

The curriculum must define what the platform needs to support. We should avoid building a large learning platform before we understand the actual teaching and assessment requirements.

## 12. Decisions

### Locked in for the first version

| Decision | Recommendation |
|---|---|
| Starting level | Absolute beginner |
| Teaching method | AI-produced narrated visual lessons |
| Lecturer | The instructor's cloned voice (no live or recorded lectures) |
| Live classes | Not required |
| Programming foundations | Python |
| Professional development language | TypeScript |
| Frontend | React and Next.js |
| Backend | Node.js and TypeScript |
| Database | PostgreSQL |
| Assessment | Automated tests + AI grading |
| AI tutor | Available throughout |
| Final qualification | Academy certificate of completion initially |
| Accreditation | Future objective |

One important curriculum choice: AI-assisted development should be introduced gradually from Module 02, not withheld until the end. Students need to learn how to use AI as an engineering assistant while still demonstrating that they understand the code they produce.

### Recorded in the planning conversation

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
