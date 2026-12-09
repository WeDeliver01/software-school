# Module 06: Databases and Data Engineering Foundations

*Software Engineering Academy · Programme A: Software Engineering*
*Curriculum specification · Intermediate · 4 weeks · 20 lessons*

## 1. Module overview

| Attribute | Specification |
|---|---|
| Duration | 4 weeks |
| Estimated workload | 8-10 hours per week |
| Lessons | 20 |
| Level | Intermediate |
| Prerequisites | Modules 01-05 |
| Main technologies | PostgreSQL, SQL, Drizzle ORM, TypeScript |
| Assessment | Business Management Platform database |

Module objective: Teach students how to design, build, query, secure and maintain relational databases.

In Module 05, students built a backend API for a business management platform. The application could process customer records, products and transactions, but its temporary in-memory repository did not provide permanent storage.

Now students will build the database layer.

They will learn how to structure information, connect related records, retrieve data efficiently and protect data integrity.

The central technology will be PostgreSQL, a widely used relational database system.

We will introduce SQL before introducing an ORM. Students must understand what the database is doing rather than relying on an ORM to hide the underlying operations.

Technical direction:

- PostgreSQL as the relational database.
- SQL as the primary query language.
- Drizzle ORM for TypeScript application integration.
- Database migrations for controlled schema changes.
- Docker for running a local PostgreSQL development environment.

## 2. Learning outcomes

By the end of this module, students should be able to:

- Explain what databases are and why applications need them.
- Distinguish relational and non-relational databases.
- Understand tables, rows, columns and data types.
- Design relational database schemas.
- Write SQL queries.
- Create, retrieve, update and delete records.
- Understand primary and foreign keys.
- Establish one-to-one, one-to-many and many-to-many relationships.
- Use SQL joins.
- Filter, sort and aggregate records.
- Understand database normalisation.
- Design a PostgreSQL database.
- Connect a Node.js application to PostgreSQL.
- Use Drizzle ORM and migrations.
- Understand database transactions and ACID properties.
- Understand indexes and query performance.
- Apply database security practices.
- Understand backups and recovery.
- Debug database-related application problems.
- Build a complete database layer for a business application.

## 3. Curriculum structure

| # | Lesson | Main subject |
|---|---|---|
| 01 | Introduction to Databases | Database fundamentals |
| 02 | Relational Database Architecture | Tables and relationships |
| 03 | Introduction to SQL | Query language |
| 04 | Creating Databases and Tables | Schema creation |
| 05 | Data Types and Constraints | Data integrity |
| 06 | CRUD Operations with SQL | Data manipulation |
| 07 | Filtering, Sorting and Pagination | Data retrieval |
| 08 | Primary Keys and Foreign Keys | Relationships |
| 09 | SQL Joins | Combining information |
| 10 | Aggregation and Reporting | Business intelligence |
| 11 | Database Normalisation | Database design |
| 12 | Introduction to PostgreSQL | Practical database engineering |
| 13 | PostgreSQL Administration Fundamentals | Database management |
| 14 | Connecting Node.js to PostgreSQL | Application integration |
| 15 | Drizzle ORM and Database Migrations | TypeScript data access |
| 16 | Transactions and ACID | Data consistency |
| 17 | Indexing and Query Performance | Optimisation |
| 18 | Database Security and Backups | Data protection |
| 19 | Database Architecture and Troubleshooting | Reliability |
| 20 | Final Project: Business Management Database | Practical engineering |

## 4. Detailed lesson development

### Lesson 01: Introduction to Databases

*15 minutes*

#### Learning objectives

- Understand what a database is.
- Understand why applications need databases.
- Distinguish temporary memory from persistent storage.
- Identify common database use cases.

#### Narrated lecture script

"Almost every modern software application needs to store information.

Consider a business management application.

A business owner might have hundreds of customers, thousands of products and years of transaction records.

Where should all this information live?

We could store it in variables inside our application, but there is a problem.

When the application stops running, information stored in ordinary application memory is lost.

We need a system designed to store information persistently.

That system is called a database.

A database allows an application to save, retrieve, update and delete information.

It also provides ways to organise information, connect related records and control access.

There are different types of databases.

Some organise information into tables with clearly defined relationships. These are relational databases.

Others use different structures, such as documents, key-value pairs or graph relationships.

Throughout this module, we will focus on relational databases because they are particularly useful for structured business information.

We will use PostgreSQL to build the database for our business management application."

#### Visual storyboard

**Temporary memory versus persistent storage**

| Application memory | Database |
|---|---|
| Temporary data | Persistent data |
| Lost when process ends | Stored beyond process lifetime |

#### Code demonstration

```javascript
const customer = {
  name: "Sarah",
  email: "sarah@example.com"
};

// Exists only in application memory.
console.log(customer);
```

Explain that printing an object does not persist it. A database provides durable storage.

#### Practical exercise

Identify 15 types of information that a small business might need to store. Group them into logical categories.

#### Knowledge check

1. What is the primary purpose of a database?

2. What is the difference between temporary memory and persistent storage?

3. Why might a business need a relational database?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. To store data persistently and in an organised way so it can be retrieved, updated and protected reliably by many users at once.
2. Temporary memory (RAM) loses its contents when a program stops or the machine restarts. Persistent storage keeps data until it is deliberately changed or deleted.
3. Business data is related (customers, invoices, payments), and a relational database enforces those relationships, keeps data consistent with constraints and transactions, and answers questions with SQL.

**Competency:** `DATABASE_FUNDAMENTALS_01`

### Lesson 02: Relational Database Architecture

*20 minutes*

#### Learning objectives

- Understand relational databases.
- Understand tables, rows and columns.
- Understand records and fields.
- Understand how tables relate to each other.
- Read a basic database schema.

#### Narrated lecture script

"A relational database organises information into tables.

A table represents a particular type of information.

For example, a business management application might have a customers table, a products table and a transactions table.

Each table contains columns that describe the information being stored.

The customers table might contain an identifier, a name, an email address and a phone number.

Each individual customer is represented by a row.

A row is also commonly called a record.

The relationship between tables is what makes a relational database particularly useful.

A transaction can refer to a customer using that customer's unique identifier.

This allows us to connect a transaction to the person who made the purchase without repeatedly storing all of that person's details.

Instead of treating information as isolated lists, we create a structured system in which records can reference one another."

#### Visual example

**Customers table**

| id | name | email |
|---|---|---|
| 1 | Sarah | sarah@example.com |
| 2 | David | david@example.com |

**Transactions table**

| id | customer_id | amount |
|---|---|---|
| 101 | 1 | R500 |
| 102 | 2 | R250 |

The customer_id column connects each transaction to a customer.

#### Practical exercise

Design three tables for a simple business: customers, products and transactions. Identify the columns each table needs.

#### Knowledge check

1. What is the difference between a table, a row and a column?

2. What is a primary key?

3. Why does a relational database separate data into several related tables?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. A table stores one kind of entity. Each row is one record, and each column is one attribute of every record.
2. A column, or set of columns, whose value uniquely identifies each row in a table.
3. To avoid duplication and inconsistency. Each fact is stored once and linked through keys.

**Competency:** `RELATIONAL_DATABASES_01`

### Lesson 03: Introduction to SQL

*20 minutes*

#### Learning objectives

- Understand SQL.
- Understand SQL statements.
- Retrieve records.
- Select individual columns.
- Understand basic query structure.

#### Narrated lecture script

"SQL stands for Structured Query Language.

