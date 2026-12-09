# Module 03: Web Development Foundations

*Software Engineering Academy · Programme A: Software Engineering*
*Instructional design pack · Beginner to intermediate · 5-6 weeks · 20 lessons · Version 1.0*

Module 03 takes students from command-line programming into web development.

They will learn how websites are structured, styled and made interactive. They will also understand how a browser communicates with external services and how frontend applications consume data from APIs.

The practical objective is to equip students to build a responsive, interactive website using HTML, CSS and JavaScript, with an introduction to TypeScript.

## 1. Module specification

| Attribute | Specification |
|---|---|
| Estimated duration | 5-6 weeks |
| Lessons | 20 |
| Study commitment | 8-10 hours/week |
| Core technologies | HTML, CSS, JavaScript |

#### Prerequisites

- Module 01: Computing and Programming Foundations.
- Module 02: Intermediate Programming and Software Logic.
- Basic programming and Git knowledge.

#### Learning outcomes

By the end of this module, students should be able to:

- Explain how websites and web applications work.
- Understand the roles of browsers, servers and web technologies.
- Create structured HTML documents.
- Use semantic HTML elements appropriately.
- Build forms and collect user information.
- Style websites using CSS.
- Understand the CSS box model.
- Create responsive layouts using Flexbox and Grid.
- Apply basic accessibility principles.
- Understand JavaScript syntax and data structures.
- Manipulate the Document Object Model (DOM).
- Respond to user interactions through events.
- Validate form inputs.
- Work with asynchronous JavaScript.
- Retrieve information from external APIs.
- Use browser storage.
- Understand JavaScript modules.
- Understand TypeScript fundamentals.
- Build a responsive multi-page website.
- Publish a working website.

## 2. The 20-lesson curriculum

| # | Lesson | Focus |
|---|---|---|
| 01 | How the Web Works | Browsers, servers, URLs, HTTP, HTTPS and web architecture. |
| 02 | Introduction to HTML | HTML documents, elements, attributes and structure. |
| 03 | HTML Text, Links and Images | Headings, paragraphs, hyperlinks and images. |
| 04 | Semantic HTML | Meaningful document structure and accessibility. |
| 05 | HTML Forms and User Input | Inputs, labels, buttons, validation and form submission. |
| 06 | Introduction to CSS | Selectors, declarations, properties and styling. |
| 07 | CSS Box Model and Layout | Margins, padding, borders, width and positioning. |
| 08 | Flexbox and CSS Grid | Modern layout systems. |
| 09 | Responsive Web Design | Media queries, mobile-first design and breakpoints. |
| 10 | CSS Organisation and Reusability | Variables, naming conventions and maintainable stylesheets. |
| 11 | Introduction to JavaScript | Syntax, variables, data types, operators and functions. |
| 12 | JavaScript Arrays and Objects | Managing collections and structured data. |
| 13 | DOM Manipulation | Selecting and modifying browser elements. |
| 14 | Events and Interactive Interfaces | Click, input, submit and event handling. |
| 15 | Form Validation and Browser Storage | Validation, localStorage and sessionStorage. |
| 16 | Asynchronous JavaScript | Promises, async/await and execution flow. |
| 17 | Working with APIs | HTTP requests, fetch, JSON and error handling. |
| 18 | JavaScript Modules and TypeScript | Code organisation, types and interfaces. |
| 19 | Frontend Project Engineering | Website testing, accessibility, debugging and deployment preparation. |
| 20 | Project: Responsive Business Website | Build and publish a complete multi-page website. |

## 3. Detailed instructional design

### Lesson 01: How the Web Works

*Web foundations · 45-55 minutes*

#### Learning objectives

- Understand the difference between the internet and the web.
- Explain the role of a browser.
- Understand web servers and clients.
- Explain URLs, HTTP and HTTPS.
- Understand how a website is delivered to a browser.

#### Narration script

Welcome to web development.

In the previous modules, you learned how to write programmes that execute on your computer.

Now we are going to learn how to build software that people can access through a web browser.

When you visit a website, your browser communicates with a computer somewhere on the internet.

Your browser is the client. The computer providing the website is commonly referred to as the server.

The browser requests information, and the server responds with the resources needed to display the website.

These resources may include HTML, CSS, JavaScript, images and other files.

HTML provides the structure of a website. CSS controls its appearance. JavaScript adds behaviour and interactivity.

A URL identifies a resource or destination on the web. HTTP defines how web clients and servers communicate. HTTPS adds encryption and authentication through TLS.

Understanding this relationship is important because modern software applications depend heavily on communication between browsers, servers and external services.

In this module, you will begin creating the part of an application that users see and interact with.

#### Visual storyboard

| Scene | Visual direction |
|---|---|
| 1 | Browser displays a website. |
| 2 | Browser sends a request to a server. |
| 3 | Server responds with website resources. |
| 4 | HTML structure appears. |
| 5 | CSS styles the page. |
| 6 | JavaScript adds interactive behaviour. |

#### Knowledge check

1. What is the role of a browser?

2. What is the difference between a client and a server?

3. What does HTML control?

