# Module 04: Modern Frontend Engineering

*Software Engineering Academy · Programme A: Software Engineering*
*Curriculum specification · Intermediate · 5-6 weeks · 20 lessons*

## 1. Module overview

| Attribute | Specification |
|---|---|
| Duration | 5-6 weeks |
| Estimated workload | 8-10 hours per week |
| Lessons | 20 |
| Level | Intermediate |
| Prerequisites | Modules 01, 02 and 03 |
| Main technologies | React, TypeScript, Next.js |
| Assessment | Business Management Dashboard |

Module objective: Move students from building individual web pages to engineering structured, reusable, data-driven frontend applications.

Students will learn to build interfaces that communicate with backend services, manage application state, handle user interactions, and provide reliable experiences across desktop and mobile devices.

By the end of this module, students should be capable of independently building a production-style frontend application using React, TypeScript and Next.js.

## 2. Learning outcomes

Students must be able to:

- Explain component-based frontend architecture.
- Build reusable React components.
- Understand JSX, props, state and component composition.
- Use React hooks appropriately.
- Manage forms and user input.
- Build multi-page applications using Next.js App Router.
- Understand server and client components.
- Integrate frontend applications with REST APIs.
- Manage loading, error and empty states.
- Use TypeScript throughout a React application.
- Implement reusable layouts, navigation and UI patterns.
- Build authentication interfaces.
- Understand frontend security limitations.
- Write component and end-to-end tests.
- Improve accessibility and frontend performance.
- Build and deploy a complete dashboard application.

## 3. Curriculum structure

| # | Lesson | Main subject |
|---|---|---|
| 01 | Introduction to Modern Frontend Engineering | Frontend architecture |
| 02 | Introduction to React | React fundamentals |
| 03 | JSX and Component Engineering | Components and JSX |
| 04 | Props and Component Composition | Reusable architecture |
| 05 | State and User Interactions | React state |
| 06 | React Hooks | State, effects and references |
| 07 | Lists and Conditional Rendering | Dynamic interfaces |
| 08 | Forms and Input Management | Controlled forms |
| 09 | Component Architecture and Custom Hooks | Application structure |
| 10 | Introduction to TypeScript with React | Typed components |
| 11 | Advanced TypeScript for Frontend Applications | Types and API contracts |
| 12 | Introduction to Next.js | Next.js fundamentals |
| 13 | Next.js App Router | Pages, layouts and navigation |
| 14 | Server and Client Components | Rendering architecture |
| 15 | API Integration and Data Management | Connecting to backend services |
| 16 | Authentication Interfaces and Application Permissions | Authentication UI |
| 17 | Building Data-Driven Dashboards | Charts and reporting |
| 18 | Testing, Accessibility and Frontend Quality | Testing and usability |
| 19 | Frontend Performance and Production Readiness | Optimisation |
| 20 | Final Project: Business Management Dashboard | Practical engineering |

## 4. Detailed lesson development

Each lesson follows the same instructional structure:

- Learning objectives.
- Narrated visual lecture.
- Guided code demonstration.
- Interactive knowledge checks.
- Independent practical exercise.
- AI tutor support.
- Competency assessment.

The narration below is original course content. It provides the foundation for producing the actual videos and demonstrations.

### Lesson 01: Introduction to Modern Frontend Engineering

*15 minutes*

#### Learning objectives

- Understand modern frontend engineering.
- Distinguish between frontend and backend responsibilities.
- Understand component-based architecture.
- Understand why frameworks exist.

#### Narrated lecture script

"During the previous module, you learned how to build websites using HTML, CSS and JavaScript.

You now understand how a browser interprets HTML, applies styling and executes JavaScript.

However, as applications become more sophisticated, managing everything through individual HTML pages and separate JavaScript files becomes increasingly difficult.

Imagine building a business management application.

The application might contain a dashboard, customer management, inventory, transactions, reports, user settings and authentication.

Each section has its own interface, functionality and data requirements.

If we build every section independently, we end up duplicating code and making the application difficult to maintain.

Modern frontend engineering solves this problem through component-based architecture.

Instead of thinking about an application as a collection of pages, we begin thinking about it as a collection of reusable components.

For example, a dashboard might contain a navigation sidebar, header, notification panel, revenue card and transaction table.

Each of these elements can be developed independently and reused throughout the application.

React is one of the most widely used technologies for building these interfaces.

Next.js builds on React and provides additional application infrastructure, including routing, rendering strategies and production features.

TypeScript introduces stronger typing to JavaScript, helping developers identify certain errors before their applications run.

Throughout this module, we will combine these technologies to build a complete business management dashboard."

#### Visual storyboard

**From individual pages to application architecture**

| Traditional approach | Component approach |
|---|---|
| HTML page | Application |
| Separate CSS | Header, Sidebar, Cards, Tables |
| Separate JS | Reusable components |
| Repeated structures | |

#### Practical exercise

Ask students to examine a business dashboard and identify at least ten components that could be developed independently and reused.

#### Knowledge check

1. What problems does a component-based frontend framework solve compared with manual DOM manipulation?

2. What is the difference between a library such as React and a framework such as Next.js?

3. Why do modern frontend projects use a build step?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. It keeps the interface in sync with data automatically, breaks the interface into reusable, testable components and makes large applications easier to organise.
2. React handles building user interfaces from components. Next.js builds on React and adds routing, server rendering, data fetching and build tooling.
3. To compile JSX and TypeScript, bundle modules, optimise assets and produce efficient files for production.

**Competency:** `FRONTEND_ARCHITECTURE_01`

### Lesson 02: Introduction to React

*15 minutes*

#### Learning objectives

- Understand React.
- Understand declarative interfaces.
- Create a React application.
- Understand the relationship between React and the browser.

#### Narrated lecture script

"React is a JavaScript library used to build user interfaces.

Its central idea is that developers describe what an interface should look like based on the current application data.

React then manages updating the interface when that data changes.

Consider a simple application displaying a customer's name.

In traditional JavaScript, you might manually locate an HTML element and change its text.

With React, you define the interface using components and provide the data that the component should display.

This approach is called declarative programming.

Rather than manually controlling every visual change, you describe the expected interface and allow React to manage the updates.

React applications are built using components.

A component is a reusable piece of interface functionality.

It could be a button, navigation menu, product card or an entire dashboard section.

We will start with small components and gradually combine them into complete application interfaces."

#### Visual direction

- A web page decomposed into a tree of labelled components: App, Header, ProductList, ProductCard, Footer.
- Diagram of state changing and React re-rendering only the affected component.
- Terminal capture creating a new React project with Vite and running the development server.

#### Code demonstration

A React component:

```tsx
function Welcome() {
  return (
    <h1>Welcome to your dashboard</h1>
  );
}

export default Welcome;
```

Explain:

```tsx
function Welcome() defines a component.
```

JSX describes the interface.

```tsx
return specifies what the component renders.

export default makes the component available to other files.
```

#### Practical exercise

Create three React components: Welcome, Navigation and Dashboard.

