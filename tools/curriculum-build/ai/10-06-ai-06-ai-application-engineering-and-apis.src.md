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

@@LESSON_TABLE@@

## 4. Detailed instructional design

=== 01 | Architecture of LLM-Powered Applications | Architecture · 40-50 minutes | AI_APP_ARCH_01
O: Identify the components of an LLM application.
O: Explain where the model sits relative to business logic and data.
O: Separate deterministic logic from model calls.
N: An LLM application is mostly ordinary software. There is a frontend, a backend, a database, authentication and logging. The model is one component, called through a service layer.
N: A common architecture has an API layer that authenticates users and validates input, an orchestration layer that builds prompts and runs workflows and tool calls, an LLM client that talks to the provider, data stores and observability.
N: Keep deterministic work deterministic. Permissions, calculations, database queries and business rules belong in code. The model handles language: understanding requests, drafting text and choosing among options you allow.
N: This separation makes the system testable, secure and cheaper, and it limits the damage when the model gets something wrong.
V: Layered architecture diagram with the model as one box behind the orchestration layer.
V: A request traced through authentication, validation, prompt building, model call, output validation and response.
V: Two columns: tasks for code and tasks for the model.
D: Walk through the architecture of the module project assistant, naming the responsibility of each component and the data that crosses each boundary.
P: Draw the architecture for an AI feature that drafts replies to supplier emails in the Business Management Platform, marking which steps are deterministic and which use the model.
Q: Where should permission checks happen in an LLM application?
A: In deterministic application code, before any data reaches the model, never left to the model.
Q: What is the role of the orchestration layer?
A: Building prompts, running workflows and tool calls, and coordinating model calls with application logic.
Q: Why keep calculations out of the model?
A: Code computes exactly and testably, while a model may produce plausible but wrong numbers.
E: Student produces an architecture with a clear split between deterministic logic and model calls.

=== 02 | Designing an LLM Service Layer | Architecture · 50-60 minutes | AI_APP_ARCH_01
O: Wrap the provider SDK in an application service.
O: Centralise configuration for models, effort and limits.
O: Log every call with usage and metadata.
N: Calling the SDK directly from every route handler scatters model names, prompts and error handling across the codebase. A service layer puts them in one place.
N: The service exposes operations in business terms, such as summarise_ticket or draft_reply, not "call the model". Inside, it loads the versioned prompt, chooses the configured model and effort, calls the SDK, validates the result and logs usage.
N: Configuration lives in one module or settings file: model identifiers per feature, effort levels, maximum output tokens and timeouts. Changing a model then means changing one line and re-running the evaluation.
N: Every call is logged with a request ID, feature, prompt version, model, token counts, latency and outcome. These logs drive cost reports, debugging and monitoring.
V: Before and after code maps: SDK calls scattered across routes, then routed through one service.
V: Settings file with model and effort per feature.
V: Structured log entry for one model call.
D: ```python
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
P: Build an LLMService for two features of your choice with versioned prompt files, central configuration and structured logging, and write unit tests using a stub client.
Q: What is the benefit of exposing operations in business terms?
A: Callers do not depend on prompts, models or SDK details, which can then change in one place.
Q: What should be logged for every model call?
A: Request ID, feature, prompt version, model, token counts, latency and outcome or stop reason.
Q: Why centralise model configuration?
A: To change models or settings in one place and re-evaluate, without hunting through the codebase.
E: Student builds a tested service layer with central configuration and structured logs.

=== 03 | Building an AI Backend with FastAPI | Backend · 55-65 minutes | AI_APP_ARCH_01
O: Expose AI features through authenticated, validated endpoints.
O: Use dependency injection for the LLM service.
O: Apply timeouts and request limits.
N: AI features are exposed through ordinary API endpoints, with the same rules you learned in Module 05: authenticate the user, authorise the action, validate input and return clear errors.
N: FastAPI's dependency injection provides the LLM service to each route. In tests, you swap it for a stub with one line, so tests never call the real API.
N: Limit input size, because users can paste enormous text that costs money and slows everything down. Apply per-user rate limits for AI endpoints, which are expensive compared with ordinary endpoints.
N: Set timeouts on model calls and return a helpful error when they expire. Run model calls asynchronously, so one slow call does not block other requests.
V: Endpoint flow: authentication, validation, rate limiting, service call, response.
V: Dependency injection swap from real service to stub in tests.
V: Rate limit counter per user rejecting the eleventh request in a minute.
D: ```python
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
P: Add an AI summary endpoint to a FastAPI project with authentication, input limits, a per-user rate limit and a timeout, and test each behaviour with a stub service.
Q: Why use dependency injection for the LLM service?
A: It lets tests replace the real service with a stub, so tests are fast, free and deterministic.
Q: Why limit input size on AI endpoints?
A: Very large inputs increase cost and latency and can be used for abuse.
Q: Why apply stricter rate limits to AI endpoints?
A: Each call has a real per-token cost and uses provider rate limits.
E: Student's endpoint enforces authentication, limits and timeouts with tests.