4. What does HTTPS provide beyond ordinary HTTP?

#### Practical exercise

Students must inspect three websites and identify:

- Their domain names.
- Their visible page structure.
- Interactive elements.
- Images and other resources.
- They should also open the browser's developer tools and inspect the page source.

**Competency:** `WEB_FOUNDATIONS_01`

### Lesson 02: Introduction to HTML

*HTML fundamentals · 45-55 minutes*

#### Learning objectives

- Explain HTML.
- Understand elements and tags.
- Create an HTML document.
- Understand document structure.
- Use headings, paragraphs and basic elements.

#### Narration script

HTML stands for HyperText Markup Language.

It is the standard markup language used to structure content on the web.

HTML is not a programming language in the traditional sense. It describes the structure and meaning of content.

An HTML document contains elements represented by tags.

For example, a heading element tells the browser that a particular piece of content is a heading.

A paragraph element identifies a paragraph.

Most HTML elements have an opening tag and a closing tag, with content between them.

An HTML document also has a standard structure.

The doctype declaration identifies the document as HTML. The html element contains the entire document. The head contains metadata, and the body contains the content displayed on the page.

Once you understand this structure, you can begin building the foundation of any website.

#### Code demonstration

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>My First Website</title>
</head>
<body>
    <h1>Welcome to My Website</h1>

    <p>I am learning web development.</p>
</body>
</html>
```

#### Practical exercise

Create a personal introduction webpage containing:

- A main heading.
- Your name.
- A short biography.
- Three interests.
- A section describing why you want to become a software engineer.

**Competency:** `HTML_FUNDAMENTALS_01`

### Lesson 03: HTML Text, Links and Images

*HTML fundamentals · 45-55 minutes*

#### Learning objectives

- Use HTML text elements.
- Create hyperlinks.
- Embed images.
- Understand relative and absolute paths.
- Use appropriate image attributes.

#### Narration script

Websites contain different types of content.

They may contain headings, paragraphs, lists, images and hyperlinks.

HTML provides elements for representing each of these content types.

Headings help organise information. Paragraphs contain text. Lists present related items, and hyperlinks allow users to navigate between resources.

Images are added using the image element.

The source attribute identifies the image location, while alternative text describes the image for users who cannot see it.

A hyperlink is created using the anchor element.

Links can point to other pages on the same website or to external websites.

As you build more complex websites, organising these resources correctly becomes increasingly important.

#### Code demonstration

```html
<h1>Our Products</h1>

<p>Explore our available products.</p>

<ul>
    <li>Cakes</li>
    <li>Bread</li>
    <li>Platters</li>
</ul>

<a href="contact.html">Contact us</a>

<img
    src="images/cake.jpg"
    alt="Chocolate celebration cake"
>
```

#### Practical exercise

Create a product information page containing:

- A product heading.
- A description.
- A product image.
- A list of features.
- A link to a contact page.

**Competency:** `HTML_FUNDAMENTALS_02`

### Lesson 04: Semantic HTML

*Professional web development · 45-55 minutes*

#### Learning objectives

- Understand semantic HTML.
- Distinguish semantic and generic elements.
- Use header, nav, main, section, article and footer.
- Understand accessibility benefits.
- Structure a complete webpage.

#### Narration script

HTML elements do more than control how content appears.

They also communicate the meaning of that content.

This is why semantic HTML is important.

Consider two ways of creating a page section.

We could use a generic div element, or we could use an article element when the content represents a self-contained piece of information.

Both may look similar visually, but they communicate different meanings to browsers, assistive technologies and developers.

Semantic elements help screen readers understand page structure. They also make websites easier for developers to maintain.

A typical webpage may contain a header, navigation, main content, sections and a footer.

Using these elements appropriately is part of writing professional frontend code.

#### Code demonstration

```html
<header>
    <h1>Delicate Bakery</h1>

    <nav aria-label="Main navigation">
        <a href="/">Home</a>
        <a href="/products.html">Products</a>
        <a href="/contact.html">Contact</a>
    </nav>
</header>

<main>
    <section>
        <h2>Our Products</h2>

        <article>
            <h3>Chocolate Cake</h3>
            <p>Freshly prepared chocolate cake.</p>
        </article>
    </section>
</main>

<footer>
    <p>Copyright 2026 Delicate Bakery</p>
</footer>
```

#### Practical exercise

Refactor the personal webpage from Lesson 02 to use semantic HTML appropriately.

**Competency:** `HTML_SEMANTICS_01`

### Lesson 05: HTML Forms and User Input

*Interactive interfaces · 55-65 minutes*

#### Learning objectives

- Create HTML forms.
- Use common input types.
- Connect labels to inputs.
- Understand form submission.
- Apply basic HTML validation.
- Understand the difference between client-side and server-side validation.

#### Narration script

Most websites need to collect information from their users.

Think about creating an account, submitting a contact enquiry or placing an order.

These interactions usually involve forms.

HTML provides the form element, which groups the fields used to collect information.

We can use different input types depending on the information required.

A text input collects text. An email input expects an email address format. A password input hides the characters being entered.

Labels are also important because they tell users what information each field requires.

HTML provides basic validation attributes such as required, minlength and type.

However, browser-side validation should never be the only validation used by a production application. Information must also be validated by the server.

In later modules, you will learn how frontend forms communicate with backend APIs to submit information securely.

#### Code demonstration

```html
<form>
    <label for="customer-name">Full name</label>

    <input
        type="text"
        id="customer-name"
        name="customer_name"
        required
    >

    <label for="customer-email">Email address</label>

    <input
        type="email"
        id="customer-email"
        name="email"
        required
    >

    <button type="submit">Register</button>