#### Knowledge check

1. What is a React component?

2. Why must component names start with a capital letter?

3. What does React do when a component's data changes?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. A function that returns a description of part of the user interface, written in JSX, which can be reused and composed with other components.
2. React treats lowercase tags as built-in HTML elements and capitalised tags as components.
3. It re-renders the component, compares the result with the previous output and updates only the parts of the DOM that changed.

**Competency:** `REACT_FUNDAMENTALS_01`

### Lesson 03: JSX and Component Engineering

*15 minutes*

#### Learning objectives

- Understand JSX.
- Write JavaScript expressions inside JSX.
- Understand JSX restrictions.
- Create structured component interfaces.

#### Narrated lecture script

"JSX is a syntax extension commonly used with React.

It allows developers to write interface structures that resemble HTML directly inside JavaScript or TypeScript files.

Although JSX looks like HTML, it is not exactly the same.

JSX is transformed into JavaScript instructions that React can use to construct an interface.

One important feature of JSX is that it allows JavaScript expressions to be embedded inside the interface.

For example, we can display a user's name dynamically rather than hardcoding the same text for every user.

We can also use expressions to calculate values, format information and display data conditionally.

JSX has a few important rules.

Components must return a single enclosing element or fragment.

Many HTML attributes use JavaScript naming conventions, such as className instead of class.

JavaScript expressions are placed inside curly braces.

These rules become familiar as you develop more React applications."

#### Visual direction

- JSX on the left compiling to React.createElement calls on the right.
- Callouts showing curly braces embedding expressions, className and self-closing tags.
- A large component split live into three smaller components.

#### Code demonstration

```tsx
function UserProfile() {
  const name = "Ashley";
  const accountType = "Business";

  return (
    <section>
      <h1>Welcome, {name}</h1>
      <p>Account type: {accountType}</p>
    </section>
  );
}
```

Interactive exercise: Students receive five JSX snippets containing errors and must identify and correct them.

#### Knowledge check

1. Why does JSX use className instead of class?

2. What can be placed inside curly braces in JSX?

3. Why must a component return a single root element?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. class is a reserved word in JavaScript, and JSX compiles to JavaScript.
2. Any JavaScript expression, such as a variable, a calculation or a function call. Statements such as if and for cannot be used directly.
3. A function returns one value. Several siblings must be wrapped in one element or a fragment (<>...</>).

**Competency:** `REACT_JSX_01`

### Lesson 04: Props and Component Composition

*20 minutes*

#### Learning objectives

- Understand props.
- Pass information between components.
- Build reusable components.
- Understand component composition.

#### Narrated lecture script

"One of the most important concepts in React is component reusability.

Imagine building a business dashboard with six financial summary cards.

Each card has a similar design, but the information displayed is different.

One card displays total revenue. Another displays outstanding invoices. Another displays expenses.

Instead of creating six separate components, we can create one reusable component and provide different information to it.

React uses something called props to achieve this.

Props allow a parent component to pass information into a child component.

A component receives those values and uses them to construct its interface.

This makes our applications easier to maintain because we can change the design in one place rather than updating multiple copies."

#### Visual direction

- Data flowing down a component tree as labelled props, from a parent ProductList into each ProductCard.
- A Card component wrapping different content through children.
- A callback prop shown travelling down and an event travelling back up to the parent.

#### Code demonstration

```tsx
type SummaryCardProps = {
  title: string;
  value: string;
};

function SummaryCard({
  title,
  value,
}: SummaryCardProps) {
  return (
    <article>
      <h3>{title}</h3>
      <p>{value}</p>
    </article>
  );
}

function Dashboard() {
  return (
    <main>
      <SummaryCard
        title="Total Revenue"
        value="R85,000"
      />

      <SummaryCard
        title="Outstanding Invoices"
        value="R12,500"
      />
    </main>
  );
}
```

#### Practical exercise

Build reusable product cards, customer cards and financial summary cards.

#### Knowledge check

1. Can a child component change the props it receives?

2. What is the children prop used for?

3. What is prop drilling, and why can it become a problem?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. No. Props are read-only. A child asks the parent to change data by calling a function passed as a prop.
2. To pass nested content into a component, so layout components such as Card or Modal can wrap any content.
3. Passing props through several layers of components that do not use them. It makes components tightly coupled and harder to change.

**Competency:** `REACT_PROPS_01`

### Lesson 05: State and User Interactions

*20 minutes*

#### Learning objectives

- Understand application state.
- Use useState.
- Respond to user interactions.
- Understand how state updates affect rendering.

#### Narrated lecture script

"Props allow information to be passed into components.

However, applications also need to manage information that changes while the user interacts with them.

Consider a shopping cart.

When a customer adds a product, the quantity changes.

When a user clicks a menu button, the navigation panel opens or closes.

When a user completes a form, the interface may display a confirmation message.

These changing values are examples of state.

React provides a hook called useState that allows components to manage state.

A state variable stores a value.

React also provides a function that allows us to update that value.

When the state changes, React schedules the component to render again using the updated information.

This is fundamental to building interactive applications."

#### Visual direction

- A counter component with its state value shown in a box that updates on each click, triggering a re-render flash.
- Incorrect direct mutation of state shown failing to update the screen, then fixed with the setter.
- Updater function example adding three times in one click, comparing stale and correct results.

#### Code demonstration

```tsx
import { useState } from "react";

function Counter() {
  const [count, setCount] = useState(0);

  return (
    <div>
      <p>Current count: {count}</p>

      <button
        onClick={() => setCount(count + 1)}
      >
        Add one
      </button>
    </div>
  );
}
```

Interactive learning component:

- React state demonstration

```tsx
0
```

Conceptual demonstration of a state value changing in response to user interactions.

#### Practical exercise

Build a product quantity selector and a dashboard notification toggle.

#### Knowledge check

1. Why must state be updated with the setter function instead of being changed directly?

2. When should you pass a function to a state setter, as in setCount(c => c + 1)?

3. How should an array in state be updated to add an item?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. React only re-renders when the setter is called. Changing the value directly does not notify React, so the screen does not update.
2. When the new value depends on the previous value, so the update uses the latest state even when several updates are batched.
3. By creating a new array, for example setItems([...items, newItem]), rather than calling push on the existing array.

**Competency:** `REACT_STATE_01`

### Lesson 06: React Hooks

*25 minutes*

#### Learning objectives

- Understand React hooks.
- Use useState.
- Understand useEffect.
- Understand useRef.
- Recognise when memoisation is appropriate.

#### Narrated lecture script

"Hooks allow React components to use capabilities such as state, lifecycle-related synchronisation and references.

You have already encountered useState.

We will now introduce several additional hooks.

The first is useEffect.

useEffect is used to synchronise a component with external systems, such as browser APIs, subscriptions or network-related effects.

For example, a component might subscribe to an event and remove that subscription when it is no longer needed.

The second is useRef.

A reference can hold a value that persists between renders without triggering another render when changed.

It is also commonly used to access DOM elements.

