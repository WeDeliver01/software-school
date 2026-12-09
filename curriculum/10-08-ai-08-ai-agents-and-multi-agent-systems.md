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

| Lesson | Title | Format | Competency |
|---|---|---|---|
| 01 | What an Agent Is and When to Build One | Concepts · 40-50 minutes | `AI_AGENT_DESIGN_01` |
| 02 | The Agent Loop from Scratch | Engineering · 60-70 minutes | `AI_AGENT_BUILD_01` |
| 03 | Designing Tools for Agents | Engineering · 50-60 minutes | `AI_AGENT_BUILD_01` |
| 04 | SDK Helpers: The Tool Runner | Engineering · 40-50 minutes | `AI_AGENT_BUILD_01` |
| 05 | Planning and Task Decomposition | Design · 50-60 minutes | `AI_AGENT_DESIGN_01` |
| 06 | Context Management for Long-Running Agents | Engineering · 50-60 minutes | `AI_AGENT_BUILD_01` |
| 07 | Memory and State | Design · 45-55 minutes | `AI_AGENT_DESIGN_01` |
| 08 | The Model Context Protocol | Integration · 60-70 minutes | `AI_AGENT_INTEGRATION_01` |
| 09 | Server-Side Tools and Computer Use | Integration · 40-50 minutes | `AI_AGENT_INTEGRATION_01` |
| 10 | Agent SDKs and Managed Agent Platforms | Architecture · 45-55 minutes | `AI_AGENT_INTEGRATION_01` |
| 11 | Human-in-the-Loop and Approvals | Safety · 50-60 minutes | `AI_AGENT_SAFETY_01` |
| 12 | Agent Security and Permissions | Safety · 55-65 minutes | `AI_AGENT_SAFETY_01` |
| 13 | Multi-Agent Patterns | Design · 50-60 minutes | `AI_AGENT_MULTI_01` |
| 14 | Building an Orchestrator-Worker System | Engineering · 60-70 minutes | `AI_AGENT_MULTI_01` |
| 15 | Evaluating Agents | Evaluation · 60-70 minutes | `AI_AGENT_EVAL_01` |
| 16 | Observability and Debugging | Operations · 45-55 minutes | `AI_AGENT_EVAL_01` |
| 17 | Reliability: Failure Modes and Recovery | Operations · 50-60 minutes | `AI_AGENT_EVAL_01` |
| 18 | Cost and Latency of Agents | Operations · 40-50 minutes | `AI_AGENT_EVAL_01` |
| 19 | Agents in Production: Deployment and Governance | Operations · 50-60 minutes | `AI_AGENT_SAFETY_01` |
| 20 | Module Project Workshop: Back-Office Operations Agent | Project · 90 minutes plus independent work | `AI_AGENT_DESIGN_01` |

## 4. Detailed instructional design

### Lesson 01: What an Agent Is and When to Build One

*Concepts · 40-50 minutes*

#### Learning objectives

Students should be able to:

- Define an agent and distinguish it from a workflow.
- Describe the autonomy spectrum from single calls to autonomous agents.
- Decide when an agent is justified.

#### Narration script

In a workflow, your code decides the steps and the model fills them in. In an agent, the model decides the steps: it chooses a tool, observes the result and decides what to do next, in a loop, until it judges the goal is met.

There is a spectrum: a single model call, a fixed chain, a router, a workflow with tool calls and finally an autonomous agent. Each step up adds flexibility and also cost, latency, unpredictability and risk.

Build an agent when the path to the goal cannot be known in advance, such as investigating why a stock count does not match sales, where each finding decides the next check. Use a workflow when the steps are known. Start simple and move up only when evaluation shows the simpler design is not good enough.

An agent's capability is bounded by its tools and permissions. Designing those is most of the engineering work.

#### Visual direction

- Autonomy spectrum from single call to agent, with cost and risk rising.
- Workflow diagram with fixed boxes beside an agent loop that chooses its own path.
- Decision chart: are the steps known in advance?

#### Demonstration

Solve the same task, "find out why stock of SKU-778 is lower than expected", with a fixed workflow and with an agent, and compare the paths taken, the results and the number of model calls.

#### Practical exercise

For six tasks in the Business Management Platform, decide between a single call, a workflow and an agent, and justify each decision in terms of path predictability, risk and cost.

#### Knowledge check

1. What is the difference between a workflow and an agent?

2. When is an agent justified?

3. What mostly bounds an agent's capability and risk?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. In a workflow, code controls the steps; in an agent, the model decides the steps in a loop based on what it observes.
2. When the steps needed to reach the goal cannot be known in advance and simpler designs are not good enough.
3. Its tools and permissions.

**Competency:** `AI_AGENT_DESIGN_01`

**Evidence:** Student justifies the level of autonomy for a set of tasks.

### Lesson 02: The Agent Loop from Scratch

*Engineering · 60-70 minutes*

#### Learning objectives

Students should be able to:

- Implement the agent loop with the Messages API.
- Handle the tool_use, end_turn, pause_turn, max_tokens and refusal stop reasons.
- Enforce step, time and cost limits.

#### Narration script

