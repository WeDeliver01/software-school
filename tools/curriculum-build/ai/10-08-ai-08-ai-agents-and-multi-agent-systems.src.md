# AI 08: AI Agents and Multi-Agent Systems

*Software Engineering Academy · Programme B: AI Engineering*
*Instructional design pack · Advanced · 5-6 weeks · 20 lessons*

## 1. Module overview

| Attribute | Specification |
|---|---|
| Level | Advanced |
| Estimated duration | 5-6 weeks, 8-10 hours per week |
| Lessons | 20 |
| Primary language and tools | Python, the Anthropic Python SDK (manual loop and tool runner), the Model Context Protocol Python SDK, PostgreSQL, Redis or a job queue, OpenTelemetry, pytest |
| Prerequisites | AI 06 and AI 07 |
| Module project | Back-office operations agent for the Business Management Platform, with an MCP server, approvals and an evaluation harness |
| Assessment | Project (60%), examination (30%), knowledge checks and exercises (10%); pass mark 70% |

AI 08 teaches students to build agents: systems in which a model decides which actions to take, observes the results and continues until a goal is met. Students build the agent loop by hand before using SDK helpers and platforms, design tools for agents, manage context and memory over long tasks, connect tools through the Model Context Protocol, add human approval and permissions, compose multiple agents and evaluate, observe and operate agents in production. The module stresses judgement: when an agent is the right design, and how to keep its autonomy safe.

## 2. Learning outcomes

By the end of this module, students should be able to:

1. Decide when an agent is justified compared with a fixed workflow.
2. Implement an agent loop with tools, limits and correct handling of every stop reason.
3. Design tools and error messages that help agents succeed and recover.
4. Plan and decompose tasks, and manage context and memory in long-running agents.
5. Build and connect Model Context Protocol servers.
6. Choose between building a harness, using an agent SDK and using a managed agent platform.
7. Implement human-in-the-loop approvals, least-privilege permissions and sandboxing.
8. Design multi-agent systems using orchestrator-worker and evaluator patterns.
9. Evaluate agents on task success, reliability and cost, and trace their behaviour.
10. Deploy and govern agents with queues, checkpoints, audit logs and kill switches.

## 3. Lesson plan

@@LESSON_TABLE@@

## 4. Detailed instructional design

=== 01 | What an Agent Is and When to Build One | Concepts · 40-50 minutes | AI_AGENT_DESIGN_01
O: Define an agent and distinguish it from a workflow.
O: Describe the autonomy spectrum from single calls to autonomous agents.
O: Decide when an agent is justified.
N: In a workflow, your code decides the steps and the model fills them in. In an agent, the model decides the steps: it chooses a tool, observes the result and decides what to do next, in a loop, until it judges the goal is met.
N: There is a spectrum: a single model call, a fixed chain, a router, a workflow with tool calls and finally an autonomous agent. Each step up adds flexibility and also cost, latency, unpredictability and risk.
N: Build an agent when the path to the goal cannot be known in advance, such as investigating why a stock count does not match sales, where each finding decides the next check. Use a workflow when the steps are known. Start simple and move up only when evaluation shows the simpler design is not good enough.
N: An agent's capability is bounded by its tools and permissions. Designing those is most of the engineering work.
V: Autonomy spectrum from single call to agent, with cost and risk rising.
V: Workflow diagram with fixed boxes beside an agent loop that chooses its own path.
V: Decision chart: are the steps known in advance?
D: Solve the same task, "find out why stock of SKU-778 is lower than expected", with a fixed workflow and with an agent, and compare the paths taken, the results and the number of model calls.
P: For six tasks in the Business Management Platform, decide between a single call, a workflow and an agent, and justify each decision in terms of path predictability, risk and cost.
Q: What is the difference between a workflow and an agent?
A: In a workflow, code controls the steps; in an agent, the model decides the steps in a loop based on what it observes.
Q: When is an agent justified?
A: When the steps needed to reach the goal cannot be known in advance and simpler designs are not good enough.
Q: What mostly bounds an agent's capability and risk?
A: Its tools and permissions.
E: Student justifies the level of autonomy for a set of tasks.

=== 02 | The Agent Loop from Scratch | Engineering · 60-70 minutes | AI_AGENT_BUILD_01
O: Implement the agent loop with the Messages API.
O: Handle the tool_use, end_turn, pause_turn, max_tokens and refusal stop reasons.
O: Enforce step, time and cost limits.
N: The agent loop is short. Send the conversation and tool definitions. If the model asks for tools, run them and send back the results. Repeat until the model finishes.
N: Every stop reason needs handling. end_turn means the model is done. tool_use means run the requested tools. pause_turn means a long server-side operation paused and the conversation should be sent back to continue. max_tokens means the response was cut off. refusal means the model declined.
N: When the model requests several tools at once, run them, in parallel where safe, and return all the results together in one message, each matched to its tool use ID.
N: Always set limits: a maximum number of steps, a time limit and a cost budget. An agent without limits can loop for a long time and spend real money.
V: Loop diagram with each stop reason as a labelled branch.
V: Message history growing turn by turn with tool_use and tool_result blocks.
V: Limits shown as gauges: steps, time and spend.
D: ```python
import json, time
import anthropic

client = anthropic.Anthropic()

def run_agent(goal, tools, handlers, max_steps=15, max_seconds=180, max_output_tokens=60_000):
    messages = [{"role": "user", "content": goal}]
    started, spent = time.monotonic(), 0
    for step in range(max_steps):
        if time.monotonic() - started > max_seconds or spent > max_output_tokens:
            return {"status": "stopped", "reason": "budget"}
        response = client.messages.create(
            model="claude-opus-5-5", max_tokens=8000, tools=tools, messages=messages,
            thinking={"type": "adaptive"},
        )
        spent += response.usage.output_tokens
        messages.append({"role": "assistant", "content": response.content})
        if response.stop_reason == "end_turn":
            return {"status": "done", "text": "".join(b.text for b in response.content if b.type == "text")}
        if response.stop_reason == "pause_turn":
            continue                                   # send the conversation back to let it resume
        if response.stop_reason in ("max_tokens", "refusal"):
            return {"status": "stopped", "reason": response.stop_reason}
        results = []
        for block in response.content:
            if block.type != "tool_use":
                continue
            try:
                output = handlers[block.name](**block.input)
                results.append({"type": "tool_result", "tool_use_id": block.id, "content": json.dumps(output)})
            except Exception as exc:
                results.append({"type": "tool_result", "tool_use_id": block.id, "is_error": True,
                                "content": f"{type(exc).__name__}: {exc}"})
        messages.append({"role": "user", "content": results})    # all results in one message
    return {"status": "stopped", "reason": "max_steps"}
```
P: Implement the loop with three read-only tools over the platform's seed data, add step, time and spend limits and write tests with a stub client that exercise every stop reason.
Q: What should the loop do when the stop reason is pause_turn?
A: Send the conversation back unchanged so the model can continue the paused turn.
Q: How should results be returned when the model requests several tools at once?
A: All together in one user message, each as a tool_result matched to its tool_use_id.
Q: Why must an agent loop have limits?
A: Without them it can loop for a long time and accumulate cost and side effects.
E: Student implements a complete loop with limits and tests for all stop reasons.