We will also introduce useMemo and useCallback.

These hooks can help avoid certain unnecessary calculations or function identity changes, but they should not be used automatically.

Premature optimisation can make code more complicated without improving performance.

The objective is to understand what each hook does and when it is appropriate."

#### Visual direction

- Component lifecycle timeline showing mount, update and unmount, with useEffect running after render.
- Dependency array variations shown side by side: no array, empty array, array with values.
- A data fetch inside useEffect with a cleanup function cancelling a stale request.

#### Code demonstration

```tsx
import { useEffect, useState } from "react";

function Clock() {
  const [time, setTime] = useState(
    new Date()
  );

  useEffect(() => {
    const interval = setInterval(() => {
      setTime(new Date());
    }, 1000);

    return () => clearInterval(interval);
  }, []);

  return (
    <p>{time.toLocaleTimeString()}</p>
  );
}
```

Explain:

- State stores the current time.
- The effect creates an interval.
- The cleanup function removes the interval.
- The empty dependency array means the effect is set up when the component mounts.

#### Practical exercise

Build a live clock and a component that subscribes to and cleans up an event listener.

#### Knowledge check

1. When does a useEffect with an empty dependency array run?

2. What is the purpose of an effect's cleanup function?

3. What are the rules of hooks?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Once, after the component first renders.
2. To undo what the effect set up, such as removing listeners, clearing timers or cancelling requests, before the effect runs again or the component unmounts.
3. Call hooks only at the top level of a component or custom hook, never inside conditions or loops, and only from React functions.

**Competency:** `REACT_HOOKS_01`

### Lesson 07: Lists and Conditional Rendering

*20 minutes*

#### Learning objectives

- Render dynamic lists.
- Use .map().
- Understand React keys.
- Display content conditionally.

#### Narrated lecture script

"Real-world applications rarely display static information.

A business dashboard might display hundreds of customers, transactions or products.

Instead of manually writing an individual component for every record, we can generate interface elements from data.

React commonly uses JavaScript's map method to transform arrays into collections of components.

Every element in a rendered list should have a stable key.

Keys help React identify which items have changed, been added or removed.

We can also display different interface elements depending on application conditions.

For example, a transaction table might display a list of transactions when records exist.

If no records exist, we can display an empty state.

If data is being loaded, we can display a loading indicator.

If an error occurs, we can display an appropriate message.

These patterns are essential for professional frontend applications."

#### Visual direction

- An array of orders rendered into a list with map, each item tagged with its key.
- Reorder animation showing why index keys cause the wrong item to keep its state.
- Loading, empty and populated states of the same list shown with conditional rendering.

#### Code demonstration

```tsx
type Customer = {
  id: number;
  name: string;
};

const customers: Customer[] = [
  { id: 1, name: "John" },
  { id: 2, name: "Sarah" },
  { id: 3, name: "David" },
];

function CustomerList() {
  return (
    <ul>
      {customers.map((customer) => (
        <li key={customer.id}>
          {customer.name}
        </li>
      ))}
    </ul>
  );
}
```

#### Practical exercise

Create a customer list that displays an empty state when no customers exist.

#### Knowledge check

1. Why does React need a key on list items?

2. Why is an array index usually a poor key?

3. What is a risk of writing {count && <Badge />} when count can be 0?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Keys identify each item between renders, so React can update, reorder and keep state for the correct item.
2. If items are added, removed or reordered, the index changes, so React may attach state to the wrong item.
3. When count is 0, React renders the 0 itself. Use {count > 0 && <Badge />} instead.

**Competency:** `REACT_LISTS_01`

### Lesson 08: Forms and Input Management

*25 minutes*

#### Learning objectives

- Build React forms.
- Understand controlled inputs.
- Manage form state.
- Validate user input.
- Handle form submission.

#### Narrated lecture script

"Forms are among the most important parts of business applications.

Users need to create accounts, register customers, add products, submit transactions and update records.

In React, we commonly use controlled inputs.

A controlled input is connected to React state.

This means the input's displayed value is managed by the application.

When a user types something, an event handler updates the state.

When the form is submitted, the application can validate the information before continuing.

Validation should happen at more than one level.

Frontend validation improves the user experience by providing immediate feedback.

However, frontend validation is not a security boundary.

A user can bypass browser-side validation.

The backend must independently validate incoming information before accepting it."

#### Visual direction

- A controlled input with its value flowing from state and each keystroke updating state.
- Form submit flow: validate, show field errors, disable the button while submitting, show a success message.
- Comparison of controlled and uncontrolled inputs.

#### Code demonstration

```tsx
import { useState } from "react";

function CustomerForm() {
  const [name, setName] = useState("");

  function handleSubmit(
    event: React.FormEvent<HTMLFormElement>
  ) {
    event.preventDefault();

    if (!name.trim()) {
      return;
    }

    alert(`Customer added: ${name}`);
  }

  return (
    <form onSubmit={handleSubmit}>
      <label htmlFor="customer-name">
        Customer name
      </label>

      <input
        id="customer-name"
        value={name}
        onChange={(event) =>
          setName(event.target.value)
        }
      />

      <button type="submit">
        Add customer
      </button>
    </form>
  );
}
```

#### Practical exercise

Build a customer registration form with required fields, email validation and success/error messages.

#### Knowledge check

1. What is a controlled input?

2. Why disable a submit button while a request is in progress?

3. Where should form validation happen in a React application with an API?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. An input whose value comes from React state and is updated through an onChange handler, so React is the single source of truth.
2. To prevent duplicate submissions and show the user that the action is being processed.
3. In the browser for immediate feedback, and again on the server, which is the authority.

**Competency:** `REACT_FORMS_01`

### Lesson 09: Component Architecture and Custom Hooks

*25 minutes*

#### Learning objectives

- Organise frontend applications.
- Separate concerns.
- Understand composition.
- Create reusable custom hooks.
- Avoid unnecessarily large components.

#### Narrated lecture script

"As applications grow, component organisation becomes increasingly important.

A component that handles navigation, API requests, form validation, data transformation and visual presentation all at once becomes difficult to understand.

Professional frontend engineering involves separating responsibilities.

For example, a customer management section might contain:

- A page component responsible for arranging the section.
- A customer table responsible for displaying records.
- A customer form responsible for collecting information.
- A customer service responsible for interacting with the API.
- A custom hook responsible for sharing reusable stateful behaviour.
- Custom hooks allow us to extract reusable React logic into functions whose names begin with the word use.

This allows us to share behaviour without duplicating implementation across multiple components."

#### Visual direction

- Folder structure diagram grouping components by feature with shared ui components.
- Repeated fetch logic in two components extracted into a useFetch custom hook.
- Container and presentational components drawn as two layers.

#### Code demonstration

```tsx
import { useState } from "react";

function useToggle(initialValue = false) {
  const [value, setValue] = useState(initialValue);

  function toggle() {
    setValue(current => !current);
  }

  return { value, toggle };
}
```

Usage:

