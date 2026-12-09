# Module 05: Backend Engineering and APIs

*Software Engineering Academy · Programme A: Software Engineering*
*Curriculum specification · Intermediate · 5-6 weeks · 20 lessons*

## 1. Module overview

| Attribute | Specification |
|---|---|
| Duration | 5-6 weeks |
| Estimated workload | 8-10 hours per week |
| Lessons | 20 |
| Level | Intermediate |
| Prerequisites | Modules 01-04 |
| Main technologies | Node.js, TypeScript, Express, REST |
| Assessment | Business Management Platform backend |

Module objective: Teach students how to build the server-side systems that power modern applications.

In Module 04, students built the frontend of a business management platform. It could display customers, products, transactions and reports using mock data.

Now they will build the backend that receives requests, validates information, applies business rules, manages authentication and returns structured responses.

By the end of this module, students should be able to build a structured, tested and documented REST API using Node.js and TypeScript.

Technical direction: We will use Node.js with TypeScript and Express for the teaching examples. The concepts will transfer to NestJS and other backend frameworks later. This avoids introducing too much framework-specific complexity before students understand backend fundamentals.

## 2. Learning outcomes

Students must be able to:

- Explain how backend applications work.
- Understand the Node.js runtime and event loop.
- Build a TypeScript backend application.
- Understand HTTP methods, status codes and headers.
- Design RESTful API endpoints.
- Organise backend code into routes, controllers and services.
- Implement request validation and error handling.
- Understand middleware and request processing.
- Implement authentication and authorisation.
- Secure API endpoints and sensitive information.
- Handle file uploads safely.
- Integrate external services.
- Understand asynchronous operations and background jobs.
- Document APIs using OpenAPI.
- Write backend unit and integration tests.
- Connect a frontend application to a backend API.
- Debug and troubleshoot backend applications.
- Build a maintainable backend architecture.

## 3. Curriculum structure

| # | Lesson | Main subject |
|---|---|---|
| 01 | Introduction to Backend Engineering | Backend architecture |
| 02 | Introduction to Node.js | Runtime and event loop |
| 03 | Building a TypeScript Backend | Project setup |
| 04 | Understanding HTTP and Web Communication | Requests and responses |
| 05 | Introduction to REST API Design | API architecture |
| 06 | Routes, Controllers and Services | Separation of concerns |
| 07 | Middleware and Request Processing | Middleware architecture |
| 08 | Request Validation and Data Handling | Input validation |
| 09 | Error Handling and Logging | Reliability |
| 10 | Building CRUD APIs | Business operations |
| 11 | Authentication Fundamentals | Identity and sessions |
| 12 | Authorisation and Access Control | Permissions |
| 13 | Backend Security Engineering | API security |
| 14 | File Uploads and Storage | File management |
| 15 | External API Integrations | Third-party services |
| 16 | Asynchronous Processing and Background Jobs | Queues and jobs |
| 17 | API Documentation and Versioning | OpenAPI |
| 18 | Backend Testing and Debugging | Automated testing |
| 19 | Backend Architecture and Production Readiness | Maintainability |
| 20 | Final Project: Business Management API | Practical engineering |

## 4. Detailed lesson development

### Lesson 01: Introduction to Backend Engineering

*15 minutes*

#### Learning objectives

- Understand what a backend is.
- Distinguish frontend and backend responsibilities.
- Understand client-server architecture.
- Understand how APIs connect applications.

#### Narrated lecture script

"In the previous module, you developed the frontend of a business management application.

You created dashboards, customer pages, product interfaces and transaction tables.

However, there is something important missing.

Where does the information come from?

Where are customer records stored?

How does the application know whether a user is authorised to access a particular record?

What happens when someone creates a new product or submits a transaction?

These responsibilities belong to the backend.

The backend is the server-side part of an application.

It receives requests from clients, processes information, applies business rules and communicates with databases and external services.

Imagine a business owner registering a new customer.

The frontend collects the customer's information and sends it to the backend.

The backend validates the information, checks whether the operation is permitted and processes the request.

It then returns a response indicating whether the operation succeeded.

The frontend uses that response to update the interface.

This is the foundation of modern application architecture.

Throughout this module, we will build the backend that powers the business management dashboard from Module 04."

#### Visual storyboard

**How a web application communicates**

| Layer | Example |
|---|---|
| Frontend | React / Next.js application |
| (HTTP requests and responses) | |
| Backend | Node.js / TypeScript API |
| Database | Persistent records |
| External services | Payments, email, maps |

#### Practical exercise

Draw the architecture of a business management application and identify which responsibilities belong to the frontend, backend, database and external services.

#### Knowledge check

1. What responsibilities does a backend have that a frontend should not?

2. Why can the backend not trust data sent by the frontend?

3. What is an API?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Enforcing business rules and permissions, validating all input, storing and retrieving data securely, protecting secrets and integrating with other services.
2. Anyone can send requests directly to the API with any data, bypassing the frontend entirely.
3. An application programming interface: a defined set of requests a program accepts and the responses it returns, which lets other software use its functionality.

**Competency:** `BACKEND_ARCHITECTURE_01`

### Lesson 02: Introduction to Node.js

*20 minutes*

#### Learning objectives

- Understand Node.js.
- Understand the JavaScript runtime.
- Understand the event loop.
- Understand asynchronous operations.
- Execute JavaScript outside a browser.

#### Narrated lecture script

"JavaScript is traditionally associated with web browsers.

However, JavaScript can also run outside the browser.

Node.js is a JavaScript runtime that allows developers to execute JavaScript on a computer or server.

This means we can use JavaScript to build backend applications, command-line tools, automation systems and network services.

Node.js is built around an event-driven, non-blocking I/O model.

This means it can handle certain operations asynchronously without waiting for every operation to finish before continuing.

Consider a backend receiving a request that requires information from an external service.

Instead of blocking the entire application while waiting for that response, Node.js can continue processing other work while the asynchronous operation is pending.

The event loop helps coordinate asynchronous operations and execute their callbacks when they are ready.

This is one reason Node.js is widely used for network applications.

However, developers must understand that long-running CPU-intensive tasks can still block the event loop if handled incorrectly."

#### Visual direction

- Event loop diagram: requests arriving, I/O handed off, callbacks returning to a single thread.
- Terminal capture running a script with node and installing a package with npm.
- package.json opened with dependencies, devDependencies and scripts labelled.

#### Code demonstration

```ts
console.log("Starting application");

setTimeout(() => {
  console.log("Asynchronous task completed");
}, 1000);

console.log("Application continues");
```

Explain the expected output order:

- Starting application
- Application continues
- Asynchronous task completed

Introduce asynchronous functions:

```ts
async function getMessage(): Promise<string> {
  return "Hello from Node.js";
}

getMessage().then(console.log);
```

#### Practical exercise

Write a Node.js program that performs several asynchronous operations and explains their execution order.

#### Knowledge check

1. What is Node.js?

2. Why is blocking work dangerous in Node.js?

3. What is the difference between dependencies and devDependencies?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. A runtime that executes JavaScript outside the browser, commonly used to build servers and command-line tools.
2. Node runs JavaScript on a single main thread. Long synchronous work stops it from handling other requests until it finishes.
3. dependencies are needed to run the application. devDependencies are only needed during development and testing, such as TypeScript and test runners.

**Competency:** `NODEJS_FUNDAMENTALS_01`

### Lesson 03: Building a TypeScript Backend

*25 minutes*

#### Learning objectives

- Create a Node.js project.
- Configure TypeScript.
- Understand npm.
- Understand dependencies and development dependencies.
- Run a TypeScript backend application.

#### Narrated lecture script

"Now that you understand Node.js, we can create our first backend project.

A professional backend application needs more than a single JavaScript file.

We need a structured project, dependency management, configuration and a development workflow.

