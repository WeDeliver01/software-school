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

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Building before the problem is understood produces software that solves the wrong problem, and rework after implementation is far more expensive than clarifying requirements first.
2. Software keeps changing after release: bugs are fixed, dependencies and security patches are updated and features evolve. Most of a system's cost is usually spent after its first release.
3. No. Teams adapt the lifecycle to their context, such as Scrum, Kanban or a regulated, document-heavy process, but the core activities of planning, building, testing, releasing and maintaining remain.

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

#### Visual direction

- Two boards side by side: a Scrum sprint board with a fixed sprint goal and a Kanban board with work-in-progress limits.
- Sprint calendar showing planning, daily stand-ups, review and retrospective.
- A card moving across the Kanban columns while cycle time is measured.

#### Code demonstration

Create a sample development board for a customer management feature.

#### Practical exercise

Break a small application feature into tasks and organise them using a Kanban board.

#### Knowledge check

1. Explain the difference between a sprint-based workflow and a continuous-flow workflow.

2. What is the purpose of a retrospective?

3. Why do Kanban boards limit work in progress?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. A sprint-based workflow plans a fixed set of work for a fixed time box, usually one to two weeks, and reviews it at the end. A continuous-flow workflow such as Kanban pulls work one item at a time as capacity allows, limiting work in progress, with no fixed iteration.
2. For the team to review how it worked and agree specific improvements for the next iteration.
3. Fewer items in progress means each finishes faster, bottlenecks become visible and context switching is reduced.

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

#### Visual direction

- A vague request, "make it fast", transformed on screen into a measurable requirement with a number, a condition and a test environment.
- Two columns sorting sample requirements into functional and non-functional.
- Stakeholder interview notes highlighted and converted into requirement statements.

#### Code demonstration

Turn vague business requests into specific functional and non-functional requirements.

#### Practical exercise

Write ten requirements for a customer management application, including at least three non-functional requirements.

#### Knowledge check

1. Why is a measurable requirement more useful than a vague requirement?

2. Give an example of a non-functional requirement.

3. Why involve stakeholders when writing requirements?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. It can be tested and verified. Everyone agrees on what done means, and the team can prove whether the system meets it.
2. For example: the invoice list page loads within two seconds for 1,000 invoices on the reference environment, or customer data is visible only to members of the same business.
3. They hold the knowledge of the business problem. Involving them early avoids building on wrong assumptions.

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

#### Visual direction

- User story card in the "As a, I want, so that" format, flipped to show acceptance criteria on the back.
- Given, When, Then scenario turned directly into an automated test outline.
- INVEST checklist ticking against a sample story.

#### Code demonstration

Write user stories and acceptance criteria for customer creation, editing and deletion.

#### Practical exercise

Produce five user stories with at least three acceptance criteria each.

#### Knowledge check

1. What is the difference between a user story and acceptance criteria?

2. What does the Given, When, Then format describe?

3. Why should large stories be split?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. A user story describes who needs something and why. Acceptance criteria define the specific, testable conditions the story must meet to be accepted as done.
2. The starting context, the action taken and the expected outcome of one scenario.
3. Small stories are easier to estimate, build, test and deliver within one iteration, and give feedback sooner.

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

#### Visual direction

- Layered architecture diagram for the business platform: interface, API, services, data access, database.
- A request traced through each layer with the responsibility of each labelled.
- A tangled single-file design compared with the separated layers.

#### Code demonstration

Compare a backend with all logic inside one controller against a layered implementation.

#### Practical exercise

Draw a simple architecture for a business management application.

#### Knowledge check

1. Why should database operations and HTTP request handling have separate responsibilities?

2. What is a monolith, and is it always a bad choice?

3. What does separation of concerns mean?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. HTTP handling and data access change for different reasons. Separating them keeps each part simpler, lets business logic be tested without a database or server and means a storage change does not ripple through request handling.
2. A single deployable application containing all features. It is not bad by default. A well-structured modular monolith is often the right choice for a small team.
3. Each part of the system has one clear responsibility and does not mix in unrelated work.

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

#### Visual direction

- C4 diagrams zooming from system context to containers to components for the business platform.
- An architecture decision record document opened, with each section highlighted.
- Decision log timeline showing a later decision superseding an earlier one.

#### Code demonstration

Create a simple C4-style architecture diagram and a short ADR.

#### Practical exercise

Document the architecture of the business management application developed in earlier modules.

#### Knowledge check

1. What information should an ADR preserve?

2. Why keep architecture decisions in the repository?

3. What is the purpose of a system context diagram?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. The context, the decision taken, the options considered, the reasons for the choice and the consequences, together with its date and status.
2. They are versioned with the code, easy to find and reviewed through the same process as code changes.
3. To show the system as one box with its users and the external systems it interacts with, without internal details.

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

#### Visual direction

- A long if and else chain for payment methods refactored into Strategy classes sharing one interface.
- Class diagram of the pattern with the context and interchangeable strategies.
- A new payment method added by writing one class, without touching existing code.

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

2. When can a design pattern make code worse?