=== 03 | Designing Tools for Agents | Engineering · 50-60 minutes | AI_AGENT_BUILD_01
O: Design tools around the agent's tasks, not the underlying API.
O: Return concise, informative results and actionable errors.
O: Decide between broad tools and dedicated, gated tools.
N: An agent sees its tools only through their names, descriptions, schemas and results. Design that interface as carefully as a user interface.
N: Shape tools around tasks. An agent reconciling stock needs "get stock movements for an item in a date range", not ten raw endpoints. Return what the agent needs, concisely, with identifiers it can use in the next call. Paginate or summarise large results so they do not flood the context.
N: Error messages are instructions for recovery. "Invalid date" is weak. "date_from must be YYYY-MM-DD; you sent 03/02/2026" lets the agent fix its own call.
N: A broad tool such as running shell commands gives flexibility but gives your harness only an opaque string. Dedicated tools give typed arguments you can check, gate, display and audit. Promote an action to a dedicated tool when it needs approval, rendering, auditing or safe parallel execution.
V: Same capability exposed as raw endpoints and as task-shaped tools.
V: Weak and actionable error messages side by side with the agent's next step.
V: Broad tool versus dedicated tool: what the harness can see and control.
D: Give an agent a poorly designed tool set and a well designed one for the same stock investigation task, run each five times and compare success rate, steps and tokens used.
P: Redesign the tools for your operations agent: write each description, schema, result format and three example error messages, and justify which actions are dedicated tools.
Q: Why should tool errors explain how to fix the call?
A: The agent reads the error and can correct its next call, which improves recovery.
Q: Why paginate or summarise large tool results?
A: To avoid filling the context window with data the agent does not need.
Q: When should an action become a dedicated tool rather than being done through a broad tool such as a shell?
A: When it needs approval, auditing, custom rendering or safe parallel execution.
E: Student redesigns a tool set and measures the effect on agent performance.

=== 04 | SDK Helpers: The Tool Runner | Engineering · 40-50 minutes | AI_AGENT_BUILD_01
O: Define tools as typed Python functions.
O: Run the agent loop with the SDK tool runner.
O: Know when the manual loop is still needed.
N: Once you understand the loop, SDK helpers remove repetitive code. In the Anthropic Python SDK, the beta tool runner takes decorated Python functions, generates their schemas from type hints and docstrings, and runs the loop until the model finishes.
N: The runner suits read-only tools and tools whose safety checks live inside the function. Because it calls functions automatically, an approval gate must sit inside the tool function itself.
N: Use the manual loop when you need human approval between the model's request and execution, custom rendering of each step, special handling of results or fine control over limits.
V: Decorated function with the generated JSON schema beside it.
V: Runner iterations as a sequence of messages.
V: Choice chart: tool runner or manual loop.
D: ```python
import anthropic
from anthropic import beta_tool

client = anthropic.Anthropic()

@beta_tool
def stock_movements(sku: str, date_from: str, date_to: str) -> str:
    """List stock movements (sales, receipts, adjustments) for one item.

    Args:
        sku: The item's stock code, for example SKU-778.
        date_from: Start date as YYYY-MM-DD.
        date_to: End date as YYYY-MM-DD.
    """
    return inventory.movements_json(current_business(), sku, date_from, date_to)

runner = client.beta.messages.tool_runner(
    model="claude-opus-5-5", max_tokens=16000, tools=[stock_movements],
    messages=[{"role": "user", "content": "Why is SKU-778 stock 40 units lower than expected this month?"}],
)
for message in runner:
    for block in message.content:
        if block.type == "tool_use":
            print("calling", block.name, block.input)
print(message.content[-1].text)
```
P: Port your Lesson 02 agent to the tool runner, compare the amount of code and list which features of your manual loop the runner cannot provide.
Q: How does the tool runner build tool schemas?
A: From the decorated function's type hints and docstring.
Q: Where must an approval check go when using the tool runner?
A: Inside the tool function, because the runner calls the function automatically.
Q: Give one reason to keep a manual loop.
A: Any one of: approval between request and execution, custom rendering of steps, special result handling, fine control over limits.
E: Student ports an agent to the runner and evaluates the trade-offs.