</form>
```

#### Practical exercise

Create a customer registration form containing:

- Full name.
- Email address.
- Telephone number.
- Password.
- Customer type.
- Terms and conditions checkbox.
- Submit button.

**Competency:** `HTML_FORMS_01`

## 4. Detailed instructional design (continued)

### Lesson 06: Introduction to CSS

*CSS fundamentals · 50-60 minutes*

#### Learning objectives

- Explain CSS.
- Understand selectors and declarations.
- Apply colours, typography and backgrounds.
- Connect an external stylesheet to HTML.
- Understand the cascade and specificity at an introductory level.

#### Narration script

We have learned how to create the structure of a webpage using HTML.

But HTML alone does not give us much control over how the page looks.

This is where CSS comes in.

CSS stands for Cascading Style Sheets. It controls the presentation of HTML documents.

With CSS, we can change colours, fonts, spacing, borders, layouts and many other visual properties.

CSS works through rules.

A rule contains a selector and a declaration block.

The selector identifies the HTML elements we want to style. The declarations define the properties and values we want to apply.

For example, we can select all paragraph elements and change their text colour.

CSS can be written directly inside an HTML document, but professional projects generally use external stylesheets to keep structure and presentation separate.

As you progress, you will learn how to use CSS to build polished, responsive interfaces.

#### Code demonstration

```css
h1 {
    color: #333333;
    font-size: 36px;
}

p {
    color: #666666;
    line-height: 1.6;
}

button {
    background-color: #f4c542;
    border: none;
    padding: 12px 20px;
}
```

#### Practical exercise

Style the personal website from the previous lessons:

- Add a background colour.
- Change heading colours.
- Set a readable font.
- Style hyperlinks.
- Create a consistent button design.

**Competency:** `CSS_FUNDAMENTALS_01`

### Lesson 07: CSS Box Model and Layout

*CSS fundamentals · 55-65 minutes*

#### Learning objectives

- Understand the CSS box model.
- Distinguish content, padding, border and margin.
- Understand width and height.
- Use box-sizing.
- Understand basic positioning.

#### Narration script

Every HTML element displayed by a browser can be understood as a box.

This is the foundation of the CSS box model.

The box model contains four important parts.

First, there is the content. This is the actual text, image or other content inside the element.

Around the content is padding. Padding creates space between the content and the element's border.

The border surrounds the padding and content.

Finally, margin creates space outside the border, separating the element from other elements.

Understanding these four parts is essential when designing layouts.

A common source of confusion is that the default CSS box-sizing behaviour can affect the final dimensions of an element.

Many developers use border-box sizing because it makes width and height calculations more predictable.

#### Code demonstration

```css
* {
    box-sizing: border-box;
}

.product-card {
    width: 300px;
    padding: 20px;
    border: 1px solid #dddddd;
    margin: 15px;
}
```

#### Practical exercise

Create three product cards and control:

- Their width.
- Internal spacing.
- Border thickness.
- External spacing.
- Rounded corners.

**Competency:** `CSS_LAYOUT_01`

### Lesson 08: Flexbox and CSS Grid

*Modern CSS layout · 60-70 minutes*

#### Learning objectives

- Explain Flexbox.
- Use display: flex.
- Understand alignment and distribution.
- Explain CSS Grid.
- Create two-dimensional layouts.
- Choose an appropriate layout system.

#### Narration script

Websites rarely contain only one element.

They contain navigation bars, cards, sidebars, content sections and footers.

To arrange these elements, CSS provides modern layout systems.

Two of the most important are Flexbox and CSS Grid.

Flexbox is particularly useful for arranging items along one main axis, either horizontally or vertically.

It allows us to align elements, distribute available space and control how items behave when the available space changes.

CSS Grid is designed for two-dimensional layouts. It allows us to organise content using rows and columns.

For example, a product catalogue might use Grid to create a structured collection of cards.

A navigation bar might use Flexbox to align a logo, navigation links and an account button.

These two systems are not competitors. They are complementary tools that developers use together.

#### Visual direction

#### Code demonstration: Flexbox

```css
.navigation {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 20px;
}
```

#### Code demonstration: Grid

```css
.product-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 24px;
}
```

#### Practical exercise

Build a product catalogue containing six cards.

#### Requirements

- Three columns on a desktop-sized screen.
- Two columns on a tablet-sized screen.
- One column on a narrow mobile screen.
- Consistent spacing between cards.

**Competency:** `CSS_LAYOUT_02`

### Lesson 09: Responsive Web Design

*Modern web development · 55-65 minutes*

#### Learning objectives

- Explain responsive design.
- Understand mobile-first development.
- Use media queries.
- Apply flexible dimensions.
- Test layouts at different screen sizes.

#### Narration script

People access websites using different devices.

Some use large desktop monitors, others use laptops, tablets or mobile phones.

A website should remain usable across these different screen sizes.

This is the purpose of responsive web design.

Responsive design means creating layouts that adapt to the available screen space.

One common approach is mobile-first development.

Instead of designing the largest screen first, we begin with the smaller screen and progressively introduce layout enhancements for larger devices.

CSS media queries allow us to apply different styles depending on conditions such as viewport width.

We can also use flexible units and responsive layout systems to prevent content from overflowing.

Responsive design is not simply about making a website smaller. It is about ensuring that the experience remains useful and accessible across devices.

#### Code demonstration

```css
.product-grid {
    display: grid;
    grid-template-columns: 1fr;
    gap: 16px;
}

