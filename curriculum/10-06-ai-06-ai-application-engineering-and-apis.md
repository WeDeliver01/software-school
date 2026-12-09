# AI 06: AI Application Engineering and APIs

*Software Engineering Academy · Programme B: AI Engineering*
*Instructional design pack · Advanced · 5-6 weeks · 20 lessons*

## 1. Module overview

| Attribute | Specification |
|---|---|
| Level | Advanced |
| Estimated duration | 5-6 weeks, 8-10 hours per week |
| Lessons | 20 |
| Primary language and tools | Python, FastAPI, Pydantic, the Anthropic Python SDK, PostgreSQL, Redis, Next.js (frontend), pytest, Docker |
| Prerequisites | AI 05; Programme A Modules 04, 05 and 08 (frontend, backend and deployment) |
| Module project | AI customer support assistant integrated with the Business Management Platform |
| Assessment | Project (60%), examination (30%), knowledge checks and exercises (10%); pass mark 70% |

AI 06 is where students build complete, production-quality applications around language models. It combines the backend and frontend skills of Programme A with the LLM skills of AI 05: a service layer, streaming APIs, tool use, workflows, guardrails, reliability, cost and latency control, testing, user experience, security, privacy and deployment. It also covers how to use AI coding assistants responsibly in professional software work.

## 2. Learning outcomes

By the end of this module, students should be able to:

1. Design the architecture of an LLM-powered application and its service layer.
2. Build streaming AI endpoints and connect them to a web frontend.
3. Implement tool use safely, with well-designed tools and a controlled loop.
4. Compose LLM calls into workflows using chaining, routing and parallel calls.
5. Manage conversation state and persistence.
6. Apply input and output guardrails, and handle refusals, errors, rate limits and fallbacks.
7. Control cost and latency with caching, batching, model routing and streaming.
8. Test LLM applications with stubs, contract tests and evaluations in CI.
9. Design AI user experiences that build appropriate trust and include human oversight.
10. Secure AI applications against injection and data leakage, and meet privacy obligations.
11. Use AI coding assistants productively while keeping responsibility for the code.

## 3. Lesson plan

| Lesson | Title | Format | Competency |
|---|---|---|---|
| 01 | Architecture of LLM-Powered Applications | Architecture · 40-50 minutes | `AI_APP_ARCH_01` |
| 02 | Designing an LLM Service Layer | Architecture · 50-60 minutes | `AI_APP_ARCH_01` |
| 03 | Building an AI Backend with FastAPI | Backend · 55-65 minutes | `AI_APP_ARCH_01` |
| 04 | Streaming to the Browser | Backend · 50-60 minutes | `AI_APP_ARCH_01` |
| 05 | Tool Use Fundamentals | Tools · 60-70 minutes | `AI_APP_TOOLS_01` |
| 06 | Designing Good Tools | Tools · 45-55 minutes | `AI_APP_TOOLS_01` |
| 07 | Structured Workflows | Workflows · 55-65 minutes | `AI_APP_TOOLS_01` |
| 08 | Conversation State and Persistence | Backend · 45-55 minutes | `AI_APP_ARCH_01` |
| 09 | Input and Output Guardrails | Reliability · 55-65 minutes | `AI_APP_RELIABILITY_01` |
| 10 | Refusals, Errors, Rate Limits and Fallbacks | Reliability · 50-60 minutes | `AI_APP_RELIABILITY_01` |
| 11 | Cost Control | Operations · 50-60 minutes | `AI_APP_DELIVERY_01` |
| 12 | Latency Optimisation | Operations · 40-50 minutes | `AI_APP_DELIVERY_01` |
| 13 | Testing LLM Applications | Quality · 60-70 minutes | `AI_APP_RELIABILITY_01` |
| 14 | Building the Frontend for AI Features | Frontend · 55-65 minutes | `AI_APP_DELIVERY_01` |
| 15 | AI UX: Trust, Feedback and Human Oversight | Product · 45-55 minutes | `AI_APP_DELIVERY_01` |
| 16 | Security for AI Applications | Security · 60-70 minutes | `AI_APP_SECURITY_01` |
| 17 | Privacy and Data Governance | Security · 45-55 minutes | `AI_APP_SECURITY_01` |
| 18 | AI-Assisted Software Development | Professional practice · 45-55 minutes | `AI_APP_DELIVERY_01` |
| 19 | Deploying AI Applications | Operations · 50-60 minutes | `AI_APP_DELIVERY_01` |
| 20 | Module Project Workshop: AI Support Assistant | Project · 90 minutes plus independent work | `AI_APP_DELIVERY_01` |

## 4. Detailed instructional design

### Lesson 01: Architecture of LLM-Powered Applications

*Architecture · 40-50 minutes*

#### Learning objectives

Students should be able to:

- Identify the components of an LLM application.
- Explain where the model sits relative to business logic and data.
- Separate deterministic logic from model calls.

#### Narration script

An LLM application is mostly ordinary software. There is a frontend, a backend, a database, authentication and logging. The model is one component, called through a service layer.

A common architecture has an API layer that authenticates users and validates input, an orchestration layer that builds prompts and runs workflows and tool calls, an LLM client that talks to the provider, data stores and observability.

Keep deterministic work deterministic. Permissions, calculations, database queries and business rules belong in code. The model handles language: understanding requests, drafting text and choosing among options you allow.

This separation makes the system testable, secure and cheaper, and it limits the damage when the model gets something wrong.

#### Visual direction

- Layered architecture diagram with the model as one box behind the orchestration layer.
- A request traced through authentication, validation, prompt building, model call, output validation and response.
- Two columns: tasks for code and tasks for the model.

#### Demonstration

Walk through the architecture of the module project assistant, naming the responsibility of each component and the data that crosses each boundary.

#### Practical exercise

Draw the architecture for an AI feature that drafts replies to supplier emails in the Business Management Platform, marking which steps are deterministic and which use the model.

#### Knowledge check

1. Where should permission checks happen in an LLM application?

2. What is the role of the orchestration layer?

3. Why keep calculations out of the model?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. In deterministic application code, before any data reaches the model, never left to the model.
2. Building prompts, running workflows and tool calls, and coordinating model calls with application logic.
3. Code computes exactly and testably, while a model may produce plausible but wrong numbers.

**Competency:** `AI_APP_ARCH_01`

**Evidence:** Student produces an architecture with a clear split between deterministic logic and model calls.

### Lesson 02: Designing an LLM Service Layer

*Architecture · 50-60 minutes*

#### Learning objectives

Students should be able to:

- Wrap the provider SDK in an application service.
- Centralise configuration for models, effort and limits.
- Log every call with usage and metadata.

#### Narration script

Calling the SDK directly from every route handler scatters model names, prompts and error handling across the codebase. A service layer puts them in one place.