Node.js projects commonly use npm to install and manage packages.

TypeScript provides the type system we introduced in Module 04.

We will combine Node.js and TypeScript so that our backend can benefit from structured data types and development-time checks.

We will also introduce Express, a web framework that makes it easier to create HTTP routes and handle requests.

The objective is to establish a clean development environment before building more complicated backend functionality."

#### Visual direction

- Project setup sequence: npm init, install TypeScript, tsconfig.json, src folder, build and start scripts.
- A type error caught in the editor before the server runs.
- Compiled output in dist shown beside the source in src.

#### Code demonstration

```bash
mkdir business-api
cd business-api

npm init -y

npm install express cors helmet dotenv zod

npm install -D typescript tsx @types/node @types/express @types/cors vitest supertest @types/supertest
```

Initial TypeScript configuration:

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "strict": true,
    "esModuleInterop": true,
    "outDir": "dist",
    "rootDir": "src",
    "skipLibCheck": true
  },
  "include": ["src/**/*.ts"]
}
```

Create src/server.ts:

```ts
import express from "express";

const app = express();

app.use(express.json());

app.get("/", (_req, res) => {
  res.json({
    message: "Business API is running"
  });
});

app.listen(3000, () => {
  console.log("Server running on port 3000");
});
```

Add a development script to package.json:

```json
{
  "scripts": {
    "dev": "tsx watch src/server.ts",
    "build": "tsc",
    "start": "node dist/server.js"
  }
}
```

#### Practical exercise

Create a working TypeScript backend and return a JSON response from its homepage.

#### Knowledge check

1. What does tsc do?

2. What setting in tsconfig.json enables the strictest type checks?

3. Why use a tool such as tsx during development?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. It type-checks TypeScript code and compiles it to JavaScript.
2. "strict": true.
3. It runs TypeScript directly and restarts on changes, so you do not need a separate compile step each time.

**Competency:** `NODEJS_TYPESCRIPT_SETUP_01`

### Lesson 04: Understanding HTTP and Web Communication

*25 minutes*

#### Learning objectives

- Understand HTTP.
- Understand requests and responses.
- Understand HTTP methods.
- Understand status codes.
- Understand headers and request bodies.

#### Narrated lecture script

"When a browser communicates with a backend, it needs a communication protocol.

One of the most important protocols used by web applications is HTTP.

HTTP defines how clients and servers exchange requests and responses.

A request usually contains a method, a destination URL, headers and sometimes a body.

The backend processes that request and returns a response.

The response contains a status code, headers and potentially a response body.

There are several HTTP methods that you will encounter regularly.

GET is commonly used to retrieve information.

POST is commonly used to submit information or create resources.

PUT is commonly used to replace a resource.

PATCH is commonly used to partially update a resource.

DELETE is used to request removal of a resource.

Understanding these methods helps us design predictable APIs.

We must also understand status codes.

For example, 200 indicates success, 201 indicates that a resource was created, 400 indicates a bad request and 500 indicates a server-side error.

These codes communicate what happened without requiring the client to interpret arbitrary messages."

Key HTTP status codes:

| Code | Meaning | Example |
|---|---|---|
| 200 | OK | Successful retrieval |
| 201 | Created | Customer created |
| 204 | No Content | Successful deletion |
| 400 | Bad Request | Invalid request |
| 401 | Unauthenticated | Missing or invalid credentials |
| 403 | Forbidden | Insufficient permission |
| 404 | Not Found | Customer does not exist |
| 409 | Conflict | Duplicate resource |
| 422 | Unprocessable Content | Semantic validation failure |
| 429 | Too Many Requests | Rate limit exceeded |
| 500 | Internal Server Error | Unexpected backend failure |
| 503 | Service Unavailable | Service temporarily unavailable |

#### Visual direction

- An HTTP request and response drawn as envelopes, labelled with method, path, headers, body and status code.
- curl capture showing a raw request and the response headers.
- Status code families laid out as cards: 2xx, 3xx, 4xx, 5xx.

#### Code demonstration

```ts
app.get("/health", (_req, res) => {
  res.status(200).json({
    status: "healthy"
  });
});

app.post("/customers", (_req, res) => {
  res.status(201).json({
    message: "Customer created"
  });
});
```

#### Practical exercise

Create endpoints that demonstrate GET, POST, PATCH and DELETE responses using Postman or an equivalent API client.

#### Knowledge check

1. What is the difference between a 4xx and a 5xx status code?

2. What does it mean for HTTP to be stateless?

3. What is the Content-Type header used for?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. 4xx means the client sent a request that cannot be processed, such as bad input or missing authorisation. 5xx means the server failed while handling a valid request.
2. Each request is independent and carries everything the server needs. The server does not remember previous requests unless state is stored, for example in a session.
3. It tells the receiver the format of the body, such as application/json.

**Competency:** `HTTP_FUNDAMENTALS_01`

### Lesson 05: Introduction to REST API Design

*25 minutes*

#### Learning objectives

- Understand REST principles.
- Design resource-based endpoints.
- Understand API conventions.
- Understand stateless communication.
- Design consistent responses.

#### Narrated lecture script

"An API allows different software systems to communicate.

However, APIs should not be designed randomly.

REST is an architectural style commonly used when designing web APIs.

A RESTful API generally organises information around resources.

For example, a business management application might have customers, products, transactions and invoices.

We represent these resources using URLs.

The customers collection might be available at an endpoint called /api/customers.

A specific customer might be available at /api/customers/123.

We then use HTTP methods to describe the operation we want to perform.

GET retrieves a customer.

POST creates a customer.

PATCH updates a customer.

DELETE requests removal of a customer.

A good API should be predictable.

Developers should be able to understand its structure without needing to memorise dozens of unrelated endpoint conventions."

#### Visual direction

- Resource tree for customers and their invoices mapped to URL paths.
- Table of HTTP methods against actions: GET read, POST create, PATCH update, DELETE remove.
- Good and poor endpoint names compared side by side.

#### Example endpoint design

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /api/customers | Retrieve customers |
| GET | /api/customers/:id | Retrieve one customer |
| POST | /api/customers | Create customer |
| PATCH | /api/customers/:id | Update customer |
| DELETE | /api/customers/:id | Delete customer |
| GET | /api/products | Retrieve products |
| POST | /api/products | Create product |
| GET | /api/transactions | Retrieve transactions |

#### Code demonstration

```ts
app.get("/api/customers", (_req, res) => {
  res.json({
    data: [],
    message: "Customers retrieved"
  });
});
```

#### Practical exercise

Design a complete endpoint list for the business management platform. Include customers, products, inventory and transactions.

#### Knowledge check

1. Why should REST URLs use nouns rather than verbs?

2. Which status code should a successful create return?

3. What is the difference between PUT and PATCH?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. The URL identifies a resource and the HTTP method expresses the action, for example POST /customers rather than /createCustomer.
2. 201 Created, usually with the new resource in the body or a Location header.
3. PUT replaces the whole resource. PATCH applies a partial update.

**Competency:** `REST_API_DESIGN_01`

### Lesson 06: Routes, Controllers and Services

*30 minutes*

#### Learning objectives

- Understand backend separation of concerns.
- Create route files.
- Create controllers.
- Create service functions.
- Understand how requests move through an application.

#### Narrated lecture script

"As backend applications become more complicated, putting all the logic inside one file becomes difficult to maintain.

Professional backend applications separate responsibilities.

Routes define which endpoint receives a request.

Controllers coordinate the handling of that request.

Services contain business logic.

Repositories or data-access layers handle communication with the database.

For example, when a request arrives to create a customer, the route identifies the endpoint.

The controller reads the incoming information and calls the appropriate service.

The service applies business rules and eventually interacts with the data layer.

The controller then returns an appropriate response.

This separation makes applications easier to test, maintain and extend.

It also makes it easier for multiple developers to work on different parts of a project."

Suggested architecture:

```text
src/
  routes/
    customer.routes.ts

  controllers/
    customer.controller.ts

  services/
    customer.service.ts

  repositories/
    customer.repository.ts

  middleware/
    error-handler.ts

  types/
    customer.ts

  app.ts
  server.ts