@media (min-width: 600px) {
    .product-grid {
        grid-template-columns: repeat(2, 1fr);
    }
}

@media (min-width: 1000px) {
    .product-grid {
        grid-template-columns: repeat(3, 1fr);
    }
}
```

#### Practical exercise

Make the previous product catalogue responsive.

Test it at:

- 375px.
- 768px.
- 1024px.
- 1440px.
- Students should identify and fix overflow, unreadable text and broken layouts.

**Competency:** `CSS_RESPONSIVE_01`

### Lesson 10: CSS Organisation and Reusability

*Professional frontend practices · 50-60 minutes*

#### Learning objectives

- Organise CSS into reusable sections.
- Understand CSS variables.
- Use consistent naming conventions.
- Avoid unnecessary duplication.
- Understand the cascade and specificity.
- Create maintainable stylesheets.

#### Narration script

As your website becomes larger, the amount of CSS you write will increase.

Without a clear structure, your stylesheet can become difficult to understand and maintain.

Professional developers organise their stylesheets using consistent conventions.

One useful feature is CSS custom properties, commonly called CSS variables.

These allow us to define reusable values, such as brand colours, spacing and typography sizes.

Instead of writing the same colour repeatedly throughout a stylesheet, we can define it once and reference it wherever needed.

We should also use meaningful class names and avoid creating unnecessary overrides.

Understanding specificity is important because multiple CSS rules can target the same element.

Learning to organise CSS properly will make it easier to work on larger applications and collaborate with other developers.

#### Code demonstration

```css
:root {
    --color-primary: #f2c94c;
    --color-text: #252525;
    --color-background: #ffffff;

    --spacing-small: 8px;
    --spacing-medium: 16px;
    --spacing-large: 32px;
}

.button-primary {
    background: var(--color-primary);
    padding: var(--spacing-medium);
}

.card {
    background: var(--color-background);
    color: var(--color-text);
}
```

#### Practical exercise

Refactor the product catalogue stylesheet:

- Introduce reusable CSS variables.
- Remove duplicate declarations.
- Organise styles into logical sections.
- Use consistent class names.

**Competency:** `CSS_ENGINEERING_01`

### Lesson 11: Introduction to JavaScript

*JavaScript fundamentals · 60-70 minutes*

#### Learning objectives

- Explain the role of JavaScript in web development.
- Declare variables using let and const.
- Understand basic data types.
- Use operators and expressions.
- Write functions.
- Understand basic control flow.

#### Narration script

HTML gives a webpage its structure, and CSS controls how it looks.

But how do we make the webpage respond when someone clicks a button, submits a form or interacts with a menu?

This is where JavaScript comes in.

JavaScript is a programming language widely used to create interactive web experiences.

Unlike HTML and CSS, JavaScript can execute programming logic, process information, make decisions and communicate with external services.

We can use variables to store information, functions to organise logic and conditional statements to control how our programmes behave.

JavaScript is particularly important because it executes directly in modern web browsers.

You have already learned many of these programming concepts using Python. Now you will learn how similar ideas are expressed in JavaScript.

The syntax is different, but many of the underlying programming principles remain the same.

#### Code demonstration

```javascript
const customerName = "Ashley";
let orderTotal = 450;

if (orderTotal >= 500) {
    console.log("Free delivery");
} else {
    console.log("Delivery fee applies");
}

function calculateTotal(price, quantity) {
    return price * quantity;
}

console.log(calculateTotal(150, 3));
```

#### Practical exercise

Create a JavaScript programme that:

- Stores a customer's name.
- Stores an order value.
- Calculates a discount.
- Determines whether free delivery applies.
- Displays the results in the browser console.

**Competency:** `JAVASCRIPT_FUNDAMENTALS_01`

### Lesson 12: JavaScript Arrays and Objects

*JavaScript fundamentals · 55-65 minutes*

#### Learning objectives

- Create and manipulate arrays.
- Access and modify array elements.
- Understand JavaScript objects.
- Access object properties.
- Use array methods.
- Iterate over collections.

#### Narration script

Just like Python, JavaScript needs ways to organise information.

Two of its most commonly used structures are arrays and objects.

An array stores an ordered collection of values.

For example, we can store several product names inside one array.

JavaScript objects allow us to represent structured information using properties and values.

A product object might contain an identification number, name, price and stock quantity.

These structures are essential when building web applications because websites regularly display collections of information received from APIs.

JavaScript also provides useful array methods for filtering, transforming and searching collections.

Learning to work with arrays and objects will prepare you for building more sophisticated frontend applications.

#### Code demonstration

```javascript
const products = [
    {
        id: 1,
        name: "Chocolate Cake",
        price: 250
    },
    {
        id: 2,
        name: "Vanilla Cake",
        price: 200
    }
];

