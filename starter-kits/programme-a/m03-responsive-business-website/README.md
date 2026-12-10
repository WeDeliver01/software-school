# Module 03 project: Responsive Business Website

Build and publish a four-page website for Golden Crust Bakery, a fictional bakery in Cape Town, or another small business you choose. The full brief is in Module 03, Lesson 20.

## Get started

1. Install Node.js 22, then run `npm install` and `npx playwright install chromium`.
2. Start the site locally with `npm start` and open <http://127.0.0.1:4173>.
3. Run the browser tests with `npm test`. Most of them fail at first.
4. Build the pages, styles and scripts until the tests pass, then deploy the site (for example to GitHub Pages or Netlify) and put the public link at the top of this README.

## What is already here

- Four HTML pages with the shared header, footer and script tags.
- `data/products.json`: the products "API" your catalogue must fetch. Treat it as a remote service: do not copy the products into your HTML or JavaScript.
- CSS files split into reset, variables, components and main styles.
- JavaScript files with `TODO` comments for each feature.

If you choose a different business, replace the text and `data/products.json`, but keep the IDs and `data-testid` attributes below.

## The contract the tests rely on

| What | Requirement |
|---|---|
| Every page | `lang` on `<html>`, a `<title>`, one `<main>`, one `<h1>` and one `<nav>` with links to all four pages |
| Product cards | One `<li data-testid="product-card" data-category="...">` per product, containing an element with `data-testid="product-name"` |
| Search | `#search`: matches product names, ignoring upper and lower case |
| Filter | `#category`: a `<select>` with "All categories" (value `""`) and one option per category in the data |
| Messages | `#product-status`: a message when nothing matches or the request fails, empty otherwise |
| Enquiry form | `#name`, `#email`, `#message`; errors in `#name-error`, `#email-error`, `#message-error`; invalid fields get `aria-invalid="true"`; success message in `#form-success` |
| Theme | `#theme-toggle` switches `<html data-theme="dark">` on and off and remembers the choice in `localStorage` |
| Mobile | No horizontal scrolling at 375 pixels wide |

The enquiry form must not pretend to send a message. Show a confirmation that says it is a demonstration, unless you connect a real form service.

## How it is assessed

- Public tests: the automated scenarios in the brief.
- Hidden tests: different product data served by the API, combined search and filtering, server errors, more email formats, keyboard access, image alternative text and tablet layouts.
- Review against the rubric, including your deployed link, Git history and a short explanation of your code.
