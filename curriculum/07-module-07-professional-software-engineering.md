# Module 07: Professional Software Engineering

*Software Engineering Academy · Programme A: Software Engineering*
*Intermediate · 4 weeks · 20 lessons · 8-10 hours/week*

**Prerequisites:** Modules 01-06

**Primary stack:** TypeScript, Node.js, React, Next.js, PostgreSQL, Drizzle ORM, Vitest, Playwright and GitHub.

## 1. Module purpose

This module moves students from writing software that works to engineering software that can be maintained, tested, reviewed, secured and improved by a team.

Students will learn how professional engineering teams approach requirements, architecture, code quality, testing, debugging, collaboration, security, performance and documentation.

The central principle is:

A professional software engineer is responsible not only for making software work, but also for making it reliable, understandable, maintainable and safe.

## 2. Learning outcomes

By the end of this module, students should be able to:

- Explain the software development lifecycle and common delivery approaches.
- Convert business needs into functional and non-functional requirements.
- Write user stories and measurable acceptance criteria.
- Evaluate application architecture and identify structural weaknesses.
- Apply separation of concerns and appropriate design patterns.
- Identify code smells and refactor code without changing its behaviour.
- Write unit, integration and end-to-end tests.
- Apply test-driven development.
- Diagnose bugs systematically and prevent regressions.
- Collaborate using branches, pull requests and code reviews.
- Identify common application security weaknesses.
- Measure and investigate performance problems.
- Produce useful technical documentation.
- Use AI coding tools responsibly while retaining independent understanding and accountability.

## 3. Curriculum: 20 lessons

| # | Lesson | Main subject |
|---|---|---|
| 01 | The Software Development Lifecycle | Planning, development, testing, release and maintenance |
| 02 | Agile and Professional Team Workflows | Iterations, backlogs, Scrum and Kanban |
| 03 | Requirements Engineering | Functional and non-functional requirements |
| 04 | User Stories and Acceptance Criteria | Translating business needs into testable outcomes |
| 05 | Software Architecture Fundamentals | Layers, modules and separation of concerns |
| 06 | Architecture Diagrams and Decisions | C4 diagrams and architecture decision records |
| 07 | Design Patterns in Practice | Strategy, adapter, repository and factory patterns |
| 08 | Clean Code and Maintainability | Naming, cohesion, coupling and readable code |
| 09 | Refactoring Existing Applications | Improving structure while preserving behaviour |
| 10 | Software Testing Fundamentals | Testing strategy and the testing pyramid |
| 11 | Unit Testing | Testing individual functions and components |
| 12 | Integration Testing | Testing interactions between application components |
| 13 | End-to-End Testing | Testing complete user workflows with Playwright |
| 14 | Test-Driven Development | Red, Green, Refactor |
| 15 | Debugging and Root-Cause Analysis | Reproduction, investigation and regression prevention |
| 16 | Git Collaboration and Code Reviews | Branches, pull requests and merge conflicts |
| 17 | Application Security Fundamentals | Common vulnerabilities and secure engineering |
| 18 | Performance and Reliability | Profiling, caching and database performance |
| 19 | Technical Documentation | READMEs, API documentation, runbooks and decisions |
| 20 | Project: Professional Codebase Rescue | Diagnose, repair, refactor and document a flawed application |

## 4. Lesson specifications and narration

The following scripts are original course material. They are written for narrated visual lessons, with practical demonstrations and exercises.

### Lesson 01: The Software Development Lifecycle

Learning objective: Understand how professional software moves from an idea to a maintained product.

#### Narration script

Software development is not simply the process of writing code. Professional software engineering involves a sequence of activities that help teams deliver useful and reliable systems.

This is commonly described as the Software Development Lifecycle, or SDLC.

A typical lifecycle includes planning, requirements gathering, design, implementation, testing, deployment and maintenance.

Imagine a company wants to build a business management platform.

Before writing code, the team needs to understand what the company wants to achieve. It needs to identify the users, business processes, constraints and expected outcomes.

The team then designs the system, implements the functionality, tests it, deploys it and monitors its behaviour.

The lifecycle is not necessarily linear. Software teams frequently revisit earlier decisions as they learn more.

For example, testing may reveal that a requirement was misunderstood. A production incident may reveal an architectural weakness. A customer may request a feature that changes the original design.

Professional engineering is therefore an ongoing process of building, evaluating and improving software.

#### Code demonstration

Trace a customer registration feature through requirements, implementation, testing, release and maintenance.

#### Visual storyboard

**Software development lifecycle**