3. What does the Repository pattern provide?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. It lets an algorithm be chosen at runtime from interchangeable implementations behind a common interface, which removes long conditional chains and makes new behaviour easy to add.
2. When it is applied without a real need, adding layers and indirection that make simple code harder to understand.
3. An interface for storing and retrieving domain objects that hides the database details from business logic.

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

#### Visual direction

- A poorly named function renamed step by step until its purpose is obvious.
- Cohesion and coupling drawn as tidy modules with few links beside a knot of cross-dependencies.
- Linter and formatter run in the editor, fixing issues automatically.

#### Code demonstration

Refactor an oversized function into smaller, well-named functions.

#### Practical exercise

Review a supplied code sample and identify ten maintainability problems.

#### Knowledge check

1. Explain cohesion and coupling in your own words.

2. Why should functions be small and do one thing?

3. Why is code read more often than it is written?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Cohesion is how closely related the responsibilities inside a module are. High cohesion is good. Coupling is how much a module depends on other modules. Low coupling is good.
2. They are easier to name, understand, test and reuse.
3. Every change, review and debugging session requires reading existing code, so clarity saves time over the whole life of the code.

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

#### Visual direction

- Before and after view of a long function refactored by Extract Function, with tests running green after each step.
- Code smells shown as cards: long function, duplicated code, large class, long parameter list.
- Commit history showing small refactoring steps.

#### Code demonstration

Extract duplicated validation logic into a shared TypeScript function and verify that existing tests still pass.

#### Practical exercise

Refactor a deliberately repetitive customer service without changing its test results.

#### Knowledge check

1. Why should tests be run before and after refactoring?

2. What is the difference between refactoring and rewriting?

3. What is a code smell?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Tests before refactoring confirm the code works and capture its current behaviour. Tests after prove the refactoring did not change that behaviour.
2. Refactoring changes structure in small, safe steps without changing behaviour. Rewriting replaces the code, which carries much higher risk.
3. A surface sign, such as duplication or a very long function, that suggests a deeper design problem worth investigating.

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

#### Visual direction

- Test pyramid with unit, integration and end-to-end layers, showing speed and cost.
- The same bug caught at each level with the time to feedback shown.
- Test report summarising pass and fail counts per type.

#### Code demonstration

Map a customer registration feature to unit, integration and end-to-end tests.

#### Practical exercise

Design a testing strategy for a transaction creation workflow.

#### Knowledge check

1. Why should a team use more than one type of test?

2. Why does the test pyramid recommend many unit tests and few end-to-end tests?

3. What is a flaky test?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Each type catches different problems at different cost. Unit tests are fast and precise, integration tests check that parts work together, and end-to-end tests confirm real user journeys.
2. Unit tests are fast and stable. End-to-end tests are slow and brittle, so they are used for the most important journeys.
3. A test that sometimes passes and sometimes fails without any code change, often because of timing, shared state or external dependencies.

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

#### Visual direction

- A unit test written in Arrange, Act, Assert sections, with each section highlighted.
- A function under test with its dependency replaced by a mock.
- Coverage report showing tested and untested branches.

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

2. What should a unit test focus on?

3. Does 100% code coverage mean the code has no bugs?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. It gives every test the same readable shape: set up the data, perform one action and check the result, which makes tests easier to write, read and debug.
2. One behaviour of a small unit of code, independent of databases, networks and other external systems.
3. No. Coverage shows which lines ran, not whether the assertions check the right behaviour or whether all important cases are tested.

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

#### Visual direction

- An API endpoint test running against a real test database, with data created and cleaned up.
- Diagram showing which components are real and which are replaced in integration tests.
- A failing integration test revealing a mismatch between a query and the schema.

#### Code demonstration

Test a customer creation endpoint against a test database.

#### Practical exercise

Write an integration test that creates a customer, retrieves it and verifies the stored data.

#### Knowledge check

1. Why might an application pass unit tests but fail an integration test?

2. Why should each integration test start from a known database state?

3. What is a typical subject of an integration test in a web API?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Unit tests check parts in isolation, often with mocks. An integration test exercises the real connections, so it can reveal wrong queries, configuration errors or mismatched data formats between components.
2. So tests are repeatable and do not depend on data left behind by other tests.
3. An endpoint together with its validation, services and real database, checking the HTTP response and the stored data.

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

#### Visual direction

- Playwright running a login and invoice-creation journey in a visible browser.
- Trace viewer showing each step, screenshot and network call of a failed run.
- Selector comparison: a fragile CSS path compared with a role-based locator.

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

2. Why should end-to-end tests use role or label locators?

3. Why keep the number of end-to-end tests small?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. An end-to-end test drives the whole running application through the real interface as a user would. An integration test checks a few components working together, usually below the interface.
2. They match how users find elements and survive changes to styling and markup.
3. They are slow, more brittle and expensive to maintain, so they cover only the most important user journeys.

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

#### Visual direction

- The red, green, refactor cycle drawn as a loop with a timer.
- Screen capture of writing a failing test, the minimum code to pass and then a refactor.
- Test list growing as each requirement is added.