```

#### Visual direction

- Layered diagram: route, controller, service, repository, database, with a request passing through each layer.
- A single bloated route handler refactored live into controller and service.
- Test for a service function running without starting an HTTP server.

#### Code demonstration

Service:

```ts
type Customer = {
  id: string;
  name: string;
};

const customers: Customer[] = [];

export function createCustomer(name: string): Customer {
  const customer = {
    id: crypto.randomUUID(),
    name
  };

  customers.push(customer);

  return customer;
}
```

Controller:

```ts
import type { Request, Response } from "express";
import { createCustomer } from "../services/customer.service.js";

export function createCustomerController(
  req: Request,
  res: Response
) {
  const customer = createCustomer(req.body.name);

  res.status(201).json({
    data: customer
  });
}
```

Route:

```ts
import { Router } from "express";
import { createCustomerController } from "../controllers/customer.controller.js";

const router = Router();

router.post("/", createCustomerController);

export default router;
```

The in-memory array is only a teaching example. It will be replaced with persistent database storage in Module 06.

#### Practical exercise

Refactor a single-file backend into routes, controllers and services.

#### Knowledge check

1. What is the responsibility of a controller?

2. Why should business logic live in a service rather than a route handler?

3. What does a repository layer hide from the rest of the application?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Translating HTTP into application calls: reading the request, calling the service and returning an HTTP response.
2. It can be reused and tested without HTTP, and the rules stay in one place.
3. The details of data storage, such as SQL queries or ORM calls.

**Competency:** `BACKEND_LAYERED_ARCHITECTURE_01`

### Lesson 07: Middleware and Request Processing

*25 minutes*

#### Learning objectives

- Understand middleware.
- Understand request-processing pipelines.
- Create custom middleware.
- Understand middleware order.
- Apply middleware to routes.

#### Narrated lecture script

"Middleware is an important concept in backend engineering.

Middleware functions execute during the processing of an incoming request.

They can inspect information, modify the request, perform checks or decide whether the request should continue.

For example, a logging middleware might record the method and URL of every incoming request.

An authentication middleware might verify whether a user has a valid session.

A validation middleware might check whether required information has been provided.

Middleware functions are executed in a particular order.

This matters because an authentication check must happen before a protected controller executes.

A request-processing pipeline allows us to implement common functionality without repeating the same code inside every endpoint."

#### Visual direction

- Request pipeline drawn as a series of gates: logging, JSON parsing, authentication, validation, route handler.
- Code view of a middleware function calling next().
- Request stopped at the authentication gate with a 401 response.

#### Code demonstration

```ts
import type {
  Request,
  Response,
  NextFunction
} from "express";

function requestLogger(
  req: Request,
  _res: Response,
  next: NextFunction
) {
  console.log(
    `${req.method} ${req.originalUrl}`
  );

  next();
}

app.use(requestLogger);
```

Explain that next() passes control to the next middleware or route handler.

#### Practical exercise

Build request logging middleware, a request timing middleware and a simple route-specific middleware.

#### Knowledge check

1. What is middleware?

2. What happens if a middleware neither sends a response nor calls next()?

3. Why does middleware order matter?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. A function that runs during request processing, before the route handler or between steps, and can read or change the request, end the response or pass control on.
2. The request hangs until the client times out.
3. Middleware runs in the order it is registered, so, for example, body parsing must run before validation, and authentication before protected routes.

**Competency:** `BACKEND_MIDDLEWARE_01`

### Lesson 08: Request Validation and Data Handling

*30 minutes*

#### Learning objectives

- Understand why backend validation is essential.
- Validate request bodies.
- Validate query parameters.
- Validate route parameters.
- Understand sanitisation and data normalisation.
- Use Zod schemas.

#### Narrated lecture script

"Every backend application receives information from external sources.

We cannot assume that the information is correct.

A frontend might validate a customer's email address, but someone can bypass the frontend and send a request directly to the API.

This means the backend must independently validate every piece of information it accepts.

Consider a customer registration endpoint.

It might require a name, email address and phone number.

We need to verify that the required fields exist, that their types are correct and that they satisfy our business rules.

We also need to distinguish between validation and security.

Validation checks whether information meets expected requirements.

Security controls determine whether an operation is permitted and whether information can be safely processed.

We will use Zod to define reusable validation schemas.

These schemas help us check incoming data and infer corresponding TypeScript types."

#### Visual direction

- An incoming request body passing through a Zod schema, with invalid fields rejected and listed.
- Error response JSON showing field-level messages.
- Type inference from a schema shown in the editor.

#### Code demonstration

```ts
import { z } from "zod";

const createCustomerSchema = z.object({
  name: z.string().trim().min(2).max(100),
  email: z.string().trim().email(),
  phone: z.string().trim().min(7).max(20)
});

type CreateCustomerInput =
  z.infer<typeof createCustomerSchema>;
```

Validation middleware:

```tsx
import type {
  Request,
  Response,
  NextFunction
} from "express";

function validateBody(schema: z.ZodType) {
  return (
    req: Request,
    res: Response,
    next: NextFunction
  ) => {
    const result = schema.safeParse(req.body);

    if (!result.success) {
      return res.status(400).json({
        error: {
          code: "VALIDATION_ERROR",
          details: result.error.issues
        }
      });
    }

    req.body = result.data;
    next();
  };
}
```

#### Practical exercise

Create validation schemas for customers, products and transactions. Test valid and invalid requests.

#### Knowledge check

1. Why use a schema library such as Zod for validation?

2. What status code should invalid input usually return?

3. Why should unknown fields be stripped or rejected?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. It validates data at runtime and produces TypeScript types from the same schema, so rules and types stay in sync.
2. 400 Bad Request, or 422 Unprocessable Content, with details of which fields failed.
3. To stop clients setting fields they should not control, such as role or businessId (mass assignment).

**Competency:** `BACKEND_VALIDATION_01`

### Lesson 09: Error Handling and Logging

*25 minutes*

#### Learning objectives

- Understand backend errors.
- Distinguish expected and unexpected errors.
- Implement centralised error handling.
- Understand structured logging.
- Avoid exposing sensitive error information.

#### Narrated lecture script

"Errors are unavoidable in real applications.

A customer might request a record that does not exist.

A user might submit invalid information.

An external payment provider might become unavailable.

A database operation might fail.

The backend must handle these situations consistently.

One of the worst approaches is returning arbitrary error messages from every endpoint.

Instead, we should create a centralised error-handling system.

Expected errors should have appropriate status codes and safe messages.

Unexpected errors should be logged for investigation.

We must never expose private database details, passwords, access tokens or internal stack traces to ordinary API consumers.

Logging helps developers understand what happened.

In production, structured logging is preferable to relying entirely on console statements because it supports searching, filtering and monitoring."

#### Visual direction

- Error flow diagram: thrown error, central error handler, safe client response, detailed server log.
- Comparison of a leaked stack trace in a response and a safe error message.
- Structured JSON log lines filtered by request ID.

#### Code demonstration

```css
import type {
  Request,
  Response,
  NextFunction
} from "express";