```tsx
function Sidebar() {
  const { value, toggle } = useToggle(true);

  return (
    <div>
      <button onClick={toggle}>
        Toggle sidebar
      </button>

      {value && <aside>Navigation</aside>}
    </div>
  );
}
```

#### Practical exercise

Refactor an oversized component into smaller reusable components and extract at least one custom hook.

#### Knowledge check

1. What is a custom hook?

2. Do two components that use the same custom hook share state?

3. Why separate data-fetching logic from presentational components?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. A function whose name starts with use that calls other hooks to package reusable stateful logic.
2. No. Each call to the hook has its own independent state.
3. Presentational components become simpler, reusable and easy to test with sample data, while the data logic can change in one place.

**Competency:** `REACT_ARCHITECTURE_01`

### Lesson 10: Introduction to TypeScript with React

*25 minutes*

#### Learning objectives

- Understand why TypeScript is used.
- Type component props.
- Type state variables.
- Understand interfaces and type aliases.
- Identify common typing errors.

#### Narrated lecture script

"JavaScript allows us to build powerful applications, but it does not enforce many of the rules that developers expect their data to follow.

For example, a customer record might be expected to contain an identifier, name, email address and phone number.

Without an agreed structure, different parts of an application might accidentally use different property names or data types.

TypeScript introduces a type system on top of JavaScript.

It allows us to describe the structure of data and the expected inputs and outputs of functions.

When used with React, TypeScript helps us define component props, state values, event handlers and API responses.

This makes larger frontend applications easier to maintain.

It is important to understand that TypeScript checks types during development and compilation.

It does not automatically validate incoming data at runtime.

External data must still be validated when necessary."

#### Visual direction

- A props interface shown beside a component, with an editor error appearing when a required prop is missing.
- Typed useState for a list of products, with autocomplete suggesting the correct fields.
- Event handler typed with React.ChangeEvent<HTMLInputElement>.

#### Code demonstration

```tsx
type Customer = {
  id: number;
  name: string;
  email: string;
  active: boolean;
};

type CustomerCardProps = {
  customer: Customer;
};

function CustomerCard({
  customer,
}: CustomerCardProps) {
  return (
    <article>
      <h3>{customer.name}</h3>
      <p>{customer.email}</p>
      <p>
        {customer.active ? "Active" : "Inactive"}
      </p>
    </article>
  );
}
```

#### Practical exercise

Convert an existing JavaScript React component into a TypeScript component.

#### Knowledge check

1. How do you type a component's props in TypeScript?

2. What is the difference between an optional and a required prop?

3. Why avoid the any type?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Define a type or interface for the props and annotate the function parameter, for example function Card({ title }: CardProps).
2. An optional prop is marked with ? and may be undefined. A required prop must always be passed or TypeScript reports an error.
3. It switches off type checking for that value, so errors TypeScript would normally catch can reach production.

**Competency:** `REACT_TYPESCRIPT_01`

### Lesson 11: Advanced TypeScript for Frontend Applications

*25 minutes*

#### Learning objectives

- Understand interfaces and type aliases.
- Understand optional properties.
- Use union types.
- Type API responses.
- Model application states safely.

#### Narrated lecture script

"TypeScript becomes particularly useful when applications contain many different types of data.

Consider a transaction.

A transaction might be pending, completed, failed or cancelled.

Instead of storing an unrestricted string, we can define a union type that allows only specific values.

This reduces accidental inconsistencies.

We can also define interfaces and type aliases to represent more complex data structures.

Another important concept is discriminated unions.

These allow us to represent different possible states of an application in a way that makes invalid combinations harder to express.

For example, a data request should be in a loading state, an error state or a successful state.

By modelling these states carefully, we can write clearer and more reliable frontend code."

#### Visual direction

- Union type for an order status drawn as a set of allowed values, with an invalid value rejected.
- A discriminated union for request state (loading, success, error) narrowing in a switch.
- Generic List component reused for products and customers with type safety.

#### Code demonstration

```tsx
type RequestState<T> =
  | { status: "loading" }
  | { status: "error"; message: string }
  | { status: "success"; data: T };

type Transaction = {
  id: string;
  amount: number;
};

function TransactionStatus({
  state,
}: {
  state: RequestState<Transaction[]>;
}) {
  if (state.status === "loading") {
    return <p>Loading...</p>;
  }

  if (state.status === "error") {
    return <p>{state.message}</p>;
  }

  return (
    <p>
      Transactions: {state.data.length}
    </p>
  );
}
```

#### Practical exercise

Define TypeScript models for customers, products, transactions and API request states.

#### Knowledge check

1. What is a discriminated union?

2. What do generics allow you to do?

3. What do the Partial<T> and Pick<T, K> utility types produce?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. A union of object types that share a literal field, such as status, which TypeScript uses to narrow to the correct type.
2. Write functions, components or types that work with many types while keeping type safety, for example List<T>.
3. Partial<T> makes every property of T optional. Pick<T, K> creates a type with only the chosen keys of T.

**Competency:** `TYPESCRIPT_APPLICATIONS_01`

### Lesson 12: Introduction to Next.js

*20 minutes*

#### Learning objectives

- Understand Next.js.
- Understand its relationship with React.
- Understand application routing and rendering.
- Create a Next.js application.

#### Narrated lecture script

"React provides the foundation for building user interfaces.

However, a complete web application also needs routing, rendering infrastructure, asset optimisation and a structured application environment.

Next.js is a React framework that provides these capabilities.

It gives developers an established structure for building full-stack web applications.

Next.js includes a routing system based on the application's file structure.

It also supports different rendering approaches.

Some parts of an application can be rendered on the server.

Other parts can run in the browser when user interaction is required.

Next.js also provides tools for optimising images, managing metadata and building production applications.

Throughout this module, we will use the App Router architecture."

#### Visual direction

- Comparison of client-side rendering and server rendering timelines showing when content becomes visible.
- Terminal capture creating a Next.js project and opening the generated folder structure.
- A page source view showing server-rendered HTML present before JavaScript loads.

#### Code demonstration

Create a project:

```bash
npx create-next-app@latest business-dashboard
```

Recommended configuration:

| Option | Setting |
|---|---|
| TypeScript | Yes |
| ESLint | Yes |
| Tailwind CSS | Optional, but recommended for this course |
| App Router | Yes |
| Source directory | Yes |
| Import alias | `@/*` |

Start the development server:

```bash
cd business-dashboard
npm run dev
```

#### Practical exercise

Create a working Next.js project and customise its initial homepage.

#### Knowledge check

1. What does Next.js add on top of React?

2. What is one benefit of server rendering?

3. Which folder holds routes in a project using the App Router?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. File-based routing, server rendering and static generation, server components, data fetching patterns, API routes and an optimised build pipeline.
2. Content is sent as HTML, so it appears faster and is readable by search engines before JavaScript runs.
3. The app directory.

**Competency:** `NEXTJS_FOUNDATIONS_01`

### Lesson 13: Next.js App Router

*25 minutes*

#### Learning objectives