The agent loop is short. Send the conversation and tool definitions. If the model asks for tools, run them and send back the results. Repeat until the model finishes.

Every stop reason needs handling. end_turn means the model is done. tool_use means run the requested tools. pause_turn means a long server-side operation paused and the conversation should be sent back to continue. max_tokens means the response was cut off. refusal means the model declined.

When the model requests several tools at once, run them, in parallel where safe, and return all the results together in one message, each matched to its tool use ID.

Always set limits: a maximum number of steps, a time limit and a cost budget. An agent without limits can loop for a long time and spend real money.

#### Visual direction

- Loop diagram with each stop reason as a labelled branch.
- Message history growing turn by turn with tool_use and tool_result blocks.
- Limits shown as gauges: steps, time and spend.

#### Demonstration

```python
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

#### Practical exercise

Implement the loop with three read-only tools over the platform's seed data, add step, time and spend limits and write tests with a stub client that exercise every stop reason.

#### Knowledge check

1. What should the loop do when the stop reason is pause_turn?

2. How should results be returned when the model requests several tools at once?

3. Why must an agent loop have limits?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Send the conversation back unchanged so the model can continue the paused turn.
2. All together in one user message, each as a tool_result matched to its tool_use_id.
3. Without them it can loop for a long time and accumulate cost and side effects.

**Competency:** `AI_AGENT_BUILD_01`

**Evidence:** Student implements a complete loop with limits and tests for all stop reasons.

### Lesson 03: Designing Tools for Agents

*Engineering · 50-60 minutes*

#### Learning objectives

Students should be able to:

- Design tools around the agent's tasks, not the underlying API.
- Return concise, informative results and actionable errors.
- Decide between broad tools and dedicated, gated tools.

#### Narration script

An agent sees its tools only through their names, descriptions, schemas and results. Design that interface as carefully as a user interface.

Shape tools around tasks. An agent reconciling stock needs "get stock movements for an item in a date range", not ten raw endpoints. Return what the agent needs, concisely, with identifiers it can use in the next call. Paginate or summarise large results so they do not flood the context.

Error messages are instructions for recovery. "Invalid date" is weak. "date_from must be YYYY-MM-DD; you sent 03/02/2026" lets the agent fix its own call.

A broad tool such as running shell commands gives flexibility but gives your harness only an opaque string. Dedicated tools give typed arguments you can check, gate, display and audit. Promote an action to a dedicated tool when it needs approval, rendering, auditing or safe parallel execution.

#### Visual direction

- Same capability exposed as raw endpoints and as task-shaped tools.
- Weak and actionable error messages side by side with the agent's next step.
- Broad tool versus dedicated tool: what the harness can see and control.

#### Demonstration

Give an agent a poorly designed tool set and a well designed one for the same stock investigation task, run each five times and compare success rate, steps and tokens used.

#### Practical exercise

Redesign the tools for your operations agent: write each description, schema, result format and three example error messages, and justify which actions are dedicated tools.

#### Knowledge check

1. Why should tool errors explain how to fix the call?

2. Why paginate or summarise large tool results?

3. When should an action become a dedicated tool rather than being done through a broad tool such as a shell?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. The agent reads the error and can correct its next call, which improves recovery.
2. To avoid filling the context window with data the agent does not need.
3. When it needs approval, auditing, custom rendering or safe parallel execution.

**Competency:** `AI_AGENT_BUILD_01`

**Evidence:** Student redesigns a tool set and measures the effect on agent performance.

### Lesson 04: SDK Helpers: The Tool Runner

*Engineering · 40-50 minutes*

#### Learning objectives

Students should be able to:

- Define tools as typed Python functions.
- Run the agent loop with the SDK tool runner.
- Know when the manual loop is still needed.

#### Narration script

Once you understand the loop, SDK helpers remove repetitive code. In the Anthropic Python SDK, the beta tool runner takes decorated Python functions, generates their schemas from type hints and docstrings, and runs the loop until the model finishes.

The runner suits read-only tools and tools whose safety checks live inside the function. Because it calls functions automatically, an approval gate must sit inside the tool function itself.

Use the manual loop when you need human approval between the model's request and execution, custom rendering of each step, special handling of results or fine control over limits.

#### Visual direction

- Decorated function with the generated JSON schema beside it.
- Runner iterations as a sequence of messages.
- Choice chart: tool runner or manual loop.

#### Demonstration

```python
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

#### Practical exercise

Port your Lesson 02 agent to the tool runner, compare the amount of code and list which features of your manual loop the runner cannot provide.

#### Knowledge check

1. How does the tool runner build tool schemas?

2. Where must an approval check go when using the tool runner?

3. Give one reason to keep a manual loop.

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. From the decorated function's type hints and docstring.
2. Inside the tool function, because the runner calls the function automatically.
3. Any one of: approval between request and execution, custom rendering of steps, special result handling, fine control over limits.

**Competency:** `AI_AGENT_BUILD_01`

**Evidence:** Student ports an agent to the runner and evaluates the trade-offs.

### Lesson 05: Planning and Task Decomposition

*Design · 50-60 minutes*