class AppError extends Error {
  constructor(
    public statusCode: number,
    public code: string,
    message: string
  ) {
    super(message);
  }
}
```

Centralised error handler:

```ts
function errorHandler(
  err: unknown,
  _req: Request,
  res: Response,
  _next: NextFunction
) {
  if (err instanceof AppError) {
    return res.status(err.statusCode).json({
      error: {
        code: err.code,
        message: err.message
      }
    });
  }

  console.error(err);

  return res.status(500).json({
    error: {
      code: "INTERNAL_SERVER_ERROR",
      message: "An unexpected error occurred"
    }
  });
}
```

Register the error handler after application routes.

#### Practical exercise

Implement centralised error handling for not-found, validation and unexpected server errors.

#### Knowledge check

1. Why should internal error details not be returned to clients?

2. What is the benefit of a central error handler?

3. Why is structured logging useful?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Stack traces and database messages can reveal implementation details that help attackers. Clients receive a safe message, and details go to the logs.
2. All errors are handled and formatted consistently in one place, and are not duplicated in every route.
3. Logs in a consistent format such as JSON can be searched, filtered and analysed by tools, for example by request ID or level.

**Competency:** `BACKEND_ERROR_HANDLING_01`

### Lesson 10: Building CRUD APIs

*30 minutes*

#### Learning objectives

- Understand CRUD operations.
- Build complete resource endpoints.
- Handle creation, retrieval, updating and deletion.
- Understand resource identifiers.
- Implement consistent response structures.

#### Narrated lecture script

"CRUD stands for Create, Read, Update and Delete.

These are four fundamental operations performed by many business applications.

Consider customer management.

A business needs to create customer records, retrieve them, update their details and remove or archive them when appropriate.

A backend exposes these operations through API endpoints.

We have already learned about HTTP methods and REST.

Now we will combine those concepts to build a complete resource API.

We will also introduce pagination.

Imagine a business has 50,000 customers.

Returning every customer in a single request is inefficient.

Instead, we can return a limited number of records and allow the client to request additional pages.

We will also introduce filtering and sorting so that users can retrieve the information they need."

#### Visual direction

- Full CRUD cycle for products demonstrated with an API client, with the data store updating after each call.
- 404 response for a missing product and 400 for invalid input.
- Pagination parameters in a list request with metadata in the response.

#### Code demonstration

```ts
const customers = [
  { id: "1", name: "Sarah", email: "sarah@example.com" },
  { id: "2", name: "David", email: "david@example.com" }
];

app.get("/api/customers", (req, res) => {
  const page = Math.max(
    1,
    Number(req.query.page) || 1
  );

  const limit = Math.min(
    100,
    Math.max(1, Number(req.query.limit) || 20)
  );

  const start = (page - 1) * limit;

  const data = customers.slice(
    start,
    start + limit
  );

  res.json({
    data,
    pagination: {
      page,
      limit,
      total: customers.length
    }
  });
});
```

This example demonstrates pagination logic using in-memory data. Production pagination must be implemented at the database query level to avoid loading an entire large dataset into memory.

#### Practical exercise

Build a complete customer CRUD API with validation, pagination, filtering and appropriate error responses.

#### Knowledge check

1. What should GET /products/999 return if the product does not exist?

2. What should a successful DELETE usually return?

3. Why should list endpoints support pagination?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. 404 Not Found with an error body.
2. 204 No Content, or 200 with a confirmation body.
3. Returning every record becomes slow and memory-heavy as data grows. Pagination keeps responses fast and predictable.

**Competency:** `BACKEND_CRUD_01`

### Lesson 11: Authentication Fundamentals

*30 minutes*

#### Learning objectives

- Understand authentication.
- Understand password hashing.
- Understand sessions and tokens.
- Understand access and refresh tokens.
- Implement a basic login workflow.

#### Narrated lecture script

"Authentication is the process of verifying someone's identity.

When a user signs into a business application, the backend needs to establish that the person attempting to access the account is authorised to act as that user.

The first concept we need to understand is password storage.

A backend should never store users' passwords as ordinary readable text.

Instead, passwords should be processed using a dedicated password-hashing algorithm.

A secure password-hashing algorithm such as Argon2id produces a stored hash that can later be verified against a password supplied during login.

When a user signs in, the backend retrieves the stored hash and verifies the submitted password.

If the credentials are correct, the backend establishes an authenticated session.

There are different ways to manage sessions.

One approach is server-side sessions, where the backend stores session information and the browser receives a session identifier.

Another approach uses tokens, such as JSON Web Tokens.

Tokens can be useful in distributed applications, but they introduce additional security and lifecycle considerations.

There is no single authentication strategy that is best for every application.

We must choose an approach based on the architecture, security requirements and operational needs."

#### Visual direction

- Registration and login flow: password hashed with bcrypt or argon2, session or token issued, protected request.
- Database table view showing hashes rather than plain passwords.
- Comparison card for session cookies and JSON Web Tokens.

#### Key concepts

| Concept | Explanation |
|---|---|
| Authentication | Verifying identity |
| Password hashing | Securely transforming passwords for storage |
| Session | A record of an authenticated interaction |
| Session cookie | Browser-held identifier for a session |
| Access token | Credential used to access protected resources |
| Refresh token | Credential used to obtain a new access token |
| Logout | Ending or invalidating an authenticated session |

#### Code demonstration

Password hashing with Argon2:

```ts
npm install argon2

import argon2 from "argon2";

async function hashPassword(password: string) {
  return argon2.hash(password);
}

async function verifyPassword(
  password: string,
  storedHash: string
) {
  return argon2.verify(storedHash, password);
}
```

Explain that the application stores the resulting hash, never the original password.

Authentication architecture exercise:

Students design the following workflow:

- User submits login credentials.
- Backend validates the request.
- Backend retrieves the user account.
- Backend verifies the password.
- Backend establishes an authenticated session.
- Browser receives the appropriate session credential.
- User accesses a protected endpoint.
- Backend verifies the session.
- User logs out and the session is invalidated.

#### Practical exercise

Build a basic registration and login service using hashed passwords and a mock user repository. Students must not store real passwords or use production accounts in this exercise.

#### Knowledge check

1. Why must passwords be hashed and not encrypted or stored as plain text?

2. What is the difference between authentication and authorisation?

3. Why should login error messages not say whether the email or the password was wrong?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. A hash is one-way, so even if the database leaks, the original passwords cannot easily be recovered. Slow, salted algorithms such as argon2 or bcrypt resist guessing.
2. Authentication confirms who the user is. Authorisation decides what that user is allowed to do.
3. It would let attackers find out which email addresses have accounts.

**Competency:** `BACKEND_AUTHENTICATION_01`

### Lesson 12: Authorisation and Access Control

*30 minutes*

#### Learning objectives

- Distinguish authentication from authorisation.
- Understand role-based access control.
- Understand resource ownership.
- Implement permission checks.
- Understand least privilege.

#### Narrated lecture script

"Authentication tells us who a user is.

Authorisation determines what that user is allowed to do.

Imagine a business management platform with two users.

The first user is the business owner.

The second user is an employee.

Both users can sign in successfully.

However, they should not necessarily have the same permissions.

The business owner might be allowed to manage employees, view financial reports and change account settings.

An employee might only be allowed to manage customers and record transactions.

This is an example of role-based access control.

We can assign roles to users and associate permissions with those roles.

However, we must also consider ownership.

A user might be permitted to view customer records belonging to their business, but not records belonging to another business.

This is particularly important in multi-tenant applications.

The backend must verify both the user's permissions and the user's relationship with the requested resource.

Never rely on the frontend to enforce these restrictions."

#### Visual direction

- Permission matrix of roles (owner, manager, staff) against actions.
- A request from one business trying to read another business's invoice, rejected with 404 or 403.
- Middleware checking role and membership before the handler runs.

#### Example permission model

| Action | Owner | Manager | Staff |
|---|---|---|---|
| View dashboard | Yes | Yes | Limited |
| View customers | Yes | Yes | Yes |
| Create customers | Yes | Yes | Yes |
| Manage employees | Yes | Limited | No |
| View financial reports | Yes | Yes | No |
| Change business settings | Yes | No | No |

#### Code demonstration

```ts
type Role = "owner" | "manager" | "staff";