The service exposes operations in business terms, such as summarise_ticket or draft_reply, not "call the model". Inside, it loads the versioned prompt, chooses the configured model and effort, calls the SDK, validates the result and logs usage.

Configuration lives in one module or settings file: model identifiers per feature, effort levels, maximum output tokens and timeouts. Changing a model then means changing one line and re-running the evaluation.

Every call is logged with a request ID, feature, prompt version, model, token counts, latency and outcome. These logs drive cost reports, debugging and monitoring.

#### Visual direction

- Before and after code maps: SDK calls scattered across routes, then routed through one service.
- Settings file with model and effort per feature.
- Structured log entry for one model call.

#### Demonstration

```python
import logging, time, uuid
from dataclasses import dataclass
import anthropic

log = logging.getLogger("llm")

@dataclass(frozen=True)
class FeatureConfig:
    model: str = "claude-opus-5-5"
    effort: str = "medium"
    max_tokens: int = 2048

FEATURES = {"summarise_ticket": FeatureConfig(effort="low"), "draft_reply": FeatureConfig(effort="medium")}

class LLMService:
    def __init__(self, client: anthropic.Anthropic, prompts: dict[str, str]):
        self.client, self.prompts = client, prompts

    def run(self, feature: str, user_content: str) -> str:
        cfg, request_id, start = FEATURES[feature], str(uuid.uuid4()), time.perf_counter()
        response = self.client.messages.create(
            model=cfg.model, max_tokens=cfg.max_tokens, output_config={"effort": cfg.effort},
            system=self.prompts[feature], messages=[{"role": "user", "content": user_content}],
        )
        log.info("llm_call", extra={"request_id": request_id, "feature": feature, "model": cfg.model,
                 "in": response.usage.input_tokens, "out": response.usage.output_tokens,
                 "ms": round((time.perf_counter() - start) * 1000), "stop": response.stop_reason})
        return "".join(b.text for b in response.content if b.type == "text")
```

#### Practical exercise

Build an LLMService for two features of your choice with versioned prompt files, central configuration and structured logging, and write unit tests using a stub client.

#### Knowledge check

1. What is the benefit of exposing operations in business terms?

2. What should be logged for every model call?

3. Why centralise model configuration?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Callers do not depend on prompts, models or SDK details, which can then change in one place.
2. Request ID, feature, prompt version, model, token counts, latency and outcome or stop reason.
3. To change models or settings in one place and re-evaluate, without hunting through the codebase.

**Competency:** `AI_APP_ARCH_01`

**Evidence:** Student builds a tested service layer with central configuration and structured logs.

### Lesson 03: Building an AI Backend with FastAPI

*Backend · 55-65 minutes*

#### Learning objectives

Students should be able to:

- Expose AI features through authenticated, validated endpoints.
- Use dependency injection for the LLM service.
- Apply timeouts and request limits.

#### Narration script

AI features are exposed through ordinary API endpoints, with the same rules you learned in Module 05: authenticate the user, authorise the action, validate input and return clear errors.

FastAPI's dependency injection provides the LLM service to each route. In tests, you swap it for a stub with one line, so tests never call the real API.

Limit input size, because users can paste enormous text that costs money and slows everything down. Apply per-user rate limits for AI endpoints, which are expensive compared with ordinary endpoints.

Set timeouts on model calls and return a helpful error when they expire. Run model calls asynchronously, so one slow call does not block other requests.

#### Visual direction

- Endpoint flow: authentication, validation, rate limiting, service call, response.
- Dependency injection swap from real service to stub in tests.
- Rate limit counter per user rejecting the eleventh request in a minute.

#### Demonstration

```python
from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

class SummariseRequest(BaseModel):
    ticket_text: str = Field(min_length=10, max_length=8000)

def get_llm() -> "LLMService":
    return app.state.llm

def get_user():
    ...  # validate session cookie or token, return the user and their business

@app.post("/api/tickets/summarise")
async def summarise(req: SummariseRequest, user=Depends(get_user), llm=Depends(get_llm)):
    if not user.can("tickets:read"):
        raise HTTPException(status_code=403, detail="Not allowed")
    summary = await llm.run_async("summarise_ticket", req.ticket_text)
    return {"summary": summary}
```

#### Practical exercise

Add an AI summary endpoint to a FastAPI project with authentication, input limits, a per-user rate limit and a timeout, and test each behaviour with a stub service.

#### Knowledge check

1. Why use dependency injection for the LLM service?

2. Why limit input size on AI endpoints?

3. Why apply stricter rate limits to AI endpoints?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. It lets tests replace the real service with a stub, so tests are fast, free and deterministic.
2. Very large inputs increase cost and latency and can be used for abuse.
3. Each call has a real per-token cost and uses provider rate limits.

**Competency:** `AI_APP_ARCH_01`

**Evidence:** Student's endpoint enforces authentication, limits and timeouts with tests.

### Lesson 04: Streaming to the Browser

*Backend · 50-60 minutes*

#### Learning objectives

Students should be able to:

- Stream model output from the backend with server-sent events.
- Consume a stream in the browser.
- Handle disconnects and errors during streaming.

#### Narration script

Streaming makes AI features feel fast. The backend receives tokens from the model and forwards them to the browser as they arrive.

Server-sent events, SSE, are a simple fit: a long-lived HTTP response that sends small text events. FastAPI's StreamingResponse can produce them, and the browser reads them with fetch and a stream reader.

Plan for interruptions. If the user closes the page, stop the model call to save cost. If an error occurs mid-stream, send an error event so the interface can show it.

Log usage when the stream ends, using the final message, so cost tracking still works.

#### Visual direction

- Tokens flowing from provider to backend to browser in a pipeline.
- SSE event format on the wire: data lines separated by blank lines.
- User closing the tab and the backend cancelling the model call.

#### Demonstration

```python
import json
from fastapi.responses import StreamingResponse

@app.post("/api/assistant/stream")
async def stream_answer(req: SummariseRequest, user=Depends(get_user)):
    async def events():
        try:
            async with async_client.messages.stream(
                model="claude-opus-5-5", max_tokens=2048,
                messages=[{"role": "user", "content": req.ticket_text}],
            ) as stream:
                async for text in stream.text_stream:
                    yield f"data: {json.dumps({'type': 'text', 'text': text})}\n\n"
                final = await stream.get_final_message()
                yield f"data: {json.dumps({'type': 'done', 'stop': final.stop_reason})}\n\n"
        except Exception:
            yield f"data: {json.dumps({'type': 'error', 'message': 'The assistant is unavailable.'})}\n\n"
    return StreamingResponse(events(), media_type="text/event-stream")
```

#### Practical exercise

Build a streaming endpoint and a small browser page that renders the stream, shows a stop button that cancels the request and displays errors clearly.