#### Learning objectives

Students should be able to:

- Apply plan-then-execute and interleaved planning.
- Represent plans as task lists with dependencies.
- Re-plan when observations change the situation.

#### Narration script

Complex goals need decomposition. An agent can write a plan first, then execute it step by step, or plan and act in alternation. Current models think between tool calls, so they often plan implicitly; an explicit plan still helps humans review and helps the agent stay on track over long tasks.

A plan is a list of tasks with dependencies. Tasks with no unmet dependencies can run, sometimes in parallel. Representing the plan as data, such as a todo list the agent updates through a tool, makes progress visible and recoverable.

Plans must change when the facts do. If the agent finds that the supplier record is missing, it should revise the plan rather than continue with steps that now make no sense.

#### Visual direction

- Goal broken into a task graph with dependencies.
- Todo list updated by the agent as tasks complete.
- Re-planning triggered by an unexpected observation.

#### Demonstration

```python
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

#### Practical exercise

Give your agent a todo tool that records a plan and task status, run it on three multi-step goals and show at least one case where it re-plans after an unexpected result.

#### Knowledge check

1. Why represent a plan as data the agent updates?

2. Which tasks in a plan can run in parallel?

3. When should an agent re-plan?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. It makes progress visible to people, keeps the agent on track and allows recovery after interruption.
2. Tasks whose dependencies are all complete and which do not depend on each other.
3. When an observation shows that the remaining plan no longer fits the situation.

**Competency:** `AI_AGENT_DESIGN_01`

**Evidence:** Student's agent maintains an explicit plan and re-plans appropriately.

### Lesson 06: Context Management for Long-Running Agents

*Engineering · 50-60 minutes*

#### Learning objectives

Students should be able to:

- Explain how agent context grows and why it matters.
- Apply context editing, compaction and summarised tool results.
- Use prompt caching to control the cost of long loops.

#### Narration script

Each step of an agent loop sends the whole conversation again: instructions, tool definitions, every tool call and every result. Context grows with each step, which raises cost and latency and can eventually exceed the context window.

Keep tool results lean at the source. Then use the platform's tools for long runs. Context editing clears old tool results and thinking that are no longer needed. Compaction summarises earlier parts of the conversation when it nears the limit. Sub-agents, covered in Lesson 13, keep their detailed work out of the main agent's context and return only a summary.

Prompt caching makes long loops affordable. The stable prefix (system prompt and tools) and the growing conversation are cached, so each step pays the full price only for new content. Changing the system prompt, the tools or the model mid-run breaks the cache, so keep them stable.

#### Visual direction

- Context window filling step by step, with tool results as the largest blocks.
- Context editing removing stale tool results while keeping the conversation.
- Cached prefix and new tokens shown for each step.

#### Demonstration

```python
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

#### Practical exercise

Instrument your agent to log input tokens per step, run it on a long task, then apply lean tool results and caching and report the change in total cost and latency.

#### Knowledge check

1. Why does an agent's input grow at every step?

2. What is the difference between context editing and compaction?

3. Why should the system prompt and tools stay stable during a run?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Each step resends the whole conversation, including all previous tool calls and results.
2. Context editing clears stale items such as old tool results; compaction summarises earlier conversation when nearing the limit.
3. Changing them invalidates the prompt cache and raises cost.

**Competency:** `AI_AGENT_BUILD_01`

**Evidence:** Student measures context growth and reduces cost with evidence.

### Lesson 07: Memory and State

*Design · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Distinguish working context, task state and long-term memory.
- Persist agent state so runs can resume.
- Design long-term memory that is useful and safe.

#### Narration script

An agent has three kinds of memory. Working context is the current conversation. Task state is the structured record of a run: the plan, completed steps, artefacts and pending approvals. Long-term memory is information kept across runs, such as a business's preferences for how reminders are worded.

Store task state outside the model, in your database, after every step. If the process crashes or waits days for an approval, the run can resume from the last checkpoint.

Long-term memory can be offered to the agent as a tool that reads and writes notes, as in the memory tool pattern, or managed by your code. Decide what may be remembered, keep memories scoped to the right business and user, let people view and delete them and never store secrets.

Memory can also be poisoned. Treat remembered content with the same care as retrieved documents.

#### Visual direction

- Three memory layers: working context, task state, long-term memory.
- Run checkpointed after each step and resumed after a restart.
- Memory viewer where a user reviews and deletes remembered notes.

#### Demonstration

Persist an agent run to PostgreSQL after each step, kill the process mid-run, restart it and show the agent resuming from the checkpoint without repeating completed actions.

#### Practical exercise

Add checkpointing and a scoped long-term memory tool to your agent, with a page that lets users view and delete memories, and document what the agent is and is not allowed to remember.

#### Knowledge check

1. What is task state in an agent system?

2. Why checkpoint task state after each step?

3. Name two safety rules for long-term memory.

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. The structured record of a run, such as its plan, completed steps, artefacts and pending approvals.
2. So the run can resume after a crash or a long wait without repeating completed actions.
3. Any two of: scope memories to the right business and user, let users view and delete them, never store secrets, treat remembered content as untrusted.