#### Code demonstration

Build a discount calculation function using Red-Green-Refactor.

#### Practical exercise

Implement an inventory availability function using TDD.

#### Knowledge check

1. Why should the initial test fail before the implementation is written?

2. What happens in the refactor step of TDD?

3. Name one benefit of TDD beyond catching bugs.

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. A failing test proves the test can detect the missing behaviour. If it passes before the code exists, it is not testing what you think.
2. The code is improved without changing behaviour, while all tests stay green.
3. It shapes testable, simple designs and gives fast feedback while you work.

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

#### Visual direction

- Debugging workflow: reproduce, isolate, hypothesise, test, fix, verify, prevent.
- Five whys diagram tracing a missing invoice back to a time zone assumption.
- Debugger session stepping through code and watching variables.

#### Code demonstration

Debug a transaction calculation using breakpoints and structured logging.

#### Practical exercise

Investigate three intentionally broken application behaviours. Submit the root cause, fix and regression test for each.

#### Knowledge check

1. Why is fixing the root cause better than simply hiding the error?

2. Why write a test that reproduces a bug before fixing it?

3. What is git bisect used for?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Hiding the error leaves the defect in place, so it returns or causes worse problems elsewhere. Fixing the root cause removes it and can be protected with a regression test.
2. It confirms you understand the bug, proves the fix works and prevents the bug from returning.
3. Finding the commit that introduced a bug by binary search through the history.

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

#### Visual direction

- Branch diagram: feature branch created from main, pull request opened, reviewed and merged.
- Pull request page with inline review comments and requested changes.
- Merge conflict shown in the editor and resolved.

#### Code demonstration

Create a feature branch, commit a change, open a pull request and resolve a simple merge conflict.

#### Practical exercise

Review a supplied pull request and identify five issues with clear explanations.

#### Knowledge check

1. Why should code be reviewed before being merged into the main branch?

2. What makes a pull request easy to review?

3. How should review feedback be written?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Review catches bugs, security issues and unclear code before they reach the shared branch, spreads knowledge across the team and keeps standards consistent.
2. A small, focused change with a clear description, the reason for it, testing notes and passing checks.
3. Specific, respectful and focused on the code, explaining the reason and suggesting an alternative where possible.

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

#### Visual direction

- OWASP Top 10 cards with the business platform's matching risks circled.
- Secret accidentally committed, detected by a scanner, then rotated.
- An API request with a changed ID rejected by a server-side permission check.

#### Code demonstration

Compare unsafe query construction with parameterised database access. Demonstrate backend authorisation checks for business ownership.

#### Practical exercise

Conduct a basic threat assessment of a customer management application and identify at least eight risks with mitigations.

#### Knowledge check

1. What is the difference between authentication and authorisation?

2. Why must a frontend not be trusted to enforce access permissions?

3. Why should secrets never be committed to Git?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Authentication verifies who a user is. Authorisation decides what that authenticated user is allowed to do.
2. Users control the browser and can modify or bypass any frontend code, sending requests directly to the API.
3. Git history is permanent and widely copied. A committed secret must be treated as exposed and rotated, even after it is deleted.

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

#### Visual direction

- Profiler flame chart identifying a slow function.
- Load test graph showing response time rising with concurrent users.
- Timeout, retry and circuit breaker drawn on a request between two services.

#### Code demonstration

Compare a poorly structured database query with an indexed and measured alternative. Use browser performance tools to inspect a frontend bottleneck.

#### Practical exercise

Profile a supplied application and produce a short report identifying three measured bottlenecks and proposed improvements.

#### Knowledge check

1. Why should performance optimisation begin with measurement?

2. What is an N+1 query problem?

3. Why add timeouts to calls between services?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Without measurement, effort goes to code that is not the bottleneck. Measuring identifies the real slow point and proves whether a change helped.
2. Fetching a list with one query, then running one more query per item, which causes many round trips. It is fixed with a join or a batched query.
3. A slow dependency could otherwise hold resources indefinitely and spread failure through the system.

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

#### Visual direction

- README sections built up on screen: purpose, setup, configuration, scripts, testing, deployment.
- A new developer following the README from clone to a running application, with timing shown.
- Generated API reference beside hand-written guides.

#### Code demonstration

Create a professional README, API endpoint description and simple operational runbook.

#### Practical exercise

Document a supplied backend so that another developer can run and test it without assistance.

#### Knowledge check

1. What should a useful README contain?

2. Why should documentation be stored with the code?

3. Who is the main audience for a runbook?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. What the project does, prerequisites, setup and run instructions, configuration and environment variables, how to run tests, the project structure and how to contribute or deploy.
2. It is versioned and reviewed with the code, so it stays accurate as the code changes.
3. The people operating the system, often under pressure during an incident, who need clear step-by-step procedures.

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

#### Visual direction

- Opening tour of the supplied messy codebase, with problems flagged as they are found.
- Progress board tracking audit findings, tests added, refactors and fixes.
- Before and after metrics: failing tests, lint errors, security findings, documentation coverage.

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