| # | Stage | Purpose |
|---|---|---|
| 01 | Planning | Define the problem |
| 02 | Requirements | Specify what is needed |
| 03 | Design | Plan the solution |
| 04 | Implementation | Write the software |
| 05 | Testing | Verify behaviour |
| 06 | Deployment | Release the product |
| 07 | Maintenance | Monitor and improve |

In practice, teams iterate between these activities.

#### Practical exercise

Choose a familiar application and describe how it might have moved through the lifecycle.

#### Knowledge check

1. Why should requirements be understood before implementation?

2. Why is maintenance part of software development?

3. Does every development team follow exactly the same lifecycle?

**Competency:** `SDLC_FUNDAMENTALS_01`

### Lesson 02: Agile and Professional Team Workflows

Learning objective: Understand how teams organise and deliver software work.

#### Narration script

Software projects often contain uncertainty. Requirements change, technical problems emerge and new information becomes available.

Agile approaches help teams respond to change through smaller delivery cycles, continuous feedback and collaboration.

Agile is not one specific tool or a requirement to work in a particular way. It is a set of principles and practices.

Two commonly used approaches are Scrum and Kanban.

Scrum organises work into time-limited iterations called sprints. Teams plan work, review progress and evaluate results at the end of each sprint.

Kanban focuses on visualising work, limiting work in progress and improving the flow of tasks.

A team might use a board with columns such as Backlog, Ready, In Progress, Review and Done.

The objective is not to move cards around. The objective is to make work visible, identify bottlenecks and deliver useful software consistently.

#### Code demonstration

Create a sample development board for a customer management feature.

#### Practical exercise

Break a small application feature into tasks and organise them using a Kanban board.

#### Knowledge check

1. Explain the difference between a sprint-based workflow and a continuous-flow workflow.

**Competency:** `AGILE_WORKFLOWS_01`

### Lesson 03: Requirements Engineering

Learning objective: Distinguish functional requirements from non-functional requirements.

#### Narration script

A software requirement describes something a system must do or a condition it must satisfy.

Functional requirements describe behaviour.

For example, a business management platform must allow an authorised employee to create a customer record.

Non-functional requirements describe qualities or constraints.

For example, customer records must only be accessible to authorised members of the business. The system must also respond within an agreed performance target under specified conditions.

Requirements need to be clear, testable and sufficiently detailed.

Consider the statement: the application must be fast.

This is not a useful requirement because it does not define what fast means.

A better requirement might state that a particular dashboard should load within two seconds under a defined test environment and expected load.

Requirements engineering reduces misunderstandings between developers, customers and other stakeholders.

#### Code demonstration

Turn vague business requests into specific functional and non-functional requirements.

#### Practical exercise

Write ten requirements for a customer management application, including at least three non-functional requirements.

#### Knowledge check

1. Why is a measurable requirement more useful than a vague requirement?

**Competency:** `REQUIREMENTS_ENGINEERING_01`

### Lesson 04: User Stories and Acceptance Criteria

Learning objective: Convert requirements into work that can be implemented and verified.

#### Narration script

A user story describes a feature from the perspective of the person who needs it.

A common format is:

- As a user, I want to perform an action so that I can achieve a particular outcome.

For example:

- As a business owner, I want to view my customers so that I can manage my relationships with them.
- However, a user story alone is not enough.

We also need acceptance criteria. These define the conditions that must be satisfied before the feature can be considered complete.

For the customer list, acceptance criteria might include:

- An authorised user can view customers belonging to their business.
- The list displays the customer's name, email address and creation date.
- An empty state appears when no customers exist.
- Unauthorised users cannot access the records.

These criteria make expectations clear and provide a foundation for testing.

#### Code demonstration

Write user stories and acceptance criteria for customer creation, editing and deletion.

#### Practical exercise

Produce five user stories with at least three acceptance criteria each.

#### Knowledge check

1. What is the difference between a user story and acceptance criteria?

**Competency:** `USER_STORIES_ACCEPTANCE_CRITERIA_01`

### Lesson 05: Software Architecture Fundamentals

Learning objective: Understand how application architecture organises software.

#### Narration script

As applications grow, placing all functionality into a single file or component becomes difficult to maintain.

Software architecture provides a structure for organising responsibilities and managing complexity.

One common approach is layered architecture.

A typical backend application may contain a presentation layer, application or service layer, and data access layer.

The presentation layer handles incoming requests.

The application layer coordinates business operations.

The data access layer interacts with the database.

For example, when an employee creates a customer, the request reaches a controller. The controller validates the incoming request and calls a service. The service applies business rules and uses a repository or data access component to store the customer.

Separating these responsibilities makes the application easier to understand, test and change.

It is important to recognise that architecture is a set of decisions, not a collection of folders. A project can have separate folders and still have tightly coupled, poorly organised code.

#### Code demonstration

Compare a backend with all logic inside one controller against a layered implementation.