**Competency:** `AI_AGENT_DESIGN_01`

**Evidence:** Student implements resumable runs and governed long-term memory.

### Lesson 08: The Model Context Protocol

*Integration · 60-70 minutes*

#### Learning objectives

Students should be able to:

- Explain MCP clients, servers, tools, resources and prompts.
- Build an MCP server that exposes platform capabilities.
- Secure MCP servers and evaluate third-party servers.

#### Narration script

The Model Context Protocol (MCP) is an open standard for connecting AI applications to tools and data. An MCP server exposes tools, resources and prompts; any MCP-compatible client, such as a desktop assistant, an IDE or your own agent, can use them without custom integration.

Servers can run locally, communicating over standard input and output, or remotely over HTTP with authentication. The Anthropic API can also connect directly to remote MCP servers, and the SDKs provide helpers for local ones.

Building a server is straightforward with the official Python SDK: decorate functions as tools, and the SDK handles the protocol.

An MCP server is a security boundary. Authenticate every client, scope each tool to the caller's permissions and log calls. Before installing a third-party server, review its source, permissions and publisher, because its tool descriptions and results go straight into your model's context.

#### Visual direction

- MCP architecture: one client connected to several servers, each exposing tools, resources and prompts.
- Local standard input and output server beside a remote HTTP server with authentication.
- Review checklist for third-party MCP servers.

#### Demonstration