- Understand file-based routing.
- Create application pages.
- Create shared layouts.
- Navigate between routes.
- Understand dynamic route segments.

#### Narrated lecture script

"Next.js uses a file-based routing system.

This means the structure of certain files and folders determines the routes available in the application.

The App Router uses a directory called app.

Inside this directory, we create folders representing different route segments.

A page file defines the interface for a particular route.

A layout file defines a shared interface structure that can wrap multiple pages.

For example, a business management application might have a dashboard route, customers route, inventory route and reports route.

We can create a shared layout containing the navigation sidebar and header.

Each page then displays its own content inside that shared structure.

This approach helps us build consistent multi-page applications without duplicating the same interface elements."

#### Visual direction

- The app folder tree mapped to URLs, with each page.tsx lighting up its route.
- A shared layout persisting while navigation swaps the page inside it.
- Dynamic segment [id] resolving to a real order number in the address bar.

#### Example structure

```text
src/
  app/
    layout.tsx
    page.tsx
    dashboard/
      page.tsx
    customers/
      page.tsx
      [id]/
        page.tsx
    inventory/
      page.tsx
    reports/
      page.tsx
```

`customers/page.tsx` renders the customer list. `customers/[id]/page.tsx` renders a single customer record.

#### Code demonstration

```tsx
import Link from "next/link";

export default function Navigation() {
  return (
    <nav>
      <Link href="/dashboard">
        Dashboard
      </Link>

      <Link href="/customers">
        Customers
      </Link>

      <Link href="/inventory">
        Inventory
      </Link>
    </nav>
  );
}
```

#### Practical exercise

Create four routes and a shared application layout.

#### Knowledge check

1. What file makes a folder in the app directory into a route?

2. What is the purpose of layout.tsx?

3. How do you create a route such as /orders/123?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. page.tsx (or page.js).
2. It wraps the pages below it with shared interface, such as navigation, and persists across navigation between those pages.
3. Create app/orders/[id]/page.tsx and read the id from the route parameters.

**Competency:** `NEXTJS_ROUTING_01`

### Lesson 14: Server and Client Components

*30 minutes*

#### Learning objectives

- Understand server components.
- Understand client components.
- Understand the "use client" directive.
- Understand where interactivity belongs.
- Make appropriate rendering decisions.

#### Narrated lecture script

"One of the most important architectural concepts in modern Next.js is the distinction between server and client components.

In the App Router, components are server components by default.

A server component is rendered on the server and is useful for presenting content, accessing server-side resources and reducing the amount of JavaScript sent to the browser.

Client components are used when we need browser-based interactivity.

For example, a dashboard containing a button that opens a menu needs client-side interactivity.

A page displaying static information may not need to be a client component.

We identify a client component using the use client directive at the top of the file.

This distinction matters because client components have access to browser APIs and React client-side hooks, while server components have access to server-side capabilities.

However, client components can still be pre-rendered by Next.js. The distinction is not simply that one is visible in the browser and the other is not.

A common mistake is marking an entire application as a client component unnecessarily.

Instead, we should keep interactive components as small and focused as practical.

Server and client components can be composed together, but the boundary between them must be understood."

#### Visual direction

- Two-column diagram of server components and client components, listing what each can do.
- The use client boundary drawn as a line in the component tree.
- Bundle size comparison when an interactive widget is moved into a small client component.

#### Code demonstration

Server component:

```tsx
export default async function DashboardPage() {
  const summary = {
    revenue: 85000,
    customers: 42,
  };

  return (
    <main>
      <h1>Dashboard</h1>
      <p>Revenue: R{summary.revenue}</p>
      <p>Customers: {summary.customers}</p>
    </main>
  );
}
```

Client component:

- "use client";

```tsx
import { useState } from "react";

export default function MenuButton() {
  const [open, setOpen] = useState(false);

  return (
    <div>
      <button
        onClick={() => setOpen(!open)}
      >
        Menu
      </button>

      {open && <nav>Navigation links</nav>}
    </div>
  );
}
```

#### Practical exercise

Take a dashboard page and separate server-rendered content from interactive client components.

#### Knowledge check

1. When must a component be a client component?

2. Why are server components the default in the App Router?

3. Can a server component import a client component?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. When it uses state, effects, event handlers or browser-only APIs.
2. They run on the server, can access data directly and send no component JavaScript to the browser, which reduces bundle size.
3. Yes. A client component cannot import a server component directly, but it can receive one as children.

**Competency:** `NEXTJS_RENDERING_01`

### Lesson 15: API Integration and Data Management

*30 minutes*

#### Learning objectives

- Connect frontend applications to APIs.
- Understand HTTP requests.
- Fetch and display data.
- Handle loading and error states.
- Organise API communication.
- Understand environment variables.

#### Narrated lecture script

"Up to this point, we have primarily worked with information stored directly inside our frontend application.

Real business applications need to communicate with backend services.

For example, when a user opens the customer management page, the frontend needs to retrieve customer records from an API.

When a user creates a new customer, the frontend needs to submit that information to the backend.

This communication usually happens through HTTP requests.

The frontend sends a request to an API endpoint.

The backend processes that request and returns a response.

The frontend then updates the interface based on the result.

However, network requests are not guaranteed to succeed.

A server might be unavailable.

An internet connection might fail.

A request might take several seconds.

A record might not exist.

Professional frontend applications must account for these situations.

We will therefore build interfaces that explicitly manage loading, error, empty and successful states."

#### Visual direction

- Data flow diagram from database or API through a server component to rendered HTML.
- Mutation flow: form submit, server action or API call, revalidation, updated list.
- Network tab showing cached and uncached requests.

#### Code demonstration

```ts
type Customer = {
  id: number;
  name: string;
};

async function getCustomers(): Promise<Customer[]> {
  const response = await fetch(
    "https://example.com/api/customers"
  );

  if (!response.ok) {
    throw new Error("Unable to load customers");
  }

  return response.json();
}
```

A client-side state example:

- "use client";

```tsx
import { useEffect, useState } from "react";

type Customer = {
  id: number;
  name: string;
};

export default function CustomersPage() {
  const [customers, setCustomers] =
    useState<Customer[]>([]);

  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    const controller = new AbortController();

    async function loadCustomers() {
      try {
        const response = await fetch(
          "/api/customers",
          { signal: controller.signal }
        );

        if (!response.ok) {
          throw new Error("Request failed");
        }

        const data: Customer[] =
          await response.json();

        setCustomers(data);
      } catch (err) {
        if (
          err instanceof Error &&
          err.name !== "AbortError"
        ) {
          setError(err.message);
        }
      } finally {
        if (!controller.signal.aborted) {
          setLoading(false);
        }
      }
    }

    loadCustomers();

    return () => controller.abort();
  }, []);

  if (loading) return <p>Loading customers...</p>;

  if (error) return <p>{error}</p>;

  if (customers.length === 0) {
    return <p>No customers found.</p>;
  }

  return (
    <ul>
      {customers.map(customer => (
        <li key={customer.id}>
          {customer.name}
        </li>
      ))}
    </ul>
  );
}
```