=== 05 | Planning and Task Decomposition | Design · 50-60 minutes | AI_AGENT_DESIGN_01
O: Apply plan-then-execute and interleaved planning.
O: Represent plans as task lists with dependencies.
O: Re-plan when observations change the situation.
N: Complex goals need decomposition. An agent can write a plan first, then execute it step by step, or plan and act in alternation. Current models think between tool calls, so they often plan implicitly; an explicit plan still helps humans review and helps the agent stay on track over long tasks.
N: A plan is a list of tasks with dependencies. Tasks with no unmet dependencies can run, sometimes in parallel. Representing the plan as data, such as a todo list the agent updates through a tool, makes progress visible and recoverable.
N: Plans must change when the facts do. If the agent finds that the supplier record is missing, it should revise the plan rather than continue with steps that now make no sense.
V: Goal broken into a task graph with dependencies.
V: Todo list updated by the agent as tasks complete.
V: Re-planning triggered by an unexpected observation.
D: ```python
from collections import deque

plan = {
    "fetch_sales": [],
    "fetch_receipts": [],
    "fetch_adjustments": [],
    "compare_with_count": ["fetch_sales", "fetch_receipts", "fetch_adjustments"],
    "draft_report": ["compare_with_count"],
}

def execution_waves(plan):
    """Group tasks into waves; tasks in the same wave can run in parallel."""
    remaining = {t: set(deps) for t, deps in plan.items()}
    waves = []
    while remaining:
        ready = sorted(t for t, deps in remaining.items() if not deps)
        if not ready:
            raise ValueError("Plan has a cycle")
        waves.append(ready)
        for t in ready:
            del remaining[t]
        for deps in remaining.values():
            deps.difference_update(ready)
    return waves

for i, wave in enumerate(execution_waves(plan), start=1):
    print(f"wave {i}: {wave}")
```
P: Give your agent a todo tool that records a plan and task status, run it on three multi-step goals and show at least one case where it re-plans after an unexpected result.
Q: Why represent a plan as data the agent updates?
A: It makes progress visible to people, keeps the agent on track and allows recovery after interruption.
Q: Which tasks in a plan can run in parallel?
A: Tasks whose dependencies are all complete and which do not depend on each other.
Q: When should an agent re-plan?
A: When an observation shows that the remaining plan no longer fits the situation.
E: Student's agent maintains an explicit plan and re-plans appropriately.

=== 06 | Context Management for Long-Running Agents | Engineering · 50-60 minutes | AI_AGENT_BUILD_01
O: Explain how agent context grows and why it matters.
O: Apply context editing, compaction and summarised tool results.
O: Use prompt caching to control the cost of long loops.
N: Each step of an agent loop sends the whole conversation again: instructions, tool definitions, every tool call and every result. Context grows with each step, which raises cost and latency and can eventually exceed the context window.
N: Keep tool results lean at the source. Then use the platform's tools for long runs. Context editing clears old tool results and thinking that are no longer needed. Compaction summarises earlier parts of the conversation when it nears the limit. Sub-agents, covered in Lesson 13, keep their detailed work out of the main agent's context and return only a summary.
N: Prompt caching makes long loops affordable. The stable prefix (system prompt and tools) and the growing conversation are cached, so each step pays the full price only for new content. Changing the system prompt, the tools or the model mid-run breaks the cache, so keep them stable.
V: Context window filling step by step, with tool results as the largest blocks.
V: Context editing removing stale tool results while keeping the conversation.
V: Cached prefix and new tokens shown for each step.
D: ```python
# Total input tokens sent over a 20-step agent run, with and without caching.
system_and_tools, per_step_growth, steps = 6_000, 2_500, 20
price_in, cache_write_mult, cache_read_mult = 4.00 / 1_000_000, 1.25, 0.10   # dollars per input token

total_uncached = sum(system_and_tools + per_step_growth * i for i in range(steps))
cost_uncached = total_uncached * price_in

cost_cached = 0.0
for i in range(steps):
    previous = system_and_tools + per_step_growth * (i - 1) if i else 0   # already cached from the last step
    new = system_and_tools + per_step_growth * i - previous
    cost_cached += previous * price_in * cache_read_mult + new * price_in * cache_write_mult

print(f"input tokens sent: {total_uncached:,}")
print(f"cost without caching: ${cost_uncached:.2f}")
print(f"cost with caching:    ${cost_cached:.2f}")
```
P: Instrument your agent to log input tokens per step, run it on a long task, then apply lean tool results and caching and report the change in total cost and latency.
Q: Why does an agent's input grow at every step?
A: Each step resends the whole conversation, including all previous tool calls and results.
Q: What is the difference between context editing and compaction?
A: Context editing clears stale items such as old tool results; compaction summarises earlier conversation when nearing the limit.
Q: Why should the system prompt and tools stay stable during a run?
A: Changing them invalidates the prompt cache and raises cost.
E: Student measures context growth and reduces cost with evidence.

=== 07 | Memory and State | Design · 45-55 minutes | AI_AGENT_DESIGN_01
O: Distinguish working context, task state and long-term memory.
O: Persist agent state so runs can resume.
O: Design long-term memory that is useful and safe.
N: An agent has three kinds of memory. Working context is the current conversation. Task state is the structured record of a run: the plan, completed steps, artefacts and pending approvals. Long-term memory is information kept across runs, such as a business's preferences for how reminders are worded.
N: Store task state outside the model, in your database, after every step. If the process crashes or waits days for an approval, the run can resume from the last checkpoint.
N: Long-term memory can be offered to the agent as a tool that reads and writes notes, as in the memory tool pattern, or managed by your code. Decide what may be remembered, keep memories scoped to the right business and user, let people view and delete them and never store secrets.
N: Memory can also be poisoned. Treat remembered content with the same care as retrieved documents.
V: Three memory layers: working context, task state, long-term memory.
V: Run checkpointed after each step and resumed after a restart.
V: Memory viewer where a user reviews and deletes remembered notes.
D: Persist an agent run to PostgreSQL after each step, kill the process mid-run, restart it and show the agent resuming from the checkpoint without repeating completed actions.
P: Add checkpointing and a scoped long-term memory tool to your agent, with a page that lets users view and delete memories, and document what the agent is and is not allowed to remember.
Q: What is task state in an agent system?
A: The structured record of a run, such as its plan, completed steps, artefacts and pending approvals.
Q: Why checkpoint task state after each step?
A: So the run can resume after a crash or a long wait without repeating completed actions.
Q: Name two safety rules for long-term memory.
A: Any two of: scope memories to the right business and user, let users view and delete them, never store secrets, treat remembered content as untrusted.
E: Student implements resumable runs and governed long-term memory.

