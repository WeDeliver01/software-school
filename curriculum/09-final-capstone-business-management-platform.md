# Final Capstone: Business Management Platform

*Programme A final assessment · 6-8 weeks suggested · Advanced beginner / intermediate · Individual project*

The capstone brings together all eight modules. Students must demonstrate that they can independently plan, design, build, test, secure, deploy and document a complete software application.

## 1. Project brief

Build a business management platform for a fictional small business.

The application should allow a business to manage its customers, products, inventory, sales and basic financial reporting.

Students should treat this as a real software engineering assignment, not simply a frontend exercise.

They must make technical decisions, document those decisions, implement the application and demonstrate that it works.

The project should be sufficiently realistic to showcase in a portfolio or discuss during a junior developer job interview.

## 2. Required technology stack

| Layer | Technology |
|---|---|
| Frontend framework | React and Next.js |
| Programming language | TypeScript |
| Styling | CSS or a suitable component styling system |
| Backend | Node.js and TypeScript |
| API | REST |
| Database | PostgreSQL |
| ORM | Drizzle ORM |
| Version control | Git and GitHub |
| Unit testing | Vitest |
| Frontend testing | React Testing Library |
| Browser testing | Playwright |
| Containerisation | Docker and Docker Compose |
| Reverse proxy | Nginx |
| CI/CD | GitHub Actions |
| Hosting | Linux VPS or equivalent cloud environment |

Students may use additional libraries where justified, but should explain why they chose them.

## 3. Application modules

#### Feature area A: Authentication and business access

Users should be able to:

- Register an account.
- Sign in and sign out.
- View their account details.
- Access protected application pages.
- Manage their business profile.
- Invite or manage business members if this is included in their design.

The backend must enforce authentication and authorisation.

Students must understand the difference between a user being signed in and a user having permission to access a particular business.

#### Feature area B: Dashboard

The dashboard should provide a summary of business activity.

Required information:

- Total customers.
- Total products.
- Total sales.
- Total transaction value.
- Recent transactions.
- Low-stock products.

Dashboard figures must be derived from database records rather than hardcoded values.

#### Feature area C: Customer management

Users should be able to:

- Create customers.
- View customers.
- Edit customer details.
- Delete or archive customers.
- Search customers.
- Filter and paginate customer records.

Validation should be applied on both the frontend and backend.

#### Feature area D: Product and inventory management

Users should be able to:

- Create products.
- Edit product information.
- Categorise products.
- Set selling prices.
- Record stock quantities.
- View inventory history.
- Identify low-stock products.

Inventory changes should be recorded as movements rather than simply overwriting stock quantities without an audit trail.

#### Feature area E: Sales and transactions

Users should be able to:

- Create a transaction.
- Select a customer.
- Add products.
- Specify quantities.
- Calculate line totals.
- Calculate transaction totals.
- Record payment status.
- View transaction history.

Financial calculations must be handled carefully.

Use appropriate decimal precision, such as PostgreSQL NUMERIC or integer minor units, rather than relying on floating-point arithmetic for monetary values.

Transaction creation and related inventory changes should be handled consistently using database transactions.

#### Feature area F: Reports

The application should provide:

- Sales summaries.
- Customer summaries.
- Product performance.
- Inventory summaries.
- Transaction history.

Students should use SQL aggregation and appropriate database queries rather than loading every record into the frontend and calculating all reports there.

#### Feature area G: API integration

Students must demonstrate at least one external API integration.

Examples include:

- A currency conversion service.
- A public address or location service.
- An external business information API.

The integration must handle errors, timeouts and unavailable services.

No real payment integration is required for the capstone.

#### Feature area H: Production deployment

The completed application must be deployed and accessible through a configured domain or approved deployment environment.

It must include:

- Production frontend.
- Production backend.
- PostgreSQL database.
- Docker configuration.
- HTTPS.
- CI/CD.
- Application logs.
- Database backup and restoration instructions.

## 4. Database design requirements

Students should produce a relational database design that supports their application.

Suggested tables:

| Table | Purpose |
|---|---|
| businesses | Business profiles |
| users | User accounts |
| business_members | Business membership |
| roles | Access roles |
| customers | Customer records |
| product_categories | Product categories |
| products | Product records |
| inventory_movements | Stock history |
| transactions | Sales transactions |
| transaction_items | Products in each transaction |
| audit_logs | Important recorded activities |

This is a suggested design, not a rigid schema that every student must copy.

The student should explain their relationships, constraints and design decisions.

Multi-tenant security requirement: A business must not be able to access another business's records. The backend must derive business access from verified user membership, not trust a business ID supplied by the browser.