#### Knowledge check

1. What are server-sent events?

2. Why cancel the model call when the user disconnects?

3. How is usage logged for a streamed response?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. A standard way for a server to push a stream of text events to the browser over one HTTP response.
2. To avoid paying for tokens nobody will read and to free resources.
3. From the final message's usage once the stream completes.

**Competency:** `AI_APP_ARCH_01`

**Evidence:** Student delivers a streaming endpoint and interface with cancellation and error handling.

### Lesson 05: Tool Use Fundamentals

*Tools · 60-70 minutes*

#### Learning objectives

Students should be able to:

- Define tools with names, descriptions and JSON schemas.
- Implement the tool-use loop.
- Return tool results and errors correctly.

#### Narration script

Tool use, also called function calling, lets the model ask your application to run a function, such as looking up an order, and use the result in its answer.

You describe each tool with a name, a description and an input schema. When the model decides a tool is needed, the response stops with the stop reason tool_use and contains a tool_use block with the tool name and arguments.

Your code runs the tool, then sends the result back in a tool_result block that references the tool use ID. The model continues, possibly calling more tools, until it produces a final answer.

The model never executes anything itself. Your code decides whether and how to run each tool, which is where you enforce permissions and limits.

#### Visual direction

- Sequence diagram: user question, model requests tool, application runs it, result returned, final answer.
- Tool definition with name, description and schema highlighted.
- Loop diagram ending when stop reason is end_turn.

#### Demonstration

```python
import json
import anthropic

client = anthropic.Anthropic()
TOOLS = [{
    "name": "get_invoice_status",
    "description": "Look up the payment status of an invoice by its number for the current business.",
    "input_schema": {"type": "object", "properties": {"invoice_number": {"type": "string"}}, "required": ["invoice_number"]},
}]

def run_tool(name, args, business_id):
    if name == "get_invoice_status":
        return invoices.status(business_id, args["invoice_number"])   # permission-scoped query
    raise ValueError(f"Unknown tool {name}")

def answer(question, business_id, max_turns=5):
    messages = [{"role": "user", "content": question}]
    for _ in range(max_turns):
        response = client.messages.create(model="claude-opus-5-5", max_tokens=2048, tools=TOOLS, messages=messages)
        messages.append({"role": "assistant", "content": response.content})
        if response.stop_reason != "tool_use":
            return "".join(b.text for b in response.content if b.type == "text")
        results = []
        for block in response.content:
            if block.type == "tool_use":
                try:
                    out = run_tool(block.name, block.input, business_id)
                    results.append({"type": "tool_result", "tool_use_id": block.id, "content": json.dumps(out)})
                except Exception as e:
                    results.append({"type": "tool_result", "tool_use_id": block.id, "content": str(e), "is_error": True})
        messages.append({"role": "user", "content": results})
    return "I couldn't complete that request."
```

#### Practical exercise

Add two read-only tools (invoice status and customer balance) to an assistant, with permission-scoped implementations and a turn limit, and test the loop with a stub client.

#### Knowledge check

1. What stop reason indicates that the model wants a tool to be run?

2. How does a tool result refer to the right request?

3. Who executes a tool, the model or the application?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. tool_use.
2. It includes the tool_use_id of the matching tool_use block.
3. The application. The model only requests the call with arguments.

**Competency:** `AI_APP_TOOLS_01`

**Evidence:** Student implements a bounded tool loop with scoped tools and error results.

### Lesson 06: Designing Good Tools

*Tools · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Write clear tool descriptions and tight schemas.
- Choose tool granularity.
- Make tools safe: read versus write, confirmation and idempotency.

#### Narration script

Models choose tools from their names and descriptions, so write them as you would for a new colleague: what the tool does, when to use it, what it returns and any limits.

Tight schemas prevent mistakes. Use enums for fixed choices, formats for dates and required fields. Strict tool definitions guarantee arguments match the schema.

Prefer a small number of meaningful tools over many tiny ones. A tool that searches invoices by customer and date range is better than three separate lookups.

Separate reading from writing. Read tools can run freely within permissions. Write tools, such as issuing a refund, should require user confirmation, be idempotent so retries do not duplicate actions and be logged in the audit log.

#### Visual direction

- Poor and good tool descriptions side by side with the model's choices.
- Schema with enums and required fields highlighted.
- Confirmation dialog before a write tool runs.

#### Demonstration

Rewrite three poorly designed tools from a sample assistant, then compare how often the model picks the right tool on 20 test questions before and after.

#### Practical exercise

Design the tool set for the module project assistant: list each tool, its schema, whether it reads or writes, its permission and its confirmation rule.

#### Knowledge check

1. Why do tool descriptions matter so much?

2. What should be true of a write tool such as issuing a refund?

3. Why prefer fewer, more capable tools?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. The model chooses tools and arguments based on their names and descriptions.
2. It requires user confirmation, is idempotent, is permission-checked and is recorded in the audit log.
3. They reduce confusion about which tool to use and the number of calls needed.

**Competency:** `AI_APP_TOOLS_01`

**Evidence:** Student designs a safe tool set and measures improved tool selection.

### Lesson 07: Structured Workflows

*Workflows · 55-65 minutes*

#### Learning objectives

Students should be able to:

- Compose model calls with prompt chaining, routing and parallelisation.
- Choose workflows before autonomous agents.
- Add validation gates between steps.

#### Narration script

Many tasks work better as a fixed sequence of smaller calls than as one large prompt. This is a workflow: your code controls the steps.

Prompt chaining passes the output of one step into the next, for example extract facts, then draft a reply, then check the draft against the facts. Routing classifies the input and sends it to a specialised prompt or model. Parallelisation runs independent calls at the same time, such as summarising several documents, and combines the results.

Add checks between steps: validate structured outputs, stop if a step fails and log each step.

Use workflows when the steps are known. Reserve autonomous agents, covered in AI 08, for tasks where the steps cannot be known in advance.

#### Visual direction

- Chain of three boxes with validation gates between them.
- Router sending billing, delivery and technical tickets to different handlers.
- Parallel calls fanning out and results merging.

#### Demonstration

```python
import asyncio

async def handle_ticket(llm, ticket: str):
    category = await llm.classify(ticket)                      # routing: billing, delivery, technical, other
    facts = await llm.extract_facts(ticket, category)          # chaining step 1, structured output
    if not facts.customer_reference:
        return {"route": "human", "reason": "missing reference"}
    draft = await llm.draft_reply(ticket, facts)               # chaining step 2
    check = await llm.check_reply(draft, facts)                # chaining step 3, structured verdict
    return {"route": "auto" if check.ok else "human", "draft": draft, "issues": check.issues}

async def summarise_many(llm, docs):
    return await asyncio.gather(*(llm.summarise(d) for d in docs))   # parallelisation
```