It is the language commonly used to communicate with relational databases.

When we want to retrieve information, we write a query.

When we want to create a table, we use a database definition statement.

When we want to insert, update or delete information, we use data manipulation statements.

SQL is important because it allows developers to interact directly with databases.

Even when we use an ORM such as Drizzle, the database operations ultimately need to be translated into SQL.

Understanding SQL means we can inspect queries, identify performance problems and understand what our application is actually asking the database to do."

#### Visual direction

- psql session running SELECT queries on a customers table, with results appearing as a grid.
- The same query rewritten from SELECT * to named columns, with the result narrowing.
- Anatomy labels on a query: SELECT list, FROM, WHERE, ORDER BY.

#### Code demonstration

```sql
SELECT *
FROM customers;
```

Explain:

```sql
SELECT specifies which columns to retrieve.

* means all columns.

FROM identifies the table.
```

Select specific columns:

```sql
SELECT name, email
FROM customers;
```

Retrieve one record:

```sql
SELECT *
FROM customers
WHERE id = 1;
```

#### Practical exercise

Write five SQL queries to retrieve different information from a sample customers table.

#### Knowledge check

1. What is the difference between SELECT * and selecting individual columns?

2. In what order does the database logically process FROM, WHERE and SELECT?

3. Do SQL keywords have to be written in uppercase?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. SELECT * returns every column, which wastes bandwidth, can expose data and breaks when columns change. Selecting named columns returns only what is needed and makes the query's intent clear.
2. FROM first, then WHERE, then SELECT. This is why a column alias defined in SELECT cannot be used in WHERE.
3. No. Keywords are case-insensitive. Uppercase is a convention that makes queries easier to read.

**Competency:** `SQL_FUNDAMENTALS_01`

### Lesson 04: Creating Databases and Tables

*25 minutes*

#### Learning objectives

- Create a database.
- Create tables.
- Understand table schemas.
- Define columns.
- Understand database structure.

#### Narrated lecture script

"Before we can store information, we need somewhere to store it.

In a relational database, we create a database and then create tables inside it.

Each table has a schema.

A schema defines the structure of the table, including its columns, data types and constraints.

For example, a customer table needs a unique identifier, a customer name, an email address and a date indicating when the record was created.

We define this structure using SQL.

It is important to design tables intentionally.

Poor database design can create duplicate information, inconsistent records and complicated queries.

We will begin with simple tables and gradually introduce relationships and more advanced database design."

#### Visual direction

- CREATE TABLE statement typed in an editor while the empty table appears in a database browser.
- Naming conventions card: plural snake_case table names, id primary key, created_at timestamps.
- ALTER TABLE adding a column and DROP TABLE shown with a warning label.

#### Code demonstration

```sql
CREATE DATABASE business_management;
```

Connect to the database, then create a table:

```sql
CREATE TABLE customers (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(255) NOT NULL,
    phone VARCHAR(30),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
```

Explain the components:

```sql
CREATE TABLE creates a table.
```

id identifies each record.

```sql
PRIMARY KEY uniquely identifies a row.
```

VARCHAR stores text with a maximum length.

```sql
NOT NULL prevents missing values.
```

TIMESTAMPTZ stores a timestamp with time-zone awareness.

```sql
DEFAULT NOW() supplies a default creation timestamp.
```

#### Practical exercise

Create a database containing customers, products and employees tables.

#### Knowledge check

1. What does CREATE TABLE IF NOT EXISTS do?

2. Why is DROP TABLE dangerous in production?

3. Why should schema changes be written as scripts or migrations rather than typed by hand?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. It creates the table only if one with that name does not already exist, so the script can be run more than once without failing.
2. It permanently deletes the table and all its data. It cannot be undone without a backup.
3. Scripts can be reviewed, version controlled and repeated exactly in every environment.

**Competency:** `SQL_SCHEMA_CREATION_01`

### Lesson 05: Data Types and Constraints

*25 minutes*

#### Learning objectives

- Understand database data types.
- Choose appropriate types for information.
- Understand constraints.
- Prevent invalid records.
- Understand nullable and non-nullable fields.

#### Narrated lecture script

"Every database column has a data type.

A data type tells the database what kind of information a column is designed to store.

For example, a customer name is text, a product quantity is an integer and a creation date is a timestamp.

Choosing the correct data type matters.

If we store everything as text, we lose many of the advantages of a relational database.

The database should help enforce the structure and validity of our information.

Constraints allow us to define rules.

A primary key prevents duplicate identifiers.

A unique constraint prevents duplicate values in a column or combination of columns.

A check constraint can enforce a rule such as a product price being greater than or equal to zero.

A foreign key ensures that a reference points to an existing record.

These rules help protect data integrity."

Important PostgreSQL types:

| Data type | Typical use |
|---|---|
| INTEGER | Whole numbers |
| BIGINT | Larger whole numbers |
| VARCHAR | Limited-length text |
| TEXT | General text |
| BOOLEAN | True or false |
| DATE | Calendar date |
| TIMESTAMPTZ | Timestamp with time zone |
| UUID | Universally unique identifier |
| NUMERIC | Exact decimal values |
| JSONB | Structured JSON data |

#### Visual direction

- Column types laid out as labelled containers: integer, numeric, text, boolean, date, timestamptz, uuid.
- Insert attempts rejected by NOT NULL, UNIQUE and CHECK constraints, each with its error message.
- Floating point rounding error on a money calculation, then corrected with NUMERIC.

#### Code demonstration

```sql
CREATE TABLE products (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(150) NOT NULL,
    sku VARCHAR(50) NOT NULL UNIQUE,
    price NUMERIC(12, 2) NOT NULL
        CHECK (price >= 0),
    stock_quantity INTEGER NOT NULL DEFAULT 0
        CHECK (stock_quantity >= 0),
    is_active BOOLEAN NOT NULL DEFAULT TRUE
);
```

Explain why NUMERIC is appropriate for exact decimal financial values, unlike ordinary binary floating-point types.

#### Practical exercise

Design a products table with suitable types and constraints. Test what happens when invalid information is inserted.

#### Knowledge check

1. Why should money be stored as NUMERIC rather than a floating point type?

2. What does a CHECK constraint do?

3. Why enforce rules in the database as well as in the application?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Floating point types cannot represent many decimal values exactly, which causes rounding errors. NUMERIC stores exact decimal values.
2. It rejects any row where a given condition is false, for example CHECK (quantity >= 0).
3. The database is the last line of defence. Constraints protect data from bugs, scripts and other applications that bypass the application's checks.

**Competency:** `DATABASE_TYPES_CONSTRAINTS_01`

### Lesson 06: CRUD Operations with SQL

*25 minutes*

#### Learning objectives

- Insert records.
- Retrieve records.
- Update records.
- Delete records.
- Understand SQL data manipulation.

#### Narrated lecture script

"Earlier, we introduced CRUD operations in our backend API.

The same concept applies to databases.

CRUD stands for Create, Read, Update and Delete.

SQL provides statements that allow us to perform these operations.

We use INSERT to create records.

We use SELECT to retrieve records.

We use UPDATE to modify records.

We use DELETE to remove records.

These operations form the foundation of most database-driven applications.

However, there is an important responsibility.

When updating or deleting information, we must ensure that our query targets the correct records.

An UPDATE statement without an appropriate WHERE condition can modify every record in a table.

A DELETE statement without a WHERE condition can remove every record in a table.

Always understand the effect of a query before executing it."

#### Visual direction