=== 04 | Streaming to the Browser | Backend · 50-60 minutes | AI_APP_ARCH_01
O: Stream model output from the backend with server-sent events.
O: Consume a stream in the browser.
O: Handle disconnects and errors during streaming.
N: Streaming makes AI features feel fast. The backend receives tokens from the model and forwards them to the browser as they arrive.
N: Server-sent events, SSE, are a simple fit: a long-lived HTTP response that sends small text events. FastAPI's StreamingResponse can produce them, and the browser reads them with fetch and a stream reader.
N: Plan for interruptions. If the user closes the page, stop the model call to save cost. If an error occurs mid-stream, send an error event so the interface can show it.
N: Log usage when the stream ends, using the final message, so cost tracking still works.
V: Tokens flowing from provider to backend to browser in a pipeline.
V: SSE event format on the wire: data lines separated by blank lines.
V: User closing the tab and the backend cancelling the model call.
D: ```python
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
P: Build a streaming endpoint and a small browser page that renders the stream, shows a stop button that cancels the request and displays errors clearly.
Q: What are server-sent events?
A: A standard way for a server to push a stream of text events to the browser over one HTTP response.
Q: Why cancel the model call when the user disconnects?
A: To avoid paying for tokens nobody will read and to free resources.
Q: How is usage logged for a streamed response?
A: From the final message's usage once the stream completes.
E: Student delivers a streaming endpoint and interface with cancellation and error handling.

=== 05 | Tool Use Fundamentals | Tools · 60-70 minutes | AI_APP_TOOLS_01
O: Define tools with names, descriptions and JSON schemas.
O: Implement the tool-use loop.
O: Return tool results and errors correctly.
N: Tool use, also called function calling, lets the model ask your application to run a function, such as looking up an order, and use the result in its answer.
N: You describe each tool with a name, a description and an input schema. When the model decides a tool is needed, the response stops with the stop reason tool_use and contains a tool_use block with the tool name and arguments.
N: Your code runs the tool, then sends the result back in a tool_result block that references the tool use ID. The model continues, possibly calling more tools, until it produces a final answer.
N: The model never executes anything itself. Your code decides whether and how to run each tool, which is where you enforce permissions and limits.
V: Sequence diagram: user question, model requests tool, application runs it, result returned, final answer.
V: Tool definition with name, description and schema highlighted.
V: Loop diagram ending when stop reason is end_turn.
D: ```python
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
P: Add two read-only tools (invoice status and customer balance) to an assistant, with permission-scoped implementations and a turn limit, and test the loop with a stub client.
Q: What stop reason indicates that the model wants a tool to be run?
A: tool_use.
Q: How does a tool result refer to the right request?
A: It includes the tool_use_id of the matching tool_use block.
Q: Who executes a tool, the model or the application?
A: The application. The model only requests the call with arguments.
E: Student implements a bounded tool loop with scoped tools and error results.