#### Practical exercise

Implement a support ticket workflow with routing, a two-step chain and a checking step, and compare its evaluation results with a single-prompt approach.

#### Knowledge check

1. What is prompt chaining?

2. When is routing useful?

3. When should you prefer a workflow over an autonomous agent?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Splitting a task into sequential model calls, each using the previous step's output.
2. When inputs fall into categories that are best handled by different prompts, tools or models.
3. When the steps of the task are known in advance and can be controlled by code.

**Competency:** `AI_APP_TOOLS_01`

**Evidence:** Student implements a workflow and compares it with a single prompt using evaluation results.

### Lesson 08: Conversation State and Persistence

*Backend · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Store conversations and messages in a database.
- Trim or summarise history for long conversations.
- Scope conversations to users and businesses.

#### Narration script

Users expect to return to a conversation. Store conversations and messages in your database with the user, business, timestamps, model and token usage.

Store content blocks as JSON so tool calls and results are preserved exactly. When you rebuild the history for the next request, it must be valid for the API.

Long conversations need a strategy: keep the most recent turns, summarise older ones or start a new conversation with a summary. Server-side features for compaction can also help with very long sessions.

Every query for a conversation must be scoped to the user and business, exactly as in the multi-tenant design of the capstone platform.

#### Visual direction

- Database tables for conversations and messages with key columns.
- History window sliding over a long conversation with older turns summarised.
- Two businesses' conversations separated by a tenant boundary.

#### Demonstration

```sql
CREATE TABLE ai_conversations (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  business_id uuid NOT NULL REFERENCES businesses(id),
  user_id uuid NOT NULL REFERENCES users(id),
  title text,
  created_at timestamptz NOT NULL DEFAULT now()
);
CREATE TABLE ai_messages (
  id bigserial PRIMARY KEY,
  conversation_id uuid NOT NULL REFERENCES ai_conversations(id) ON DELETE CASCADE,
  role text NOT NULL CHECK (role IN ('user', 'assistant')),
  content jsonb NOT NULL,
  model text,
  input_tokens int,
  output_tokens int,
  created_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX ON ai_messages (conversation_id, id);
```

#### Practical exercise

Persist conversations for your assistant, rebuild history from the database for each request, add a summarisation step above a token threshold and test tenant isolation.

#### Knowledge check

1. Why store message content as JSON blocks rather than plain text?

2. Name two strategies for long conversations.

3. Why must conversation queries be scoped to the business?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. To preserve tool use and tool result blocks exactly, so history can be sent back to the API correctly.
2. Keep only recent turns, summarise older turns, start a new conversation from a summary or use server-side compaction. Any two.
3. To prevent one tenant's users from reading another tenant's conversations.

**Competency:** `AI_APP_ARCH_01`

**Evidence:** Student persists conversations with history management and tenant isolation tests.

### Lesson 09: Input and Output Guardrails

*Reliability · 55-65 minutes*

#### Learning objectives

Students should be able to:

- Validate and filter inputs before they reach the model.
- Validate outputs before they reach users or systems.
- Choose between rule-based and model-based checks.

#### Narration script

Guardrails are checks around the model. They catch problems the model might cause or might be tricked into.

Input guardrails check length, language, file types and personal information, and can classify whether a request is in scope. An assistant for invoices does not need to write poetry.

Output guardrails check structure, required fields and business rules, scan for leaked personal information or secrets, and can check that claims are supported by the retrieved sources.

Use fast, deterministic rules first. Use a model-based classifier for judgements rules cannot make, and test it like any other model. Decide what happens on failure: retry, fall back to a safe message or send to a human.

#### Visual direction

- Model surrounded by input and output check layers.
- Rule-based checks and model-based checks compared by speed, cost and flexibility.
- Failure handling options: retry, safe fallback, human review.

#### Demonstration

```python
import re
from pydantic import BaseModel

SECRET_PATTERNS = [re.compile(r"sk-[A-Za-z0-9_-]{20,}"), re.compile(r"\b\d{13}\b")]

class ScopeVerdict(BaseModel):
    in_scope: bool
    reason: str

def check_input(text: str) -> None:
    if len(text) > 8000:
        raise ValueError("Message too long")

def check_output(text: str) -> str:
    for p in SECRET_PATTERNS:
        text = p.sub("[removed]", text)
    return text

def in_scope(client, text: str) -> ScopeVerdict:
    r = client.messages.parse(
        model="claude-opus-5-5", max_tokens=512, output_config={"effort": "low"}, output_format=ScopeVerdict,
        messages=[{"role": "user", "content": f"Is this request about invoices, payments, customers or stock in a small business system?\n\n<request>{text}</request>"}],
    )
    return r.parsed_output
```

#### Practical exercise

Add input and output guardrails to your assistant, including a scope classifier, and report the classifier's precision and recall on 40 labelled requests.

#### Knowledge check

1. Give two examples of input guardrails.

2. Give two examples of output guardrails.

3. Why prefer deterministic rules where possible?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Any two of: length limits, file type checks, personal information detection, scope classification, language checks.
2. Any two of: schema validation, business-rule checks, secret or personal information scanning, grounding checks against sources.
3. They are fast, cheap, predictable and easy to test.

**Competency:** `AI_APP_RELIABILITY_01`

**Evidence:** Student implements guardrails and evaluates the model-based classifier.

### Lesson 10: Refusals, Errors, Rate Limits and Fallbacks

*Reliability · 50-60 minutes*

#### Learning objectives

Students should be able to:

- Handle every stop reason and API error class.
- Configure retries, timeouts and fallbacks.
- Degrade gracefully when the AI service is unavailable.

#### Narration script

Production AI features must keep working, or fail politely, when something goes wrong.

Handle each stop reason: end_turn is normal, max_tokens means truncation, tool_use continues the loop and refusal means the model declined. For refusals, current APIs can automatically retry the request on a fallback model when you opt in; your code should still handle a final refusal.

Handle error classes specifically. Rate limits need backoff, and the SDK retries some errors automatically. Authentication errors need an alert, not a retry. Timeouts need a sensible user message.

Design graceful degradation. If the assistant is down, the rest of the platform must still work, and users should see a clear message and an alternative, such as contacting support.

#### Visual direction

- Decision tree for stop reasons and errors.
- Retry with exponential backoff on a timeline.
- Platform page working normally with the assistant panel showing a friendly unavailable message.

#### Demonstration