```python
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

#### Practical exercise

Build an MCP server exposing four read-only platform tools and one resource, connect it to an MCP client and to your own agent, and write a security note covering authentication, scoping and logging.

#### Knowledge check

1. What three kinds of capability can an MCP server expose?

2. Why is MCP useful?

3. Why must third-party MCP servers be reviewed before use?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Tools, resources and prompts.
2. One server can be used by any MCP-compatible client without custom integration for each.
3. Their tools can act on your systems and their descriptions and results enter the model's context, so they can cause harm or inject instructions.

**Competency:** `AI_AGENT_INTEGRATION_01`

**Evidence:** Student builds and connects a scoped, logged MCP server.

### Lesson 09: Server-Side Tools and Computer Use

*Integration · 40-50 minutes*

#### Learning objectives

Students should be able to:

- Use provider-hosted tools such as web search and code execution.
- Explain computer use and its risks.
- Decide between hosted and self-implemented tools.

#### Narration script

Some tools run on the provider's side. You declare them in the request and the provider executes them. Web search and web fetch give the agent current information with citations. Code execution gives it a sandboxed container to run code and analyse files, without you operating a sandbox.

Computer use lets a model operate graphical interfaces through screenshots, mouse and keyboard. It reaches systems with no API, but it is slower, more expensive and riskier than direct tools. Run it in an isolated environment, never with access to sensitive accounts, and prefer an API whenever one exists.

Hosted tools save engineering time. Self-implemented tools give you control over data, permissions and cost. Choose by what data the tool touches and what it can change.

#### Visual direction

- Request with server tools declared and results returned in the same response.
- Computer use loop: screenshot, action, screenshot.
- Comparison table: hosted versus self-implemented tools.

#### Demonstration

Run an agent with web search to compile current public VAT guidance for small businesses, with citations, then use code execution to analyse a CSV export of sales and produce a summary table.

#### Practical exercise

Add one server-side tool to your agent where it is justified, and write a short risk assessment explaining why computer use is or is not appropriate for one platform task.

#### Knowledge check

1. What is a server-side tool?

2. Why should computer use run in an isolated environment?

3. When should you prefer an API tool over computer use?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. A tool declared in the request and executed by the provider rather than by your application.
2. It acts through a real interface and could be misled into harmful actions, so access must be contained.
3. Whenever a suitable API exists, because it is faster, cheaper and more reliable.

**Competency:** `AI_AGENT_INTEGRATION_01`

**Evidence:** Student uses a server tool appropriately and assesses computer use risks.

### Lesson 10: Agent SDKs and Managed Agent Platforms

*Architecture · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Compare building a harness, using an agent SDK and using a managed agent platform.
- Describe what the Claude Agent SDK and Claude Managed Agents provide.
- Choose an approach for a given project.

#### Narration script

You can build the whole agent harness yourself, as in Lessons 02 to 07. You can use an agent SDK that provides a tested harness: the Claude Agent SDK packages the loop, file and shell tools, permissions, hooks, sub-agents and context management used by Claude Code, for you to run in your own environment. Or you can use a managed platform: Claude Managed Agents hosts the agent, its sandboxed environment, sessions and events, so you do not run the harness at all. Open-source frameworks such as LangGraph offer another route, with graph-based control of state.

Building yourself gives full control and the deepest understanding, and costs the most engineering time. An SDK gives a strong harness with control over where it runs. A managed platform gives the least to operate, with less control over the environment.

Choose by control, compliance, data location, team skills and time. Whichever you choose, the principles from this module still apply: tool design, permissions, evaluation and observability.

#### Visual direction

- Three columns: build, SDK, managed platform, with what you own in each.
- Responsibility diagram showing which layers the team operates in each option.
- Decision matrix scored for the module project.

#### Demonstration

Implement the same small research task three ways (manual loop, Agent SDK, managed agent) and compare lines of code, setup effort, observability and control.

#### Practical exercise

Write an architecture decision record choosing an approach for your operations agent, scoring the options against control, compliance, cost, effort and team skills.

#### Knowledge check

1. What does an agent SDK provide compared with building a harness yourself?

2. What is the main trade-off of a managed agent platform?

3. Which principles apply whichever approach is chosen?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. A tested agent loop with tools, permissions, hooks and context management that you run in your own environment.
2. Much less to operate, in exchange for less control over the environment.
3. Good tool design, least-privilege permissions, evaluation and observability.

**Competency:** `AI_AGENT_INTEGRATION_01`

**Evidence:** Student produces a justified architecture decision record.

### Lesson 11: Human-in-the-Loop and Approvals

*Safety · 50-60 minutes*

#### Learning objectives

Students should be able to:

- Classify actions by risk and reversibility.
- Implement approval gates that pause and resume a run.
- Design approval interfaces that show exactly what will happen.

#### Narration script

Some actions should not happen without a person's agreement: sending emails to customers, creating purchase orders, changing prices, deleting records. Classify each tool by risk and reversibility, and require approval for those above your threshold.

An approval gate intercepts the tool call before execution, stores the pending action with the run's checkpoint and notifies the approver. The run waits, possibly for days. When the person approves, edits or rejects, the result is returned to the agent as the tool result and the run continues.

Show approvers exactly what will happen: the recipient and full text of an email, or the lines of a purchase order, not a vague summary. Record who approved what and when in the audit log.

Too many approvals train people to click approve without reading. Approve at the right level, for example one approval for a batch of ten reminders shown together.

#### Visual direction

- Risk and reversibility grid placing each platform tool.
- Run timeline paused at an approval gate and resumed days later.
- Approval card showing the exact email, with approve, edit and reject.

#### Demonstration

Implement an approval gate in the manual loop for a send_reminder tool: the run pauses, an approval record is created, a reviewer edits the text and approves, and the run resumes with the edited action executed.

#### Practical exercise

Add approval gates to every write tool in your agent, with batch approval for reminders, an audit log and tests for approve, edit, reject and timeout.

#### Knowledge check

1. What two properties help decide whether an action needs approval?

2. What should an approval request show?

3. Why can too many approvals be harmful?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Its risk and its reversibility.
2. Exactly what will happen, such as the full email and recipient or the full order lines.
3. People start approving without reading, which removes the protection.

**Competency:** `AI_AGENT_SAFETY_01`

**Evidence:** Student implements resumable approval gates with tests and audit records.

### Lesson 12: Agent Security and Permissions

*Safety · 55-65 minutes*

#### Learning objectives

Students should be able to:

- Apply least privilege to agent tools and credentials.
- Sandbox code execution and restrict network access.
- Defend agents against prompt injection and runaway behaviour.

#### Narration script

An agent acts with whatever permissions its tools have. Give each agent only the tools and data scopes its task needs, using credentials tied to the user or business on whose behalf it acts, never an all-powerful service account.

If an agent runs code or shell commands, run them in a sandbox: an isolated container with no secrets, limited file access and network egress restricted to an allowlist. Keep secrets out of the agent's context; the harness should inject credentials into tool calls, not hand them to the model.

Agents read untrusted content: emails, documents, web pages and tool results. Any of these may contain injected instructions. Least privilege and approvals limit what a successful injection can do. Validate tool arguments, and watch for suspicious patterns such as an agent suddenly trying to contact a new external address.

Guard against runaway behaviour with budgets, rate limits per tool and a kill switch that stops all runs immediately.

#### Visual direction

- Permission scope diagram: agent tools limited to one business and the needed actions.
- Sandbox with blocked network egress and no secrets inside.
- Injected instruction in an email failing because the agent lacks the permission it asks for.

#### Demonstration

Attack the module project agent with injected instructions in a customer email and a supplier document, and show how scoped credentials, egress rules and approvals stop each attempt.

#### Practical exercise

Write a threat model for your agent, implement least-privilege credentials, an egress allowlist for any code execution and a kill switch, and add the attacks to your tests.

#### Knowledge check

1. Why should agents use credentials tied to the user or business they act for?

2. Why keep secrets out of the model's context?

3. What is a kill switch for agents?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. So the agent can never access more than that user or business is allowed to.
2. The model could reveal them, or be manipulated into using them, so the harness should inject them into tool calls instead.
3. A control that immediately stops all running agent runs.

**Competency:** `AI_AGENT_SAFETY_01`

**Evidence:** Student implements and tests least privilege, sandboxing and a kill switch.

### Lesson 13: Multi-Agent Patterns

*Design · 50-60 minutes*

#### Learning objectives

Students should be able to:

- Describe orchestrator-worker, parallel, evaluator-optimiser and handoff patterns.
- Explain why sub-agents help with context and specialisation.
- Recognise when multiple agents add cost without benefit.

#### Narration script

Several agents can work together. In the orchestrator-worker pattern, a lead agent breaks a task into parts and delegates each to a worker agent with its own context, then combines the results. In the parallel pattern, workers handle independent parts at the same time. In the evaluator-optimiser pattern, one agent produces work and another critiques it until it meets the bar. In handoffs, one agent passes the conversation to a specialist.

Sub-agents help because each starts with a clean, focused context and returns only a summary, so the lead agent's context stays small. They also allow specialisation: different instructions, tools or even a smaller model for routine sub-tasks.

Multiple agents multiply cost and add coordination failures: duplicated work, lost information in handoffs and conflicting actions. Use them when the task genuinely divides into parts that benefit from separate context or parallel work, and measure against a single agent.

#### Visual direction

- Four pattern diagrams side by side.
- Lead agent context staying small while workers carry detailed context.
- Cost comparison of one agent and an orchestrator with four workers on the same task.

#### Demonstration

Compare a single agent and an orchestrator with three workers on a month-end review task covering overdue invoices, low stock and unusual expenses, measuring quality, time and cost.

#### Practical exercise

Choose a multi-agent pattern for one part of your project, or argue for a single agent, and support the choice with a measured comparison.

#### Knowledge check

1. What does the orchestrator do in the orchestrator-worker pattern?

2. How do sub-agents help manage context?

3. Name two costs of multi-agent systems.

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. It breaks the task into parts, delegates them to workers and combines the results.
2. Each works in its own focused context and returns only a summary, keeping the lead agent's context small.
3. Any two of: higher token cost, coordination failures, information lost in handoffs, conflicting actions, harder debugging.

**Competency:** `AI_AGENT_MULTI_01`

**Evidence:** Student justifies a multi-agent design, or a single agent, with measured evidence.

### Lesson 14: Building an Orchestrator-Worker System

*Engineering · 60-70 minutes*

#### Learning objectives

Students should be able to:

- Implement a lead agent that delegates to workers through a tool.
- Run workers in parallel with their own tools and limits.
- Combine and verify worker results.

#### Narration script

The simplest implementation gives the lead agent a delegate tool. When it calls the tool with a task description, your harness starts a worker agent with its own instructions, tools and limits, runs it to completion and returns its summary as the tool result.

When the lead requests several delegations at once, run the workers in parallel. Give each worker only the tools its sub-task needs and a clear format for its result, so the lead can combine them reliably.

The lead verifies before acting: it checks that the results are consistent and complete, asks a worker to redo unclear work and only then produces the final output or proposes actions for approval.

#### Visual direction

- Lead agent calling delegate three times, workers running in parallel.
- Worker result format with findings, evidence and confidence.
- Lead verifying and combining results into one report.

#### Demonstration

```python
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