const affordableProducts = products.filter(
    product => product.price <= 220
);

console.log(affordableProducts);
```

#### Practical exercise

Create a product collection and:

- Display all products.
- Find a product by its ID.
- Filter products below R300.
- Calculate the total value of all products.

**Competency:** `JAVASCRIPT_DATA_01`

### Lesson 13: DOM Manipulation

*Browser programming · 60-70 minutes*

#### Learning objectives

- Explain the Document Object Model.
- Select HTML elements.
- Change text and attributes.
- Create and remove elements.
- Modify CSS classes using JavaScript.
- Understand how JavaScript interacts with a webpage.

#### Narration script

When a browser loads an HTML document, it creates a structured representation of the page.

This representation is called the Document Object Model, or DOM.

The DOM allows JavaScript to interact with the elements on a webpage.

We can select an element using its ID, class or other CSS selectors.

Once we have selected an element, we can change its text, update its attributes, modify its classes or create additional elements.

For example, imagine a shopping website where a user clicks a button to add a product to their cart.

JavaScript can update the cart count without requiring the entire webpage to reload.

This interaction between JavaScript and the DOM is one of the foundations of modern frontend development.

#### Code demonstration

HTML:

```html
<h1 id="heading">Welcome</h1>

<button id="change-button">
    Change heading
</button>
```

JavaScript:

```javascript
const heading = document.querySelector("#heading");

const button = document.querySelector("#change-button");

button.addEventListener("click", () => {
    heading.textContent = "Welcome to JavaScript";
});
```

#### Practical exercise

Create an interactive shopping cart counter:

- Display a cart count.
- Add an item when the user clicks a button.
- Remove an item.
- Prevent the count from becoming negative.
- Update the page immediately.

**Competency:** `JAVASCRIPT_DOM_01`

### Lesson 14: Events and Interactive Interfaces

*Browser programming · 55-65 minutes*

#### Learning objectives

- Understand browser events.
- Use event listeners.
- Handle click events.
- Handle input and submit events.
- Understand event objects.
- Prevent default browser behaviour where appropriate.

#### Narration script

Websites become interactive when they respond to actions performed by users.

These actions are represented by events.

A click is an event. Typing into an input field is an event. Submitting a form is an event.

JavaScript allows us to listen for these events and execute functions when they occur.

We use addEventListener to attach an event handler to an element.

An event handler is the function that executes when the event takes place.

For example, we can listen for a button click and display a message.

We can also listen for form submissions, validate the information and decide whether the form should be processed.

Events are essential because they allow the browser interface to respond to what users are doing.

#### Code demonstration

```javascript
const form = document.querySelector("#contact-form");

form.addEventListener("submit", (event) => {
    event.preventDefault();

    console.log("Form submitted");
});
```

#### Practical exercise

Create an interactive contact form that:

- Detects form submission.
- Reads the entered information.
- Displays a confirmation message.
- Prevents submission when required information is missing.

**Competency:** `JAVASCRIPT_EVENTS_01`

### Lesson 15: Form Validation and Browser Storage

*Frontend functionality · 55-65 minutes*

#### Learning objectives

- Validate user input using JavaScript.
- Display validation messages.
- Understand localStorage.
- Understand sessionStorage.
- Store and retrieve JSON data.
- Understand browser storage limitations.

#### Narration script

Users do not always enter information correctly.

A form might contain missing fields, invalid email addresses or values that do not meet the application's requirements.

JavaScript allows us to validate information before submitting it.

We can check whether fields contain values, whether numbers fall within acceptable ranges and whether information follows a particular format.

We can also store certain information directly in the browser.

The browser provides localStorage and sessionStorage.

Local storage generally keeps information after the browser is closed. Session storage is associated with the current browser tab session.

Both store data as strings, so we commonly use JSON to convert structured JavaScript objects into a format that can be stored and later reconstructed.

Browser storage is useful for preferences and simple application state. It should not be treated as a secure database or used to store sensitive credentials or confidential information.

#### Code demonstration

```javascript
const customer = {
    name: "Ashley",
    preferredCity: "Pretoria"
};

localStorage.setItem(
    "customer",
    JSON.stringify(customer)
);

const savedCustomer = JSON.parse(
    localStorage.getItem("customer")
);