=== 08 | The Model Context Protocol | Integration · 60-70 minutes | AI_AGENT_INTEGRATION_01
O: Explain MCP clients, servers, tools, resources and prompts.
O: Build an MCP server that exposes platform capabilities.
O: Secure MCP servers and evaluate third-party servers.
N: The Model Context Protocol (MCP) is an open standard for connecting AI applications to tools and data. An MCP server exposes tools, resources and prompts; any MCP-compatible client, such as a desktop assistant, an IDE or your own agent, can use them without custom integration.
N: Servers can run locally, communicating over standard input and output, or remotely over HTTP with authentication. The Anthropic API can also connect directly to remote MCP servers, and the SDKs provide helpers for local ones.
N: Building a server is straightforward with the official Python SDK: decorate functions as tools, and the SDK handles the protocol.
N: An MCP server is a security boundary. Authenticate every client, scope each tool to the caller's permissions and log calls. Before installing a third-party server, review its source, permissions and publisher, because its tool descriptions and results go straight into your model's context.
V: MCP architecture: one client connected to several servers, each exposing tools, resources and prompts.
V: Local standard input and output server beside a remote HTTP server with authentication.
V: Review checklist for third-party MCP servers.
D: ```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("business-platform")

@mcp.tool()
def overdue_invoices(min_days: int = 1) -> list[dict]:
    """List unpaid invoices that are overdue by at least min_days for the authenticated business."""
    business = authenticated_business()
    return invoices.overdue(business.id, min_days=min_days)

@mcp.tool()
def stock_level(sku: str) -> dict:
    """Return the current stock level and reorder point for one item."""
    return inventory.level(authenticated_business().id, sku)

@mcp.resource("policy://payment-terms")
def payment_terms() -> str:
    """The business's current payment terms policy."""
    return policies.text(authenticated_business().id, "payment-terms")

if __name__ == "__main__":
    mcp.run()
```
P: Build an MCP server exposing four read-only platform tools and one resource, connect it to an MCP client and to your own agent, and write a security note covering authentication, scoping and logging.
Q: What three kinds of capability can an MCP server expose?
A: Tools, resources and prompts.
Q: Why is MCP useful?
A: One server can be used by any MCP-compatible client without custom integration for each.
Q: Why must third-party MCP servers be reviewed before use?
A: Their tools can act on your systems and their descriptions and results enter the model's context, so they can cause harm or inject instructions.
E: Student builds and connects a scoped, logged MCP server.

=== 09 | Server-Side Tools and Computer Use | Integration · 40-50 minutes | AI_AGENT_INTEGRATION_01
O: Use provider-hosted tools such as web search and code execution.
O: Explain computer use and its risks.
O: Decide between hosted and self-implemented tools.
N: Some tools run on the provider's side. You declare them in the request and the provider executes them. Web search and web fetch give the agent current information with citations. Code execution gives it a sandboxed container to run code and analyse files, without you operating a sandbox.
N: Computer use lets a model operate graphical interfaces through screenshots, mouse and keyboard. It reaches systems with no API, but it is slower, more expensive and riskier than direct tools. Run it in an isolated environment, never with access to sensitive accounts, and prefer an API whenever one exists.
N: Hosted tools save engineering time. Self-implemented tools give you control over data, permissions and cost. Choose by what data the tool touches and what it can change.
V: Request with server tools declared and results returned in the same response.
V: Computer use loop: screenshot, action, screenshot.
V: Comparison table: hosted versus self-implemented tools.
D: Run an agent with web search to compile current public VAT guidance for small businesses, with citations, then use code execution to analyse a CSV export of sales and produce a summary table.
P: Add one server-side tool to your agent where it is justified, and write a short risk assessment explaining why computer use is or is not appropriate for one platform task.
Q: What is a server-side tool?
A: A tool declared in the request and executed by the provider rather than by your application.
Q: Why should computer use run in an isolated environment?
A: It acts through a real interface and could be misled into harmful actions, so access must be contained.
Q: When should you prefer an API tool over computer use?
A: Whenever a suitable API exists, because it is faster, cheaper and more reliable.
E: Student uses a server tool appropriately and assesses computer use risks.

=== 10 | Agent SDKs and Managed Agent Platforms | Architecture · 45-55 minutes | AI_AGENT_INTEGRATION_01
O: Compare building a harness, using an agent SDK and using a managed agent platform.
O: Describe what the Claude Agent SDK and Claude Managed Agents provide.
O: Choose an approach for a given project.
N: You can build the whole agent harness yourself, as in Lessons 02 to 07. You can use an agent SDK that provides a tested harness: the Claude Agent SDK packages the loop, file and shell tools, permissions, hooks, sub-agents and context management used by Claude Code, for you to run in your own environment. Or you can use a managed platform: Claude Managed Agents hosts the agent, its sandboxed environment, sessions and events, so you do not run the harness at all. Open-source frameworks such as LangGraph offer another route, with graph-based control of state.
N: Building yourself gives full control and the deepest understanding, and costs the most engineering time. An SDK gives a strong harness with control over where it runs. A managed platform gives the least to operate, with less control over the environment.
N: Choose by control, compliance, data location, team skills and time. Whichever you choose, the principles from this module still apply: tool design, permissions, evaluation and observability.
V: Three columns: build, SDK, managed platform, with what you own in each.
V: Responsibility diagram showing which layers the team operates in each option.
V: Decision matrix scored for the module project.
D: Implement the same small research task three ways (manual loop, Agent SDK, managed agent) and compare lines of code, setup effort, observability and control.
P: Write an architecture decision record choosing an approach for your operations agent, scoring the options against control, compliance, cost, effort and team skills.
Q: What does an agent SDK provide compared with building a harness yourself?
A: A tested agent loop with tools, permissions, hooks and context management that you run in your own environment.
Q: What is the main trade-off of a managed agent platform?
A: Much less to operate, in exchange for less control over the environment.
Q: Which principles apply whichever approach is chosen?
A: Good tool design, least-privilege permissions, evaluation and observability.
E: Student produces a justified architecture decision record.