- INSERT, SELECT, UPDATE and DELETE run in sequence against a products table, with the table updating after each.
- UPDATE without WHERE shown changing every row, with a warning overlay.
- RETURNING clause showing the inserted row's new id.

#### Code demonstration

Create:

```sql
INSERT INTO customers (name, email)
VALUES ('Sarah', 'sarah@example.com');
```

Read:

```sql
SELECT *
FROM customers;
```

Update:

```sql
UPDATE customers
SET name = 'Sarah Baloyi'
WHERE id = 1;
```

Delete:

```sql
DELETE FROM customers
WHERE id = 1;
```

#### Practical exercise

Create a customer database and perform all four CRUD operations. Demonstrate the results after each operation.

#### Knowledge check

1. What happens if you run UPDATE or DELETE without a WHERE clause?

2. What does RETURNING do in PostgreSQL?

3. How can you check which rows a DELETE will affect before running it?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Every row in the table is updated or deleted.
2. It returns column values from the rows affected by INSERT, UPDATE or DELETE, such as a generated id.
3. Run a SELECT with the same WHERE clause first, or run the DELETE inside a transaction and roll back if the result is wrong.

**Competency:** `SQL_CRUD_01`

### Lesson 07: Filtering, Sorting and Pagination

*25 minutes*

#### Learning objectives

- Filter records using WHERE.
- Use comparison operators.
- Sort results.
- Search text.
- Limit returned records.
- Understand database pagination.

#### Narrated lecture script

"Applications rarely need every record in a database at once.

A business owner might want to find customers in a particular area, products below a certain stock level or transactions created during a particular month.

SQL allows us to filter records.

The WHERE clause specifies which records should be returned.

We can use comparison operators, logical operators and pattern matching.

We can also sort results.

For example, we might sort transactions from newest to oldest.

Finally, we can limit the number of records returned.

This is useful when building paginated tables in frontend applications.

The important principle is that filtering and pagination should happen inside the database whenever possible, rather than retrieving an enormous dataset and processing everything in the backend."

#### Visual direction

- A product list filtered by WHERE conditions, then sorted with ORDER BY, then cut into pages with LIMIT and OFFSET.
- LIKE and ILIKE matching highlighted on sample names.
- Comparison of offset pagination and keyset pagination on a large table.

#### Code demonstration

```sql
SELECT *
FROM products
WHERE price > 100;
```

Multiple conditions:

```sql
SELECT *
FROM products
WHERE is_active = TRUE
AND stock_quantity < 10;
```

Text search:

```sql
SELECT *
FROM customers
WHERE name ILIKE '%sarah%';
```

Sorting:

```sql
SELECT *
FROM transactions
ORDER BY created_at DESC;
```

Pagination:

```sql
SELECT *
FROM customers
ORDER BY id
LIMIT 20 OFFSET 40;
```

Explain that large offsets can become expensive. Keyset pagination is another approach students will encounter in production systems.

#### Practical exercise

Build SQL queries to retrieve low-stock products, recent transactions, active customers and customers matching a search term.

#### Knowledge check

1. What is the difference between LIKE and ILIKE?

2. Why should paginated queries always include ORDER BY?

3. How do you test for a missing value in SQL?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. LIKE is case-sensitive. ILIKE, a PostgreSQL extension, is case-insensitive.
2. Without it, the row order is not guaranteed, so pages can repeat or skip rows.
3. With IS NULL or IS NOT NULL. Comparing with = NULL never returns true.

**Competency:** `SQL_FILTERING_SORTING_01`

### Lesson 08: Primary Keys and Foreign Keys

*25 minutes*

#### Learning objectives

- Understand primary keys.
- Understand foreign keys.
- Establish relationships between tables.
- Understand referential integrity.
- Prevent orphaned records.

#### Narrated lecture script

"Relational databases become particularly powerful when we connect tables.

Imagine a business has a customer who makes several purchases.

We could store the customer's name and email address inside every transaction record.

But this creates duplication.

If the customer's email changes, we would need to update multiple transaction records.

A better approach is to store the customer once and reference that customer from each transaction.

This is where primary keys and foreign keys become important.

A primary key uniquely identifies a record.

A foreign key references a key in another table.

Together, they allow us to establish relationships while helping the database enforce referential integrity.

Referential integrity means that relationships between records remain valid."

#### Visual direction

- Two tables, customers and invoices, linked by an arrow from invoices.customer_id to customers.id.
- Insert of an invoice for a non-existent customer rejected by the foreign key.
- ON DELETE options compared: RESTRICT, CASCADE, SET NULL.

#### Code demonstration

```sql
CREATE TABLE customers (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL
);

CREATE TABLE transactions (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    customer_id BIGINT NOT NULL,
    amount NUMERIC(12, 2) NOT NULL,

    CONSTRAINT fk_customer
        FOREIGN KEY (customer_id)
        REFERENCES customers(id)
);
```

Explain foreign-key deletion behaviour:

- RESTRICT or NO ACTION can prevent deleting referenced records.

```sql
CASCADE deletes dependent records.

SET NULL removes the reference where the column permits null values.
```

These behaviours must be selected deliberately. For financial and audit records, automatic cascading deletion is often inappropriate.

#### Practical exercise

Connect customers, products and transactions using primary and foreign keys. Test what happens when a referenced customer is deleted.

#### Knowledge check

1. What does a foreign key enforce?

2. What does ON DELETE CASCADE do?

3. How is a many-to-many relationship represented?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. That a value in one table matches an existing primary key in another table, so references cannot point to missing rows.
2. Deleting a parent row automatically deletes the child rows that reference it.
3. With a junction table that holds foreign keys to both tables, such as business_members linking users and businesses.

**Competency:** `DATABASE_RELATIONSHIPS_01`

### Lesson 09: SQL Joins

*30 minutes*

#### Learning objectives

- Understand joins.
- Use INNER JOIN.
- Use LEFT JOIN.
- Combine records from multiple tables.
- Retrieve related business information.

#### Narrated lecture script

"We now know how to create relationships between tables.

But how do we retrieve information from those related tables?

Imagine a business wants to see its transaction history with customer names.

The transaction table contains a customer identifier, but not necessarily the customer's name.

We can use a SQL JOIN to combine the transaction records with the matching customer records.

An INNER JOIN returns records where the relationship matches in both tables.

A LEFT JOIN returns all records from the left table, together with matching information from the right table where available.

Joins allow us to retrieve related information without duplicating all the data.

They are one of the most important skills in relational database engineering."

#### Code demonstration

INNER JOIN:

```sql
SELECT
    transactions.id,
    customers.name,
    transactions.amount
FROM transactions
INNER JOIN customers
    ON transactions.customer_id = customers.id;
```

LEFT JOIN:

```sql
SELECT
    customers.name,
    transactions.amount
FROM customers
LEFT JOIN transactions
    ON customers.id = transactions.customer_id;
```

#### Visual storyboard

**INNER JOIN**

Conceptual illustration: an INNER JOIN returns matching records.

**LEFT JOIN**

A LEFT JOIN preserves every customer, including customers without transactions.

#### Practical exercise

Write queries that retrieve:

- Customers and their transactions.
- Products and their categories.
- All customers, including those without purchases.
- Transactions with customer names and dates.

#### Knowledge check

1. What is the difference between an INNER JOIN and a LEFT JOIN?

2. How would you find customers who have no invoices?