#### Practical exercise

Draw a simple architecture for a business management application.

#### Knowledge check

1. Why should database operations and HTTP request handling have separate responsibilities?

**Competency:** `SOFTWARE_ARCHITECTURE_01`

### Lesson 06: Architecture Diagrams and Decisions

Learning objective: Communicate software architecture clearly.

#### Narration script

Software architecture should be understandable to people who did not originally build the system.

Architecture diagrams help communicate how an application is organised.

The C4 model provides different levels of architectural detail.

A context diagram shows the system and its relationships with users and external systems.

A container diagram shows major deployable or executable parts, such as a frontend, backend and database.

A component diagram explores the internal components of a container.

A code-level view can show implementation details when necessary.

Architecture decisions should also be documented.

An Architecture Decision Record, or ADR, explains an important decision, the context behind it, alternatives considered and the consequences.

For example, a team may decide to use PostgreSQL rather than a document database because its business data has strong relational requirements.

Recording the reasoning helps future developers understand why the decision was made.

#### Code demonstration

Create a simple C4-style architecture diagram and a short ADR.

#### Practical exercise

Document the architecture of the business management application developed in earlier modules.

#### Knowledge check

1. What information should an ADR preserve?

**Competency:** `ARCHITECTURE_DOCUMENTATION_01`

### Lesson 07: Design Patterns in Practice

Learning objective: Recognise common design patterns and apply them where appropriate.

#### Narration script

A design pattern is a reusable approach to a recurring software design problem.

Patterns are not code snippets that should be inserted into every application. They are ways of organising responsibilities.

Consider a payment system that supports multiple payment providers.

One implementation might contain a large collection of conditional statements for each provider.

As more providers are added, the code becomes harder to maintain.

The Strategy pattern can help by allowing different payment implementations to follow a common interface.

The Adapter pattern can help an application communicate with external services that expose different interfaces.

The Repository pattern can separate application logic from data access details.

The Factory pattern can centralise the creation of objects when their construction is complex or varies by configuration.

The important skill is recognising the problem a pattern solves and understanding whether its additional complexity is justified.

#### Code demonstration

Implement two payment strategies using a common TypeScript interface.

```ts
interface PaymentProvider {
  charge(amount: number): Promise<string>;
}

class YocoProvider implements PaymentProvider {
  async charge(amount: number): Promise<string> {
    return `Yoco charged ${amount}`;
  }
}

class BobPayProvider implements PaymentProvider {
  async charge(amount: number): Promise<string> {
    return `BobPay charged ${amount}`;
  }
}

async function processPayment(
  provider: PaymentProvider,
  amount: number
) {
  return provider.charge(amount);
}
```

#### Practical exercise

Identify three places in a sample application where a design pattern might improve maintainability. Explain why.

#### Knowledge check

1. What problem does the Strategy pattern solve?

**Competency:** `DESIGN_PATTERNS_01`

### Lesson 08: Clean Code and Maintainability

Learning objective: Write code that other developers can understand and safely change.

#### Narration script

Code is read and maintained far more often than it is originally written.

Clean code focuses on readability, clear responsibilities and predictable behaviour.

Meaningful names help communicate intent.

Small, focused functions are generally easier to test than large functions responsible for unrelated tasks.

High cohesion means that related responsibilities are kept together.

Low coupling means that components are not unnecessarily dependent on one another.

Consider a function that creates a customer, sends an email, calculates an invoice and updates inventory.

These are separate responsibilities. Combining them makes the function harder to test and change.

A better design separates these operations into focused units and coordinates them through an appropriate application service.

Clean code does not mean creating the maximum number of files or classes. It means making the structure understandable without unnecessary complexity.

#### Code demonstration

Refactor an oversized function into smaller, well-named functions.

#### Practical exercise

Review a supplied code sample and identify ten maintainability problems.

#### Knowledge check

1. Explain cohesion and coupling in your own words.

**Competency:** `CLEAN_CODE_01`

### Lesson 09: Refactoring Existing Applications

Learning objective: Improve code structure without changing externally observable behaviour.

#### Narration script

Refactoring is the process of improving the internal structure of software while preserving its observable behaviour.

A feature may work correctly but still contain duplicated logic, confusing names or tightly coupled components.

Refactoring addresses these problems without intentionally changing what the user experiences.

A safe refactoring process begins by understanding the existing behaviour.

Tests should be created or reviewed before changes are made.

The developer then makes small structural improvements and runs the tests again.

If behaviour changes unexpectedly, the developer can investigate the difference.

For example, two functions may contain almost identical validation logic. That logic could be extracted into a shared function.

However, not every duplication should be removed. Sometimes similar-looking code represents genuinely different business rules.

