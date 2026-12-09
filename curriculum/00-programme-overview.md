# Programme A: Software Engineering

*Software Engineering Academy · Programme A: Software Engineering · Curriculum and platform specification*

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