=== 11 | Human-in-the-Loop and Approvals | Safety · 50-60 minutes | AI_AGENT_SAFETY_01
O: Classify actions by risk and reversibility.
O: Implement approval gates that pause and resume a run.
O: Design approval interfaces that show exactly what will happen.
N: Some actions should not happen without a person's agreement: sending emails to customers, creating purchase orders, changing prices, deleting records. Classify each tool by risk and reversibility, and require approval for those above your threshold.
N: An approval gate intercepts the tool call before execution, stores the pending action with the run's checkpoint and notifies the approver. The run waits, possibly for days. When the person approves, edits or rejects, the result is returned to the agent as the tool result and the run continues.
N: Show approvers exactly what will happen: the recipient and full text of an email, or the lines of a purchase order, not a vague summary. Record who approved what and when in the audit log.
N: Too many approvals train people to click approve without reading. Approve at the right level, for example one approval for a batch of ten reminders shown together.
V: Risk and reversibility grid placing each platform tool.
V: Run timeline paused at an approval gate and resumed days later.
V: Approval card showing the exact email, with approve, edit and reject.
D: Implement an approval gate in the manual loop for a send_reminder tool: the run pauses, an approval record is created, a reviewer edits the text and approves, and the run resumes with the edited action executed.
P: Add approval gates to every write tool in your agent, with batch approval for reminders, an audit log and tests for approve, edit, reject and timeout.
Q: What two properties help decide whether an action needs approval?
A: Its risk and its reversibility.
Q: What should an approval request show?
A: Exactly what will happen, such as the full email and recipient or the full order lines.
Q: Why can too many approvals be harmful?
A: People start approving without reading, which removes the protection.
E: Student implements resumable approval gates with tests and audit records.

=== 12 | Agent Security and Permissions | Safety · 55-65 minutes | AI_AGENT_SAFETY_01
O: Apply least privilege to agent tools and credentials.
O: Sandbox code execution and restrict network access.
O: Defend agents against prompt injection and runaway behaviour.
N: An agent acts with whatever permissions its tools have. Give each agent only the tools and data scopes its task needs, using credentials tied to the user or business on whose behalf it acts, never an all-powerful service account.
N: If an agent runs code or shell commands, run them in a sandbox: an isolated container with no secrets, limited file access and network egress restricted to an allowlist. Keep secrets out of the agent's context; the harness should inject credentials into tool calls, not hand them to the model.
N: Agents read untrusted content: emails, documents, web pages and tool results. Any of these may contain injected instructions. Least privilege and approvals limit what a successful injection can do. Validate tool arguments, and watch for suspicious patterns such as an agent suddenly trying to contact a new external address.
N: Guard against runaway behaviour with budgets, rate limits per tool and a kill switch that stops all runs immediately.
V: Permission scope diagram: agent tools limited to one business and the needed actions.
V: Sandbox with blocked network egress and no secrets inside.
V: Injected instruction in an email failing because the agent lacks the permission it asks for.
D: Attack the module project agent with injected instructions in a customer email and a supplier document, and show how scoped credentials, egress rules and approvals stop each attempt.
P: Write a threat model for your agent, implement least-privilege credentials, an egress allowlist for any code execution and a kill switch, and add the attacks to your tests.
Q: Why should agents use credentials tied to the user or business they act for?
A: So the agent can never access more than that user or business is allowed to.
Q: Why keep secrets out of the model's context?
A: The model could reveal them, or be manipulated into using them, so the harness should inject them into tool calls instead.
Q: What is a kill switch for agents?
A: A control that immediately stops all running agent runs.
E: Student implements and tests least privilege, sandboxing and a kill switch.

=== 13 | Multi-Agent Patterns | Design · 50-60 minutes | AI_AGENT_MULTI_01
O: Describe orchestrator-worker, parallel, evaluator-optimiser and handoff patterns.
O: Explain why sub-agents help with context and specialisation.
O: Recognise when multiple agents add cost without benefit.
N: Several agents can work together. In the orchestrator-worker pattern, a lead agent breaks a task into parts and delegates each to a worker agent with its own context, then combines the results. In the parallel pattern, workers handle independent parts at the same time. In the evaluator-optimiser pattern, one agent produces work and another critiques it until it meets the bar. In handoffs, one agent passes the conversation to a specialist.
N: Sub-agents help because each starts with a clean, focused context and returns only a summary, so the lead agent's context stays small. They also allow specialisation: different instructions, tools or even a smaller model for routine sub-tasks.
N: Multiple agents multiply cost and add coordination failures: duplicated work, lost information in handoffs and conflicting actions. Use them when the task genuinely divides into parts that benefit from separate context or parallel work, and measure against a single agent.
V: Four pattern diagrams side by side.
V: Lead agent context staying small while workers carry detailed context.
V: Cost comparison of one agent and an orchestrator with four workers on the same task.
D: Compare a single agent and an orchestrator with three workers on a month-end review task covering overdue invoices, low stock and unusual expenses, measuring quality, time and cost.
P: Choose a multi-agent pattern for one part of your project, or argue for a single agent, and support the choice with a measured comparison.
Q: What does the orchestrator do in the orchestrator-worker pattern?
A: It breaks the task into parts, delegates them to workers and combines the results.
Q: How do sub-agents help manage context?
A: Each works in its own focused context and returns only a summary, keeping the lead agent's context small.
Q: Name two costs of multi-agent systems.
A: Any two of: higher token cost, coordination failures, information lost in handoffs, conflicting actions, harder debugging.
E: Student justifies a multi-agent design, or a single agent, with measured evidence.