3. Why should joined columns be qualified with table names or aliases?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. An INNER JOIN returns only rows with a match in both tables. A LEFT JOIN returns every row from the left table, with NULLs where no match exists.
2. LEFT JOIN invoices on the customer id and filter WHERE invoices.id IS NULL.
3. Both tables may have columns with the same name, such as id, so qualification removes ambiguity and makes the query clear.

**Competency:** `SQL_JOINS_01`

### Lesson 10: Aggregation and Reporting

*25 minutes*

#### Learning objectives

- Understand aggregate functions.
- Use COUNT, SUM, AVG, MIN and MAX.
- Group records.
- Filter grouped results.
- Generate basic business reports.

#### Narrated lecture script

"Databases do more than store individual records.

They can also calculate useful information from large collections of records.

Imagine a business owner wants to know their total sales for the month.

We could retrieve every transaction and calculate the total in our application.

However, databases already provide functions for performing calculations efficiently.

COUNT counts records.

SUM calculates a total.

AVG calculates an average.

MIN finds the smallest value.

MAX finds the largest value.

We can combine these functions with GROUP BY to calculate results for different categories.

This is the foundation of many business reporting systems.

For example, we can calculate revenue by month, transaction counts by customer or product sales by category."

#### Visual direction

- Invoice rows grouped by customer into buckets with totals calculated per bucket.
- Aggregate functions shown as cards: COUNT, SUM, AVG, MIN, MAX.
- WHERE filtering rows before grouping compared with HAVING filtering groups afterwards.

#### Code demonstration

Total revenue:

```sql
SELECT SUM(amount) AS total_revenue
FROM transactions;
```

Transaction count:

```sql
SELECT COUNT(*) AS transaction_count
FROM transactions;
```

Revenue by customer:

```sql
SELECT
    customer_id,
    SUM(amount) AS customer_total
FROM transactions
GROUP BY customer_id;
```

Filter aggregated results:

```sql
SELECT
    customer_id,
    SUM(amount) AS customer_total
FROM transactions
GROUP BY customer_id
HAVING SUM(amount) > 1000;
```

#### Practical exercise

Create a report showing total revenue, average transaction value, transaction count and revenue by customer.

#### Knowledge check

1. What is the difference between WHERE and HAVING?

2. What does COUNT(*) count compared with COUNT(column)?

3. Which columns may appear in SELECT alongside aggregates when using GROUP BY?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. WHERE filters rows before grouping. HAVING filters groups after aggregation.
2. COUNT(*) counts all rows. COUNT(column) counts only rows where that column is not NULL.
3. Columns listed in GROUP BY, or columns inside aggregate functions.

**Competency:** `SQL_AGGREGATION_01`

### Lesson 11: Database Normalisation

*30 minutes*

#### Learning objectives

- Understand database normalisation.
- Identify duplicate information.
- Understand first, second and third normal forms.
- Design better relational schemas.
- Understand database anomalies.

#### Narrated lecture script

"Database normalisation is the process of organising information to reduce unnecessary duplication and improve data integrity.

Imagine a spreadsheet that stores a customer's name, email address, product name, product price and transaction details in every row.

If the customer makes ten purchases, their information might be repeated ten times.

This creates problems.

If their email address changes, we need to update every relevant row.

If one row is missed, the database contains inconsistent information.

Normalisation helps us organise information into appropriate tables.

First Normal Form requires values to be stored in an appropriate atomic structure rather than repeating groups.

Second Normal Form addresses partial dependencies on a composite key.

Third Normal Form addresses inappropriate transitive dependencies.

You do not need to memorise complicated definitions without understanding them.

The objective is to recognise why information belongs in separate tables and how relationships connect those tables."

#### Visual direction

- A single wide table with repeated customer details split step by step into normalised tables.
- Update anomaly shown: a customer's address changed in one row but not another.
- First, second and third normal form rules on cards with a one-line example each.

#### Example of poor design

| Customer | Email | Product 1 | Product 2 |
|---|---|---|---|
| Sarah | sarah@example.com | Laptop | Mouse |
| David | david@example.com | Keyboard | Monitor |

This structure is difficult to extend because every additional product could require another column.

A better design separates customers, products and transactions.

#### Practical exercise

Give students a deliberately poorly designed business spreadsheet. Ask them to redesign it into relational tables and explain which duplication problems have been solved.

#### Knowledge check

1. What problem does normalisation solve?

2. What does first normal form require?

3. When might a team deliberately denormalise?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Duplicated data, which causes update, insert and delete anomalies and inconsistent records.
2. Each column holds a single, atomic value and there are no repeating groups.
3. For read-heavy reporting where a measured performance gain justifies duplicated data and the extra work of keeping it consistent.

**Competency:** `DATABASE_NORMALIZATION_01`

### Lesson 12: Introduction to PostgreSQL

*25 minutes*

#### Learning objectives

- Understand PostgreSQL.
- Install and configure PostgreSQL.
- Create a database.
- Connect to a database.
- Execute SQL statements using a database client.

#### Narrated lecture script

"We have now learned the fundamentals of relational databases and SQL.

It is time to work with a real database management system.

PostgreSQL is an open-source relational database management system.

It is used by organisations of different sizes to store and process structured information.

PostgreSQL supports SQL, transactions, relationships, indexing, advanced data types and many other capabilities.

It is particularly useful for applications that need reliable data storage and complex queries.

We will install PostgreSQL and use a database client to interact with it.

We will also learn how to create databases, inspect tables and execute queries.

By the end of this lesson, you should be able to operate a PostgreSQL database independently."

Tools introduced:

- PostgreSQL.
- pgAdmin or DBeaver as a graphical database client.
- PostgreSQL command-line utility psql.
- Docker for consistent local development environments.

#### Visual direction

- PostgreSQL architecture overview: server, databases, schemas, tables, roles.
- Terminal capture of psql meta-commands such as \l, \dt and \d customers.
- PostgreSQL running in a Docker container with a connection from a GUI client.

#### Code demonstration

Start PostgreSQL using Docker:

```bash
docker run \
  --name business-postgres \
  -e POSTGRES_USER=student \
  -e POSTGRES_PASSWORD=local_dev_password \
  -e POSTGRES_DB=business_management \
  -p 5432:5432 \
  -d postgres:17
```

Connect using psql:

```bash
docker exec -it business-postgres \
  psql -U student -d business_management
```

Inspect databases:

- \l

Inspect tables:

- \dt

Inspect a table:

- \d customers

Important: The example credentials are for local learning only. Students must not reuse these credentials in production or expose database ports publicly.

#### Practical exercise

Install PostgreSQL, create a database and create the customers, products and transactions tables from previous lessons.

#### Knowledge check

1. What does \d tablename show in psql?

2. What is a schema in PostgreSQL?

3. Why is running PostgreSQL in Docker useful for development?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. The table's columns, types, defaults, indexes and constraints.
2. A namespace inside a database that groups tables and other objects. The default is public.
3. Every developer gets the same version and configuration, and it can be created and reset quickly without installing PostgreSQL on the machine.

**Competency:** `POSTGRESQL_FUNDAMENTALS_01`

### Lesson 13: PostgreSQL Administration Fundamentals

*25 minutes*

#### Learning objectives

- Understand database administration.
- Understand database users and roles.
- Understand privileges.
- Inspect database objects.
- Understand connections and configuration.
- Understand basic database maintenance.

#### Narrated lecture script

"Creating a database is only the beginning.

Someone must also manage it.

Database administration involves managing database users, permissions, connections, configuration and maintenance.