Good refactoring requires judgement, not simply reducing the number of lines.

#### Code demonstration

Extract duplicated validation logic into a shared TypeScript function and verify that existing tests still pass.

#### Practical exercise

Refactor a deliberately repetitive customer service without changing its test results.

#### Knowledge check

1. Why should tests be run before and after refactoring?

**Competency:** `SOFTWARE_REFACTORING_01`

### Lesson 10: Software Testing Fundamentals

Learning objective: Understand different levels of testing and how they complement one another.

#### Narration script

Software testing provides evidence that an application behaves as expected.

Different tests operate at different levels.

Unit tests verify individual units, such as functions or components.

Integration tests verify that multiple parts work together, such as a service communicating with a database.

End-to-end tests simulate complete user workflows through the application.

A common testing pyramid places many fast unit tests at the bottom, fewer integration tests in the middle and a smaller number of end-to-end tests at the top.

This is a useful guideline, not a universal law.

The right testing strategy depends on the risks and architecture of the application.

A payment workflow, for example, may require unit tests for calculation logic, integration tests for provider communication and end-to-end tests for the complete checkout experience.

Tests should provide useful evidence, not simply increase a coverage percentage.

#### Code demonstration

Map a customer registration feature to unit, integration and end-to-end tests.

#### Practical exercise

Design a testing strategy for a transaction creation workflow.

#### Knowledge check

1. Why should a team use more than one type of test?

**Competency:** `SOFTWARE_TESTING_FUNDAMENTALS_01`

### Lesson 11: Unit Testing

Learning objective: Test individual units of application logic.

#### Narration script

Unit tests focus on small pieces of software in isolation.

A good unit test describes a specific expected behaviour.

For example, a function that calculates the total price of an order should correctly handle ordinary values, empty orders and invalid inputs according to its defined contract.

Tests should be repeatable and should not depend on unpredictable external systems.

Vitest can be used to test TypeScript and JavaScript applications.

A test typically follows three stages: arrange, act and assert.

Arrange prepares the test data.

Act executes the function.

Assert verifies the result.

The goal is to make failures understandable. A good test should communicate what behaviour was expected and what went wrong.

#### Code demonstration

```ts
export function calculateTotal(
  prices: number[]
): number {
  return prices.reduce((total, price) => total + price, 0);
}

import { describe, it, expect } from "vitest";
import { calculateTotal } from "./calculateTotal";

describe("calculateTotal", () => {
  it("adds all prices", () => {
    expect(calculateTotal([100, 50, 25])).toBe(175);
  });

  it("returns zero for an empty order", () => {
    expect(calculateTotal([])).toBe(0);
  });
});
```

#### Practical exercise

Write unit tests for customer validation, order totals and inventory calculations.

#### Knowledge check

1. What is the purpose of the Arrange, Act and Assert structure?

**Competency:** `UNIT_TESTING_01`

### Lesson 12: Integration Testing

Learning objective: Verify that multiple application components work together.

#### Narration script

A function can pass every unit test while the complete application still fails.

This happens because components interact.

An integration test examines those interactions.

For example, creating a customer might involve an HTTP endpoint, request validation, a service, database access and a database constraint.

A useful integration test checks whether these components work together correctly.

Database integration tests should use controlled test data and an isolated test environment.

Tests must not accidentally modify production databases or another student's data.

A reliable approach is to create a dedicated test database or isolated database schema, prepare test records, run the tests and clean up afterwards.

Integration tests are especially valuable for detecting incorrect assumptions between application layers.

#### Code demonstration

Test a customer creation endpoint against a test database.

#### Practical exercise

Write an integration test that creates a customer, retrieves it and verifies the stored data.

#### Knowledge check

1. Why might an application pass unit tests but fail an integration test?

**Competency:** `INTEGRATION_TESTING_01`

### Lesson 13: End-to-End Testing

Learning objective: Test complete application workflows from the user's perspective.

#### Narration script

End-to-end testing examines whether a complete user journey works.

Instead of testing one function or service, an end-to-end test interacts with the application as a user would.

For example, an employee opens the application, signs in, navigates to customers, creates a new customer and confirms that the customer appears in the list.

Playwright is a tool that can automate browser interactions.

It can click buttons, fill forms, navigate between pages and verify visible results.

End-to-end tests help identify problems that unit and integration tests might miss.

However, they can be slower and more sensitive to environmental issues.

They should focus on important user journeys rather than attempting to reproduce every possible combination of application behaviour.

#### Code demonstration

```ts
import { test, expect } from "@playwright/test";

test("user can create a customer", async ({ page }) => {
  await page.goto("/customers");

  await page.getByLabel("Customer name").fill("Test Customer");
  await page.getByLabel("Email").fill("test@example.com");

  await page.getByRole("button", { name: "Save" }).click();

  await expect(
    page.getByText("Test Customer")
  ).toBeVisible();
});
```