=== 06 | Designing Good Tools | Tools · 45-55 minutes | AI_APP_TOOLS_01
O: Write clear tool descriptions and tight schemas.
O: Choose tool granularity.
O: Make tools safe: read versus write, confirmation and idempotency.
N: Models choose tools from their names and descriptions, so write them as you would for a new colleague: what the tool does, when to use it, what it returns and any limits.
N: Tight schemas prevent mistakes. Use enums for fixed choices, formats for dates and required fields. Strict tool definitions guarantee arguments match the schema.
N: Prefer a small number of meaningful tools over many tiny ones. A tool that searches invoices by customer and date range is better than three separate lookups.
N: Separate reading from writing. Read tools can run freely within permissions. Write tools, such as issuing a refund, should require user confirmation, be idempotent so retries do not duplicate actions and be logged in the audit log.
V: Poor and good tool descriptions side by side with the model's choices.
V: Schema with enums and required fields highlighted.
V: Confirmation dialog before a write tool runs.
D: Rewrite three poorly designed tools from a sample assistant, then compare how often the model picks the right tool on 20 test questions before and after.
P: Design the tool set for the module project assistant: list each tool, its schema, whether it reads or writes, its permission and its confirmation rule.
Q: Why do tool descriptions matter so much?
A: The model chooses tools and arguments based on their names and descriptions.
Q: What should be true of a write tool such as issuing a refund?
A: It requires user confirmation, is idempotent, is permission-checked and is recorded in the audit log.
Q: Why prefer fewer, more capable tools?
A: They reduce confusion about which tool to use and the number of calls needed.
E: Student designs a safe tool set and measures improved tool selection.

=== 07 | Structured Workflows | Workflows · 55-65 minutes | AI_APP_TOOLS_01
O: Compose model calls with prompt chaining, routing and parallelisation.
O: Choose workflows before autonomous agents.
O: Add validation gates between steps.
N: Many tasks work better as a fixed sequence of smaller calls than as one large prompt. This is a workflow: your code controls the steps.
N: Prompt chaining passes the output of one step into the next, for example extract facts, then draft a reply, then check the draft against the facts. Routing classifies the input and sends it to a specialised prompt or model. Parallelisation runs independent calls at the same time, such as summarising several documents, and combines the results.
N: Add checks between steps: validate structured outputs, stop if a step fails and log each step.
N: Use workflows when the steps are known. Reserve autonomous agents, covered in AI 08, for tasks where the steps cannot be known in advance.
V: Chain of three boxes with validation gates between them.
V: Router sending billing, delivery and technical tickets to different handlers.
V: Parallel calls fanning out and results merging.
D: ```python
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
P: Implement a support ticket workflow with routing, a two-step chain and a checking step, and compare its evaluation results with a single-prompt approach.
Q: What is prompt chaining?
A: Splitting a task into sequential model calls, each using the previous step's output.
Q: When is routing useful?
A: When inputs fall into categories that are best handled by different prompts, tools or models.
Q: When should you prefer a workflow over an autonomous agent?
A: When the steps of the task are known in advance and can be controlled by code.
E: Student implements a workflow and compares it with a single prompt using evaluation results.

=== 08 | Conversation State and Persistence | Backend · 45-55 minutes | AI_APP_ARCH_01
O: Store conversations and messages in a database.
O: Trim or summarise history for long conversations.
O: Scope conversations to users and businesses.
N: Users expect to return to a conversation. Store conversations and messages in your database with the user, business, timestamps, model and token usage.
N: Store content blocks as JSON so tool calls and results are preserved exactly. When you rebuild the history for the next request, it must be valid for the API.
N: Long conversations need a strategy: keep the most recent turns, summarise older ones or start a new conversation with a summary. Server-side features for compaction can also help with very long sessions.
N: Every query for a conversation must be scoped to the user and business, exactly as in the multi-tenant design of the capstone platform.
V: Database tables for conversations and messages with key columns.
V: History window sliding over a long conversation with older turns summarised.
V: Two businesses' conversations separated by a tenant boundary.
D: ```sql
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
P: Persist conversations for your assistant, rebuild history from the database for each request, add a summarisation step above a token threshold and test tenant isolation.
Q: Why store message content as JSON blocks rather than plain text?
A: To preserve tool use and tool result blocks exactly, so history can be sent back to the API correctly.
Q: Name two strategies for long conversations.
A: Keep only recent turns, summarise older turns, start a new conversation from a summary or use server-side compaction. Any two.
Q: Why must conversation queries be scoped to the business?
A: To prevent one tenant's users from reading another tenant's conversations.
E: Student persists conversations with history management and tenant isolation tests.