type Permission =
  | "customers:read"
  | "customers:create"
  | "employees:manage"
  | "reports:read";

const rolePermissions: Record<Role, Permission[]> = {
  owner: [
    "customers:read",
    "customers:create",
    "employees:manage",
    "reports:read"
  ],
  manager: [
    "customers:read",
    "customers:create",
    "reports:read"
  ],
  staff: [
    "customers:read",
    "customers:create"
  ]
};

function hasPermission(
  role: Role,
  permission: Permission
) {
  return rolePermissions[role].includes(permission);
}
```

Important: This example demonstrates a permission model. A production implementation must obtain the authenticated identity from a verified server-side session or token, not from a role supplied by the client.

#### Practical exercise

Build an authorisation middleware that checks permissions and prevents unauthorised access to protected endpoints.

#### Knowledge check

1. What is role-based access control?

2. What is an insecure direct object reference?

3. Why must every query in a multi-tenant system be scoped to the user's business?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Granting permissions to roles and assigning roles to users, so access is managed by role rather than per user.
2. When an API returns or changes a record by ID without checking that the user is allowed to access it.
3. Otherwise a user could read or change another business's data by changing an ID.

**Competency:** `BACKEND_AUTHORIZATION_01`

### Lesson 13: Backend Security Engineering

*35 minutes*

#### Learning objectives

- Understand common backend vulnerabilities.
- Protect sensitive information.
- Understand SQL injection.
- Understand cross-origin resource sharing.
- Understand rate limiting.
- Secure authentication and API endpoints.
- Understand security headers.

#### Narrated lecture script

"Backend security is not a feature that we add at the end of development.

It must be considered throughout the application architecture.

A backend may process passwords, personal information, financial records and confidential business information.

If these systems are poorly secured, attackers may gain access to information they should never see.

One common vulnerability is injection.

Injection occurs when an application incorrectly handles untrusted input and allows it to influence commands or queries.

Another risk is broken access control.

This happens when users can access information or perform operations they should not be permitted to access.

We must also protect against brute-force attempts, insecure configuration, leaked credentials and unsafe file handling.

Security requires several layers.

We validate inputs, authenticate users, enforce permissions, restrict access, monitor suspicious activity and protect sensitive information.

We also need to understand that security is an ongoing process rather than a one-time checklist."

Core security topics:

| Topic | What students must understand |
|---|---|
| SQL injection | Prevent unsafe query construction |
| Broken access control | Enforce permissions on the server |
| Password security | Use dedicated password hashing |
| Rate limiting | Restrict excessive requests |
| CORS | Restrict browser-based cross-origin access |
| Security headers | Apply appropriate HTTP security headers |
| Secrets management | Keep private credentials outside source code |
| Input validation | Reject invalid or unexpected data |
| Logging | Avoid recording passwords and access tokens |
| HTTPS | Protect data in transit |
| CSRF | Understand cross-site request forgery protections |
| SSRF | Understand server-side request forgery risks |

#### Visual direction

- OWASP risk cards for injection, broken access control, misconfiguration and SSRF.
- SQL injection attempt shown failing against a parameterised query.
- Response headers set by Helmet, plus a rate limiter returning 429.

#### Code demonstration

Install security middleware:

```ts
npm install express-rate-limit

import helmet from "helmet";
import rateLimit from "express-rate-limit";

app.use(helmet());

const apiLimiter = rateLimit({
  windowMs: 15 * 60 * 1000,
  limit: 100
});

app.use("/api", apiLimiter);
```

CORS configuration:

```ts
import cors from "cors";

app.use(cors({
  origin: ["https://app.example.com"],
  methods: ["GET", "POST", "PATCH", "DELETE"],
  credentials: true
}));
```

Explain that CORS is a browser access-control mechanism. It does not authenticate users or replace backend authorisation.

Security exercise:

Give students an intentionally insecure API and ask them to identify:

- Missing authorisation.
- Unvalidated input.
- Exposed error details.
- Missing rate limits.
- Unsafe query construction.
- Hardcoded secrets.
- Insecure session handling.

#### Knowledge check

1. How do parameterised queries prevent SQL injection?

2. Why add rate limiting to a login endpoint?

3. What is server-side request forgery?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. User input is sent as data separately from the SQL text, so it cannot change the structure of the query.
2. To slow down brute-force and credential-stuffing attacks.
3. When an attacker makes the server send requests to destinations they choose, such as internal services, usually through a user-supplied URL.

**Competency:** `BACKEND_SECURITY_01`

### Lesson 14: File Uploads and Storage

*25 minutes*

#### Learning objectives

- Understand multipart form data.
- Receive uploaded files.
- Validate file types and sizes.
- Understand local and object storage.
- Secure uploaded files.

#### Narrated lecture script

"Many business applications allow users to upload files.

A user might upload a company logo, customer document, invoice or product image.

The frontend collects the file and sends it to the backend.

The backend receives the file, checks whether it is acceptable and stores it.

However, file uploads introduce security risks.

A malicious user might attempt to upload an executable file, an oversized file or a file disguised as an ordinary image.

We must therefore validate uploads carefully.

We should restrict allowed file types, impose size limits and avoid trusting the original filename.

In production, uploaded files are often stored in object storage rather than directly inside the application's server directory.

The database stores metadata and a reference to the file.

The backend controls who is permitted to retrieve that file."

#### Visual direction

- Upload flow: client, validation of size and type, storage, database record with a reference.
- Rejected upload of an oversized or wrong-type file.
- Signed URL granting time-limited access to a private file.

#### Code demonstration

Install Multer:

```bash
npm install multer
npm install -D @types/multer
```

Basic upload example:

```ts
import multer from "multer";

const upload = multer({
  storage: multer.memoryStorage(),
  limits: {
    fileSize: 5 * 1024 * 1024
  },
  fileFilter: (_req, file, callback) => {
    const allowedTypes = [
      "image/jpeg",
      "image/png",
      "image/webp"
    ];

    if (!allowedTypes.includes(file.mimetype)) {
      return callback(
        new Error("Unsupported file type")
      );
    }

    callback(null, true);
  }
});