Explain that this is a client-side fetching example. In Next.js, server-side data fetching is also appropriate for many pages, depending on the data and interactivity requirements.

Important security lesson:

Environment variables prefixed with NEXT_PUBLIC_ can be exposed to the browser. Private API keys, database credentials and secret tokens must never be placed in client-side code.

#### Practical exercise

Connect a customer page to a mock API and implement loading, error, empty and successful states.

#### Knowledge check

1. Where should secret API keys be used in a Next.js application?

2. Why does data need revalidating after a mutation?

3. What three states should an interface handle for every request?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Only in server-side code, such as server components, route handlers or server actions, never in client components.
2. Cached data would otherwise remain stale, so the interface would not show the change the user just made.
3. Loading, success and error.

**Competency:** `FRONTEND_API_INTEGRATION_01`

### Lesson 16: Authentication Interfaces and Application Permissions

*25 minutes*

#### Learning objectives

- Understand authentication.
- Understand the frontend's role in authentication.
- Build login and logout interfaces.
- Understand session states.
- Understand role-based UI presentation.
- Distinguish authentication from authorisation.

#### Narrated lecture script

"Most business applications require users to sign in.

A user might enter an email address and password, submit the information and receive an authenticated session.

The frontend is responsible for presenting the authentication interface and responding to the authentication state.

For example, an unauthenticated user might see a sign-in page.

An authenticated user might see the dashboard.

A user with an administrator role might see additional navigation options.

However, we must understand an important security distinction.

The frontend does not provide authoritative security.

Hiding an administrator button does not prevent someone from attempting to access the underlying API.

A user can manipulate browser code, modify requests or call API endpoints directly.

The backend must independently verify identity and enforce permissions on every protected operation.

In this module, we will build the authentication experience and understand its responsibilities.

Actual authentication infrastructure, secure sessions and backend authorisation will be developed in the backend module."

#### Visual direction

- Login flow diagram from form to API, session cookie and redirect to the dashboard.
- Two dashboard views for an owner and a staff member, with permitted actions highlighted.
- A hidden button in the interface beside a direct API request still being rejected by the server.

#### Code demonstration

```tsx
type User = {
  name: string;
  role: "admin" | "staff";
};

function DashboardNavigation({
  user,
}: {
  user: User;
}) {
  return (
    <nav>
      <a href="/dashboard">Dashboard</a>
      <a href="/customers">Customers</a>

      {user.role === "admin" && (
        <a href="/settings">
          Administration
        </a>
      )}
    </nav>
  );
}
```

Critical distinction:

The example controls what the interface displays. It does not secure the settings route or API. Those checks must happen on the server.

#### Practical exercise

Build a login page, authentication state display, logout interface and administrator/staff navigation variations.

#### Knowledge check

1. Is hiding a button enough to stop an unauthorised user from performing an action?

2. Why are httpOnly cookies often used for session tokens?

3. What should happen when an unauthenticated user visits a protected page?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. No. Hiding it only improves the interface. The server must check permissions on every request.
2. JavaScript cannot read them, which reduces the risk of tokens being stolen through cross-site scripting.
3. They should be redirected to the login page, ideally with a return path so they come back after signing in.

**Competency:** `FRONTEND_AUTH_UI_01`

### Lesson 17: Building Data-Driven Dashboards

*25 minutes*

#### Learning objectives

- Display business data.
- Build reusable dashboard cards.
- Present charts and tables.
- Understand data formatting.
- Build responsive dashboard layouts.

#### Narrated lecture script

"Business applications are often designed to help users understand what is happening inside their organisations.

A dashboard should make important information easy to understand.

For example, a business owner might want to see revenue, expenses, outstanding invoices, customer activity and recent transactions.

The frontend needs to turn raw information into a clear visual presentation.

We can use reusable components to display financial summaries.

Tables can present detailed records.

Charts can help users understand changes over time.

However, visual presentation must not distort the underlying information.

We should use appropriate scales, clear labels and meaningful units.

We should also ensure that dashboard components work on smaller screens.

The objective is not simply to make a dashboard look attractive.

It is to communicate information accurately and efficiently."

#### Visual direction

- A dashboard assembled tile by tile: summary cards, a sales chart, a recent orders table.
- Table with sorting, filtering and pagination controls driven by URL search parameters.
- Skeleton loading placeholders replaced by data.

#### Code demonstration

```tsx
type MetricProps = {
  title: string;
  amount: number;
};

function MetricCard({
  title,
  amount,
}: MetricProps) {
  const formatted = new Intl.NumberFormat(
    "en-ZA",
    {
      style: "currency",
      currency: "ZAR",
    }
  ).format(amount);

  return (
    <article>
      <h3>{title}</h3>
      <strong>{formatted}</strong>
    </article>
  );
}
```

#### Practical exercise

Build a dashboard with:

- Revenue summary.
- Expenses summary.
- Outstanding invoices.
- Customer count.
- Recent transactions.
- Revenue chart.

Use mock data initially. Real data integration will follow in the backend module.

#### Knowledge check

1. Why store table filters and page numbers in the URL?

2. Why paginate large tables instead of loading every row?

3. What should a dashboard show when there is no data yet?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Users can bookmark, share and refresh the view without losing it, and the back button works as expected.
2. It reduces load time, memory and server work, and keeps the interface usable.
3. A clear empty state explaining that no data exists and, where possible, an action to add the first record.

**Competency:** `FRONTEND_DASHBOARDS_01`

### Lesson 18: Testing, Accessibility and Frontend Quality

*30 minutes*

#### Learning objectives

- Understand frontend testing.
- Write component tests.
- Understand end-to-end testing.
- Apply accessibility principles.
- Understand keyboard navigation.
- Test form behaviour.

#### Narrated lecture script

"Building an interface that works once is not the same as building a reliable application.

A professional frontend should be tested.

We need to know whether buttons work, forms validate correctly, information appears as expected and important user journeys remain functional.

We will introduce two testing approaches.

The first is component testing.

Component tests allow us to test individual interface elements in isolation.

For example, we can test whether a customer form displays validation errors when required fields are missing.

The second is end-to-end testing.

End-to-end tests simulate a user interacting with the application.

For example, a test might open the application, navigate to customers, create a customer and verify that the new record appears.

We will also cover accessibility.

A usable application should support people navigating through a keyboard, using assistive technologies and interacting with different screen sizes.

Accessibility is not an optional decoration.

It is part of responsible frontend engineering."

Recommended testing stack:

- Vitest for test execution.
- React Testing Library for component tests.
- Playwright for browser-based end-to-end tests.

#### Visual direction

- Test runner output for component tests using React Testing Library.
- Keyboard-only navigation through a form with focus outlines visible.
- Accessibility audit report showing a contrast issue fixed and rechecked.

#### Code demonstration