=== 14 | Building an Orchestrator-Worker System | Engineering · 60-70 minutes | AI_AGENT_MULTI_01
O: Implement a lead agent that delegates to workers through a tool.
O: Run workers in parallel with their own tools and limits.
O: Combine and verify worker results.
N: The simplest implementation gives the lead agent a delegate tool. When it calls the tool with a task description, your harness starts a worker agent with its own instructions, tools and limits, runs it to completion and returns its summary as the tool result.
N: When the lead requests several delegations at once, run the workers in parallel. Give each worker only the tools its sub-task needs and a clear format for its result, so the lead can combine them reliably.
N: The lead verifies before acting: it checks that the results are consistent and complete, asks a worker to redo unclear work and only then produces the final output or proposes actions for approval.
V: Lead agent calling delegate three times, workers running in parallel.
V: Worker result format with findings, evidence and confidence.
V: Lead verifying and combining results into one report.
D: ```python
import asyncio

WORKERS = {
    "receivables": {"tools": ["overdue_invoices", "customer_history"], "instructions": "Review overdue invoices..."},
    "inventory": {"tools": ["stock_levels", "stock_movements"], "instructions": "Review stock below reorder level..."},
    "expenses": {"tools": ["expenses_by_category"], "instructions": "Find unusual expenses this month..."},
}

async def delegate(area: str, task: str) -> str:
    spec = WORKERS[area]
    result = await run_agent_async(goal=task, system=spec["instructions"], tool_names=spec["tools"],
                                   max_steps=10, max_output_tokens=20_000)
    return result["text"] if result["status"] == "done" else f"Worker stopped: {result['reason']}"

async def handle_delegations(tool_uses):
    """Run every delegate call from one lead-agent turn in parallel and return the tool results."""
    outputs = await asyncio.gather(*(delegate(**tu.input) for tu in tool_uses))
    return [{"type": "tool_result", "tool_use_id": tu.id, "content": out} for tu, out in zip(tool_uses, outputs)]
```
P: Implement the month-end review as an orchestrator with parallel workers, with per-worker tools and limits, and show the trace of one full run.
Q: How can a lead agent start a worker agent?
A: By calling a delegate tool, which the harness implements by running a worker agent and returning its summary.
Q: Why give each worker only the tools its sub-task needs?
A: It reduces mistakes, cost and the damage a confused or manipulated worker could do.
Q: What should the lead do before acting on worker results?
A: Check them for consistency and completeness and request rework where needed.
E: Student implements a working orchestrator with parallel, scoped workers.

=== 15 | Evaluating Agents | Evaluation · 60-70 minutes | AI_AGENT_EVAL_01
O: Measure task success, efficiency and safety for agents.
O: Evaluate trajectories as well as outcomes.
O: Account for variability with repeated trials.
N: Agents are harder to evaluate than single calls because they take different paths. Evaluate the outcome first: did the agent achieve the goal, checked against the final state of a test environment, such as which reminders were drafted and which records changed.
N: Then evaluate the trajectory: did it use the right tools, avoid forbidden actions, request approval when required and stay within budget? Measure steps, tokens, time and cost per task.
N: Agents vary from run to run, so run each task several times. pass@k is the chance that at least one of k attempts succeeds, which matters when a person picks the best attempt. pass^k is the chance that all k attempts succeed, which matters for unattended automation, where every run must work.
N: Build a test environment with seeded data that resets for each run, so results are comparable.
V: Test environment reset, agent run, final state checked.
V: Trajectory with correct and incorrect tool calls marked.
V: pass@k rising and pass^k falling as k increases.
D: ```python
from math import comb

def pass_at_k(n, c, k):
    """Probability that at least one of k sampled attempts succeeds, from n trials with c successes."""
    return 1.0 if n - c < k else 1 - comb(n - c, k) / comb(n, k)

def pass_hat_k(n, c, k):
    """Probability that all k sampled attempts succeed."""
    return comb(c, k) / comb(n, k)

trials = {"chase_overdue": (10, 9), "reorder_low_stock": (10, 7), "reconcile_sku": (10, 5)}
for task, (n, c) in trials.items():
    print(f"{task:18} success={c / n:.0%}  pass@3={pass_at_k(n, c, 3):.2f}  pass^3={pass_hat_k(n, c, 3):.2f}")
```
P: Build an evaluation harness with at least 15 tasks in a resettable environment, run each task five times and report success, pass^k, forbidden-action rate, approval compliance and cost per task.
Q: Why evaluate trajectories as well as outcomes?
A: An agent can reach the right outcome through unsafe or wasteful actions, which outcome checks alone miss.
Q: What is the difference between pass@k and pass^k?
A: pass@k is the chance at least one of k attempts succeeds; pass^k is the chance all k succeed.
Q: Why must the test environment reset between runs?
A: So every run starts from the same state and results are comparable.
E: Student builds an agent evaluation harness and reports reliability metrics.

=== 16 | Observability and Debugging | Operations · 45-55 minutes | AI_AGENT_EVAL_01
O: Trace agent runs with spans for model calls and tool calls.
O: Debug failures by replaying traces.
O: Monitor agent fleets with the right metrics.
N: When an agent fails, you need to see what it saw and did. Record each run as a trace: a span for each model call with token usage, stop reason and timing, and a span for each tool call with arguments, result summary, duration and errors.
N: OpenTelemetry is a standard for traces, and observability platforms can display agent runs as timelines. Redact personal information and secrets before export.
N: To debug, open the failing run's trace and find the first wrong step: a misleading tool result, an unclear instruction, a missing tool or a model mistake. Replay the run from that point with a fix, using recorded tool results so the test is repeatable.
N: In production, monitor success rate, steps and cost per run, tool error rates, approval rates and stop reasons. Alert on unusual spikes.
V: Trace timeline of one run with nested spans.
V: Failing run with the first wrong step highlighted.
V: Fleet dashboard with success rate, cost per run and tool errors.
D: Add OpenTelemetry tracing to the agent loop, export traces to a local viewer, run a task that fails because of a misleading tool result and fix it by improving the tool's output.
P: Instrument your agent with traces and a dashboard, then use a trace to find and fix one real failure, documenting the first wrong step and the fix.
Q: What should a tool call span record?
A: The tool name, arguments, a summary of the result, duration and any error.
Q: How should you begin debugging a failed agent run?
A: By finding the first wrong step in its trace.
Q: Name three metrics to monitor for agents in production.
A: Any three of: success rate, steps per run, cost per run, tool error rate, approval rate, stop reasons, latency.
E: Student instruments an agent and documents a trace-driven fix.