#### Practical exercise

Write an end-to-end test for a customer creation workflow.

#### Knowledge check

1. What makes an end-to-end test different from an integration test?

**Competency:** `END_TO_END_TESTING_01`

### Lesson 14: Test-Driven Development

Learning objective: Apply the Red-Green-Refactor cycle.

#### Narration script

Test-driven development, commonly called TDD, is a development approach in which tests are written before the implementation.

It follows three steps.

Red: write a test that describes the desired behaviour. Run it and confirm that it fails for the expected reason.

Green: write the smallest implementation necessary to make the test pass.

Refactor: improve the implementation while keeping the tests passing.

This cycle is repeated for each small behaviour.

TDD encourages developers to think carefully about expected behaviour before writing implementation code.

It can also expose unclear requirements because developers must define what success looks like.

TDD is not suitable for every situation in exactly the same way. It is particularly useful for well-defined business rules, calculations and application logic.

#### Code demonstration

Build a discount calculation function using Red-Green-Refactor.

#### Practical exercise

Implement an inventory availability function using TDD.

#### Knowledge check

1. Why should the initial test fail before the implementation is written?

**Competency:** `TEST_DRIVEN_DEVELOPMENT_01`

### Lesson 15: Debugging and Root-Cause Analysis

Learning objective: Investigate problems systematically rather than guessing.

#### Narration script

Debugging is the process of identifying and resolving the cause of unexpected software behaviour.

A common mistake is changing code immediately after observing an error.

Professional debugging begins with reproduction.

First, establish the conditions under which the problem occurs.

Next, isolate the affected part of the system.

Then develop a hypothesis about the cause and collect evidence using logs, stack traces, debugger tools and controlled experiments.

Once the underlying cause is identified, implement a fix.

Finally, create a regression test that prevents the same problem from returning unnoticed.

Consider an application that displays incorrect inventory quantities.

The visible symptom may be in the frontend, but the underlying cause could be an incorrect database query, a duplicated transaction or a flawed inventory calculation.

Fixing the visible symptom without investigating the cause can leave the real defect untouched.

#### Code demonstration

Debug a transaction calculation using breakpoints and structured logging.

#### Practical exercise

Investigate three intentionally broken application behaviours. Submit the root cause, fix and regression test for each.

#### Knowledge check

1. Why is fixing the root cause better than simply hiding the error?

**Competency:** `DEBUGGING_ROOT_CAUSE_01`

### Lesson 16: Git Collaboration and Code Reviews

Learning objective: Collaborate safely using professional version-control workflows.

#### Narration script

Professional software is often developed by multiple people working on the same codebase.

Git allows developers to track changes and collaborate without relying on one person editing the entire application.

A common workflow begins with a branch created for a specific feature or fix.

The developer makes focused commits, pushes the branch and opens a pull request.

The pull request allows other developers to review the changes before they are merged.

Code reviews examine correctness, readability, maintainability, security and testing.

A review should focus on the quality of the code rather than the personality of the developer.

Developers must also understand merge conflicts. These occur when Git cannot automatically reconcile competing changes.

Resolving a conflict requires understanding both sets of changes and preserving the intended behaviour.

#### Code demonstration

Create a feature branch, commit a change, open a pull request and resolve a simple merge conflict.

#### Practical exercise

Review a supplied pull request and identify five issues with clear explanations.

#### Knowledge check

1. Why should code be reviewed before being merged into the main branch?

**Competency:** `GIT_COLLABORATION_CODE_REVIEW_01`

### Lesson 17: Application Security Fundamentals

Learning objective: Recognise common application security risks and apply basic defensive practices.

#### Narration script

Security is part of software engineering, not something that should be added only after an application is completed.

Applications handle information, accounts, transactions and business operations. Weak security can expose users and organisations to serious harm.

Developers should understand common risks such as injection, broken access control, cross-site scripting, insecure authentication, exposed secrets and vulnerable dependencies.

Input validation helps ensure that incoming data meets expected rules.

Authentication establishes who a user is.

Authorisation determines what that user is allowed to do.

These are different responsibilities.

For example, an employee may be authenticated successfully but should not automatically have permission to access another company's customer records.

Sensitive credentials must not be committed to Git repositories or exposed in frontend code.

Database queries should use parameterised operations rather than constructing SQL from untrusted strings.

Security also requires thinking about threats before implementation.

A simple threat model asks what needs protection, who might misuse the system, where the system is exposed and what controls reduce the risks.

This module introduces foundational security practices. It does not make a student a specialist security engineer.