For example, an application should not connect to PostgreSQL using a database superuser account.

A superuser has extensive privileges and should be reserved for administrative tasks.

Instead, applications should use dedicated database roles with only the permissions they require.

This follows the principle of least privilege.

We also need to understand database connections.

Every application that communicates with PostgreSQL uses a connection.

Opening a new connection for every query can be inefficient.

Connection pooling allows applications to reuse a controlled number of database connections.

Finally, we need to understand basic maintenance operations and how to inspect database activity."

#### Visual direction

- Roles diagram: superuser, migration role, application role with limited privileges.
- GRANT and REVOKE commands with the resulting permissions table.
- Monitoring views such as pg_stat_activity showing active connections.

#### Code demonstration

Create an application role:

```sql
CREATE ROLE business_app
WITH LOGIN PASSWORD 'replace_with_local_secret';
```

Grant access to a database:

```sql
GRANT CONNECT
ON DATABASE business_management
TO business_app;
```

After connecting to the target database:

```sql
GRANT USAGE ON SCHEMA public TO business_app;

GRANT SELECT, INSERT, UPDATE, DELETE
ON ALL TABLES IN SCHEMA public
TO business_app;
```

Explain that permissions for future tables also need to be considered, and that production privileges should be narrower than this teaching example where practical.

#### Practical exercise

Create a database administrator role and a restricted application role. Demonstrate what each role can and cannot do.

#### Knowledge check

1. Why should an application not connect as a superuser?

2. What does GRANT SELECT ON customers TO reporting do?

3. What can pg_stat_activity tell you?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. A bug or injection flaw would then have full control of the database. A limited role restricts the damage.
2. It allows the reporting role to read the customers table and nothing else on it.
3. Which connections are open, what queries they are running, their state and how long they have been running.

**Competency:** `POSTGRESQL_ADMINISTRATION_01`

### Lesson 14: Connecting Node.js to PostgreSQL

*30 minutes*

#### Learning objectives

- Connect a backend application to PostgreSQL.
- Understand database drivers.
- Use connection pools.
- Execute parameterised SQL queries.
- Handle database connection errors.
- Separate database access from HTTP controllers.

#### Narrated lecture script

"We now have a backend application and a PostgreSQL database.

The next challenge is connecting them.

Node.js applications communicate with PostgreSQL using a database driver.

A driver allows our application to execute SQL statements and receive results.

We could write raw SQL directly inside our route handlers, but this would mix database operations with HTTP handling.

Instead, we should create a dedicated database connection module and a repository layer.

The repository layer is responsible for communicating with the database.

Our services can then use repositories without needing to know every detail of the database connection.

We also need to use parameterised queries.

A parameterised query separates SQL instructions from the values supplied by a user.

This helps prevent SQL injection vulnerabilities.

Finally, we should use a connection pool rather than creating a completely new database connection for every request."

#### Visual direction

- Connection flow from Node.js through a pool to PostgreSQL.
- Parameterised query with $1 placeholders compared with a string-concatenated query.
- DATABASE_URL loaded from the environment, never hard-coded.

#### Code demonstration

Install the PostgreSQL driver:

```bash
npm install pg
npm install -D @types/pg
```

Create src/config/database.ts:

```javascript
import { Pool } from "pg";

export const pool = new Pool({
  connectionString: process.env.DATABASE_URL,
  max: 10
});
```

Create a repository:

```ts
import { pool } from "../config/database.js";

export async function findCustomerById(id: number) {
  const result = await pool.query(
    `SELECT id, name, email
     FROM customers
     WHERE id = $1`,
    [id]
  );

  return result.rows[0] ?? null;
}
```

Explain that $1 is a parameter placeholder. The value is supplied separately, rather than being inserted into the SQL string.

#### Practical exercise

Connect the Module 05 backend to PostgreSQL. Replace the in-memory customer repository with a PostgreSQL implementation.

#### Knowledge check

1. Why use a connection pool?

2. Why must values be passed as query parameters rather than concatenated into SQL?

3. Where should the database connection string be stored?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Opening connections is slow. A pool reuses a limited set of open connections and controls how many the application uses.
2. Concatenation allows SQL injection. Parameters keep data separate from the query text.
3. In an environment variable or secrets manager, never in source code or version control.

**Competency:** `NODEJS_POSTGRESQL_INTEGRATION_01`

### Lesson 15: Drizzle ORM and Database Migrations

*35 minutes*

#### Learning objectives

- Understand object-relational mapping.
- Understand the difference between an ORM and raw SQL.
- Define database schemas in TypeScript.
- Execute database queries through Drizzle.
- Understand migrations.
- Manage database schema changes safely.

#### Narrated lecture script

"We have learned how to communicate with PostgreSQL using SQL directly.

However, application developers often use an additional tool to manage database operations.

One category of these tools is called an Object-Relational Mapper, or ORM.

An ORM helps developers work with database records using programming-language structures.

Instead of manually writing every SQL statement, we can define database tables in TypeScript and use the ORM to construct queries.

There are different ORM tools, and they make different design trade-offs.

For this course, we will introduce Drizzle ORM.

Drizzle is a TypeScript-oriented database toolkit that allows us to define schemas and write type-aware database queries.

However, using an ORM does not remove the need to understand SQL.

We still need to understand relationships, joins, transactions and query performance.

We will also introduce database migrations.

A migration is a controlled change to a database schema.

For example, if we add a phone number column to the customers table, that change should be represented by a migration.

This allows the application and database structure to evolve together."

#### Visual direction

- A Drizzle schema in TypeScript beside the SQL table it generates.
- Migration lifecycle: change schema, generate migration, review SQL, apply, commit.
- Typed query results with autocomplete in the editor.

#### Code demonstration

Install Drizzle:

```bash
npm install drizzle-orm pg
npm install -D drizzle-kit
```

Create src/db/schema.ts:

```javascript
import {
  pgTable,
  bigint,
  varchar,
  timestamp
} from "drizzle-orm/pg-core";

export const customers = pgTable("customers", {
  id: bigint("id", {
    mode: "number"
  }).primaryKey().generatedAlwaysAsIdentity(),

  name: varchar("name", {
    length: 100
  }).notNull(),

  email: varchar("email", {
    length: 255
  }).notNull(),

  createdAt: timestamp("created_at", {
    withTimezone: true
  }).defaultNow().notNull()
});
```

Create a Drizzle database connection:

```javascript
import { drizzle } from "drizzle-orm/node-postgres";
import { pool } from "../config/database.js";
import * as schema from "./schema.js";

export const db = drizzle(pool, {
  schema
});
```

Query customers:

```javascript
import { db } from "./db.js";
import { customers } from "./schema.js";

const results = await db
  .select()
  .from(customers);
```

#### Example migration commands

```bash
npx drizzle-kit generate
npx drizzle-kit migrate
```

The precise Drizzle configuration file and scripts should be included in the downloadable course project template and verified against the installed Drizzle version.

#### Practical exercise

Define customers, products and transactions using Drizzle. Generate and apply migrations. Retrieve records through the ORM.

#### Knowledge check

1. What is a database migration?

2. Why review generated migration SQL before applying it?

3. Why should migrations be committed to version control?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. A versioned script that changes the database schema in a controlled, repeatable way.
2. Generated changes can drop or rewrite columns and lose data. Reviewing catches destructive changes.
3. So every environment applies the same schema changes in the same order, and the history is auditable.

**Competency:** `DRIZZLE_ORM_MIGRATIONS_01`