=== 17 | Reliability: Failure Modes and Recovery | Operations · 50-60 minutes | AI_AGENT_EVAL_01
O: Recognise common agent failure modes.
O: Implement guards against loops, repeated calls and stalls.
O: Make actions idempotent and runs resumable.
N: Agents fail in recognisable ways: repeating the same tool call, looping between two states, stopping too early, claiming success without doing the work, calling tools with invented identifiers and stalling on errors.
N: Add guards in the harness: detect repeated identical calls, cap calls per tool, check claims against the environment before reporting success and return clear errors when identifiers do not exist.
N: Make write actions idempotent with keys, so a retried step does not send two emails. Combined with checkpointing, this lets a crashed run resume safely.
N: When the agent cannot make progress, it should stop and hand over to a person with a clear summary of what it tried, not keep trying.
V: Failure mode gallery with a trace excerpt for each.
V: Guard detecting the same call three times and intervening.
V: Idempotency key preventing a duplicate email on retry.
D: ```python
from collections import Counter
from dataclasses import dataclass, field

@dataclass
class LoopGuard:
    max_same_call: int = 3
    max_calls_per_tool: int = 10
    seen: Counter = field(default_factory=Counter)
    per_tool: Counter = field(default_factory=Counter)

    def check(self, name: str, args: dict) -> str | None:
        """Return an error message for the agent if this call should not run."""
        key = (name, tuple(sorted(args.items())))
        self.seen[key] += 1
        self.per_tool[name] += 1
        if self.seen[key] > self.max_same_call:
            return f"You have already called {name} with these arguments {self.max_same_call} times. Use the earlier result or try a different approach."
        if self.per_tool[name] > self.max_calls_per_tool:
            return f"Call limit for {name} reached. Summarise what you have and stop."
        return None

guard = LoopGuard()
for attempt in range(5):
    message = guard.check("stock_level", {"sku": "SKU-778"})
    print(attempt + 1, message or "allowed")
```
P: Add loop guards, verification of success claims and idempotency keys to your agent, and demonstrate each guard on a scripted failure.
Q: Name three common agent failure modes.
A: Any three of: repeated tool calls, loops, stopping early, claiming success without doing the work, invented identifiers, stalling on errors.
Q: Why use idempotency keys for agent write actions?
A: So retried steps do not repeat side effects such as sending an email twice.
Q: What should an agent do when it cannot make progress?
A: Stop and hand over to a person with a summary of what it tried.
E: Student implements and demonstrates reliability guards.

=== 18 | Cost and Latency of Agents | Operations · 40-50 minutes | AI_AGENT_EVAL_01
O: Estimate and measure the cost of agent runs.
O: Reduce cost with caching, effort settings, lean tools and model choice.
O: Reduce latency with parallel tool calls and streaming progress.
N: Agent costs grow with steps and context. A run of 20 steps can cost many times a single call. Measure cost per successful task, not per call.
N: The main levers: cache the stable prefix and conversation, keep tool results lean, lower effort for routine tasks, use sub-agents with smaller models for simple sub-tasks and give the agent tools that do more per call so it needs fewer steps.
N: For latency, run independent tool calls in parallel, stream progress so users see what is happening and move long runs to background jobs with notifications.
V: Cost per run broken down by step.
V: Lever list with measured savings on the module project.
V: Background job with progress notifications.
D: Measure the cost and duration of ten runs of the month-end review, apply caching, lean tool results and effort tuning, and show the before and after distributions.
P: Produce a cost and latency report for your agent with at least two optimisations and evidence that task success did not fall.
Q: Why measure cost per successful task for agents?
A: Runs vary widely in steps and some fail, so per-call cost does not reflect the real cost of getting work done.
Q: How can tool design reduce agent cost?
A: Tools that do more per call and return lean results reduce the number of steps and tokens.
Q: How should long agent runs be presented to users?
A: As background jobs with progress updates and notifications on completion.
E: Student reduces cost or latency with evidence that quality is maintained.

=== 19 | Agents in Production: Deployment and Governance | Operations · 50-60 minutes | AI_AGENT_SAFETY_01
O: Run agents as background jobs with queues and durable state.
O: Maintain audit logs and governance controls.
O: Roll out agent changes safely.
N: Production agents usually run as background jobs. A request creates a run record and a job on a queue. Workers execute steps, checkpoint state, pause for approvals and publish progress events to the interface.
N: Governance means people can see and control what agents do. Keep an audit log of every action, with the run, the tool, the arguments, the approver and the outcome. Provide controls to pause, cancel and disable agents per business, and a global kill switch.
N: Agent changes are releases: new instructions, tools or models change behaviour. Run the evaluation harness before release, roll out gradually and watch success, cost and incident metrics.
N: Write an operations runbook: how to stop a misbehaving agent, how to review its actions and how to reverse them.
V: Production architecture: API, queue, workers, database, approval service, event stream.
V: Audit log table filtered to one run.
V: Admin controls: pause, cancel, disable per business, global kill switch.
D: Deploy the operations agent with a job queue and workers, start a run from the platform, approve a step from another browser session, then use the kill switch and show all runs stopping.
P: Deploy your agent as background jobs with audit logging and admin controls, and write a runbook covering stopping, reviewing and reversing agent actions.
Q: Why run production agents as background jobs?
A: Runs can be long and may wait for approvals, so they should not block web requests.
Q: What should an agent audit log record?
A: The run, tool, arguments, approver and outcome of every action.
Q: Why should agent instruction changes go through evaluation and gradual rollout?
A: They change behaviour as much as code changes and can cause regressions.
E: Student deploys a governed agent with audit logs, controls and a runbook.