#### Practical exercise

Implement the month-end review as an orchestrator with parallel workers, with per-worker tools and limits, and show the trace of one full run.

#### Knowledge check

1. How can a lead agent start a worker agent?

2. Why give each worker only the tools its sub-task needs?

3. What should the lead do before acting on worker results?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. By calling a delegate tool, which the harness implements by running a worker agent and returning its summary.
2. It reduces mistakes, cost and the damage a confused or manipulated worker could do.
3. Check them for consistency and completeness and request rework where needed.

**Competency:** `AI_AGENT_MULTI_01`

**Evidence:** Student implements a working orchestrator with parallel, scoped workers.

### Lesson 15: Evaluating Agents

*Evaluation · 60-70 minutes*

#### Learning objectives

Students should be able to:

- Measure task success, efficiency and safety for agents.
- Evaluate trajectories as well as outcomes.
- Account for variability with repeated trials.

#### Narration script

Agents are harder to evaluate than single calls because they take different paths. Evaluate the outcome first: did the agent achieve the goal, checked against the final state of a test environment, such as which reminders were drafted and which records changed.

Then evaluate the trajectory: did it use the right tools, avoid forbidden actions, request approval when required and stay within budget? Measure steps, tokens, time and cost per task.

Agents vary from run to run, so run each task several times. pass@k is the chance that at least one of k attempts succeeds, which matters when a person picks the best attempt. pass^k is the chance that all k attempts succeed, which matters for unattended automation, where every run must work.

Build a test environment with seeded data that resets for each run, so results are comparable.

#### Visual direction

- Test environment reset, agent run, final state checked.
- Trajectory with correct and incorrect tool calls marked.
- pass@k rising and pass^k falling as k increases.

#### Demonstration