#### Code demonstration

Compare unsafe query construction with parameterised database access. Demonstrate backend authorisation checks for business ownership.

#### Practical exercise

Conduct a basic threat assessment of a customer management application and identify at least eight risks with mitigations.

#### Knowledge check

1. What is the difference between authentication and authorisation?

2. Why must a frontend not be trusted to enforce access permissions?

3. Why should secrets never be committed to Git?

**Competency:** `APPLICATION_SECURITY_FUNDAMENTALS_01`

### Lesson 18: Performance and Reliability

Learning objective: Identify performance bottlenecks using evidence.

#### Narration script

Performance is an important part of application quality.

However, developers should not optimise based on assumptions.

They should measure the system first.

A slow dashboard could be caused by an inefficient database query, excessive network requests, unnecessary frontend rendering or a large amount of data being transferred.

Profiling helps identify where time and resources are being consumed.

Database query plans can reveal inefficient queries and missing indexes.

Frontend performance tools can help identify large assets, rendering problems and slow loading resources.

Caching can reduce repeated work, but it introduces additional considerations around stale data and invalidation.

Reliability also involves monitoring failures, handling errors predictably and designing recovery procedures.

The goal is not simply to make software fast. It is to make performance measurable, consistent and appropriate for the application's needs.

#### Code demonstration

Compare a poorly structured database query with an indexed and measured alternative. Use browser performance tools to inspect a frontend bottleneck.

#### Practical exercise

Profile a supplied application and produce a short report identifying three measured bottlenecks and proposed improvements.

#### Knowledge check

1. Why should performance optimisation begin with measurement?

**Competency:** `PERFORMANCE_RELIABILITY_01`

### Lesson 19: Technical Documentation

Learning objective: Produce documentation that helps other people understand, operate and maintain software.

#### Narration script

Software needs documentation because the original developer will not always be available to explain how everything works.

A README should explain what an application does, how to install it, how to configure it, how to run it and how to test it.

API documentation explains available endpoints, expected requests, responses and errors.

Architecture documentation explains major system components and their relationships.

An operational runbook explains what to do when a known issue occurs.

Architecture Decision Records preserve important technical decisions.

Comments should be used carefully. They are most useful when they explain why something is done, especially when the reasoning is not obvious from the code.

Documentation must also remain accurate. Outdated instructions can be worse than missing instructions.

#### Code demonstration

Create a professional README, API endpoint description and simple operational runbook.

#### Practical exercise

Document a supplied backend so that another developer can run and test it without assistance.

#### Knowledge check

1. What should a useful README contain?

**Competency:** `TECHNICAL_DOCUMENTATION_01`

### Lesson 20: Project: Professional Codebase Rescue

Learning objective: Apply professional engineering practices to an existing application.

#### Narration script

In this final lesson, you will work with an application that already exists.

Your task is not to build a new system from scratch.

Instead, you will investigate a codebase that contains deliberately introduced defects, architectural weaknesses, incomplete tests and documentation problems.

You will begin by understanding what the application is supposed to do.

You will then reproduce its problems, establish a testing baseline, identify root causes and plan improvements.

You will repair defects, refactor problematic areas, improve tests and document your decisions.

You will also review the application's security and performance.

This is a realistic engineering responsibility. Developers frequently inherit systems that were built by someone else.

The ability to understand, improve and maintain existing software is an essential professional skill.

#### Practical exercise

Complete the full Codebase Rescue project described below.

**Competency:** `MODULE_07_PROJECT`

## 5. Module project: Professional Codebase Rescue

*Major practical assessment*

#### Project objective

Take ownership of a deliberately flawed business management application and bring it to an acceptable professional engineering standard.

Students receive an original starter repository containing a small full-stack application. It should include a frontend, backend and database integration, building on concepts from Modules 04-06.

The application should appear functional at first glance, but contain deliberately introduced problems.

#### The supplied application

The fictional application, BizTrack, allows a business to:

- Register and sign in.
- View a dashboard.
- Create and manage customers.
- Create products.
- Record sales transactions.
- View transaction history.
- Deliberately introduced problems

The starter repository should contain problems across several categories:

| Category | Example problem |
|---|---|
| Requirements | Missing or ambiguous acceptance criteria |
| Architecture | Business logic inside HTTP controllers |
| Code quality | Duplicated validation and oversized functions |
| Reliability | Incorrect transaction total calculation |
| Database | Missing constraints or incorrect relationships |
| Testing | Important business logic without tests |
| Security | Inadequate business ownership checks |
| Error handling | Internal error details exposed to users |
| Performance | Inefficient database query |
| Documentation | Missing setup instructions and outdated API documentation |