PostgreSQL Row-Level Security may provide an additional defensive layer, but it does not replace correct application authorisation.

## 5. Required software engineering practices

The capstone must demonstrate the professional practices taught in Modules 01-08.

| Area | Requirement |
|---|---|
| Requirements | Written requirements and acceptance criteria |
| Architecture | Architecture diagram and technical decisions |
| Git | Meaningful commits and branches |
| Code quality | Readable, maintainable code |
| Backend | Separation of concerns |
| Database | Relational schema and migrations |
| Security | Authentication, authorisation and validation |
| Testing | Unit, integration and E2E tests |
| Debugging | Evidence of diagnosing and resolving defects |
| Performance | At least one measured improvement |
| Documentation | Complete README and API documentation |
| Deployment | Working production deployment |
| Recovery | Demonstrated database restoration |

## 6. Final capstone assessment rubric

Total: 100 marks.

| Assessment area | Marks |
|---|---|
| Requirements and planning | 5 |
| Architecture and technical decisions | 10 |
| Frontend functionality and UX | 10 |
| Backend and API engineering | 10 |
| Database design and implementation | 15 |
| Business functionality | 15 |
| Security and data isolation | 10 |
| Automated testing | 10 |
| Deployment and production readiness | 5 |
| Documentation | 5 |
| Independent code explanation | 5 |
| Total | 100 |

Suggested pass mark: 70%.

Mandatory minimums:

- Functional authentication and access control.
- Correct business data isolation.
- Working customer, product and transaction functionality.
- Correct transaction calculations.
- Database integrity.
- Automated tests for critical business logic.
- No exposed secrets.
- Successful deployment.
- Independent explanation of the submitted code.

A student who scores 80% overall but fails a critical security requirement should not automatically pass.

## 7. Final practical demonstration

Each student must demonstrate their application to the assessment system.

The demonstration should include:

1. Explaining the architecture.
2. Registering or signing in.
3. Creating a customer.
4. Creating a product.
5. Recording inventory.
6. Creating a transaction.
7. Demonstrating the resulting dashboard figures.
8. Demonstrating business data isolation.
9. Running automated tests.
10. Explaining a technical decision.
11. Diagnosing a controlled defect.
12. Demonstrating the production deployment.

The assessment system should also introduce a small modification task based on the student's own code.

For example, the student might be asked to add a new field to a customer record, update the validation and explain which tests should change.

This helps distinguish genuine engineering understanding from simply submitting AI-generated code.

## 8. Capstone competency framework

The capstone should verify that students can combine competencies from the entire programme.

| Competency | Evidence |
|---|---|
| CAPSTONE_REQUIREMENTS | Requirements and acceptance criteria |
| CAPSTONE_ARCHITECTURE | Architecture diagrams and ADRs |
| CAPSTONE_FRONTEND | Functional React/Next.js application |
| CAPSTONE_BACKEND | Working API and business logic |
| CAPSTONE_DATABASE | Relational database and migrations |
| CAPSTONE_AUTHENTICATION | Secure authentication |
| CAPSTONE_AUTHORIZATION | Correct access control |
| CAPSTONE_BUSINESS_LOGIC | Correct business operations |
| CAPSTONE_TESTING | Automated test suite |
| CAPSTONE_SECURITY | Security assessment |
| CAPSTONE_PERFORMANCE | Measured performance improvement |
| CAPSTONE_DEPLOYMENT | Working production deployment |
| CAPSTONE_DOCUMENTATION | Complete technical documentation |
| CAPSTONE_INDEPENDENT_MASTERY | Successful technical explanation and modification |

## 9. AI tutor behaviour during the capstone

The AI tutor should change its behaviour as the student progresses.

It should act as a technical mentor rather than an automatic project generator.

#### Planning stage

- Challenge unclear requirements.
- Help evaluate architectural alternatives.
- Identify missing technical decisions.
- Explain trade-offs.

#### Development stage

- Explain unfamiliar errors.
- Provide debugging hints.
- Review submitted code.
- Suggest tests.
- Explain framework behaviour.

#### Testing stage

- Identify missing test coverage.
- Generate additional test scenarios.
- Help interpret failed tests.
- Challenge assumptions about correctness.

#### Deployment stage

- Explain deployment failures.
- Help interpret logs.
- Review configurations.
- Guide students through recovery procedures.

#### Final assessment

- Ask students to explain their code.
- Introduce controlled modifications.
- Check whether students can independently reason about their implementation.
- Evaluate project evidence against the rubric.

The AI tutor must not automatically mark a project as competent because its code appears technically sophisticated.