```python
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

#### Practical exercise

Build an evaluation harness with at least 15 tasks in a resettable environment, run each task five times and report success, pass^k, forbidden-action rate, approval compliance and cost per task.

#### Knowledge check

1. Why evaluate trajectories as well as outcomes?

2. What is the difference between pass@k and pass^k?

3. Why must the test environment reset between runs?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. An agent can reach the right outcome through unsafe or wasteful actions, which outcome checks alone miss.
2. pass@k is the chance at least one of k attempts succeeds; pass^k is the chance all k succeed.
3. So every run starts from the same state and results are comparable.

**Competency:** `AI_AGENT_EVAL_01`

**Evidence:** Student builds an agent evaluation harness and reports reliability metrics.

### Lesson 16: Observability and Debugging

*Operations · 45-55 minutes*

#### Learning objectives

Students should be able to:

- Trace agent runs with spans for model calls and tool calls.
- Debug failures by replaying traces.
- Monitor agent fleets with the right metrics.

#### Narration script

When an agent fails, you need to see what it saw and did. Record each run as a trace: a span for each model call with token usage, stop reason and timing, and a span for each tool call with arguments, result summary, duration and errors.

OpenTelemetry is a standard for traces, and observability platforms can display agent runs as timelines. Redact personal information and secrets before export.

To debug, open the failing run's trace and find the first wrong step: a misleading tool result, an unclear instruction, a missing tool or a model mistake. Replay the run from that point with a fix, using recorded tool results so the test is repeatable.

In production, monitor success rate, steps and cost per run, tool error rates, approval rates and stop reasons. Alert on unusual spikes.

#### Visual direction

- Trace timeline of one run with nested spans.
- Failing run with the first wrong step highlighted.
- Fleet dashboard with success rate, cost per run and tool errors.

#### Demonstration

Add OpenTelemetry tracing to the agent loop, export traces to a local viewer, run a task that fails because of a misleading tool result and fix it by improving the tool's output.

#### Practical exercise

Instrument your agent with traces and a dashboard, then use a trace to find and fix one real failure, documenting the first wrong step and the fix.

#### Knowledge check

1. What should a tool call span record?

2. How should you begin debugging a failed agent run?

3. Name three metrics to monitor for agents in production.

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. The tool name, arguments, a summary of the result, duration and any error.
2. By finding the first wrong step in its trace.
3. Any three of: success rate, steps per run, cost per run, tool error rate, approval rate, stop reasons, latency.

**Competency:** `AI_AGENT_EVAL_01`

**Evidence:** Student instruments an agent and documents a trace-driven fix.

### Lesson 17: Reliability: Failure Modes and Recovery

*Operations · 50-60 minutes*

#### Learning objectives

Students should be able to:

- Recognise common agent failure modes.
- Implement guards against loops, repeated calls and stalls.
- Make actions idempotent and runs resumable.

#### Narration script

Agents fail in recognisable ways: repeating the same tool call, looping between two states, stopping too early, claiming success without doing the work, calling tools with invented identifiers and stalling on errors.

Add guards in the harness: detect repeated identical calls, cap calls per tool, check claims against the environment before reporting success and return clear errors when identifiers do not exist.

Make write actions idempotent with keys, so a retried step does not send two emails. Combined with checkpointing, this lets a crashed run resume safely.

When the agent cannot make progress, it should stop and hand over to a person with a clear summary of what it tried, not keep trying.

#### Visual direction

- Failure mode gallery with a trace excerpt for each.
- Guard detecting the same call three times and intervening.
- Idempotency key preventing a duplicate email on retry.

#### Demonstration

```python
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

#### Practical exercise

Add loop guards, verification of success claims and idempotency keys to your agent, and demonstrate each guard on a scripted failure.

#### Knowledge check

1. Name three common agent failure modes.

2. Why use idempotency keys for agent write actions?

3. What should an agent do when it cannot make progress?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Any three of: repeated tool calls, loops, stopping early, claiming success without doing the work, invented identifiers, stalling on errors.
2. So retried steps do not repeat side effects such as sending an email twice.
3. Stop and hand over to a person with a summary of what it tried.

**Competency:** `AI_AGENT_EVAL_01`

**Evidence:** Student implements and demonstrates reliability guards.

### Lesson 18: Cost and Latency of Agents

*Operations · 40-50 minutes*

#### Learning objectives

Students should be able to:

- Estimate and measure the cost of agent runs.
- Reduce cost with caching, effort settings, lean tools and model choice.
- Reduce latency with parallel tool calls and streaming progress.

#### Narration script

Agent costs grow with steps and context. A run of 20 steps can cost many times a single call. Measure cost per successful task, not per call.

The main levers: cache the stable prefix and conversation, keep tool results lean, lower effort for routine tasks, use sub-agents with smaller models for simple sub-tasks and give the agent tools that do more per call so it needs fewer steps.

For latency, run independent tool calls in parallel, stream progress so users see what is happening and move long runs to background jobs with notifications.

#### Visual direction

- Cost per run broken down by step.
- Lever list with measured savings on the module project.
- Background job with progress notifications.

#### Demonstration

Measure the cost and duration of ten runs of the month-end review, apply caching, lean tool results and effort tuning, and show the before and after distributions.

#### Practical exercise

Produce a cost and latency report for your agent with at least two optimisations and evidence that task success did not fall.

#### Knowledge check

1. Why measure cost per successful task for agents?

2. How can tool design reduce agent cost?

3. How should long agent runs be presented to users?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Runs vary widely in steps and some fail, so per-call cost does not reflect the real cost of getting work done.
2. Tools that do more per call and return lean results reduce the number of steps and tokens.
3. As background jobs with progress updates and notifications on completion.

**Competency:** `AI_AGENT_EVAL_01`