=== 09 | Input and Output Guardrails | Reliability · 55-65 minutes | AI_APP_RELIABILITY_01
O: Validate and filter inputs before they reach the model.
O: Validate outputs before they reach users or systems.
O: Choose between rule-based and model-based checks.
N: Guardrails are checks around the model. They catch problems the model might cause or might be tricked into.
N: Input guardrails check length, language, file types and personal information, and can classify whether a request is in scope. An assistant for invoices does not need to write poetry.
N: Output guardrails check structure, required fields and business rules, scan for leaked personal information or secrets, and can check that claims are supported by the retrieved sources.
N: Use fast, deterministic rules first. Use a model-based classifier for judgements rules cannot make, and test it like any other model. Decide what happens on failure: retry, fall back to a safe message or send to a human.
V: Model surrounded by input and output check layers.
V: Rule-based checks and model-based checks compared by speed, cost and flexibility.
V: Failure handling options: retry, safe fallback, human review.
D: ```python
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
P: Add input and output guardrails to your assistant, including a scope classifier, and report the classifier's precision and recall on 40 labelled requests.
Q: Give two examples of input guardrails.
A: Any two of: length limits, file type checks, personal information detection, scope classification, language checks.
Q: Give two examples of output guardrails.
A: Any two of: schema validation, business-rule checks, secret or personal information scanning, grounding checks against sources.
Q: Why prefer deterministic rules where possible?
A: They are fast, cheap, predictable and easy to test.
E: Student implements guardrails and evaluates the model-based classifier.

=== 10 | Refusals, Errors, Rate Limits and Fallbacks | Reliability · 50-60 minutes | AI_APP_RELIABILITY_01
O: Handle every stop reason and API error class.
O: Configure retries, timeouts and fallbacks.
O: Degrade gracefully when the AI service is unavailable.
N: Production AI features must keep working, or fail politely, when something goes wrong.
N: Handle each stop reason: end_turn is normal, max_tokens means truncation, tool_use continues the loop and refusal means the model declined. For refusals, current APIs can automatically retry the request on a fallback model when you opt in; your code should still handle a final refusal.
N: Handle error classes specifically. Rate limits need backoff, and the SDK retries some errors automatically. Authentication errors need an alert, not a retry. Timeouts need a sensible user message.
N: Design graceful degradation. If the assistant is down, the rest of the platform must still work, and users should see a clear message and an alternative, such as contacting support.
V: Decision tree for stop reasons and errors.
V: Retry with exponential backoff on a timeline.
V: Platform page working normally with the assistant panel showing a friendly unavailable message.
D: ```python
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
P: Write tests with a stub client that simulate each error class and stop reason, and show the user-facing behaviour for each in your assistant.
Q: Why should authentication errors not be retried?
A: Retrying will not fix an invalid or revoked key. The operations team must be alerted.
Q: What is graceful degradation?
A: Keeping the rest of the system usable and giving users a clear alternative when a component such as the AI service fails.
Q: What should happen when the final response stop reason is refusal?
A: Show a clear, polite message and do not present partial content as an answer.
E: Student's tests cover every error class and stop reason with correct behaviour.