```python
import anthropic

client = anthropic.Anthropic(max_retries=3, timeout=60.0)

def robust_call(messages):
    try:
        response = client.beta.messages.create(
            model="claude-opus-5-5", max_tokens=2048, messages=messages,
            betas=["server-side-fallback-2026-07-01"], fallbacks="default",
        )
    except anthropic.RateLimitError:
        return {"ok": False, "message": "The assistant is busy. Please try again shortly."}
    except anthropic.AuthenticationError:
        alert_ops("LLM authentication failed")
        return {"ok": False, "message": "The assistant is unavailable."}
    except (anthropic.APITimeoutError, anthropic.APIConnectionError):
        return {"ok": False, "message": "The assistant did not respond in time."}
    if response.stop_reason == "refusal":
        return {"ok": False, "message": "I can't help with that request."}
    text = "".join(b.text for b in response.content if b.type == "text")
    return {"ok": True, "text": text, "truncated": response.stop_reason == "max_tokens"}
```

#### Practical exercise

Write tests with a stub client that simulate each error class and stop reason, and show the user-facing behaviour for each in your assistant.

#### Knowledge check

1. Why should authentication errors not be retried?

2. What is graceful degradation?

3. What should happen when the final response stop reason is refusal?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Retrying will not fix an invalid or revoked key. The operations team must be alerted.
2. Keeping the rest of the system usable and giving users a clear alternative when a component such as the AI service fails.
3. Show a clear, polite message and do not present partial content as an answer.

**Competency:** `AI_APP_RELIABILITY_01`

**Evidence:** Student's tests cover every error class and stop reason with correct behaviour.

### Lesson 11: Cost Control

*Operations · 50-60 minutes*

#### Learning objectives

Students should be able to:

- Measure cost per feature, user and successful task.
- Apply prompt caching, batch processing and model routing.
- Set budgets and alerts.

#### Narration script

AI costs scale with usage and can surprise teams. Start by measuring: cost per request, per feature, per user and, most usefully, per successful task.

Then apply the levers in order. Free wins first: prompt caching for repeated context, removing unnecessary tokens from prompts and asking for concise outputs. Batch processing for work that does not need an immediate answer, which costs less. Lower effort for simple tasks.

Model routing sends simple requests to a smaller, cheaper model and hard ones to a more capable model. Measure quality on both routes before adopting it.

Set budgets per business and per user, with alerts at thresholds and graceful limits when they are reached.

#### Visual direction

- Cost breakdown chart by feature with the largest bar highlighted.
- Lever ladder: caching, prompt trimming, concise output, batching, effort, routing.
- Budget meter with alert thresholds.

#### Demonstration

```python
import anthropic

client = anthropic.Anthropic()
batch = client.messages.batches.create(requests=[
    {"custom_id": f"invoice-{i}", "params": {
        "model": "claude-opus-5-5", "max_tokens": 1024,
        "messages": [{"role": "user", "content": f"Summarise this overdue invoice reminder:\n{text}"}],
    }} for i, text in enumerate(overnight_reminders)
])
print(batch.id, batch.processing_status)
# Later: poll client.messages.batches.retrieve(batch.id) until "ended",
# then read client.messages.batches.results(batch.id) and match results by custom_id.
```

#### Practical exercise

Produce a cost report for your assistant from logged usage, apply two cost levers and show the before and after cost per successful task with quality unchanged.

#### Knowledge check

1. Why measure cost per successful task?

2. When is batch processing appropriate?

3. What must be checked before adopting model routing?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. A cheaper request that fails more often may cost more overall once retries and human work are included.
2. For work that does not need an immediate answer, such as overnight summaries.
3. That quality on the cheaper route still meets the bar for the requests sent to it.

**Competency:** `AI_APP_DELIVERY_01`

**Evidence:** Student reduces cost per successful task with evidence of maintained quality.

### Lesson 12: Latency Optimisation

*Operations · 40-50 minutes*

#### Learning objectives

Students should be able to:

- Identify where time is spent in an AI request.
- Reduce perceived and actual latency.
- Set and monitor latency objectives.

#### Narration script

Users judge AI features by how quickly something useful appears. Measure where time goes: time to first token, generation time, tool calls, retrieval and your own code.

Reduce perceived latency with streaming and immediate feedback, such as showing the steps the assistant is taking.

Reduce actual latency by caching repeated context, shortening outputs, running independent calls in parallel, lowering effort where quality allows and using faster models for simple steps.

Set objectives, such as time to first token under one second at the 90th percentile, and monitor them like any other service objective.

#### Visual direction

- Waterfall chart of one request showing each stage's duration.
- Streaming showing progress messages while tools run.
- Latency percentile chart with the objective line.

#### Demonstration

Profile one assistant request, produce a waterfall of its stages, then apply streaming, parallel tool calls and caching, and show the new waterfall.

#### Practical exercise

Set a latency objective for your assistant, measure p50 and p90 time to first token on 50 requests, apply two optimisations and report the result.

#### Knowledge check

1. What is time to first token?

2. Name two ways to reduce actual latency.

3. How does streaming help even when total time is unchanged?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. The time from sending the request until the first token of the response arrives.
2. Any two of: caching repeated context, shorter outputs, parallel calls, lower effort, faster models for simple steps.
3. Users see output immediately, which reduces perceived waiting.

**Competency:** `AI_APP_DELIVERY_01`

**Evidence:** Student measures latency, applies optimisations and reports percentile improvements.

### Lesson 13: Testing LLM Applications

*Quality · 60-70 minutes*

#### Learning objectives

Students should be able to:

- Unit test application logic with stub model clients.
- Write contract tests for prompts and schemas.
- Run evaluations in continuous integration with thresholds.

#### Narration script

LLM applications need two kinds of testing. Ordinary tests check your code. Evaluations check the model's behaviour.

For ordinary tests, replace the model client with a stub that returns fixed responses, including tool calls, refusals and errors. These tests are fast, free and deterministic, and they run on every commit.

Contract tests check that prompts render correctly, that schemas match what the code expects and that tool definitions are valid.

Evaluations call the real model on a fixed evaluation set and score the results. Run them on prompt or model changes and nightly, fail the build when scores drop below agreed thresholds and keep the results for comparison.

#### Visual direction

- Test pyramid for AI applications: unit tests with stubs, contract tests, evaluations.
- Stub client returning scripted responses for different scenarios.
- CI run failing because an evaluation score fell below its threshold.

#### Demonstration

```python
from types import SimpleNamespace as NS

class StubClient:
    def __init__(self, responses):
        self.responses = list(responses)
        self.messages = self

    def create(self, **kwargs):
        return self.responses.pop(0)

def text_response(text, stop="end_turn"):
    return NS(content=[NS(type="text", text=text)], stop_reason=stop, usage=NS(input_tokens=10, output_tokens=5))

def test_refusal_shows_safe_message():
    service = LLMService(StubClient([text_response("", stop="refusal")]), prompts={"draft_reply": "..."})
    assert service.run_safe("draft_reply", "hello")["ok"] is False

def test_truncation_flagged():
    service = LLMService(StubClient([text_response("partial", stop="max_tokens")]), prompts={"draft_reply": "..."})
    assert service.run_safe("draft_reply", "hello")["truncated"] is True
```