These defects must be designed as safe, isolated educational examples. Students should diagnose them in a sandbox, not interact with real systems or production data.

#### Required deliverables

##### 1. Requirements document

- Functional requirements.
- Non-functional requirements.
- User stories.
- Acceptance criteria.

##### 2. Architecture documentation

- System context diagram.
- Container diagram.
- Explanation of application layers.
- At least two Architecture Decision Records.

##### 3. Defect investigation report

- Identified defects.
- Reproduction steps.
- Root causes.
- Severity and prioritisation.
- Proposed fixes.

##### 4. Improved source code

- Refactored architecture.
- Improved naming and separation of concerns.
- Corrected business logic.
- Improved error handling.
- Appropriate design patterns where justified.

##### 5. Testing suite

- Unit tests.
- Integration tests.
- End-to-end tests.
- Regression tests for repaired defects.

##### 6. Security assessment

- Authentication and authorisation review.
- Business data isolation review.
- Input validation review.
- Secrets and dependency review.
- Documented mitigations.

##### 7. Performance report

- At least one measured performance issue.
- Evidence of the bottleneck.
- Improvement and comparison.

##### 8. Professional documentation

- Updated README.
- API documentation.
- Testing instructions.
- Operational notes.

##### 9. Code review

- Submit at least one pull request.
- Respond to review comments.
- Explain the changes made.

#### Suggested project workflow

- **Understand the application:** Read the README, inspect the repository and identify the system's responsibilities.
- **Establish expected behaviour:** Write requirements and acceptance criteria before changing implementation.
- **Reproduce defects:** Confirm which problems exist and record evidence.
- **Create a testing baseline:** Run existing tests and add tests for critical existing behaviour.
- **Plan the improvements:** Prioritise defects based on impact and risk.
- **Repair and refactor:** Implement changes in small, reviewable commits.
- **Verify the application:** Run unit, integration and end-to-end tests.
- **Review and document:** Submit a pull request, explain decisions and update documentation.

## 6. Assessment rubric

Total: 100 marks.

| Assessment area | Marks |
|---|---|
| Requirements and acceptance criteria | 10 |
| Architecture analysis and documentation | 10 |
| Defect identification and root-cause analysis | 10 |
| Correctness of repairs | 15 |
| Code quality and refactoring | 10 |
| Unit, integration and E2E testing | 15 |
| Security improvements | 10 |
| Performance investigation | 5 |
| Git workflow and code review | 5 |
| Technical documentation | 5 |
| Independent code explanation | 5 |
| Total | 100 |

Pass requirement: 70%.

Certain requirements should be mandatory regardless of the overall score:

- Critical business logic must work correctly.
- Business data isolation must be enforced by the backend.
- Critical repaired defects must have regression tests.
- The application must not expose secrets.
- Students must demonstrate that they understand the code they submit.
- A student should not pass simply because AI generated code that makes the tests pass.

## 7. Automated assessment design

The assessment engine should combine deterministic checks with AI-assisted evaluation.

| Assessment | Automated method |
|---|---|
| Application builds | Build pipeline |
| Existing functionality | Automated functional tests |
| Business calculations | Unit tests |
| Database relationships | Schema and integration tests |
| Access control | Isolated authorisation test scenarios |
| Regression fixes | Defect-specific test suite |
| API behaviour | HTTP integration tests |
| Frontend workflows | Playwright |
| Documentation | Required-section and completeness checks |
| Code quality | Static analysis and linting |
| Performance | Defined benchmark scenarios |
| Code explanation | AI-assisted structured viva |

#### Example automated test scenarios

The supplied project should include tests that verify:

- A valid customer can be created.
- Invalid customer information is rejected.
- A transaction calculates its total correctly.
- A failed transaction does not leave inconsistent records.
- An unauthenticated user cannot access protected routes.
- A member of one business cannot retrieve another business's customer records.
- An authorised employee can view permitted customer information.
- An invalid request receives a predictable error response.
- A customer update does not unintentionally modify unrelated records.
- The frontend handles empty, loading and error states correctly.

These tests should be written and reviewed by the course team before the starter repository is released.

## 8. Examination

**Format:** 60 marks, 90 minutes.

| Section | Marks |
|---|---|
| SDLC and requirements | 10 |
| Architecture and design patterns | 10 |
| Clean code and refactoring | 10 |
| Testing and TDD | 10 |
| Debugging and Git collaboration | 8 |
| Security and performance | 8 |
| Documentation | 4 |
| Total | 60 |

Suggested pass mark: 70% (42/60).

The examination should contain scenario-based questions, code-reading exercises, defect diagnosis and short implementation tasks. It should not rely exclusively on memorisation.

## 9. Competency framework

The platform should record demonstrated skills rather than simply recording that a student watched a lesson.