=== 11 | Cost Control | Operations · 50-60 minutes | AI_APP_DELIVERY_01
O: Measure cost per feature, user and successful task.
O: Apply prompt caching, batch processing and model routing.
O: Set budgets and alerts.
N: AI costs scale with usage and can surprise teams. Start by measuring: cost per request, per feature, per user and, most usefully, per successful task.
N: Then apply the levers in order. Free wins first: prompt caching for repeated context, removing unnecessary tokens from prompts and asking for concise outputs. Batch processing for work that does not need an immediate answer, which costs less. Lower effort for simple tasks.
N: Model routing sends simple requests to a smaller, cheaper model and hard ones to a more capable model. Measure quality on both routes before adopting it.
N: Set budgets per business and per user, with alerts at thresholds and graceful limits when they are reached.
V: Cost breakdown chart by feature with the largest bar highlighted.
V: Lever ladder: caching, prompt trimming, concise output, batching, effort, routing.
V: Budget meter with alert thresholds.
D: ```python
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
P: Produce a cost report for your assistant from logged usage, apply two cost levers and show the before and after cost per successful task with quality unchanged.
Q: Why measure cost per successful task?
A: A cheaper request that fails more often may cost more overall once retries and human work are included.
Q: When is batch processing appropriate?
A: For work that does not need an immediate answer, such as overnight summaries.
Q: What must be checked before adopting model routing?
A: That quality on the cheaper route still meets the bar for the requests sent to it.
E: Student reduces cost per successful task with evidence of maintained quality.

=== 12 | Latency Optimisation | Operations · 40-50 minutes | AI_APP_DELIVERY_01
O: Identify where time is spent in an AI request.
O: Reduce perceived and actual latency.
O: Set and monitor latency objectives.
N: Users judge AI features by how quickly something useful appears. Measure where time goes: time to first token, generation time, tool calls, retrieval and your own code.
N: Reduce perceived latency with streaming and immediate feedback, such as showing the steps the assistant is taking.
N: Reduce actual latency by caching repeated context, shortening outputs, running independent calls in parallel, lowering effort where quality allows and using faster models for simple steps.
N: Set objectives, such as time to first token under one second at the 90th percentile, and monitor them like any other service objective.
V: Waterfall chart of one request showing each stage's duration.
V: Streaming showing progress messages while tools run.
V: Latency percentile chart with the objective line.
D: Profile one assistant request, produce a waterfall of its stages, then apply streaming, parallel tool calls and caching, and show the new waterfall.
P: Set a latency objective for your assistant, measure p50 and p90 time to first token on 50 requests, apply two optimisations and report the result.
Q: What is time to first token?
A: The time from sending the request until the first token of the response arrives.
Q: Name two ways to reduce actual latency.
A: Any two of: caching repeated context, shorter outputs, parallel calls, lower effort, faster models for simple steps.
Q: How does streaming help even when total time is unchanged?
A: Users see output immediately, which reduces perceived waiting.
E: Student measures latency, applies optimisations and reports percentile improvements.

=== 13 | Testing LLM Applications | Quality · 60-70 minutes | AI_APP_RELIABILITY_01
O: Unit test application logic with stub model clients.
O: Write contract tests for prompts and schemas.
O: Run evaluations in continuous integration with thresholds.
N: LLM applications need two kinds of testing. Ordinary tests check your code. Evaluations check the model's behaviour.
N: For ordinary tests, replace the model client with a stub that returns fixed responses, including tool calls, refusals and errors. These tests are fast, free and deterministic, and they run on every commit.
N: Contract tests check that prompts render correctly, that schemas match what the code expects and that tool definitions are valid.
N: Evaluations call the real model on a fixed evaluation set and score the results. Run them on prompt or model changes and nightly, fail the build when scores drop below agreed thresholds and keep the results for comparison.
V: Test pyramid for AI applications: unit tests with stubs, contract tests, evaluations.
V: Stub client returning scripted responses for different scenarios.
V: CI run failing because an evaluation score fell below its threshold.
D: ```python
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
P: Build a test suite for your assistant with at least 20 stub-based tests and an evaluation job in GitHub Actions that fails if accuracy drops below your threshold.
Q: Why use a stub client in unit tests?
A: Tests become fast, free and deterministic, and can simulate errors and edge cases on demand.
Q: When should evaluations against the real model run?
A: On prompt or model changes and on a schedule such as nightly.
Q: What should happen when an evaluation score falls below its threshold in CI?
A: The build should fail so the regression is investigated before release.
E: Student delivers stub-based tests and a CI evaluation gate.