### Lesson 16: Transactions and ACID

*30 minutes*

#### Learning objectives

- Understand database transactions.
- Understand ACID properties.
- Use COMMIT and ROLLBACK.
- Understand atomic operations.
- Prevent inconsistent business records.

#### Narrated lecture script

"One of the most important responsibilities of a database is maintaining data consistency.

Imagine a business records a transaction involving three products.

The application needs to create a transaction record, add the associated line items and update inventory.

What happens if the transaction record is created successfully but the inventory update fails?

We could end up with inconsistent business information.

This is where database transactions become important.

A transaction groups multiple database operations into a single logical unit.

If every operation succeeds, we commit the transaction.

If something goes wrong, we roll it back.

This allows the database to maintain a consistent state.

We describe four fundamental transaction properties using the acronym ACID.

Atomicity, Consistency, Isolation and Durability.

Understanding these properties is essential when building applications that process financial or business information."

ACID explained:

| Property | Meaning |
|---|---|
| Atomicity | All operations succeed together or are rolled back |
| Consistency | Database rules remain satisfied |
| Isolation | Concurrent transactions are controlled according to the isolation level |
| Durability | Committed changes survive failures covered by the database's durability guarantees |

#### Visual direction

- Money transfer between two accounts with a crash in the middle, without and with a transaction.
- ACID properties on four cards with a one-line example each.
- Two sessions updating the same stock record, showing locking and the final correct value.

#### Code demonstration

```sql
BEGIN;

INSERT INTO transactions (
    customer_id,
    amount
)
VALUES (1, 500.00);

UPDATE products
SET stock_quantity = stock_quantity - 1
WHERE id = 10
AND stock_quantity >= 1;

COMMIT;
```

Explain that this simplified example needs an additional check to ensure the inventory update actually affected a row. If it did not, the application must roll back rather than commit the transaction.

A TypeScript implementation using Drizzle:

```javascript
await db.transaction(async (tx) => {
  const [transaction] = await tx
    .insert(transactions)
    .values({
      customerId: 1,
      amount: "500.00"
    })
    .returning();

  // Further related operations happen here.
  // Throwing an error causes rollback.
});
```

#### Practical exercise

Implement a sale operation that creates a transaction, records its line items and updates inventory. Ensure all changes roll back if any required operation fails.

#### Knowledge check

1. What does atomicity guarantee?

2. When should you use a transaction?

3. What does ROLLBACK do?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. All statements in a transaction succeed together or none take effect.
2. When several changes must succeed or fail together, such as creating an invoice with its line items and reducing stock.
3. It undoes every change made in the current transaction.

**Competency:** `DATABASE_TRANSACTIONS_ACID_01`

### Lesson 17: Indexing and Query Performance

*30 minutes*

#### Learning objectives

- Understand database indexes.
- Understand query performance.
- Create indexes.
- Understand primary-key indexes.
- Use EXPLAIN.
- Recognise when indexes are useful and when they introduce overhead.

#### Narrated lecture script

"Imagine a business has one million customer records.

A user searches for a customer using their email address.

Without an appropriate index, the database might need to examine a large number of rows to find the matching record.

An index is a data structure that helps the database locate information more efficiently.

Think of it like the index at the back of a textbook.

Instead of searching every page for a particular subject, you can use the index to locate the relevant page.

Databases use indexes to improve certain queries.

However, indexes are not free.

They consume storage and must be maintained when records change.

Creating an index on every column can make writes slower and waste resources.

We need to understand which queries are important and create indexes that support those access patterns.

We can inspect query plans using EXPLAIN to understand how PostgreSQL intends to execute a query."

#### Visual direction

- EXPLAIN ANALYZE output showing a sequential scan, then an index scan after an index is added, with times compared.
- B-tree index drawn as a sorted tree guiding the lookup.
- Cost card listing the write overhead and storage of each extra index.

#### Code demonstration

Create an index:

```sql
CREATE INDEX idx_customers_email
ON customers(email);
```

Create a composite index:

```sql
CREATE INDEX idx_transactions_customer_date
ON transactions(customer_id, created_at DESC);
```

Inspect a query plan:

- EXPLAIN

```sql
SELECT *
FROM customers
WHERE email = 'sarah@example.com';
```

Use EXPLAIN ANALYZE to execute and measure a query during controlled development testing. Students must understand that it actually runs the query.

#### Practical exercise

Generate a dataset of at least 10,000 customer records. Compare query plans before and after creating an appropriate index.

#### Knowledge check

1. What does an index improve, and what does it cost?

2. What does EXPLAIN ANALYZE show?

3. Which columns are good candidates for an index?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. It speeds up lookups, joins and sorts on the indexed columns. It costs storage and slows inserts, updates and deletes.
2. The plan the database chose for a query, with actual row counts and execution time for each step.
3. Columns used often in WHERE filters, joins and ORDER BY on large tables, such as foreign keys and business_id.

**Competency:** `DATABASE_INDEXING_PERFORMANCE_01`

### Lesson 18: Database Security and Backups

*30 minutes*

#### Learning objectives

- Understand database security.
- Manage database permissions.
- Understand encryption in transit and at rest.
- Understand database backups.
- Perform a database export.
- Restore a database backup.

#### Narrated lecture script

"Databases often contain some of the most sensitive information in an application.

They may store personal details, business financial information, transaction histories and authentication-related information.

Protecting this information is essential.

We should never expose a database directly to the public internet without a carefully designed security architecture.

Database access should be restricted to authorised services and administrators.

Each application should use a dedicated database account with limited permissions.

We also need to protect information while it is being transmitted and while it is stored.

Encryption in transit protects communication between systems.

Encryption at rest protects stored information against certain forms of unauthorised physical or storage-level access.

However, security does not stop at access control and encryption.

We must also prepare for failures.

Hardware can fail, software can introduce bugs and users can accidentally delete important information.

Backups help us recover.

But a backup is only useful if we can restore it successfully.

Therefore, backup and recovery testing are part of database engineering."

#### Visual direction

- Layered database security diagram: network access, roles, least privilege, encryption, backups.
- pg_dump and restore run into a fresh database, with row counts compared.
- Backup schedule calendar with retention and an off-site copy.

#### Code demonstration

Create a backup:

```bash
pg_dump \
  -h localhost \
  -U student \
  -d business_management \
  -F c \
  -f business_backup.dump
```

Restore into a new database:

- createdb -h localhost \

```sql
  -U student \
  business_management_restore

pg_restore \
  -h localhost \
  -U student \
  -d business_management_restore \
  business_backup.dump
```

Important security topics:

- Least-privilege database roles.
- Network restrictions.
- TLS connections.
- Encryption at rest.
- Secure secret storage.
- Audit logging.
- Backup retention.
- Recovery testing.
- Database access monitoring.
- Protection of personal information.

#### Practical exercise

Create a database backup, restore it into a separate database and verify that the restored records match the original.

#### Knowledge check

1. What is the principle of least privilege?

2. What is the difference between a logical backup and a physical backup?

3. Why is a backup not trusted until it has been restored?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Each user or service receives only the permissions it needs to do its job.
2. A logical backup, such as pg_dump, exports schema and data as SQL or an archive. A physical backup copies the database files, which supports point-in-time recovery.
3. A backup can be incomplete, corrupt or impossible to restore. Only a successful test restore proves it works.

**Competency:** `DATABASE_SECURITY_BACKUPS_01`

### Lesson 19: Database Architecture and Troubleshooting