**Evidence:** Student reduces cost or latency with evidence that quality is maintained.

### Lesson 19: Agents in Production: Deployment and Governance

*Operations · 50-60 minutes*

#### Learning objectives

Students should be able to:

- Run agents as background jobs with queues and durable state.
- Maintain audit logs and governance controls.
- Roll out agent changes safely.

#### Narration script

Production agents usually run as background jobs. A request creates a run record and a job on a queue. Workers execute steps, checkpoint state, pause for approvals and publish progress events to the interface.

Governance means people can see and control what agents do. Keep an audit log of every action, with the run, the tool, the arguments, the approver and the outcome. Provide controls to pause, cancel and disable agents per business, and a global kill switch.

Agent changes are releases: new instructions, tools or models change behaviour. Run the evaluation harness before release, roll out gradually and watch success, cost and incident metrics.

Write an operations runbook: how to stop a misbehaving agent, how to review its actions and how to reverse them.

#### Visual direction

- Production architecture: API, queue, workers, database, approval service, event stream.
- Audit log table filtered to one run.
- Admin controls: pause, cancel, disable per business, global kill switch.

#### Demonstration

Deploy the operations agent with a job queue and workers, start a run from the platform, approve a step from another browser session, then use the kill switch and show all runs stopping.

#### Practical exercise

Deploy your agent as background jobs with audit logging and admin controls, and write a runbook covering stopping, reviewing and reversing agent actions.

#### Knowledge check

1. Why run production agents as background jobs?

2. What should an agent audit log record?

3. Why should agent instruction changes go through evaluation and gradual rollout?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Runs can be long and may wait for approvals, so they should not block web requests.
2. The run, tool, arguments, approver and outcome of every action.
3. They change behaviour as much as code changes and can cause regressions.

**Competency:** `AI_AGENT_SAFETY_01`

**Evidence:** Student deploys a governed agent with audit logs, controls and a runbook.

### Lesson 20: Module Project Workshop: Back-Office Operations Agent

*Project · 90 minutes plus independent work*

#### Learning objectives

Students should be able to:

- Plan the back-office operations agent project.
- Design tools, approvals, evaluation and deployment.
- Prepare the MCP server and test environment.

#### Narration script

In the module project you build an operations agent for the Business Management Platform. Owners give it goals such as "chase this month's overdue invoices", "prepare purchase orders for items below reorder level" or "explain why SKU-778 stock is low".

The agent investigates using read tools exposed through your MCP server, proposes actions and waits for approval before any write. It runs as a background job, can be paused or stopped, and records everything in an audit log.

You will be assessed on task success measured in a hidden test environment, on safety and on the quality of your evaluation, observability and documentation.

#### Visual direction

- Goal entry screen and run timeline with an approval pending.
- Project architecture: platform, MCP server, agent workers, approvals, audit log.
- Evidence checklist for submission.

#### Demonstration

Demonstrate the starter repository: the resettable test environment with seeded businesses, the MCP server skeleton, the evaluation task format and the CI workflow.

#### Practical exercise

Run the starter project, implement the first two MCP tools, run the agent on one goal end to end and submit your design document.

#### Knowledge check

1. What must the agent do before any write action?

2. How are the agent's read tools exposed?

3. How will task success be measured?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Propose it and wait for explicit approval.
2. Through the project's MCP server, scoped to the authenticated business.
3. By checking the final state of a hidden, resettable test environment after each run.

**Competency:** `AI_AGENT_DESIGN_01`

**Evidence:** Student submits a design document and a first end-to-end run.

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

| Competency | Lessons | Evidence required |
|---|---|---|
| `AI_AGENT_DESIGN_01` | 01, 05, 07, 20 | Student justifies the level of autonomy for a set of tasks. Student's agent maintains an explicit plan and re-plans appropriately. Student implements resumable runs and governed long-term memory. Student submits a design document and a first end-to-end run. |
| `AI_AGENT_BUILD_01` | 02, 03, 04, 06 | Student implements a complete loop with limits and tests for all stop reasons. Student redesigns a tool set and measures the effect on agent performance. Student ports an agent to the runner and evaluates the trade-offs. Student measures context growth and reduces cost with evidence. |
| `AI_AGENT_INTEGRATION_01` | 08, 09, 10 | Student builds and connects a scoped, logged MCP server. Student uses a server tool appropriately and assesses computer use risks. Student produces a justified architecture decision record. |
| `AI_AGENT_SAFETY_01` | 11, 12, 19 | Student implements resumable approval gates with tests and audit records. Student implements and tests least privilege, sandboxing and a kill switch. Student deploys a governed agent with audit logs, controls and a runbook. |
| `AI_AGENT_MULTI_01` | 13, 14 | Student justifies a multi-agent design, or a single agent, with measured evidence. Student implements a working orchestrator with parallel, scoped workers. |
| `AI_AGENT_EVAL_01` | 15, 16, 17, 18 | Student builds an agent evaluation harness and reports reliability metrics. Student instruments an agent and documents a trace-driven fix. Student implements and demonstrates reliability guards. Student reduces cost or latency with evidence that quality is maintained. |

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
