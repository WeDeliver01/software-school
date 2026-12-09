# Programme B: AI Engineering

*Specialisation · Builds on Programme A · Status: all nine module packs and the capstone brief written*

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