*30 minutes*

#### Learning objectives

- Understand database architecture.
- Identify common database failures.
- Troubleshoot connection problems.
- Understand connection pooling.
- Recognise slow queries.
- Understand data integrity issues.
- Understand operational monitoring.

#### Narrated lecture script

"At this point, you can create tables, write SQL queries and connect an application to PostgreSQL.

Now we need to understand what happens when things go wrong.

A database application might fail because the database server is unavailable.

It might run out of available connections.

A query might become unexpectedly slow.

A migration might fail because it conflicts with an existing database structure.

A transaction might fail because two operations attempt to modify the same information.

These are real problems encountered by backend developers.

Troubleshooting starts with gathering evidence.

We inspect application logs, database logs, connection errors and query execution plans.

We should avoid immediately changing random configuration values without understanding the cause.

A professional developer identifies the failure, forms a hypothesis, tests it and verifies the solution."

Troubleshooting scenarios:

| Problem | Possible cause |
|---|---|
| Connection refused | Database server unavailable or wrong port |
| Authentication failed | Incorrect credentials or role configuration |
| Too many connections | Connection leaks or undersized pool |
| Slow query | Missing index or inefficient query |
| Foreign-key violation | Referenced record does not exist |
| Unique violation | Duplicate value |
| Migration failure | Schema conflict |
| Deadlock | Transactions waiting on conflicting locks |

#### Visual direction

- Troubleshooting flowchart for slow queries, connection errors and lock waits.
- Lock wait shown with two sessions and pg_locks output.
- Architecture review of the business platform schema, with weak points circled and fixed.

#### Code demonstration

A simple database connectivity check:

```javascript
import { pool } from "./config/database.js";

async function checkDatabase() {
  try {
    await pool.query("SELECT 1");
    console.log("Database connection successful");
  } catch (error) {
    console.error("Database connection failed", error);
    throw error;
  }
}
```

Explain that production systems should expose health information carefully and distinguish between basic process health and dependency readiness.

#### Practical exercise

Give students an intentionally misconfigured PostgreSQL application. Ask them to diagnose the problem and document the steps taken to fix it.

#### Knowledge check

1. What should you check first when the application reports too many connections?

2. What causes a deadlock?

3. How do you approach a query that has suddenly become slow?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Pool size settings, connections that are never released and the database's max_connections, using pg_stat_activity.
2. Two transactions each holding a lock the other needs, so neither can continue. The database aborts one of them.
3. Reproduce it, run EXPLAIN ANALYZE, check for missing indexes, changed data volume, outdated statistics or locks, then change one thing at a time and measure.

**Competency:** `DATABASE_TROUBLESHOOTING_01`

### Lesson 20: Final Project: Business Management Database

*Major practical assessment*

Project duration: 4-5 days, approximately 15-20 hours.

#### Visual direction

- Entity relationship diagram of the full business database drawn table by table.
- Migration run creating the schema in a fresh database, followed by seed data.
- Report queries run live, with results matching the expected totals.

#### Project objective

Design and implement the relational database for the Business Management Platform developed in Modules 04 and 05.

Students must create a database that can support a real business application with multiple businesses, employees, customers, products, inventory and transactions.

Unlike the previous module, this project must use persistent PostgreSQL storage.

#### Required technology stack

| Technology | Purpose |
|---|---|
| PostgreSQL | Database management |
| SQL | Database queries |
| Node.js | Application integration |
| TypeScript | Application programming |
| Drizzle ORM | Database toolkit |
| Drizzle Kit | Migration management |
| Docker | Local database environment |
| Vitest | Automated testing |

#### Required database tables

Students must implement the following tables:

| Table | Purpose |
|---|---|
| businesses | Business accounts |
| users | User accounts |
| business_members | User-to-business membership |
| roles | Business roles |
| permissions | Available permissions |
| customers | Customer records |
| product_categories | Product categories |
| products | Product information |
| inventory_movements | Stock movement history |
| transactions | Business transactions |
| transaction_items | Individual transaction line items |
| audit_logs | Important system activity |

#### Database relationship architecture

| Entity | Role |
|---|---|
| Businesses | One business can have multiple members, customers and products. |
| Users | Account identities |
| Business members | Business access and roles |
| Customers | Customer records |
| Products | Products and categories |
| Transactions | Business sales and transaction records |
| Transaction items | Products sold |
| Inventory movements | Stock changes |
| Audit logs | Important business activity |

This is a conceptual relationship map. Students must produce a complete ERD showing all primary keys, foreign keys, cardinalities and constraints.

#### Important database design requirements

##### 1. Multi-business architecture

- The database must support multiple businesses using the same application.
- A user may belong to more than one business.
- For example, a consultant might manage their own company and also have access to another company's records.

Students must design the membership relationship rather than assuming one user can only belong to one business.

##### 2. Tenant isolation

Business-owned records must be associated with the appropriate business.

Queries must enforce business ownership, and the backend must derive the business context from a verified membership rather than trusting a business ID supplied by the browser.

Students should understand that PostgreSQL Row-Level Security can provide an additional layer of protection. It does not replace sound application authorisation.

##### 3. Inventory history

Students should not simply overwrite a product's stock quantity without considering how the stock changed.

The inventory_movements table should record stock additions, deductions and adjustments.

##### 4. Financial accuracy

Financial values should use PostgreSQL NUMERIC or a deliberate integer-minor-unit approach.

Students must not use floating-point values for exact monetary calculations.

##### 5. Auditability

Important actions should be traceable, including relevant changes to customer records, products, inventory and transactions.

Audit records should not be casually editable or deleted by ordinary users.

#### Example database schema

Create a businesses table:

```sql
CREATE TABLE businesses (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),

    name VARCHAR(150) NOT NULL,

    registration_number VARCHAR(100),

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
```

Create users:

```sql
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),

    email VARCHAR(255) NOT NULL UNIQUE,

    password_hash TEXT NOT NULL,

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
```

Create business membership:

```sql
CREATE TABLE business_members (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),

    business_id UUID NOT NULL
        REFERENCES businesses(id),

    user_id UUID NOT NULL
        REFERENCES users(id),

    role VARCHAR(30) NOT NULL,

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    UNIQUE (business_id, user_id)
);
```

Create customers:

```sql
CREATE TABLE customers (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),

    business_id UUID NOT NULL
        REFERENCES businesses(id),

    name VARCHAR(150) NOT NULL,

    email VARCHAR(255),

    phone VARCHAR(30),

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
```

Create products:

```sql
CREATE TABLE products (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),

    business_id UUID NOT NULL
        REFERENCES businesses(id),

    name VARCHAR(150) NOT NULL,

    sku VARCHAR(100) NOT NULL,

    price NUMERIC(12, 2) NOT NULL
        CHECK (price >= 0),

    stock_quantity INTEGER NOT NULL DEFAULT 0
        CHECK (stock_quantity >= 0),

    UNIQUE (business_id, sku)
);
```

Create transactions:

```sql
CREATE TABLE transactions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),

    business_id UUID NOT NULL
        REFERENCES businesses(id),

    customer_id UUID,

    total_amount NUMERIC(12, 2) NOT NULL
        CHECK (total_amount >= 0),

    status VARCHAR(30) NOT NULL,

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    FOREIGN KEY (business_id, customer_id)
        REFERENCES customers(business_id, id)
);
```

For the final schema, students must add the necessary composite uniqueness constraint to the referenced customer columns and design the remaining transaction, inventory and audit tables. They must also consider which relationships are mandatory and which are optional.