app.post(
  "/api/uploads",
  upload.single("file"),
  (_req, res) => {
    res.status(501).json({
      message: "Storage implementation required"
    });
  }
);
```

Explain that this is only a demonstration of request handling. Checking the MIME type alone is insufficient for production. File signatures, scanning, storage permissions, random object names and safe retrieval must also be considered.

#### Practical exercise

Build a secure upload endpoint for product images with file-size limits, file-type checks and metadata validation.

#### Knowledge check

1. Why should file type be checked by content, not only by extension?

2. Why store uploaded files in object storage rather than in the database?

3. Why generate a new file name for uploads instead of using the original?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Extensions are easy to fake. Checking the actual content, such as magic bytes, catches disguised files.
2. Object storage is designed for large files and is cheaper and easier to scale. The database stores metadata and a reference.
3. Original names can collide, contain unsafe characters or attempt path traversal.

**Competency:** `BACKEND_FILE_HANDLING_01`

### Lesson 15: External API Integrations

*25 minutes*

#### Learning objectives

- Understand third-party APIs.
- Make outbound HTTP requests.
- Handle external API failures.
- Understand API credentials.
- Understand timeouts and retries.
- Integrate external services safely.

#### Narrated lecture script

"Most modern applications depend on services provided by other companies.

A business application might use an external payment provider, an email delivery service, a mapping provider or a document verification service.

These systems expose APIs that allow our backend to communicate with them.

For example, when a customer makes a payment, our backend may send a request to a payment provider.

The provider processes the request and returns a response.

However, external services are outside our direct control.

They might become unavailable, respond slowly or return unexpected information.

We must design integrations to handle these conditions.

We also need to protect API credentials.

Private API keys should be stored in secure server-side configuration, never embedded inside frontend JavaScript.

A reliable integration should have timeouts, appropriate error handling and carefully designed retry behaviour."

#### Visual direction

- Sequence diagram of the backend calling a payment or email provider and handling the response.
- Timeout and retry with backoff shown on a timeline.
- Webhook arriving with a signature verified before processing.

#### Code demonstration

```ts
async function getExternalData() {
  const controller = new AbortController();

  const timeout = setTimeout(
    () => controller.abort(),
    5000
  );

  try {
    const response = await fetch(
      "https://api.example.com/data",
      {
        signal: controller.signal,
        headers: {
          Authorization:
            `Bearer ${process.env.EXTERNAL_API_KEY}`
        }
      }
    );

    if (!response.ok) {
      throw new Error(
        `External service failed: ${response.status}`
      );
    }

    return await response.json();
  } finally {
    clearTimeout(timeout);
  }
}
```

#### Practical exercise

Integrate a public test API into the business backend. Implement timeout handling, error handling and response validation.

#### Knowledge check

1. Why should external API calls have timeouts?

2. Why must webhook signatures be verified?

3. What does idempotency mean for retried requests?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Without them, a slow provider can tie up the server indefinitely and cause cascading failures.
2. Anyone can send a request to the webhook URL. The signature proves it came from the provider and was not altered.
3. Repeating the same request has the same effect as sending it once, so retries do not create duplicate payments or records.

**Competency:** `BACKEND_EXTERNAL_INTEGRATIONS_01`

### Lesson 16: Asynchronous Processing and Background Jobs

*30 minutes*

#### Learning objectives

- Understand background processing.
- Understand queues.
- Understand job workers.
- Understand retries.
- Understand scheduled tasks.
- Understand idempotency.

#### Narrated lecture script

"Not every backend operation should happen while the user is waiting for an HTTP response.

Imagine a business application that needs to send an invoice by email, generate a large report and notify several employees.

Performing all these tasks inside a single request might make the application slow.

If one task fails, it might also affect the entire operation.

A better approach is to move suitable work into background jobs.

The backend can accept a request, create a job and return a response while another worker processes the task.

A queue stores jobs until a worker is ready to process them.

Workers retrieve jobs, perform the required operations and report their results.

Queues also allow us to retry certain failures.

However, retries introduce an important problem.

A job might run more than once.

If a payment is processed twice, the consequences can be serious.

This is why we need to understand idempotency.

An idempotent operation can be repeated without causing unintended duplicate effects.

Background processing is an essential part of building scalable business applications."

Architecture visual:

- API request
- Creates a background job
- Job queue
- Stores pending work
- Worker
- Processes jobs asynchronously
- Success
- Retry / failure

Recommended technology: Redis and BullMQ as an introduction to queue-based background processing.

#### Visual direction

- Request that sends email synchronously compared with one that queues a job and responds immediately.
- Queue diagram with producer, queue, worker and retry path.
- Failed job moving to a dead-letter list after maximum attempts.

#### Practical exercise

Build a background job that generates a mock monthly business report and records its completion status.

#### Knowledge check

1. Why move slow tasks such as sending emails to background jobs?

2. What happens to a job that keeps failing?

3. Why should background jobs be idempotent?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. The API responds quickly, and the slow work happens separately, with retries if it fails.
2. After a maximum number of retries, it is moved to a failed or dead-letter list for investigation instead of retrying forever.
3. Jobs can run more than once after retries or crashes, and they must not cause duplicate effects.

**Competency:** `BACKEND_BACKGROUND_JOBS_01`

### Lesson 17: API Documentation and Versioning

*25 minutes*

#### Learning objectives

- Understand API documentation.
- Understand OpenAPI.
- Document endpoints.
- Understand request and response schemas.
- Understand API versioning.
- Test documented endpoints.

#### Narrated lecture script

"An API is only useful to other developers if they understand how to use it.

Imagine joining a project with 100 endpoints and no documentation.

You would need to inspect the source code to discover what every endpoint expects and what it returns.

This wastes time and creates unnecessary mistakes.

API documentation solves this problem.

OpenAPI is a standard specification for describing HTTP APIs.

It allows developers to document endpoints, request parameters, authentication requirements and response structures.

Tools such as Swagger UI can turn this documentation into an interactive interface.

API versioning is another important concept.

When an API changes, existing clients may depend on its previous behaviour.

Versioning helps us introduce changes while managing compatibility with older clients.

We will document our business management API using OpenAPI and introduce a versioned route structure."

#### Visual direction

- OpenAPI document rendered as interactive documentation with a live try-it request.
- Versioned routes /v1 and /v2 serving different response shapes.
- Changelog entry announcing a deprecation with a timeline.

#### Code demonstration

Example endpoint:

```http
GET /api/v1/customers
```

Example OpenAPI fragment:

```yaml
openapi: 3.0.3

info:
  title: Business Management API
  version: 1.0.0

paths:
  /api/v1/customers:
    get:
      summary: Retrieve customers
      responses:
        "200":
          description: Customers retrieved
        "401":
          description: Authentication required
```

#### Practical exercise

Document the customer, product and transaction endpoints. Include request schemas, response schemas and error responses.

#### Knowledge check

1. What is OpenAPI used for?

2. What is a breaking change in an API?

3. Why version an API?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Describing an API's endpoints, parameters, request and response formats in a standard machine-readable document from which documentation, clients and tests can be generated.
2. A change that can make existing clients fail, such as removing a field, renaming an endpoint or making an optional field required.
3. So clients can keep using an older version while they migrate after a breaking change.

**Competency:** `BACKEND_API_DOCUMENTATION_01`

### Lesson 18: Backend Testing and Debugging

*30 minutes*

#### Learning objectives

- Understand unit testing.
- Understand integration testing.
- Test HTTP endpoints.
- Mock dependencies.
- Debug backend failures.
- Understand test coverage limitations.

#### Narrated lecture script

"Backend applications often handle important business operations.

We cannot rely on manually testing every endpoint whenever we make a change.

Automated tests allow us to verify that our application behaves as expected.

Unit tests examine small pieces of functionality.

For example, we might test whether a service correctly calculates a transaction total.

Integration tests examine how multiple parts of the application work together.

For example, we might send an HTTP request to a customer endpoint and verify the response.

We can also test authentication, validation and permission checks.

Testing helps us detect regressions.

A regression happens when a change accidentally breaks functionality that previously worked.

We should also understand that code coverage is not the same as quality.

An application can have high test coverage while still containing incorrect business logic or security weaknesses.

Good tests should verify meaningful behaviour."

#### Visual direction

- Test pyramid for the API: many service unit tests, fewer endpoint tests, a few end-to-end tests.
- Vitest and Supertest run showing a passing endpoint test.
- Debugger paused on a breakpoint in a route handler with variables inspected.

#### Code demonstration

#### Example with Vitest and Supertest

```ts
import request from "supertest";
import { describe, it, expect } from "vitest";
import { app } from "../src/app.js";