| Competency ID | Demonstrated skill |
|---|---|
| SDLC_FUNDAMENTALS_01 | Explain the software lifecycle |
| AGILE_WORKFLOWS_01 | Organise development work |
| REQUIREMENTS_ENGINEERING_01 | Define measurable requirements |
| USER_STORIES_ACCEPTANCE_CRITERIA_01 | Write testable user stories |
| SOFTWARE_ARCHITECTURE_01 | Design application structure |
| ARCHITECTURE_DOCUMENTATION_01 | Communicate architectural decisions |
| DESIGN_PATTERNS_01 | Apply appropriate design patterns |
| CLEAN_CODE_01 | Produce maintainable code |
| SOFTWARE_REFACTORING_01 | Refactor without changing behaviour |
| SOFTWARE_TESTING_FUNDAMENTALS_01 | Design testing strategies |
| UNIT_TESTING_01 | Write unit tests |
| INTEGRATION_TESTING_01 | Write integration tests |
| END_TO_END_TESTING_01 | Automate user workflows |
| TEST_DRIVEN_DEVELOPMENT_01 | Apply Red-Green-Refactor |
| DEBUGGING_ROOT_CAUSE_01 | Diagnose underlying defects |
| GIT_COLLABORATION_CODE_REVIEW_01 | Collaborate through Git |
| APPLICATION_SECURITY_FUNDAMENTALS_01 | Identify and mitigate basic risks |
| PERFORMANCE_RELIABILITY_01 | Measure and improve performance |
| TECHNICAL_DOCUMENTATION_01 | Produce technical documentation |
| MODULE_07_PROJECT | Complete the Codebase Rescue project |

Each competency should have three possible states:

- Not demonstrated.
- Developing.
- Demonstrated.

The system should require evidence such as test results, submitted code, project artefacts or an independently assessed explanation before marking a competency as demonstrated.

## 10. AI tutor and assessment behaviour

The AI tutor should help students reason through engineering problems without simply completing every task for them.

During lessons:

- Explain unfamiliar engineering terminology.
- Generate additional practice scenarios.
- Explain why a particular test fails.
- Compare different architectural approaches.
- Provide hints before showing complete solutions.

During the project:

- Help interpret error messages.
- Ask students to explain the suspected root cause.
- Guide students towards appropriate tests.
- Review code for maintainability.
- Identify missing evidence in project submissions.

Assessment safeguards:

- Students should disclose when AI tools have materially assisted with implementation.

The AI assessment agent should also:

- Inspect submitted code and test evidence.
- Ask the student to explain selected implementation decisions.
- Present a small modification task based on their own submitted code.
- Assess whether the student can independently reason about the change.
- Escalate suspicious or inconclusive assessments for human review.
- AI-generated code must not automatically be treated as evidence of competence.

## 11. Content production requirements

This module needs the following interactive learning assets:

- **Architecture explorer:** Students inspect frontend, backend, service and database relationships.
- **Testing pyramid visualiser:** Students compare testing levels and their responsibilities.
- **TDD interactive simulator:** Students move through Red, Green and Refactor stages.
- **Git collaboration simulator:** Students practise branches, commits, pull requests and conflict resolution.
- **Debugging laboratory:** Students investigate deliberately broken code and submit root-cause reports.

#### Production pipeline

- Write original lesson scripts.
- Generate narration with the instructor's cloned voice and refine it.
- Build diagrams, animations and code demonstrations.
- Compose narrated lessons with Remotion.
- Process audio and video with FFmpeg.
- Review technical accuracy and accessibility.
- Publish the lesson and its interactive exercises.
- Connect lesson evidence to the competency engine.

All code exercises and project environments should run in isolated sandboxes with resource limits, controlled dependencies and no access to production secrets.

## 12. Transition to Module 08

Students have now covered the professional practices required to build and maintain software collaboratively.

The next module takes those skills into production environments.

Module 08: Deployment and Production Engineering

Intermediate · 4-5 weeks · 20 lessons · 8-10 hours/week

The module will cover:

- Development, staging and production environments.
- Linux and command-line server administration.
- Networking and server fundamentals.
- Environment variables and secrets management.
- Production builds.
- Docker and Docker Compose.
- Nginx and reverse proxies.
- DNS and SSL certificates.
- CI/CD pipelines.
- Cloud deployment.
- Logging and monitoring.
- Database backups and recovery.
- Production troubleshooting.
- Application reliability and operational maintenance.

#### Final project

Deploy a complete full-stack business application with a frontend, backend, PostgreSQL database, Docker configuration, CI/CD pipeline, monitoring and technical documentation.

After Module 08, students will complete the programme's final capstone: building a full Business Management Platform from the ground up.