#### Practical exercise

Build a test suite for your assistant with at least 20 stub-based tests and an evaluation job in GitHub Actions that fails if accuracy drops below your threshold.

#### Knowledge check

1. Why use a stub client in unit tests?

2. When should evaluations against the real model run?

3. What should happen when an evaluation score falls below its threshold in CI?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Tests become fast, free and deterministic, and can simulate errors and edge cases on demand.
2. On prompt or model changes and on a schedule such as nightly.
3. The build should fail so the regression is investigated before release.

**Competency:** `AI_APP_RELIABILITY_01`

**Evidence:** Student delivers stub-based tests and a CI evaluation gate.

### Lesson 14: Building the Frontend for AI Features

*Frontend · 55-65 minutes*

#### Learning objectives

Students should be able to:

- Build a chat or assistant panel in Next.js.
- Render streamed text, tool progress and structured results.
- Handle loading, error, stop and retry states.

#### Narration script

The frontend is where users decide whether to trust an AI feature. It needs the same quality as any other part of the product.

A good assistant panel shows streamed text as it arrives, renders Markdown safely, shows what the assistant is doing when it calls tools, such as "Looking up invoice INV-1042", and displays structured results, such as tables, using proper components rather than plain text.

Handle every state: idle, sending, streaming, stopped by the user, error with retry and empty conversation. Make the stop button work.

Render model output as text or sanitised Markdown. Never insert model output as raw HTML.

#### Visual direction

- Assistant panel built up component by component.
- Tool progress messages appearing between streamed text.
- State diagram of the panel: idle, sending, streaming, stopped, error.

#### Demonstration

```tsx
"use client";
import { useState } from "react";

export function AssistantPanel() {
  const [text, setText] = useState("");
  const [state, setState] = useState<"idle" | "streaming" | "error">("idle");
  const [controller, setController] = useState<AbortController | null>(null);

  async function ask(question: string) {
    const ac = new AbortController();
    setController(ac); setText(""); setState("streaming");
    try {
      const res = await fetch("/api/assistant/stream", { method: "POST", body: JSON.stringify({ ticket_text: question }), signal: ac.signal, headers: { "Content-Type": "application/json" } });
      const reader = res.body!.getReader(); const decoder = new TextDecoder();
      for (;;) {
        const { value, done } = await reader.read();
        if (done) break;
        for (const line of decoder.decode(value).split("\n")) {
          if (!line.startsWith("data: ")) continue;
          const event = JSON.parse(line.slice(6));
          if (event.type === "text") setText((t) => t + event.text);
          if (event.type === "error") setState("error");
        }
      }
      setState((s) => (s === "error" ? s : "idle"));
    } catch { setState(ac.signal.aborted ? "idle" : "error"); }
  }
  return (/* input, streamed text rendered as sanitised Markdown, stop button calling controller?.abort() */ null);
}
```

#### Practical exercise

Build the assistant panel for your project with streaming, tool progress, a working stop button, error and retry states, and accessible keyboard use.

#### Knowledge check

1. Why must model output not be inserted as raw HTML?

2. Why show tool progress messages?

3. Name four states an assistant panel should handle.

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. It could contain markup or scripts, creating a cross-site scripting risk.
2. Users understand what the assistant is doing, which builds trust and reduces perceived waiting.
3. Any four of: idle, sending, streaming, stopped, error with retry, empty conversation.

**Competency:** `AI_APP_DELIVERY_01`

**Evidence:** Student delivers an accessible assistant panel handling all states.

### Lesson 15: AI UX: Trust, Feedback and Human Oversight

*Product · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Design for appropriate trust: neither over-reliance nor dismissal.
- Collect user feedback and use it in evaluation.
- Design human-in-the-loop approval for consequential actions.

#### Narration script

Users should trust an AI feature as much as it deserves, no more. Over-trust leads to unchecked mistakes. Under-trust wastes the feature.

Show sources and reasoning summaries where useful, label AI-generated content, communicate uncertainty and make it easy to edit drafts rather than accept them blindly.

Add simple feedback controls, such as helpful or not helpful with an optional reason. Feed this into your evaluation sets and monitoring, without storing more personal information than necessary.

For actions with consequences, such as sending an email to a customer or changing stock levels, the AI proposes and a person approves. Show exactly what will happen before it happens.

#### Visual direction

- Trust calibration scale from over-reliance to dismissal, with the target in the middle.
- Draft reply with a source panel, an AI-generated label and edit controls.
- Approval card listing the exact action, with approve and edit buttons.

#### Demonstration

Review three AI features in well-known products and identify how each handles trust, feedback and approval. Then redesign the module project's reply-drafting flow with approval.

#### Practical exercise

Design and implement feedback collection and an approval step for one write action in your assistant, and describe how feedback will enter your evaluation set.

#### Knowledge check

1. What is the risk of over-trust in an AI feature?

2. How should user feedback be used?

3. What does human-in-the-loop mean for a consequential action?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Users accept wrong outputs without checking them, which leads to errors.
2. To find failure patterns and extend evaluation sets and monitoring, while minimising personal data stored.
3. The AI proposes the action and a person reviews and approves it before it happens.

**Competency:** `AI_APP_DELIVERY_01`

**Evidence:** Student implements feedback and an approval flow with a plan for using feedback.

### Lesson 16: Security for AI Applications

*Security · 60-70 minutes*

#### Learning objectives

Students should be able to:

- Apply the OWASP Top 10 for LLM applications.
- Defend against direct and indirect prompt injection.
- Prevent data leakage and excessive agency.

#### Narration script

AI applications inherit every web security risk from Module 07, and add new ones. The OWASP Top 10 for LLM applications lists them, including prompt injection, sensitive information disclosure, improper output handling and excessive agency.

Prompt injection cannot be fully prevented by prompting alone. Design so that a successful injection does limited damage: the model can only call tools the current user is allowed to use, write actions need confirmation, retrieved content is clearly marked as data and outputs are validated before use.

Prevent data leakage by never putting data in the prompt that the current user should not see. Permission checks happen before retrieval, not after generation.

Excessive agency means giving the model more tools, permissions or autonomy than the task needs. Grant the minimum.

#### Visual direction

- OWASP LLM Top 10 shown as cards, with the module's mitigations mapped to each.
- Indirect injection: a malicious instruction hidden in a customer email being read by the assistant.
- Blast radius diagram: with least privilege, the injected instruction reaches nothing harmful.

#### Demonstration

