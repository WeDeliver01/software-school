# Repository Audit and Early Curriculum Proposal

*Reference record. The curriculum in files 00-09 supersedes the proposal in section 3.*

> The repository audited here is the instructor's private bootcamp repository. It is used only as a reference for identifying knowledge areas, not as content to reproduce or redistribute without permission.

## 1. Repository audit: first findings

**Status:** repository accessible · first-pass audit of the complete directory tree on the main branch.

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

This broadly aligns with HyperionDev's publicly described progression from Python fundamentals through databases and Django to deployment and Docker.

Important limitation: This is a structural audit of the repository, not yet a detailed review of every page of all 61 PDFs. The next content review should establish the precise learning outcomes, exercises, assessment requirements and depth of each topic.

## 2. What our academy should improve

We should not simply recreate this curriculum with different videos. We should build a more current, integrated learning experience.

I see six important opportunities:

1. Modern development: Introduce JavaScript, TypeScript, React and Next.js as core technologies rather than stopping at HTML, CSS and Django.
2. Practical backend engineering: Teach APIs, authentication, authorization, database design, background jobs and application architecture.
3. Professional engineering practices: Expand automated testing, debugging, Git collaboration, CI/CD, security and production deployment.
4. AI engineering: Teach students how to build AI applications, work with LLMs, implement RAG systems and develop agents.
5. Real-world projects: Every major learning area should result in something demonstrable in a student's portfolio.
6. Individualised teaching: The AI tutor should identify exactly where a student struggles and adapt explanations and exercises accordingly.

## 3. First curriculum proposal (superseded)

This was the first proposal. Programme A was then expanded into the eight detailed module packs (files 01-08), and Programme B was replaced by the nine-module AI Engineering structure (file 10).

This is the direction I recommend. It combines software engineering and AI engineering, while allowing students to enter without previous programming experience.

### Programme A: Software Engineering

#### Core programme

Beginner to intermediate

#### Module 1: Computing and programming foundations

- How computers, operating systems and the internet work
- Programming logic and computational thinking
- Python fundamentals
- Variables, data types and control structures
- Functions, data structures and debugging

#### Module 2: Intermediate programming

- Object-oriented programming
- Algorithms and data structures
- Error handling and file operations
- Clean code and modular programming
- Git and GitHub

#### Module 3: Web development

- HTML and CSS
- JavaScript fundamentals
- Responsive interfaces
- DOM manipulation and browser APIs
- TypeScript

#### Module 4: Modern frontend engineering

- React
- Components, state and hooks
- Routing and application architecture
- Next.js
- Forms and frontend validation

#### Module 5: Backend engineering

- Server-side programming
- REST APIs
- Authentication and authorization
- Business logic
- Backend architecture

#### Module 6: Databases

- Relational database concepts
- PostgreSQL
- SQL and database design
- Relationships and migrations
- Data integrity and security

#### Module 7: Professional software engineering

- Software testing
- Unit and integration testing
- Debugging and performance
- Application security
- Code reviews and collaboration

#### Module 8: Deployment and production

- Linux and command-line tools
- Docker
- CI/CD
- Cloud deployment
- Monitoring and maintenance

Final capstone: Build and deploy a complete production-style software application.

### Programme B: AI Engineering

#### Specialisation

Beginner to intermediate, with programming foundations

#### Module 1: AI foundations

- What artificial intelligence is
- Machine learning fundamentals
- Neural networks
- Generative AI
- Large language models

#### Module 2: Python for AI

- Python for data processing
- Working with datasets
- NumPy and Pandas
- Data visualisation
- Basic statistical concepts

#### Module 3: LLM application development

- How LLMs work
- Prompt engineering
- Structured outputs
- Tool calling
- AI application architecture

#### Module 4: Retrieval-Augmented Generation

- Embeddings
- Vector databases
- Document processing
- Semantic search
- Building knowledge-based AI systems

#### Module 5: AI agents

- Agent architecture
- Tools and capabilities
- Planning and execution
- Multi-agent systems
- Memory and state management

#### Module 6: AI product engineering

- Building AI-powered applications
- Evaluation and testing
- Guardrails and reliability
- Cost and latency optimisation
- Deployment and monitoring

Final capstone: Build an AI-powered product that solves a real-world problem.