console.log(savedCustomer);
```

#### Practical exercise

Build a simple customer preference form:

- Accept a name.
- Accept a preferred delivery city.
- Save the information to localStorage.
- Restore it when the page is reopened.
- Provide a button to clear the saved preferences.

**Competency:** `JAVASCRIPT_STORAGE_01`

## 5. Detailed instructional design (continued)

### Lesson 16: Asynchronous JavaScript

*Modern JavaScript · 60-70 minutes*

#### Learning objectives

- Explain synchronous and asynchronous execution.
- Understand why asynchronous programming is necessary.
- Understand promises.
- Use async and await.
- Handle asynchronous errors.
- Understand the event loop at an introductory level.

#### Narration script

Some operations take time to complete.

Imagine a website requesting information from a remote server. The server might take several seconds to respond.

If the browser had to wait for every operation to finish before doing anything else, the experience could become slow and frustrating.

JavaScript supports asynchronous programming.

This allows certain operations to begin and complete later, while other work can continue.

One way to represent an asynchronous operation is through a promise.

A promise represents a result that may become available in the future.

We can use async and await to write asynchronous code in a way that is easier to read.

We also need to handle failures because an asynchronous request might not succeed.

This is an essential concept because modern websites regularly communicate with servers, databases through APIs, and external services.

#### Code demonstration

```javascript
function waitForMessage() {
    return new Promise((resolve) => {
        setTimeout(() => {
            resolve("Information received");
        }, 2000);
    });
}

async function displayMessage() {
    try {
        const message = await waitForMessage();

        console.log(message);
    } catch (error) {
        console.error(error);
    }
}

displayMessage();
```

#### Practical exercise

Create a simulated loading interface:

- Display a loading message.
- Wait for a simulated request.
- Display the result.
- Handle an error scenario.
- Prevent repeated requests while the operation is pending.

**Competency:** `JAVASCRIPT_ASYNC_01`

### Lesson 17: Working with APIs

*Web integration · 60-75 minutes*

#### Learning objectives

- Explain what an API is.
- Understand REST API fundamentals.
- Understand HTTP methods.
- Explain JSON.
- Make HTTP requests using fetch.
- Process API responses.
- Handle loading, success and error states.

#### Narration script

Most modern applications do not operate in isolation.

They communicate with other software systems to retrieve information and perform actions.

An API, or Application Programming Interface, defines how different software systems communicate.

Imagine a weather application. It might request weather information from an external weather service.

The service exposes an API that accepts requests and returns information in a structured format.

Many web APIs use HTTP and follow REST architectural conventions.

Common HTTP methods include GET, POST, PUT, PATCH and DELETE.

GET retrieves information. POST commonly creates information. PUT and PATCH update information, while DELETE requests the removal of a resource.

APIs frequently return JSON, which JavaScript can convert into objects.

We can use the fetch function to send requests and process responses.

This is one of the most important skills in frontend engineering because it allows a website to work with real data rather than only displaying information that has been hardcoded into the page.

#### Code demonstration

```javascript
async function loadProducts() {
    try {
        const response = await fetch(
            "https://dummyjson.com/products"
        );

        if (!response.ok) {
            throw new Error("Request failed");
        }

        const data = await response.json();

        console.log(data.products);

    } catch (error) {
        console.error("Unable to load products:", error);
    }
}

loadProducts();
```

#### Practical exercise

Build a product catalogue that:

- Retrieves products from a public demonstration API.
- Displays product names and prices.
- Displays a loading state.
- Displays an error state.
- Allows the user to search or filter products.
- Important security concept

Students must understand that frontend code is visible to users. Private API keys, database credentials and secret tokens must not be embedded in client-side JavaScript.

**Competency:** `JAVASCRIPT_API_01`

### Lesson 18: JavaScript Modules and TypeScript

*Modern development · 65-75 minutes*

#### Learning objectives

- Understand JavaScript modules.
- Export and import functions.
- Explain the purpose of TypeScript.
- Understand basic types.
- Create interfaces.
- Understand type checking.
- Distinguish compile-time checks from runtime validation.

#### Narration script

As applications become larger, writing all our JavaScript in one file becomes difficult.

JavaScript modules allow us to divide code into separate files and import the functionality we need.

For example, we could have a module for managing products and another for handling customer information.

We can export functions and import them elsewhere in our application.

Another important technology used in modern frontend development is TypeScript.

TypeScript builds on JavaScript by adding a static type system.

This allows developers to describe the kinds of values their code expects to receive.

For example, we can specify that a product has a string name, a numerical price and a numerical stock quantity.

TypeScript can identify many mistakes before the code executes.

This is particularly useful in larger projects where multiple developers work on the same codebase.

You will use TypeScript extensively in later modules when building React and backend applications.

#### Visual direction

JavaScript module demonstration

products.js:

```javascript
export function calculateTotal(price, quantity) {
    return price * quantity;
}
```

main.js:

```javascript
import { calculateTotal } from "./products.js";

console.log(calculateTotal(100, 3));
```

#### TypeScript demonstration

```ts
interface Product {
    id: number;
    name: string;
    price: number;
    stock: number;
}