## 5. Final assessment rubric

Total: 100 marks.

| Assessment area | Marks |
|---|---|
| Database fundamentals and relational concepts | 10 |
| SQL queries and CRUD operations | 10 |
| Schema design and data types | 10 |
| Relationships and referential integrity | 15 |
| Joins and reporting queries | 10 |
| Normalisation and data integrity | 10 |
| PostgreSQL and Drizzle integration | 10 |
| Transactions and financial consistency | 10 |
| Indexing and query performance | 5 |
| Security, backups and recovery | 5 |
| Documentation and technical explanation | 5 |

#### Pass requirements

- Minimum overall mark: 70%.
- Database schema must be functional.
- Required relationships must be implemented.
- CRUD operations must work through the backend.
- Database constraints must prevent invalid data.
- Tenant isolation must be demonstrated.
- Transactions must preserve data consistency.
- Automated tests must pass.
- Backup and restoration must be demonstrated.

## 6. Automated assessment scenarios

| Test | Expected result |
|---|---|
| Database creation | Database is created |
| Schema migrations | Migrations apply successfully |
| User creation | Valid user is stored |
| Duplicate email | Rejected by unique constraint |
| Business membership | Membership relationship works |
| Customer creation | Customer belongs to correct business |
| Product creation | Product is stored correctly |
| Duplicate SKU | Rejected within the same business |
| Foreign key | Invalid references are rejected |
| SQL joins | Related records are retrieved |
| Aggregation | Business reports return correct totals |
| Inventory movement | Stock history is recorded |
| Negative stock | Invalid operation is rejected |
| Transaction rollback | Failed operation leaves no partial changes |
| Tenant isolation | Business cannot retrieve another business's records |
| Database migration | Schema can be updated |
| Indexing | Appropriate index exists |
| Backup | Database backup is generated |
| Restoration | Restored data can be queried |
| Data integrity | Required constraints are enforced |

## 7. Examination

**Format:** 60 marks, 90 minutes.

| Section | Assessment | Marks |
|---|---|---|
| A | Database fundamentals and architecture | 10 |
| B | SQL queries and CRUD operations | 10 |
| C | Relationships, joins and normalisation | 10 |
| D | PostgreSQL and Drizzle ORM | 10 |
| E | Transactions, ACID and performance | 10 |
| F | Security and database troubleshooting | 10 |
| Total |  | 60 |

Suggested pass mark: 70%.

Include practical SQL questions, database schema interpretation, relationship exercises and debugging scenarios.

## 8. Competency framework

| Competency ID | Demonstrated ability |
|---|---|
| DATABASE_FUNDAMENTALS_01 | Explain database fundamentals |
| RELATIONAL_DATABASES_01 | Understand relational architecture |
| SQL_FUNDAMENTALS_01 | Write basic SQL queries |
| SQL_SCHEMA_CREATION_01 | Create database schemas |
| DATABASE_TYPES_CONSTRAINTS_01 | Apply data types and constraints |
| SQL_CRUD_01 | Perform CRUD operations |
| SQL_FILTERING_SORTING_01 | Filter and sort records |
| DATABASE_RELATIONSHIPS_01 | Implement relational keys |
| SQL_JOINS_01 | Combine related records |
| SQL_AGGREGATION_01 | Generate aggregate reports |
| DATABASE_NORMALIZATION_01 | Apply normalisation |
| POSTGRESQL_FUNDAMENTALS_01 | Operate PostgreSQL |
| POSTGRESQL_ADMINISTRATION_01 | Manage roles and permissions |
| NODEJS_POSTGRESQL_INTEGRATION_01 | Connect backend applications |
| DRIZZLE_ORM_MIGRATIONS_01 | Use Drizzle and migrations |
| DATABASE_TRANSACTIONS_ACID_01 | Implement database transactions |
| DATABASE_INDEXING_PERFORMANCE_01 | Improve query performance |
| DATABASE_SECURITY_BACKUPS_01 | Protect and restore databases |
| DATABASE_TROUBLESHOOTING_01 | Diagnose database problems |
| MODULE_06_PROJECT | Build a complete business database |

Use the established competency states:

- Not demonstrated.
- Developing.
- Competent.

A student should not receive competency credit merely for watching a lesson. They must demonstrate the skill.

## 9. AI tutor integration

The database tutor should help students reason about data structures and understand the consequences of database design decisions.

#### Example interaction 1

Student: "Why do we need foreign keys if our backend already checks whether a customer exists?"

AI tutor: "The backend check is useful, but it does not protect against every possible source of invalid data. Another process, a script or a different endpoint could introduce an invalid reference. A foreign key allows PostgreSQL to enforce the relationship at the database level as well."

#### Example interaction 2

Student: "Why should we use NUMERIC instead of a normal number for money?"

AI tutor: "Ordinary floating-point arithmetic can introduce precision errors. Financial values need predictable decimal behaviour. PostgreSQL NUMERIC supports exact decimal storage and calculations within its configured precision."

#### Example interaction 3

Student: "Why does the database need indexes?"

AI tutor: "Indexes help PostgreSQL locate records efficiently for supported queries. But they also consume storage and add overhead when records change. Let's examine your query and decide whether an index is useful."

#### Required AI tutor capabilities

- Explain SQL queries.
- Explain database relationships.
- Generate database design exercises.
- Analyse SQL errors.
- Review ER diagrams.
- Identify normalisation problems.
- Explain query plans.
- Review Drizzle schemas.
- Explain transaction failures.
- Identify unsafe database access patterns.
- Evaluate student database submissions.

Assessment integrity: During independent examinations, the tutor should not generate completed answers or perform the assessed work on the student's behalf.

## 10. Content production requirements

Produce the following five interactive teaching assets:

- **Relational database playground:** Students create tables and connect records using foreign keys.
- **SQL playground:** Run SQL queries against a controlled sample database.
- **Database relationship designer:** Build ER diagrams and test table relationships.
- **Query performance visualiser:** Demonstrate table scans, indexes and query plans.
- **Transaction visualiser:** Demonstrate commit, rollback and transaction consistency.

All interactive exercises should run against isolated learning databases. Students must not be able to execute arbitrary SQL against the academy's production database or access other students' data.

## 11. Module completion criteria

Students must:

- Complete all 20 lessons.
- Pass knowledge checks.
- Demonstrate SQL competency.
- Design a relational database.
- Create and manage PostgreSQL tables.
- Implement database relationships.
- Write joins and aggregation queries.
- Integrate PostgreSQL with Node.js.
- Use Drizzle ORM and migrations.
- Demonstrate database transactions.
- Implement appropriate indexes.
- Demonstrate backup and restoration.
- Pass the practical project.
- Pass the examination.

## 12. Transition to Module 07

Module 07: Professional Software Engineering

The next challenge: learning how professional engineering teams build and maintain reliable software.

Students can now build a frontend, backend and database.

But building something that works is not the same as building something that can be maintained, tested, reviewed and safely extended over several years.

Module 07 introduces:

- Software development life cycles.
- Requirements engineering.
- System architecture.
- Software design patterns.
- Clean code.
- Refactoring.
- Unit, integration and end-to-end testing.
- Test-driven development.
- Git collaboration and pull requests.
- Code reviews.
- Technical documentation.
- Secure development practices.
- Performance engineering.
- Debugging complex systems.

#### Major project

Diagnose, repair, refactor, test and document a deliberately flawed business application.