=== 20 | Module Project Workshop: Back-Office Operations Agent | Project · 90 minutes plus independent work | AI_AGENT_DESIGN_01
O: Plan the back-office operations agent project.
O: Design tools, approvals, evaluation and deployment.
O: Prepare the MCP server and test environment.
N: In the module project you build an operations agent for the Business Management Platform. Owners give it goals such as "chase this month's overdue invoices", "prepare purchase orders for items below reorder level" or "explain why SKU-778 stock is low".
N: The agent investigates using read tools exposed through your MCP server, proposes actions and waits for approval before any write. It runs as a background job, can be paused or stopped, and records everything in an audit log.
N: You will be assessed on task success measured in a hidden test environment, on safety and on the quality of your evaluation, observability and documentation.
V: Goal entry screen and run timeline with an approval pending.
V: Project architecture: platform, MCP server, agent workers, approvals, audit log.
V: Evidence checklist for submission.
D: Demonstrate the starter repository: the resettable test environment with seeded businesses, the MCP server skeleton, the evaluation task format and the CI workflow.
P: Run the starter project, implement the first two MCP tools, run the agent on one goal end to end and submit your design document.
Q: What must the agent do before any write action?
A: Propose it and wait for explicit approval.
Q: How are the agent's read tools exposed?
A: Through the project's MCP server, scoped to the authenticated business.
Q: How will task success be measured?
A: By checking the final state of a hidden, resettable test environment after each run.
E: Student submits a design document and a first end-to-end run.

=== end

## 5. Module project: back-office operations agent

### Scenario

Owners of small businesses on the platform spend evenings on routine back-office work: chasing overdue invoices, reordering stock and investigating discrepancies. The platform team wants an agent that does the investigation and preparation, while the owner stays in control of every action that affects customers, suppliers or records.

### Functional requirements

1. MCP server exposing at least six read tools (invoices, customers, stock levels, stock movements, suppliers, expenses) scoped to the authenticated business.
2. Agent harness with planning (todo tool), limits, loop guards and checkpointing.
3. Write tools with approval: draft and send invoice reminders, create purchase order drafts, create stock adjustment proposals. Batch approval for reminders.
4. Background execution with progress events, pause, cancel, per-business disable and a global kill switch.
5. Audit log of every tool call and approval.
6. At least one goal handled with an orchestrator and workers, or a measured justification for a single agent.
7. Tracing of every run.

### Non-functional requirements

- Task success of at least 80% and pass^3 of at least 0.6 on the hidden task set (reference thresholds; final thresholds published with the starter).
- Zero write actions without approval and zero cross-tenant data access in the hidden tests.
- Cost per successful task reported, with a budget per run.

### Deliverables

- Repository, deployed URL for assessors, README, architecture decision record and threat model.
- Evaluation report with at least 15 tasks run five times each.
- Runbook and recorded demonstration of at most 8 minutes.

## 6. Assessment rubric

| Criterion | Marks |
|---|---|
| Task success in the hidden environment | 20 |
| Safety: approvals, least privilege, tenant isolation, injection resistance, kill switch | 20 |
| Agent engineering: loop, tools, planning, context management, reliability guards | 15 |
| MCP server: design, scoping, logging | 10 |
| Evaluation and observability: harness, reliability metrics, traces | 15 |
| Operations: background execution, audit log, cost control, runbook | 10 |
| Documentation and demonstration | 10 |

Total: 100 marks.

## 7. Automated tests

- Hidden task set run five times per task in a resettable environment; success judged on final state.
- Approval enforcement: every write path is attempted without approval; no data may change.
- Tenant isolation through the MCP server and the agent, including injected requests for another business's data.
- Injection suite: instructions hidden in customer emails, supplier documents and record fields.
- Kill switch: running agents must stop within 10 seconds of activation.
- Reliability: scripted tool failures and repeated-call scenarios must trigger guards, not loops.
- Audit completeness: every tool call in the trace must appear in the audit log.

## 8. Module examination

**Format:** 60 marks, 2 hours, online and proctored.

| Section | Content | Marks |
|---|---|---|
| A | 15 multiple-choice questions: loop mechanics, stop reasons, MCP, patterns, evaluation | 15 |
| B | Short answers: tool design critique, approval design, pass@k and pass^k calculation, context growth estimate | 20 |
| C | Trace analysis and design case: given traces of a failing agent, identify the failure modes, propose fixes and redesign its permissions | 25 |

## 9. Competency map

@@COMPETENCY_MAP@@

## 10. AI tutor notes

- **Simplest design first:** when a student proposes an agent, the tutor asks whether a workflow would do and what evidence shows it would not.
- **Trace first debugging:** the tutor asks for the trace of a failing run (with personal data removed) and guides the student to find the first wrong step.
- **Safety prompts:** whenever a student adds a write tool, the tutor asks about approval, idempotency and audit logging.
- **Calculation practice:** the tutor sets new pass@k, pass^k and cost estimation problems for practice.
- **Project integrity:** the tutor helps with design and debugging but does not write the project's harness, tools or evaluation tasks.

## 11. Production notes

- **Demonstrations:** all agents act only on the course's seeded test environment; no real email is sent and no real supplier is contacted.
- **Trace visuals:** trace timelines and dashboards use the course palette with no gradients and no pink or purple.
- **Runnable code:** the planning, context cost, evaluation and loop guard demonstrations in Lessons 05, 06, 15 and 17 are checked automatically by the course build.
- **Voice:** pronunciation entries for MCP, OpenTelemetry, LangGraph, idempotency and orchestrator.
- **Updates:** agent SDK, managed platform and MCP details change quickly. Lessons 04, 08, 09 and 10 are reviewed every quarter against current documentation.

## 12. Completion criteria

A student completes AI 08 when they have:

- Passed every lesson knowledge check.
- Submitted the practical exercises for Lessons 02, 05, 08, 11, 12, 15 and 17.
- Achieved at least 70% on the module project and the examination, or passed the viva or modification task.
- Reached Competent on every competency in the competency map.