function calculateProductValue(
    product: Product
): number {
    return product.price * product.stock;
}
```

#### Practical exercise

Convert the previous product catalogue's data-handling code into TypeScript.

Students must:

- Define a Product interface.
- Define a Customer interface.
- Create typed functions.
- Import and export functions between files.
- Correct type errors reported by the compiler.

**Competency:** `TYPESCRIPT_FOUNDATIONS_01`

### Lesson 19: Frontend Project Engineering

*Professional development practices · 60-75 minutes*

#### Learning objectives

- Understand frontend project organisation.
- Inspect and debug browser errors.
- Test responsive layouts.
- Apply basic accessibility practices.
- Understand frontend performance.
- Prepare a website for deployment.

#### Narration script

Building a website that looks correct on your computer is not the same as building a website that is ready for users.

Before publishing a website, we need to check that it works reliably.

We should test the website using different screen sizes, browsers and input scenarios.

We also need to understand browser developer tools.

These tools allow us to inspect HTML, examine CSS, view JavaScript errors and monitor network requests.

Accessibility is another important consideration.

Websites should be usable by people with different abilities and assistive technologies. This means using semantic HTML, appropriate labels, keyboard navigation and sufficient colour contrast.

We should also consider performance. Large images, unnecessary JavaScript and inefficient resources can make a website slow.

Finally, we need to organise our files and prepare the website for deployment.

These engineering practices will become even more important as you move into professional frontend development.

#### Practical exercise

Audit the website built in the previous lessons:

- Inspect browser console errors.
- Test keyboard navigation.
- Check form labels.
- Test mobile and desktop layouts.
- Optimise oversized images.
- Check for broken links.
- Document any defects found and corrected.

**Competency:** `FRONTEND_ENGINEERING_01`

## 6. Lesson 20: Final project: Responsive Business Website

*Major module assessment · Estimated duration: 8-12 hours*

Students must build and publish a multi-page website for a fictional business.

This project combines HTML, CSS, JavaScript, responsive design, forms and API integration.

#### Project scenario

A small South African bakery wants a professional website where customers can:

- Learn about the business.
- View available products.
- Search or filter products.
- Submit an enquiry.
- Register their contact details.
- View business contact information.

Students can choose a bakery, florist, catering business or another suitable small business as their project scenario.

#### Required pages

| Page | Status | Content |
|---|---|---|
| 01. Homepage | Required | Business introduction, navigation, featured products and calls to action. |
| 02. Products | Required | Product catalogue with search and filtering. |
| 03. About | Required | Business story, values and service information. |
| 04. Contact | Required | Contact details and a validated enquiry form. |

#### Functional requirements

| Feature | Expected functionality |
|---|---|
| Navigation | Links between all pages |
| Responsive layout | Desktop, tablet and mobile |
| Product catalogue | Displays product information |
| Search | Finds products by name |
| Filtering | Filters by category |
| Enquiry form | Accepts and validates input |
| JavaScript interactions | Interactive buttons and components |
| API integration | Retrieves product data |
| Error handling | Handles failed API requests |
| Browser storage | Saves an appropriate user preference |
| Accessibility | Semantic HTML and keyboard access |
| Deployment | Publicly accessible website |

The enquiry form can demonstrate client-side validation and a success state. It must not pretend to send an actual enquiry to the business unless a real backend or form service has been integrated.

#### Recommended project structure

```text
business-website/
│
├── index.html
├── products.html
├── about.html
├── contact.html
│
├── css/
│   ├── reset.css
│   ├── variables.css
│   ├── components.css
│   └── main.css
│
├── js/
│   ├── main.js
│   ├── products.js
│   ├── contact.js
│   ├── api.js
│   └── storage.js
│
├── images/
│
├── README.md
└── assets/
```

#### Assessment rubric

Total: 100 marks

| Assessment category | Marks |
|---|---|
| HTML structure and semantics | 10 |
| CSS styling and visual consistency | 10 |
| Responsive design | 15 |
| JavaScript functionality | 15 |
| DOM and event handling | 10 |
| API integration | 10 |
| Form validation | 10 |
| Accessibility | 5 |
| Code organisation and Git | 5 |
| Deployment and documentation | 5 |
| Code explanation | 5 |
| Total | 100 |

Passing standard: 70%, with minimum requirements for responsive design, JavaScript functionality and working navigation.

#### Automated assessment scenarios

- All required pages exist.
- Navigation links work.
- HTML files contain valid document structures.
- Required semantic elements are present.
- Product cards render correctly.
- Search returns the expected products.
- Filtering produces the correct results.
- Invalid forms display validation messages.
- Valid forms display confirmation.
- API failures produce a useful error state.
- Mobile layouts do not overflow horizontally.
- The project can be deployed and accessed.
- The automated grader should use browser-based tests, for example Playwright, alongside static HTML checks and JavaScript tests.

## 7. Module 03 competency map

The academy should track each competency independently.

| Competency ID | Demonstrated ability |
|---|---|
| WEB_FOUNDATIONS_01 | Explain how the web works |
| HTML_FUNDAMENTALS_01 | Create HTML documents |
| HTML_FUNDAMENTALS_02 | Use text, links and images |
| HTML_SEMANTICS_01 | Apply semantic HTML |
| HTML_FORMS_01 | Create functional forms |
| CSS_FUNDAMENTALS_01 | Style HTML elements |
| CSS_LAYOUT_01 | Apply the box model |
| CSS_LAYOUT_02 | Use Flexbox and Grid |
| CSS_RESPONSIVE_01 | Build responsive layouts |
| CSS_ENGINEERING_01 | Organise reusable CSS |
| JAVASCRIPT_FUNDAMENTALS_01 | Write JavaScript programmes |
| JAVASCRIPT_DATA_01 | Manipulate arrays and objects |
| JAVASCRIPT_DOM_01 | Manipulate the DOM |
| JAVASCRIPT_EVENTS_01 | Handle browser events |
| JAVASCRIPT_STORAGE_01 | Use browser storage |
| JAVASCRIPT_ASYNC_01 | Implement asynchronous operations |
| JAVASCRIPT_API_01 | Consume external APIs |
| TYPESCRIPT_FOUNDATIONS_01 | Use TypeScript fundamentals |
| FRONTEND_ENGINEERING_01 | Test and prepare frontend projects |
| MODULE_03_PROJECT | Build and deploy a business website |

## 8. Module examination

#### Formal examination

**Format:** 60 marks, 90 minutes.

| Examination section | Marks |
|---|---|
| HTML and semantic structure | 10 |
| CSS and responsive layouts | 10 |
| JavaScript fundamentals | 10 |
| DOM and event handling | 10 |
| Asynchronous JavaScript and APIs | 10 |
| TypeScript and debugging | 10 |
| Total | 60 |

The exam should test understanding through:

- Multiple-choice questions.
- HTML and CSS interpretation.
- JavaScript output prediction.
- Identifying programming errors.
- Short coding exercises.
- Practical browser debugging.
- The final project remains a separate assessment.

## 9. Content production requirements

Module 03 needs a more advanced production system than the first two modules.

I recommend the following content formats:

| Subject | Teaching format |
|---|---|
| HTML | Animated document structure |
| CSS | Live before-and-after demonstrations |
| Box model | Interactive spacing visualisation |
| Flexbox | Interactive alignment playground |
| Grid | Interactive row and column visualiser |
| Responsive design | Live viewport resizing |
| JavaScript | Animated code execution |
| DOM | Browser element inspection |
| Events | Interactive click demonstrations |
| Async JavaScript | Event-loop animations |
| APIs | Live request and response demonstrations |
| TypeScript | Side-by-side JavaScript and TypeScript |

#### Interactive learning components

These should eventually become reusable platform components rather than separate videos.

#### Component 1: CSS playground

Students change CSS values and immediately see the result.

#### Component 2: JavaScript execution visualiser

Students should be able to:

- Enter a short JavaScript programme.
- Execute it.
- See variable values.
- Inspect console output.
- Step through execution.
- Identify errors.

This will be particularly useful for teaching the DOM, events and asynchronous execution.

#### Component 3: API request visualiser

Students should be able to:

- Select an HTTP method.
- Enter an endpoint.
- Send a request to a safe demonstration API.
- Inspect the response.
- View JSON data.
- Understand HTTP status codes.

This creates a bridge to backend engineering.

## 10. Quality assurance and publication standards

Every lesson must pass the following checks before publication.

| Quality area | Requirement |
|---|---|
| Technical accuracy | HTML, CSS and JavaScript examples verified |
| Learning alignment | Objectives mapped to competencies |
| Browser compatibility | Tested in supported browsers |
| Mobile experience | Responsive layouts verified |
| Accessibility | Keyboard and screen-reader considerations |
| Code exercises | Starter files and solutions tested |
| API demonstrations | Working endpoints or controlled mocks |
| Assessment | Automated test cases verified |
| Tutor context | Curriculum-aligned explanations |
| Narration | Accurate and understandable |
| Visual production | Diagrams match the underlying concepts |

Use the same publication workflow established in Module 01:

- DRAFT → IN_REVIEW → APPROVED → PUBLISHED

## 11. How Module 03 prepares students for professional frontend engineering

There is an important transition after this module.

Students will know how to create websites, but they will not yet know how to build large, maintainable frontend applications.

That is the purpose of Module 04.

| | Covered |
|---|---|
| **End of Module 03** | HTML, CSS, JavaScript, TypeScript, APIs, Git. Students can independently build and publish a responsive multi-page website. |
| **Module 04: Modern Frontend Engineering** | React, JSX, components, state, hooks, Next.js. Students will learn how to build production-oriented frontend applications using component architecture, reusable interfaces and modern frameworks. |

## 12. One important curriculum decision

I recommend introducing TypeScript here, but keeping its coverage introductory.

Students should first understand JavaScript properly. They should then learn enough TypeScript to understand:

- Basic types.
- Type annotations.
- Interfaces.
- Typed functions.
- Type errors.
- JavaScript versus TypeScript.

The deeper TypeScript training should happen in Module 04 and Module 05, where students will use it extensively.

This avoids overwhelming beginners while ensuring that the academy's professional software engineering stack remains consistent.