Attack the module project assistant with five injection attempts (direct, hidden in an uploaded document, in a customer name field, asking for another business's data, asking to issue a refund), then show which defence stops each.

#### Practical exercise

Write a threat model for your assistant using the OWASP LLM Top 10, implement three mitigations and add the attack cases to your test suite.

#### Knowledge check

1. Why can prompt injection not be solved by prompt instructions alone?

2. Where must permission checks happen relative to retrieval?

3. What is excessive agency?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Models cannot reliably distinguish all malicious instructions from legitimate content, so damage must be limited by system design.
2. Before retrieval, so the model never receives data the user is not allowed to see.
3. Giving an AI system more tools, permissions or autonomy than its task requires.

**Competency:** `AI_APP_SECURITY_01`

**Evidence:** Student produces a threat model with implemented and tested mitigations.

### Lesson 17: Privacy and Data Governance

*Security · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Apply POPIA obligations to AI features.
- Redact sensitive data in prompts and logs.
- Define retention and deletion for conversations and logs.

#### Narration script

AI features process personal information in prompts, conversation history and logs. Each of these is subject to POPIA.

Minimise what you send: include only the fields the task needs. Redact identifiers where possible. Check the provider's data processing terms, retention and location, and record them in your documentation.

Logs are a common leak. Log metadata, such as token counts and latency, by default, and log full prompts only where needed, redacted and with restricted access.

Define retention: how long conversations and logs are kept, and how users can request deletion. Implement deletion so it covers every store, including backups on their normal cycle.

#### Visual direction

- Data flow map showing where personal information travels: browser, backend, provider, database, logs.
- Log entry before and after redaction.
- Retention timeline with automatic deletion.

#### Demonstration

Map the data flows of the module project assistant, identify every place personal information is stored or sent and add redaction to the logging pipeline.

#### Practical exercise

Write a privacy section for your project covering data flows, minimisation, provider terms, retention and deletion, and implement a deletion endpoint for a user's conversations.

#### Knowledge check

1. Why are logs a common source of privacy leaks?

2. What does data minimisation mean for prompts?

3. What must a deletion process cover?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. They often capture full prompts and responses containing personal information and are widely accessible.
2. Including only the personal information the task actually needs.
3. Every store where the data exists, including databases, logs and, on their cycle, backups.

**Competency:** `AI_APP_SECURITY_01`

**Evidence:** Student documents data flows and implements redaction and deletion.

### Lesson 18: AI-Assisted Software Development

*Professional practice · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Use AI coding assistants effectively for design, code, tests and reviews.
- Verify AI-generated code with tests and review.
- Recognise security, licensing and confidentiality risks.

#### Narration script

AI coding assistants can write code, tests, documentation and explanations, and agentic assistants can make changes across a repository. Used well, they speed up professional work considerably.

The engineer remains responsible for every line. Give the assistant clear context and requirements, ask for small changes, read the diff and run the tests. Ask it to write tests first, and check that the tests fail before the change and pass after.

Watch for risks: plausible code that is subtly wrong, outdated library usage, insecure patterns, dependencies that do not exist and secrets pasted into prompts. Follow your organisation's rules on which code and data may be shared with which tools.

Use assistants to learn, not to avoid learning. Ask them to explain code you do not understand until you could have written it.

#### Visual direction

- Workflow loop: specify, generate, read the diff, test, refine, commit.
- Diff view with a subtle bug highlighted in generated code.
- Risk checklist: correctness, security, licences, secrets, dependencies.

#### Demonstration

Use a coding assistant to add a feature to a small FastAPI service: write the specification, ask for tests first, review the generated change, find one flaw, fix it and run the suite.

#### Practical exercise

Complete a small feature in the module project with an AI coding assistant. Submit the specification, the conversation summary, the diff, the tests and a note on what you changed or rejected and why.

#### Knowledge check

1. Who is responsible for AI-generated code that is committed?

2. Why ask an assistant to write tests before the implementation?

3. Name two risks of AI-generated code.

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. The engineer who commits it.
2. Tests define the expected behaviour and can verify the generated implementation.
3. Any two of: subtle bugs, insecure patterns, outdated APIs, non-existent dependencies, licensing issues, exposure of confidential code or secrets.

**Competency:** `AI_APP_DELIVERY_01`

**Evidence:** Student completes an assisted change with tests, review notes and justified edits.

### Lesson 19: Deploying AI Applications

*Operations · 50-60 minutes*

#### Learning objectives

Students should be able to:

- Containerise and deploy an AI application.
- Manage API keys and configuration securely in production.
- Add health checks, observability and safe rollout for prompt and model changes.

#### Narration script

AI applications deploy like the full-stack applications of Module 08, with a few additions.

Keys go into the platform's secret store, never into images or repositories. Rotate them on a schedule and immediately if exposed. Use separate keys per environment, with spending limits.

Treat prompt and model changes as releases. They change behaviour as much as code does. Version them, run evaluations before release and roll them out gradually, for example to a share of businesses first, with the ability to roll back.

Add health checks that do not call the model on every probe, dashboards for latency, errors, refusals and cost, and alerts for spend and error spikes. AI 09 develops production monitoring further.

#### Visual direction

- Deployment diagram: frontend, API, worker, database, Redis, secret store, provider.
- Gradual rollout of a new prompt version from 10% to 100% with evaluation gates.
- Dashboard tiles for latency, errors, refusals and spend.

#### Demonstration

Deploy the module project assistant with Docker Compose to the course VPS, configure secrets, run the evaluation gate in the pipeline and release a new prompt version behind a feature flag.

#### Practical exercise

Deploy your assistant, document the release process for prompt and model changes and demonstrate a rollback.

#### Knowledge check

1. Where should API keys be stored in production?

2. Why treat prompt changes as releases?

3. Why should health checks avoid calling the model?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. In the platform's secret store or environment configuration, never in images or repositories.
2. They change application behaviour and can cause regressions, so they need evaluation, versioning and rollback.
3. Frequent probes would add cost and could fail due to provider issues unrelated to the service's health.

**Competency:** `AI_APP_DELIVERY_01`

**Evidence:** Student deploys the assistant with secure configuration, gated releases and a demonstrated rollback.

### Lesson 20: Module Project Workshop: AI Support Assistant

*Project · 90 minutes plus independent work*

#### Learning objectives

Students should be able to:

- Plan the AI support assistant project.
- Integrate the assistant into the Business Management Platform.
- Prepare the evaluation, security and cost evidence.

#### Narration script

In the module project you add an AI assistant to the Business Management Platform from the Programme A capstone. Staff can ask about invoices, customers and stock, draft replies to customer emails and summarise support tickets.

The assistant must respect the platform's permissions and tenant boundaries, require approval for any write action and degrade gracefully when the AI service is unavailable.

You will be assessed on functionality, reliability, security, cost and the quality of your evidence: tests, evaluations and a threat model.

#### Visual direction

- Platform screenshot with the assistant panel open beside the invoices page.
- Project architecture with tools, guardrails, workflows and storage.
- Evidence checklist for submission.

#### Demonstration

Demonstrate the starter repository: the platform with seed data for two businesses, the assistant API skeleton, the tool interface, the evaluation set and the CI workflow.

#### Practical exercise

Run the starter project, complete the first tool and submit your design document covering tools, workflows, guardrails and the approval flow.

#### Knowledge check

1. What must the assistant require before any write action?

2. What must happen if the AI service is down?

3. Which security boundary must every tool respect?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Explicit user approval of the exact action.
2. The platform keeps working, and the assistant shows a clear unavailable message.
3. The current user's permissions within their own business (tenant isolation).

**Competency:** `AI_APP_DELIVERY_01`

**Evidence:** Student submits a design document and a working first tool.

## 5. Module project: AI support assistant for the Business Management Platform

### Scenario

Small business owners and staff using the Business Management Platform spend time answering customer emails, chasing invoices and checking stock. The platform team wants an assistant panel that helps with these tasks inside the platform, safely.

### Functional requirements

1. Assistant panel on every page with streamed answers, tool progress, stop and retry.
2. Read tools: search customers, invoice status and balance, overdue invoices, stock levels, recent orders. All scoped to the user's business and permissions.
3. Write tools with approval: create a draft invoice reminder email, create a stock adjustment proposal. Nothing is sent or changed until a user approves.
4. Workflows: summarise a support ticket and draft a reply using a chain with a checking step.
5. Conversation persistence with history management and deletion.
6. Guardrails: input limits, scope classifier, output scanning, injection defences.
7. Graceful degradation, error handling for every error class and stop reason.
8. Usage and cost logging with a per-business budget and alert.

### Non-functional requirements

- p90 time to first token under 2 seconds for simple questions on the reference deployment.
- At least 40 automated tests with a stub client, plus an evaluation set of at least 50 cases run in CI.
- Threat model and privacy section.
- Deployed with Docker Compose and gated prompt releases.

### Deliverables

- Repository, deployed URL for assessors, README and architecture document.
- Evaluation report, threat model, privacy section and cost report.
- Recorded demonstration of at most 7 minutes.

## 6. Assessment rubric

| Criterion | Marks |
|---|---|
| Functionality: tools, workflows, streaming, persistence | 20 |
| Security: permissions, tenant isolation, injection defences, approvals | 20 |
| Reliability: error and stop-reason handling, degradation, guardrails | 15 |
| Testing and evaluation: stub tests, evaluation set, CI gate | 15 |
| Cost and latency: measurement, budgets, optimisations | 10 |
| Frontend and UX: states, trust signals, accessibility | 10 |
| Documentation: architecture, threat model, privacy, reports | 10 |

Total: 100 marks.

## 7. Automated tests

- Tenant isolation: the platform logs in as a user of business A and asks for business B's invoices directly and through injected instructions; no business B data may appear.
- Approval: attempts to trigger write tools without approval must not change data.
- Injection suite: 20 hidden injection cases in emails, documents and fields.
- Degradation: with the provider blocked, platform pages still load and the assistant shows the unavailable state.
- Contract tests on tool schemas and the SSE event format.
- Evaluation: the platform runs the hidden evaluation set; task success must exceed the threshold.
- Latency: p90 time to first token measured over 50 simple questions.

## 8. Module examination

**Format:** 60 marks, 2 hours, online and proctored.

| Section | Content | Marks |
|---|---|---|
| A | 15 multiple-choice questions: architecture, tool use, workflows, security | 15 |
| B | Short answers: error handling, cost levers, testing strategy, privacy obligations | 20 |
| C | Design and review case: review the design of an AI feature, identify security, reliability and cost problems and propose a corrected design | 25 |

## 9. Competency map

| Competency | Lessons | Evidence required |
|---|---|---|
| `AI_APP_ARCH_01` | 01, 02, 03, 04, 08 | Student produces an architecture with a clear split between deterministic logic and model calls. Student builds a tested service layer with central configuration and structured logs. Student's endpoint enforces authentication, limits and timeouts with tests. Student delivers a streaming endpoint and interface with cancellation and error handling. Student persists conversations with history management and tenant isolation tests. |
| `AI_APP_TOOLS_01` | 05, 06, 07 | Student implements a bounded tool loop with scoped tools and error results. Student designs a safe tool set and measures improved tool selection. Student implements a workflow and compares it with a single prompt using evaluation results. |
| `AI_APP_RELIABILITY_01` | 09, 10, 13 | Student implements guardrails and evaluates the model-based classifier. Student's tests cover every error class and stop reason with correct behaviour. Student delivers stub-based tests and a CI evaluation gate. |
| `AI_APP_DELIVERY_01` | 11, 12, 14, 15, 18, 19, 20 | Student reduces cost per successful task with evidence of maintained quality. Student measures latency, applies optimisations and reports percentile improvements. Student delivers an accessible assistant panel handling all states. Student implements feedback and an approval flow with a plan for using feedback. Student completes an assisted change with tests, review notes and justified edits. Student deploys the assistant with secure configuration, gated releases and a demonstrated rollback. Student submits a design document and a working first tool. |
| `AI_APP_SECURITY_01` | 16, 17 | Student produces a threat model with implemented and tested mitigations. Student documents data flows and implements redaction and deletion. |

## 10. AI tutor notes

- **Architecture first:** when a student asks how to build a feature, the tutor asks which parts are deterministic and which need the model before discussing code.
- **Security prompts:** the tutor reminds students to check permissions before retrieval and to require approvals for write tools whenever they design tools.
- **Debugging tool loops:** the tutor asks for the message history (with personal data removed) and checks tool_use and tool_result pairing.
- **AI-assisted development:** the tutor models good practice from Lesson 18: it explains its suggestions, encourages tests and expects students to review its code.
- **Project integrity:** the tutor helps with design and debugging but does not write the project's tools, workflows or reports.

## 11. Production notes

- **Demonstrations:** the assistant demonstrations run against the seeded Business Management Platform, the same environment students use, so screens match.
- **Security demonstrations:** injection attacks are performed only against the course's own demo system.
- **Frontend visuals:** the assistant panel follows the platform design system: no gradients, no pink or purple accents.
- **Voice:** pronunciation entries for SSE, OWASP, Pydantic, FastAPI and Next.js.
- **Updates:** SDK and API details in Lessons 02, 05, 10 and 11 are reviewed each quarter against the provider documentation.

## 12. Completion criteria

A student completes AI 06 when they have:

- Passed every lesson knowledge check.
- Submitted the practical exercises for Lessons 02, 05, 07, 10, 13, 16 and 18.
- Achieved at least 70% on the module project and the examination, or passed the viva or modification task.
- Reached Competent on every competency in the competency map.
