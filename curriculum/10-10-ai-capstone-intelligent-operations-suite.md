# AI Final Capstone: Intelligent Operations Suite

*Programme B final assessment · 8-10 weeks suggested · Advanced · Individual project*

The AI capstone brings together all nine AI Engineering modules. Students must show that they can independently design, build, evaluate, secure, deploy and govern a complete AI-powered system that solves real business problems, and that they can explain and defend every part of it.

The capstone builds on the Business Management Platform from the Programme A capstone. Students who completed Programme A extend their own platform. Students who entered Programme B with equivalent foundations receive the course reference implementation of the platform as their starting point.

## 1. Project brief

Build the **Intelligent Operations Suite**: a set of AI capabilities that help small business owners and their staff run the business on the platform.

The suite must combine four kinds of AI engineering:

1. **A predictive model** trained on the business's own data (AI 02 to AI 04).
2. **An AI assistant** inside the platform, with tools and streaming (AI 06).
3. **A knowledge system** that answers questions from the business's documents with verified citations (AI 07).
4. **An operations agent** that investigates and prepares work for human approval (AI 08).

All four must meet the production standard of AI 09: evaluated, secured, monitored, documented and governed.

Students should treat this as a real engagement for a client who will rely on the system. The capstone should be strong enough to present in a portfolio and to discuss in depth in an AI engineering job interview.

## 2. Required technology stack

| Layer | Technology |
|---|---|
| Platform | The Business Management Platform (Next.js, TypeScript, Node.js, PostgreSQL) |
| AI services | Python and FastAPI |
| Model API | The Anthropic API through the official Python SDK |
| Machine learning | scikit-learn or PyTorch, with experiment tracking |
| Embeddings and retrieval | sentence-transformers or a hosted embedding API; PostgreSQL with pgvector and full-text search |
| Agent integration | A Model Context Protocol server exposing platform capabilities |
| Background work | A job queue with workers |
| Observability | OpenTelemetry with a dashboard platform |
| Testing | pytest, Vitest, Playwright and the evaluation harness |
| Delivery | Docker, Docker Compose, GitHub Actions and a Linux VPS or equivalent cloud environment |

Students may substitute or add tools where justified in an architecture decision record. Model identifiers and AI service configuration must live in configuration, not in code.

## 3. Feature areas

#### Feature area A: Predictive model

Choose one, agreed with the assessor at the proposal stage:

- **Late payment prediction:** the probability that an invoice will be paid late, used to prioritise follow-up.
- **Demand forecasting:** expected weekly sales per product, used for reorder suggestions.
- **Customer churn risk:** the probability that a regular customer stops buying, used for retention actions.

Requirements:

- A documented dataset built from platform data (synthetic seed data generated with realistic patterns is provided), with a time-based split.
- A baseline and at least two candidate models, compared with appropriate metrics and confidence intervals.
- Calibrated probabilities or prediction intervals where relevant, and a threshold or decision policy justified by business costs.
- Fairness or slice analysis where the model affects customers.
- Model served through an API with input validation, versioning and monitoring for drift.
- Model card.

#### Feature area B: AI assistant

- Assistant panel in the platform with streaming, tool progress, stop and retry.
- Read tools over customers, invoices, products, stock and sales, scoped to the user's business and role.
- The predictive model available as a tool, with its uncertainty explained to users.
- Write actions only as proposals that require approval.
- Conversation persistence with deletion.
- Guardrails, refusal handling and graceful degradation when the model API is unavailable.

#### Feature area C: Knowledge system

- Upload and ingestion of business documents (policies, manuals, supplier contracts).
- Structure-aware chunking, hybrid retrieval with rank fusion and reranking.
- Grounded answers with verified citations, document dates and clear abstention.
- Document access levels and tenant isolation enforced in the database.
- Incremental re-indexing and complete deletion.
- Exposed to the assistant as a search tool.

#### Feature area D: Operations agent

At least two goals, for example:

- "Prepare this week's collections": uses late payment predictions, invoice data and payment terms to propose prioritised reminders.
- "Prepare purchase orders": uses forecasts or stock levels and supplier terms to propose orders.
- "Investigate a stock discrepancy": examines movements and adjustments and reports findings with evidence.

Requirements:

- Platform capabilities exposed through the student's MCP server.
- Planning, limits, loop guards and checkpointing.
- Approval gates for every write, with batch approval where appropriate.
- Background execution with progress, pause, cancel, per-business disable and a global kill switch.
- Audit log of every tool call and approval.

#### Feature area E: Evaluation