describe("Health endpoint", () => {
  it("returns a healthy response", async () => {
    const response = await request(app)
      .get("/health");

    expect(response.status).toBe(200);
    expect(response.body.status).toBe("healthy");
  });
});
```

The application should export app separately from the code that starts the server. This makes it possible to test without binding to a production port.

#### Practical exercise

Write automated tests for:

- Customer creation.
- Customer retrieval.
- Invalid customer data.
- Missing records.
- Unauthenticated access.
- Insufficient permissions.
- Unexpected server errors.

#### Knowledge check

1. What does Supertest allow you to do?

2. Why should tests use a separate test database?

3. Name three cases an endpoint test should cover.

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Send HTTP requests to the application in tests without starting a real network server, and assert on the responses.
2. Tests create and delete data. A separate database keeps them isolated and repeatable, and protects real data.
3. A successful request, invalid input and an unauthorised or forbidden request, plus not found where it applies.

**Competency:** `BACKEND_TESTING_01`

### Lesson 19: Backend Architecture and Production Readiness

*30 minutes*

#### Learning objectives

- Understand backend maintainability.
- Understand environment configuration.
- Understand graceful shutdown.
- Understand health checks.
- Understand database connection management.
- Understand production logging.
- Understand backend scalability.

#### Narrated lecture script

"Building an API that works on your computer is an important achievement.

However, a production backend must be prepared to operate reliably in a real environment.

We need to understand the difference between development and production configuration.

Development environments are designed for debugging and rapid changes.

Production environments must protect sensitive information, handle real users and recover from failures.

Configuration should be managed through environment variables or an appropriate secrets management system.

We should also implement health checks.

A health endpoint allows infrastructure and monitoring systems to determine whether an application is responding.

Graceful shutdown is another important concept.

When a server is being restarted or stopped, it should stop accepting new work and allow existing requests or connections to finish where practical.

We must also understand logging, monitoring and resource management.

A production application is not complete simply because it can return a successful HTTP response.

It must also be observable, maintainable and operationally reliable."

#### Visual direction

- Production readiness checklist covering configuration, health checks, logging, error handling and graceful shutdown.
- Health endpoint returning status and dependency checks.
- Configuration loaded and validated at start-up, failing fast on a missing variable.

#### Code demonstration

Graceful shutdown:

```ts
const server = app.listen(3000);

async function shutdown() {
  console.log("Shutting down server");

  server.close(async () => {
    // Close database and other resources here.
    process.exit(0);
  });
}

process.on("SIGTERM", shutdown);
process.on("SIGINT", shutdown);
```

Production readiness checklist:

- No hardcoded secrets.
- Environment configuration validated at startup.
- Appropriate HTTP security headers.
- Authentication and authorisation enforced.
- Input validation on all relevant endpoints.
- Centralised error handling.
- Structured logging.
- Health checks.
- Graceful shutdown.
- Database connection lifecycle planned.
- Rate limiting where appropriate.
- Automated tests.
- API documentation.
- Backup and recovery considerations.

#### Practical exercise

Review a backend application against the production readiness checklist and correct identified problems.

#### Knowledge check

1. Why should configuration be validated when the application starts?

2. What is a health check endpoint used for?

3. What is graceful shutdown?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. A missing or invalid setting causes a clear failure immediately, rather than an obscure error later while serving users.
2. Load balancers, orchestrators and monitoring use it to confirm the application is running and able to serve requests.
3. On a stop signal, the application stops accepting new requests, finishes in-flight work and closes connections before exiting.

**Competency:** `BACKEND_PRODUCTION_READINESS_01`

### Lesson 20: Final Project: Business Management API

*Major practical assessment*

Project duration: 4-6 days of focused work, approximately 15-20 hours.

#### Visual direction

- Opening shot of the API documentation with the full endpoint list.
- Request walkthrough in an API client: register, log in, create customer, create invoice, report.
- Test suite and coverage summary on screen as the final check.

#### Project objective

Build the backend that powers the Business Management Dashboard created in Module 04.

The fictional company, Operandi Business Systems, needs a backend application that allows business owners and employees to manage customers, products, inventory and transactions.

Students must implement the API, business logic, authentication, permissions, validation, error handling and automated tests.

#### Required technology stack

| Technology | Purpose |
|---|---|
| Node.js | JavaScript runtime |
| TypeScript | Programming language |
| Express | Backend framework |
| Zod | Input validation |
| Argon2 | Password hashing |
| Vitest | Testing |
| Supertest | HTTP endpoint testing |
| OpenAPI | API documentation |
| Git/GitHub | Version control |

Module 06 will introduce PostgreSQL and database integration. Therefore, students can use a repository abstraction with an in-memory implementation for this assessment. The architecture must make it possible to replace that implementation with a real database without rewriting the controllers and business logic.

#### Required API sections

| # | Section | Responsibilities |
|---|---|---|
| 1 | Customer management | Create, retrieve, update, search and delete customers. |
| 2 | Products and inventory | Manage products, categories, stock quantities and product status. |
| 3 | Transactions | Record transactions, retrieve transaction history and filter records. |
| 4 | Business reporting | Provide revenue summaries, transaction totals and reporting data. |
| 5 | Authentication and permissions | Registration, login, logout, authenticated sessions and role-based permissions. |

#### Required API endpoints

All endpoints should use the /api/v1 prefix.

| Method | Endpoint | Function |
|---|---|---|
| POST | /auth/register | Register account |
| POST | /auth/login | Authenticate user |
| POST | /auth/logout | End session |
| GET | /auth/me | Retrieve current user |
| GET | /customers | List customers |
| POST | /customers | Create customer |
| GET | /customers/:id | Retrieve customer |
| PATCH | /customers/:id | Update customer |
| DELETE | /customers/:id | Delete customer |
| GET | /products | List products |
| POST | /products | Create product |
| PATCH | /products/:id | Update product |
| DELETE | /products/:id | Delete product |
| GET | /transactions | List transactions |
| POST | /transactions | Create transaction |
| GET | /reports/summary | Retrieve business summary |
| GET | /health | Application health check |

#### Functional requirements

Students must implement:

- Structured route, controller and service architecture.
- Consistent JSON responses.
- Input validation on all relevant endpoints.
- Centralised error handling.
- Customer CRUD operations.
- Product CRUD operations.
- Transaction creation and retrieval.
- Pagination and filtering.
- Password hashing.
- Authentication.
- Role-based authorisation.
- Business ownership checks.
- Rate limiting.
- Secure environment configuration.
- Automated endpoint tests.
- API documentation.
- Logging and health checks.
- Important business rules
- The project should introduce students to business logic rather than simply accepting and storing data.

For example:

- A transaction must reference an existing customer.
- A transaction must contain valid line items.
- Quantities must be positive.
- Monetary amounts must be validated.
- Inventory must not become negative through an invalid stock operation.
- A user must not access another business's records.
- An employee must not perform administrative operations without permission.
- Deleted or archived records must be handled consistently.

For financial calculations, students should use integer values in the smallest currency unit, such as cents, or a suitable decimal arithmetic library. They should not rely on ordinary floating-point arithmetic for exact monetary calculations.

#### Suggested project architecture

```text
src/
  config/
    environment.ts

  routes/
    auth.routes.ts
    customer.routes.ts
    product.routes.ts
    transaction.routes.ts
    report.routes.ts

  controllers/
    auth.controller.ts
    customer.controller.ts
    product.controller.ts
    transaction.controller.ts

  services/
    auth.service.ts
    customer.service.ts
    product.service.ts
    transaction.service.ts

  repositories/
    customer.repository.ts
    product.repository.ts
    transaction.repository.ts
    user.repository.ts

  middleware/
    authentication.ts
    authorization.ts
    validation.ts
    error-handler.ts
    request-logger.ts

  schemas/
    auth.schema.ts
    customer.schema.ts
    product.schema.ts
    transaction.schema.ts

  types/
    user.ts
    customer.ts
    product.ts
    transaction.ts

  tests/
    auth.test.ts
    customer.test.ts
    product.test.ts
    transaction.test.ts

  app.ts
  server.ts