=== 14 | Building the Frontend for AI Features | Frontend · 55-65 minutes | AI_APP_DELIVERY_01
O: Build a chat or assistant panel in Next.js.
O: Render streamed text, tool progress and structured results.
O: Handle loading, error, stop and retry states.
N: The frontend is where users decide whether to trust an AI feature. It needs the same quality as any other part of the product.
N: A good assistant panel shows streamed text as it arrives, renders Markdown safely, shows what the assistant is doing when it calls tools, such as "Looking up invoice INV-1042", and displays structured results, such as tables, using proper components rather than plain text.
N: Handle every state: idle, sending, streaming, stopped by the user, error with retry and empty conversation. Make the stop button work.
N: Render model output as text or sanitised Markdown. Never insert model output as raw HTML.
V: Assistant panel built up component by component.
V: Tool progress messages appearing between streamed text.
V: State diagram of the panel: idle, sending, streaming, stopped, error.
D: ```tsx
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
P: Build the assistant panel for your project with streaming, tool progress, a working stop button, error and retry states, and accessible keyboard use.
Q: Why must model output not be inserted as raw HTML?
A: It could contain markup or scripts, creating a cross-site scripting risk.
Q: Why show tool progress messages?
A: Users understand what the assistant is doing, which builds trust and reduces perceived waiting.
Q: Name four states an assistant panel should handle.
A: Any four of: idle, sending, streaming, stopped, error with retry, empty conversation.
E: Student delivers an accessible assistant panel handling all states.

=== 15 | AI UX: Trust, Feedback and Human Oversight | Product · 45-55 minutes | AI_APP_DELIVERY_01
O: Design for appropriate trust: neither over-reliance nor dismissal.
O: Collect user feedback and use it in evaluation.
O: Design human-in-the-loop approval for consequential actions.
N: Users should trust an AI feature as much as it deserves, no more. Over-trust leads to unchecked mistakes. Under-trust wastes the feature.
N: Show sources and reasoning summaries where useful, label AI-generated content, communicate uncertainty and make it easy to edit drafts rather than accept them blindly.
N: Add simple feedback controls, such as helpful or not helpful with an optional reason. Feed this into your evaluation sets and monitoring, without storing more personal information than necessary.
N: For actions with consequences, such as sending an email to a customer or changing stock levels, the AI proposes and a person approves. Show exactly what will happen before it happens.
V: Trust calibration scale from over-reliance to dismissal, with the target in the middle.
V: Draft reply with a source panel, an AI-generated label and edit controls.
V: Approval card listing the exact action, with approve and edit buttons.
D: Review three AI features in well-known products and identify how each handles trust, feedback and approval. Then redesign the module project's reply-drafting flow with approval.
P: Design and implement feedback collection and an approval step for one write action in your assistant, and describe how feedback will enter your evaluation set.
Q: What is the risk of over-trust in an AI feature?
A: Users accept wrong outputs without checking them, which leads to errors.
Q: How should user feedback be used?
A: To find failure patterns and extend evaluation sets and monitoring, while minimising personal data stored.
Q: What does human-in-the-loop mean for a consequential action?
A: The AI proposes the action and a person reviews and approves it before it happens.
E: Student implements feedback and an approval flow with a plan for using feedback.

=== 16 | Security for AI Applications | Security · 60-70 minutes | AI_APP_SECURITY_01
O: Apply the OWASP Top 10 for LLM applications.
O: Defend against direct and indirect prompt injection.
O: Prevent data leakage and excessive agency.
N: AI applications inherit every web security risk from Module 07, and add new ones. The OWASP Top 10 for LLM applications lists them, including prompt injection, sensitive information disclosure, improper output handling and excessive agency.
N: Prompt injection cannot be fully prevented by prompting alone. Design so that a successful injection does limited damage: the model can only call tools the current user is allowed to use, write actions need confirmation, retrieved content is clearly marked as data and outputs are validated before use.
N: Prevent data leakage by never putting data in the prompt that the current user should not see. Permission checks happen before retrieval, not after generation.
N: Excessive agency means giving the model more tools, permissions or autonomy than the task needs. Grant the minimum.
V: OWASP LLM Top 10 shown as cards, with the module's mitigations mapped to each.
V: Indirect injection: a malicious instruction hidden in a customer email being read by the assistant.
V: Blast radius diagram: with least privilege, the injected instruction reaches nothing harmful.
D: Attack the module project assistant with five injection attempts (direct, hidden in an uploaded document, in a customer name field, asking for another business's data, asking to issue a refund), then show which defence stops each.
P: Write a threat model for your assistant using the OWASP LLM Top 10, implement three mitigations and add the attack cases to your test suite.
Q: Why can prompt injection not be solved by prompt instructions alone?
A: Models cannot reliably distinguish all malicious instructions from legitimate content, so damage must be limited by system design.
Q: Where must permission checks happen relative to retrieval?
A: Before retrieval, so the model never receives data the user is not allowed to see.
Q: What is excessive agency?
A: Giving an AI system more tools, permissions or autonomy than its task requires.
E: Student produces a threat model with implemented and tested mitigations.

=== 17 | Privacy and Data Governance | Security · 45-55 minutes | AI_APP_SECURITY_01
O: Apply POPIA obligations to AI features.
O: Redact sensitive data in prompts and logs.
O: Define retention and deletion for conversations and logs.
N: AI features process personal information in prompts, conversation history and logs. Each of these is subject to POPIA.
N: Minimise what you send: include only the fields the task needs. Redact identifiers where possible. Check the provider's data processing terms, retention and location, and record them in your documentation.
N: Logs are a common leak. Log metadata, such as token counts and latency, by default, and log full prompts only where needed, redacted and with restricted access.
N: Define retention: how long conversations and logs are kept, and how users can request deletion. Implement deletion so it covers every store, including backups on their normal cycle.
V: Data flow map showing where personal information travels: browser, backend, provider, database, logs.
V: Log entry before and after redaction.
V: Retention timeline with automatic deletion.
D: Map the data flows of the module project assistant, identify every place personal information is stored or sent and add redaction to the logging pipeline.
P: Write a privacy section for your project covering data flows, minimisation, provider terms, retention and deletion, and implement a deletion endpoint for a user's conversations.
Q: Why are logs a common source of privacy leaks?
A: They often capture full prompts and responses containing personal information and are widely accessible.
Q: What does data minimisation mean for prompts?
A: Including only the personal information the task actually needs.
Q: What must a deletion process cover?
A: Every store where the data exists, including databases, logs and, on their cycle, backups.
E: Student documents data flows and implements redaction and deletion.

=== 18 | AI-Assisted Software Development | Professional practice · 45-55 minutes | AI_APP_DELIVERY_01
O: Use AI coding assistants effectively for design, code, tests and reviews.
O: Verify AI-generated code with tests and review.
O: Recognise security, licensing and confidentiality risks.
N: AI coding assistants can write code, tests, documentation and explanations, and agentic assistants can make changes across a repository. Used well, they speed up professional work considerably.
N: The engineer remains responsible for every line. Give the assistant clear context and requirements, ask for small changes, read the diff and run the tests. Ask it to write tests first, and check that the tests fail before the change and pass after.
N: Watch for risks: plausible code that is subtly wrong, outdated library usage, insecure patterns, dependencies that do not exist and secrets pasted into prompts. Follow your organisation's rules on which code and data may be shared with which tools.
N: Use assistants to learn, not to avoid learning. Ask them to explain code you do not understand until you could have written it.
V: Workflow loop: specify, generate, read the diff, test, refine, commit.
V: Diff view with a subtle bug highlighted in generated code.
V: Risk checklist: correctness, security, licences, secrets, dependencies.
D: Use a coding assistant to add a feature to a small FastAPI service: write the specification, ask for tests first, review the generated change, find one flaw, fix it and run the suite.
P: Complete a small feature in the module project with an AI coding assistant. Submit the specification, the conversation summary, the diff, the tests and a note on what you changed or rejected and why.
Q: Who is responsible for AI-generated code that is committed?
A: The engineer who commits it.
Q: Why ask an assistant to write tests before the implementation?
A: Tests define the expected behaviour and can verify the generated implementation.
Q: Name two risks of AI-generated code.
A: Any two of: subtle bugs, insecure patterns, outdated APIs, non-existent dependencies, licensing issues, exposure of confidential code or secrets.
E: Student completes an assisted change with tests, review notes and justified edits.

=== 19 | Deploying AI Applications | Operations · 50-60 minutes | AI_APP_DELIVERY_01
O: Containerise and deploy an AI application.
O: Manage API keys and configuration securely in production.
O: Add health checks, observability and safe rollout for prompt and model changes.
N: AI applications deploy like the full-stack applications of Module 08, with a few additions.
N: Keys go into the platform's secret store, never into images or repositories. Rotate them on a schedule and immediately if exposed. Use separate keys per environment, with spending limits.
N: Treat prompt and model changes as releases. They change behaviour as much as code does. Version them, run evaluations before release and roll them out gradually, for example to a share of businesses first, with the ability to roll back.
N: Add health checks that do not call the model on every probe, dashboards for latency, errors, refusals and cost, and alerts for spend and error spikes. AI 09 develops production monitoring further.
V: Deployment diagram: frontend, API, worker, database, Redis, secret store, provider.
V: Gradual rollout of a new prompt version from 10% to 100% with evaluation gates.
V: Dashboard tiles for latency, errors, refusals and spend.
D: Deploy the module project assistant with Docker Compose to the course VPS, configure secrets, run the evaluation gate in the pipeline and release a new prompt version behind a feature flag.
P: Deploy your assistant, document the release process for prompt and model changes and demonstrate a rollback.
Q: Where should API keys be stored in production?
A: In the platform's secret store or environment configuration, never in images or repositories.
Q: Why treat prompt changes as releases?
A: They change application behaviour and can cause regressions, so they need evaluation, versioning and rollback.
Q: Why should health checks avoid calling the model?
A: Frequent probes would add cost and could fail due to provider issues unrelated to the service's health.
E: Student deploys the assistant with secure configuration, gated releases and a demonstrated rollback.

=== 20 | Module Project Workshop: AI Support Assistant | Project · 90 minutes plus independent work | AI_APP_DELIVERY_01
O: Plan the AI support assistant project.
O: Integrate the assistant into the Business Management Platform.
O: Prepare the evaluation, security and cost evidence.
N: In the module project you add an AI assistant to the Business Management Platform from the Programme A capstone. Staff can ask about invoices, customers and stock, draft replies to customer emails and summarise support tickets.
N: The assistant must respect the platform's permissions and tenant boundaries, require approval for any write action and degrade gracefully when the AI service is unavailable.
N: You will be assessed on functionality, reliability, security, cost and the quality of your evidence: tests, evaluations and a threat model.
V: Platform screenshot with the assistant panel open beside the invoices page.
V: Project architecture with tools, guardrails, workflows and storage.
V: Evidence checklist for submission.
D: Demonstrate the starter repository: the platform with seed data for two businesses, the assistant API skeleton, the tool interface, the evaluation set and the CI workflow.
P: Run the starter project, complete the first tool and submit your design document covering tools, workflows, guardrails and the approval flow.
Q: What must the assistant require before any write action?
A: Explicit user approval of the exact action.
Q: What must happen if the AI service is down?
A: The platform keeps working, and the assistant shows a clear unavailable message.
Q: Which security boundary must every tool respect?
A: The current user's permissions within their own business (tenant isolation).
E: Student submits a design document and a working first tool.

=== end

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

@@COMPETENCY_MAP@@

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