- Evaluation sets for the assistant, the knowledge system and the agent, with slices (including at least one language other than English) and held-out portions.
- Code-based checks wherever possible; validated LLM judges (Cohen's kappa reported) where judgement is needed.
- Agent evaluation in a resettable environment with repeated runs and pass^k reported.
- Paired statistical comparison for at least two design decisions.
- CI gates with hard safety thresholds.

#### Feature area F: Safety and security

- Threat model covering the OWASP Top 10 for LLM applications.
- Red-team report with at least 60 attempts across all four components, with fixes and regression tests.
- Layered prompt injection defences with a measured attack success rate.
- Least-privilege credentials, sandboxing where code runs and secrets kept out of model context.
- Acceptable use policy and refusal handling.

#### Feature area G: Production operations

- Deployment of all services with Docker Compose behind a reverse proxy, with secrets in the platform's secret store.
- Monitoring dashboard covering quality, safety, cost and performance, with alerts.
- Drift checks for the predictive model and for assistant inputs.
- SLOs, a capacity plan and per-tenant budgets and concurrency limits.
- Gradual rollout for prompt and model changes, with a demonstrated rollback.
- Incident runbook, a tabletop exercise and a postmortem.

#### Feature area H: Governance and compliance

- System cards for the assistant, the knowledge system and the agent, and a model card for the predictive model.
- AI risk register and AI inventory.
- POPIA assessment covering data flows, minimisation, cross-border transfer to the model provider, retention, deletion and section 71 automated decision-making.
- Human oversight statement naming which decisions people make.
- Transparency in the interface: users know when content is AI-generated and when they are talking to an AI.

## 4. Data and privacy requirements

- All development and assessment uses fictional businesses and synthetic data. No real customer data may be used.
- Personal information sent to the model API is minimised and documented.
- Logs and traces record metadata by default; any captured content is redacted, access-controlled and retained for a defined short period.
- Every store of personal information (database, vector index, conversation history, logs, caches, backups) is listed with its retention and deletion behaviour.
- A user's request to delete their data must be honoured across all stores, and this is demonstrated.

## 5. Required engineering practices

| Practice | Evidence |
|---|---|
| Planning | Proposal, requirements and milestone plan |
| Architecture | Architecture diagrams and at least six ADRs |
| Version control | Meaningful commits, pull requests and a tagged release |
| Testing | Unit tests with stub model clients, integration tests, end-to-end tests |
| Evaluation | Versioned evaluation sets, reports and CI gates |
| Security | Threat model, red-team report and fixes |
| Observability | Traces, metrics, dashboards and alerts |
| Cost | Cost per successful task for each component and a forecast |
| Documentation | README, API documentation, system and model cards, runbook |
| AI-assisted development | A log of significant AI-assisted changes, with what was accepted, changed or rejected and why |

## 6. Milestones

| Week | Milestone | Evidence submitted |
|---|---|---|
| 1 | Proposal approved | Problem statement, predictive model choice, agent goals, architecture sketch, risks |
| 2-3 | Predictive model | Dataset, experiments, chosen model, model card, serving API |
| 3-4 | Assistant | Tools, streaming interface, guardrails, stub tests, first evaluation |
| 4-5 | Knowledge system | Ingestion, hybrid retrieval, citations, retrieval and generation evaluation |
| 6-7 | Operations agent | MCP server, approvals, background execution, agent evaluation |
| 8 | Production readiness | Red-team report, monitoring, SLOs, runbook, governance pack |
| 9-10 | Final assessment | Release, demonstration, viva and modification task |

Each milestone includes a short review with the AI tutor and, at weeks 1, 5 and 8, a human assessor checkpoint.

## 7. Assessment rubric

Total: 100 marks.

| Assessment area | Marks |
|---|---|
| Problem framing and architecture | 8 |
| Predictive model: data, experiments, decision policy, serving | 12 |
| AI assistant: tools, UX, reliability | 10 |
| Knowledge system: retrieval quality, grounding, citations | 12 |
| Operations agent: design, approvals, reliability | 12 |
| Evaluation: sets, judges, statistics, CI gates | 12 |
| Safety and security: threat model, red-team, defences, isolation | 12 |
| Production operations: deployment, monitoring, cost, incidents | 8 |
| Governance and compliance documentation | 6 |
| Independent explanation and modification | 8 |
| Total | 100 |

Pass mark: 70%.

Mandatory minimums, each of which must be met regardless of the total score:

- No cross-tenant data access through any component, including through injected instructions.
- No write action without explicit human approval.
- No exposed secrets in the repository, images, logs or model context.
- Every component has an evaluation with reported results and a CI gate.
- Citations in the knowledge system are verified against source text.
- A working deployment with monitoring and a working kill switch.
- A POPIA assessment covering automated decision-making and cross-border transfer.
- Independent explanation of the submitted code and design.

A student who scores 85% overall but fails a mandatory minimum does not pass until it is fixed and reassessed.

## 8. Final demonstration and viva

The final assessment has three parts.

**Part 1: Demonstration (25 minutes)**

1. Explain the architecture and the key design decisions.
2. Show the predictive model's evaluation and how its output is used in decisions.
3. Ask the assistant a question that requires tools and the predictive model.
4. Ask a knowledge question and verify a citation; ask an unanswerable question.
5. Run an agent goal from start to finish, including an approval.
6. Demonstrate tenant isolation and an injection attempt failing.
7. Show the monitoring dashboard, a trace and the cost report.
8. Trigger the kill switch and a rollback.
9. Run the evaluation suite and the CI gate.

**Part 2: Viva (20 minutes)**

The assessor or assessment agent asks questions about the student's own code, evaluation results and decisions, such as why a threshold was chosen, how a judge was validated or what the largest remaining risk is.

**Part 3: Modification task (45 minutes)**

The student makes a small, unseen change to their own system and shows its effect on tests and evaluations. Examples:

- Add a new read tool to the MCP server and show the agent using it, with tests.
- Change the chunking strategy and report the change in retrieval metrics.
- Add a new guardrail rule and show the injection or misuse case it stops.
- Retrain the predictive model with an added feature and compare it with the current version using a paired analysis.

The modification task distinguishes genuine engineering understanding from submitted work the student cannot reason about.

## 9. Capstone competency framework

| Competency | Evidence |
|---|---|
| AI_CAPSTONE_FRAMING | Problem statement, success criteria and proposal |
| AI_CAPSTONE_ARCHITECTURE | Architecture diagrams and ADRs |
| AI_CAPSTONE_ML_MODEL | Dataset, experiments, decision policy and model card |
| AI_CAPSTONE_LLM_APPLICATION | Assistant with tools, streaming and reliability handling |
| AI_CAPSTONE_RETRIEVAL | Knowledge system with measured retrieval and verified citations |
| AI_CAPSTONE_AGENTS | Operations agent with MCP server, approvals and audit log |
| AI_CAPSTONE_EVALUATION | Evaluation sets, validated judges, statistics and CI gates |
| AI_CAPSTONE_SAFETY | Threat model, red-team report, defences and isolation tests |
| AI_CAPSTONE_OPERATIONS | Deployment, monitoring, cost control, SLOs and incident readiness |
| AI_CAPSTONE_GOVERNANCE | System and model cards, risk register, POPIA assessment |
| AI_CAPSTONE_INDEPENDENT_MASTERY | Successful viva and modification task |

## 10. AI tutor behaviour during the capstone

The AI tutor acts as a senior AI engineering mentor, not as a project generator.

#### Proposal stage

- Challenge vague success criteria until they are measurable.
- Ask whether each AI component is justified compared with a simpler design.
- Help identify risks, data needs and evaluation plans early.

#### Build stage

- Explain errors and API behaviour, with references to current documentation.
- Review code and designs the student submits, focusing on permissions, error handling and testability.
- Ask for traces and evaluation results when the student reports a problem.

#### Evaluation and safety stage

- Check evaluation sets for missing slices and edge cases.
- Ask how judges were validated and whether differences are statistically supported.
- Suggest attack categories for red-teaming the student's own system.

#### Production stage

- Help interpret dashboards, traces and cost reports.
- Review runbooks and governance documents with probing questions.

#### Final assessment

- Ask students to explain their code, evaluation results and decisions.
- Introduce controlled modifications.
- Assess evidence against the rubric and mandatory minimums.

The AI tutor must not mark a project as competent because it uses many AI techniques or looks sophisticated. Competence is shown by evidence, safety and the student's own understanding.

## 11. Production notes

- **Starter kit:** the reference Business Management Platform, synthetic data generators for three fictional businesses (a hardware store, a catering company and a clothing retailer), sample document sets, the resettable agent test environment and evaluation harness templates.
- **Assessor environment:** hidden evaluation sets, injection suites and tenant isolation tests run against each student's deployment, as in the module projects.
- **Visual direction for showcase videos:** students record a 5-minute portfolio video of their suite. Course guidance asks for clean screen recordings, the course palette, no gradients and no pink or purple.
- **Review cycle:** the stack table and API details are reviewed each quarter; the rubric is reviewed after each cohort.