```tsx
import { render, screen } from "@testing-library/react";
import { describe, it, expect } from "vitest";

function Greeting() {
  return <h1>Welcome to your dashboard</h1>;
}

describe("Greeting", () => {
  it("displays the welcome message", () => {
    render(<Greeting />);

    expect(
      screen.getByRole("heading", {
        name: "Welcome to your dashboard",
      })
    ).toBeTruthy();
  });
});
```

#### Practical exercise

Write tests for a customer form, navigation component and dashboard summary card.

#### Knowledge check

1. Why does React Testing Library encourage finding elements by role or label?

2. Name two checks for keyboard accessibility.

3. Why is colour alone not enough to show an error?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. It tests the component the way users and assistive technology find elements, which makes tests more meaningful and less tied to implementation details.
2. Every interactive element can be reached with Tab in a logical order, and focus is clearly visible. Controls can be activated with Enter or Space.
3. Some users cannot distinguish colours. Errors also need text, and often an icon.

**Competency:** `FRONTEND_QUALITY_01`

### Lesson 19: Frontend Performance and Production Readiness

*25 minutes*

#### Learning objectives

- Understand frontend performance.
- Understand rendering and bundle size.
- Optimise images.
- Understand code splitting.
- Understand caching concepts.
- Understand Core Web Vitals.
- Prepare an application for production.

#### Narrated lecture script

"A frontend application can be visually impressive and still provide a poor user experience if it loads slowly or responds inconsistently.

Performance is therefore an important part of frontend engineering.

One common problem is sending too much JavaScript to the browser.

Large JavaScript bundles can delay application interactivity.

We can improve this by splitting code and loading certain features only when needed.

Images can also significantly affect performance.

Large images should be appropriately sized and compressed.

Next.js provides image optimisation capabilities through its image component.

We should also understand caching.

Caching allows certain resources or responses to be reused rather than repeatedly retrieved.

However, caching must be designed carefully when dealing with user-specific or sensitive business information.

Finally, we will introduce Core Web Vitals.

These metrics help evaluate aspects of the user experience, including loading performance, responsiveness and visual stability.

Performance is not achieved through one trick.

It is the result of good architectural decisions, measurement and continuous improvement."

#### Visual direction

- Lighthouse report before and after optimisation, with scores and key metrics highlighted.
- Image optimisation demonstration comparing an unoptimised image with next/image.
- Production build output listing route sizes.

#### Practical exercise

Students must:

- Identify unnecessarily large assets.
- Optimise image loading.
- Inspect JavaScript bundle size.
- Identify unnecessary client components.
- Test mobile responsiveness.
- Measure performance using Lighthouse.
- Document improvements.

#### Knowledge check

1. Why should performance be measured in a production build rather than the development server?

2. Name two ways to reduce the JavaScript sent to the browser.

3. What is a production readiness checklist used for?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. The development server adds debugging tools and skips optimisations, so its performance does not reflect what users experience.
2. Keep components on the server where possible, and load heavy client components lazily with dynamic import.
3. To confirm that a build passes tests, has no console errors, handles errors and loading states, uses correct environment variables and meets performance and accessibility targets before release.

**Competency:** `FRONTEND_PERFORMANCE_01`

## 5. Final lesson and practical project

### Lesson 20: Business Management Dashboard

*Major practical assessment*

Project duration: 3-5 days of focused work, approximately 10-15 hours.

#### Visual direction

- Opening montage of the finished dashboard: login, overview cards, customers, products, invoices.
- Architecture diagram of the project structure, routes and data flow.
- Checklist overlay of the required sections ticking off during the walkthrough.

#### Project objective

Build the complete frontend of a fictional business management platform.

The fictional company is called Operandi Business Systems.

The application will provide business owners with an interface for managing customers, products, inventory, sales and financial reporting.

The application must be developed using:

- Next.js.
- React.
- TypeScript.
- Tailwind CSS or an equivalent CSS approach.
- Git and GitHub.
- Vitest and React Testing Library.
- Playwright.

The project uses mock data and a mock API at this stage. A real backend will be introduced in Module 05.

#### Required application sections

| # | Section | Contents |
|---|---|---|
| 1 | Dashboard | Financial summaries, revenue chart, recent activity and business metrics. |
| 2 | Customer management | Customer listing, search, filters, details and customer registration. |
| 3 | Products and inventory | Product records, stock quantities, categories and inventory status. |
| 4 | Sales and transactions | Transaction history, status labels, search and filtering. |
| 5 | Reports | Revenue trends, expense summaries and transaction reporting. |
| 6 | Authentication interface | Sign-in, logout, user profile and role-based navigation presentation. |

#### Functional requirements

Students must implement:

- Responsive sidebar and navigation.
- Dashboard cards.
- Search and filtering.
- Customer creation and editing interfaces.
- Product creation and editing interfaces.
- Transaction listing.
- Data tables with meaningful empty states.
- Form validation.
- Loading and error states.
- Reusable modal or dialog components.
- Responsive charts.
- Authentication interface.
- Role-based UI presentation.
- Reusable components and custom hooks.
- API integration through a centralised API layer.
- TypeScript data models.
- Component tests.
- At least three Playwright end-to-end tests.

Security requirement: The project must not claim that frontend role checks secure sensitive functionality. All actual permission enforcement will be implemented by the backend in Module 05.

#### Suggested project architecture

```text
src/
  app/
    (auth)/
      login/
        page.tsx

    dashboard/
      page.tsx

    customers/
      page.tsx

    inventory/
      page.tsx

    transactions/
      page.tsx

    reports/
      page.tsx

    layout.tsx

  components/
    layout/
      Sidebar.tsx
      Header.tsx

    dashboard/
      MetricCard.tsx
      RevenueChart.tsx

    customers/
      CustomerTable.tsx
      CustomerForm.tsx

    inventory/
      ProductTable.tsx
      ProductForm.tsx

    transactions/
      TransactionTable.tsx

    ui/
      Button.tsx
      Input.tsx
      Modal.tsx
      DataTable.tsx

  hooks/
    useCustomers.ts
    useProducts.ts
    useToggle.ts

  services/
    api-client.ts
    customer-service.ts
    product-service.ts

  types/
    customer.ts
    product.ts
    transaction.ts

  lib/
    formatters.ts
    validators.ts

  tests/
```

This is a recommended starting structure, not a rigid rule. Students should understand why files and responsibilities are separated.

## 6. Final assessment rubric

Total: 100 marks.

| Assessment area | Marks |
|---|---|
| React fundamentals and component composition | 10 |
| TypeScript implementation | 10 |
| Next.js routing and architecture | 10 |
| Dashboard design and user experience | 10 |
| Customer and inventory functionality | 15 |
| API integration and state management | 10 |
| Forms and validation | 10 |
| Testing and accessibility | 10 |
| Performance and responsive design | 5 |
| Git, documentation and code quality | 5 |
| Project explanation and technical understanding | 5 |

#### Pass requirements

- Minimum overall mark: 70%.
- Core customer and inventory functionality must work.
- No critical runtime errors.
- Application must be responsive.
- Required tests must pass.
- Student must demonstrate understanding of their own implementation.
- A student who achieves 70% overall but cannot explain or modify their own code should be referred for further assessment.