```

This architecture is intentionally structured for the next module. In Module 06, students will replace the in-memory repository implementations with PostgreSQL-backed repositories.

## 5. Final assessment rubric

Total: 100 marks.

| Assessment area | Marks |
|---|---|
| Node.js and TypeScript fundamentals | 10 |
| REST API design and HTTP correctness | 10 |
| Routes, controllers and services | 10 |
| CRUD operations and business logic | 15 |
| Validation and error handling | 10 |
| Authentication and password security | 10 |
| Authorisation and data ownership | 10 |
| API security | 5 |
| Automated testing and debugging | 10 |
| Documentation and production readiness | 5 |
| Technical explanation and code quality | 5 |

#### Pass requirements

- Minimum overall mark: 70%.
- Customer and product CRUD functionality must work.
- Authentication and authorisation must work.
- Business ownership restrictions must be demonstrated.
- Automated tests must pass.
- The student must explain their architecture and business logic.
- A student must not pass merely because their endpoints return successful responses. The system must enforce the intended rules.

## 6. Automated assessment scenarios

| Test | Expected result |
|---|---|
| Server startup | Application starts successfully |
| Health endpoint | Returns healthy status |
| Registration | Valid user can register |
| Password security | Password is not stored as plaintext |
| Login | Valid credentials authenticate |
| Invalid login | Incorrect credentials are rejected |
| Customer creation | Valid customer is created |
| Customer validation | Invalid input is rejected |
| Customer retrieval | Correct record is returned |
| Product creation | Product is created |
| Inventory validation | Invalid stock values are rejected |
| Transaction creation | Valid transaction is recorded |
| Missing customer | Invalid customer reference is rejected |
| Pagination | Correct page of records is returned |
| Authentication | Protected routes reject unauthenticated requests |
| Authorisation | Restricted operations reject unauthorised users |
| Tenant isolation | One business cannot access another's records |
| Rate limiting | Excessive requests are restricted |
| Error handling | Unexpected errors do not expose internal details |
| API documentation | Required endpoints are documented |

Additional assessment requirement: Test ID manipulation. A student should attempt to access another business's customer record by changing the record identifier in the request. The backend must still enforce ownership restrictions.

## 7. Examination

**Format:** 60 marks, 90 minutes.

| Section | Assessment | Marks |
|---|---|---|
| A | Node.js and TypeScript | 10 |
| B | HTTP and REST API design | 10 |
| C | Controllers, services and middleware | 10 |
| D | Authentication and authorisation | 10 |
| E | Security and validation | 10 |
| F | Debugging and backend code interpretation | 10 |
| Total |  | 60 |

Suggested pass mark: 70%.

The examination should include practical code interpretation rather than relying entirely on memorised definitions.

## 8. Competency framework

| Competency ID | Demonstrated ability |
|---|---|
| BACKEND_ARCHITECTURE_01 | Explain client-server architecture |
| NODEJS_FUNDAMENTALS_01 | Understand Node.js runtime behaviour |
| NODEJS_TYPESCRIPT_SETUP_01 | Create a TypeScript backend |
| HTTP_FUNDAMENTALS_01 | Understand HTTP requests and responses |
| REST_API_DESIGN_01 | Design RESTful endpoints |
| BACKEND_LAYERED_ARCHITECTURE_01 | Separate routes, controllers and services |
| BACKEND_MIDDLEWARE_01 | Implement middleware |
| BACKEND_VALIDATION_01 | Validate incoming data |
| BACKEND_ERROR_HANDLING_01 | Implement centralised error handling |
| BACKEND_CRUD_01 | Build CRUD APIs |
| BACKEND_AUTHENTICATION_01 | Implement authentication |
| BACKEND_AUTHORIZATION_01 | Enforce permissions |
| BACKEND_SECURITY_01 | Apply backend security practices |
| BACKEND_FILE_HANDLING_01 | Handle file uploads |
| BACKEND_EXTERNAL_INTEGRATIONS_01 | Integrate external APIs |
| BACKEND_BACKGROUND_JOBS_01 | Implement asynchronous jobs |
| BACKEND_API_DOCUMENTATION_01 | Document APIs |
| BACKEND_TESTING_01 | Write backend tests |
| BACKEND_PRODUCTION_READINESS_01 | Prepare backend applications for production |
| MODULE_05_PROJECT | Build a complete business management API |

Use the same three competency states:

- Not demonstrated.
- Developing.
- Competent.

Students should demonstrate each competency through exercises, code submissions, tests or practical assessments.

## 9. AI tutor integration

The backend tutor must help students understand not only how to write code, but also why backend systems are designed in particular ways.

#### Example interactions

Student: "Why do we need controllers and services? Can't I just put everything inside the route?"

AI tutor: "You can technically implement an endpoint inside a route handler, particularly for a small application. However, separating controllers and services helps prevent HTTP handling from becoming mixed with business logic. Let's examine what happens when you need to reuse the same customer-creation logic from two different endpoints."

Student: "Why isn't hiding an administrator button enough to protect a page?"

AI tutor: "Because the browser is controlled by the user. They can modify frontend code or send requests directly to your backend. Your server must independently verify the user's identity and permissions before performing the operation."

Student: "Why do we need background jobs?"

AI tutor: "Some operations take too long to complete during a normal HTTP request. A background job lets the application accept the work and process it separately. Let's compare sending an email synchronously with placing an email task into a queue."

#### Required AI tutor capabilities

- Explain backend concepts at different difficulty levels.
- Analyse TypeScript errors.
- Debug HTTP requests and responses.
- Explain architectural decisions.
- Review API endpoint design.
- Identify insecure implementation patterns.
- Explain authentication and authorisation failures.
- Generate additional coding exercises.
- Evaluate submitted backend code.
- Test student understanding through follow-up questions.

Assessment integrity: The AI tutor should provide hints and explanations during learning exercises. During independent examinations, it should not provide answers or complete assessed work.

## 10. Content production requirements

The academy should produce five reusable interactive teaching assets.

- **HTTP request visualiser:** Show how requests, headers, bodies and responses move between client and server.
- **Backend request pipeline:** Animate routing, middleware, controllers, services and repositories.
- **Authentication and permission visualiser:** Demonstrate login, session verification, roles and permission checks.
- **API operations playground:** Allow students to experiment with GET, POST, PATCH and DELETE requests.
- **Background job visualiser:** Show jobs entering queues, being processed, retried and completed.

Continue using the established production pipeline:

- Original lesson script.
- The instructor's cloned voice.
- Narration refinement and audio processing.
- Original diagrams and animations.
- Real code demonstrations.
- Remotion video composition.
- FFmpeg processing.
- Captions and lesson references.
- Technical quality review.
- Publication.
- The voice engine and AI visual tools are specified in the platform document (file 11, section 3).

## 11. Module completion criteria

Students must:

- Complete all 20 lessons.
- Pass the knowledge checks.
- Demonstrate the required backend competencies.
- Build a functional REST API.
- Implement CRUD operations.
- Implement authentication.
- Implement authorisation.
- Demonstrate business ownership restrictions.
- Complete automated tests.
- Document the API.
- Pass the practical assessment.
- Pass the examination.
- Explain their implementation.

## 12. Transition to Module 06

Module 06: Databases and Data Engineering Foundations

The next challenge: making business information persistent, structured and reliable.

The backend currently processes information, but the project uses an in-memory repository for its practical assessment.

When the server restarts, that temporary information disappears.

Real business applications need a database.

Module 06 introduces:

- Database fundamentals.
- Relational database architecture.
- PostgreSQL.
- SQL queries.
- Tables, columns and data types.
- Primary and foreign keys.
- Relationships and joins.
- Database normalisation.
- Database integration with Node.js.
- Drizzle ORM and migrations.
- Transactions and ACID.
- Indexing and query performance.
- Database security and backups.

#### Major project

Design and implement the PostgreSQL database powering the Business Management Platform.

At the end of Module 06, students will have the three fundamental layers of a full-stack application:

| Layer | Built in |
|---|---|
| Frontend | Module 04 |
| Backend | Module 05 |
| Database | Module 06 |

Programme progress: Five of eight Software Engineering modules will be complete after this module. Modules 07 and 08 will then focus on professional engineering practices and production deployment, followed by the full-stack capstone.