## 7. Automated assessment scenarios

The assessment engine should test the following.

| Test | Expected result |
|---|---|
| Application startup | Application loads without critical errors |
| Dashboard navigation | All required sections are accessible |
| Customer creation | Valid customer can be submitted |
| Customer validation | Invalid fields produce appropriate errors |
| Customer search | Results match search criteria |
| Product creation | New product appears in the product list |
| Inventory display | Stock values are displayed correctly |
| Transaction filtering | Status and search filters work |
| Empty states | Empty lists show meaningful messages |
| API failure | User sees an appropriate error state |
| Responsive layout | Navigation and content adapt to mobile |
| Keyboard navigation | Main interactive controls are accessible |
| Component tests | Required component tests pass |
| E2E tests | Required user journeys pass |

#### AI grading rubric

The AI assessment agent should evaluate:

- Whether the student has implemented the required functionality.
- Whether the code is logically structured.
- Whether TypeScript has been used meaningfully.
- Whether the student has used React appropriately.
- Whether Next.js architecture is understood.
- Whether API states are handled correctly.
- Whether the interface is accessible.
- Whether tests demonstrate actual functionality.
- Whether the student can explain their implementation.
- The agent must not award marks simply because a project looks visually attractive.

Automated test results should be used as evidence, not treated as a complete substitute for reviewing architecture and reasoning.

## 8. Examination

#### Module 04 examination

**Format:** 60 marks, 90 minutes.

| Section | Assessment | Marks |
|---|---|---|
| A | React and JSX fundamentals | 10 |
| B | Props, state and hooks | 10 |
| C | TypeScript and component architecture | 10 |
| D | Next.js and rendering concepts | 10 |
| E | API integration and frontend security | 10 |
| F | Debugging and practical code interpretation | 10 |
| Total |  | 60 |

Suggested pass mark: 70%.

Students must complete the examination independently without AI-generated answers. They may use documentation if the examination instructions permit it.

## 9. Competency framework

The platform should track demonstrated competencies rather than simply recording whether a student watched a video.

| Competency ID | Demonstrated ability |
|---|---|
| FRONTEND_ARCHITECTURE_01 | Explain frontend architecture |
| REACT_FUNDAMENTALS_01 | Create React components |
| REACT_JSX_01 | Write valid JSX |
| REACT_PROPS_01 | Pass and use component props |
| REACT_STATE_01 | Manage component state |
| REACT_HOOKS_01 | Use React hooks appropriately |
| REACT_LISTS_01 | Render dynamic lists |
| REACT_FORMS_01 | Build controlled forms |
| REACT_ARCHITECTURE_01 | Build reusable architecture |
| REACT_TYPESCRIPT_01 | Type React components |
| TYPESCRIPT_APPLICATIONS_01 | Model application data and states |
| NEXTJS_FOUNDATIONS_01 | Create Next.js applications |
| NEXTJS_ROUTING_01 | Implement App Router navigation |
| NEXTJS_RENDERING_01 | Understand server/client boundaries |
| FRONTEND_API_INTEGRATION_01 | Integrate frontend with APIs |
| FRONTEND_AUTH_UI_01 | Build authentication interfaces |
| FRONTEND_DASHBOARDS_01 | Build data-driven dashboards |
| FRONTEND_QUALITY_01 | Test and improve interfaces |
| FRONTEND_PERFORMANCE_01 | Apply performance improvements |
| MODULE_04_PROJECT | Deliver a complete frontend application |

Each competency should have three possible states:

- Not demonstrated.
- Developing.
- Competent.
- A competency should only be marked competent after the student produces sufficient practical evidence.

## 10. AI tutor integration

The AI tutor should understand the current lesson, the student's previous competencies and the code they are working on.

It should provide explanations and debugging assistance without automatically completing every exercise.

#### Example tutor interactions

Student: "I don't understand why my component isn't updating when I change a variable."

AI tutor: "React only schedules a component update when its state or other relevant inputs change. A normal JavaScript variable changing does not automatically trigger a render. Let's compare a regular variable with a value managed through useState."

Student: "What is the difference between props and state?"

AI tutor: "Props are values received by a component from its parent. State is information managed by the component or another state owner and can change over time. Let's use a customer card to demonstrate both."

#### Required tutor capabilities

- Explain unfamiliar concepts at beginner or intermediate level.
- Analyse student code.
- Identify likely errors.
- Explain why errors occur.
- Generate smaller practice exercises.
- Provide hints before complete solutions.
- Compare different implementation approaches.
- Explain security implications.
- Evaluate whether a student understands their own code.
- Maintain context across lessons.

Important: The tutor should have access to the relevant course material and student code, but should not expose private information from other students or projects.

## 11. Content production requirements

This module introduces more complex visuals than the previous HTML/CSS module.

The academy should produce the following visual assets internally.

#### Required production assets

- **React component visualiser:** Show parent-child relationships, props and component composition.
- **State and rendering visualiser:** Animate state changes and explain how React updates the interface.
- **Server/client component visualiser:** Show the server, browser, component boundaries and data flow.
- **API communication visualiser:** Animate requests, responses, loading states and error handling.
- **TypeScript visualiser:** Demonstrate type errors, valid data structures and compile-time checks.

#### Production pipeline

The content-production process should be:

- Finalise the lesson script.
- Generate the narration with the instructor's cloned voice.
- Refine the generated narration for pronunciation, pacing and emphasis.
- Generate original diagrams and animations.
- Capture real code demonstrations.
- Compose the lesson using Remotion.
- Process the audio/video using FFmpeg.
- Add captions and lesson references.
- Review technical accuracy.
- Publish the lesson and associated exercises.
- The same internal production system developed for Modules 01-03 should be reused.
- The voice engine and AI visual tools are specified in the platform document (file 11, section 3).

## 12. Module completion criteria

A student should only complete Module 04 after:

- Completing all 20 lessons.
- Passing the required knowledge checks.
- Demonstrating the core React competencies.
- Demonstrating TypeScript proficiency.
- Understanding Next.js routing and rendering.
- Completing the Business Management Dashboard.
- Passing the project assessment.
- Passing the examination.
- Explaining the technical decisions behind their implementation.
- Watching the videos alone does not constitute completion.

## 13. Transition to Module 05

Module 05: Backend Engineering and APIs

The student has now built a frontend application with reusable components, routing, forms, dashboards and API integration.

The next challenge is to build the systems that make the application actually work.

Module 05 introduces:

- Node.js and TypeScript.
- Backend application architecture.
- HTTP and REST APIs.
- Controllers, services and routing.
- Middleware and validation.
- Authentication and authorisation.
- Secure API development.
- File uploads and external integrations.
- Background jobs.
- API documentation.
- Backend testing.

#### Major project

Build the backend powering the Business Management Platform created in Module 04.

The important architectural milestone: At the end of Module 04, students have built the interface. At the end of Module 05, they will have built the server-side application that powers it. Module 06 will introduce the database layer that stores and manages its information.
