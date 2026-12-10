// Public tests for the Module 03 project. Hidden tests use different product
// data, more inputs and more screen sizes, so do not hardcode the products.
const { test, expect } = require("@playwright/test");

const PAGES = ["index.html", "products.html", "about.html", "contact.html"];

test.describe("structure", () => {
  for (const page of PAGES) {
    test(`${page} has a valid structure and navigation`, async ({ page: p }) => {
      await p.goto(page);
      await expect(p.locator("html")).toHaveAttribute("lang", /.+/);
      await expect(p).toHaveTitle(/.+/);
      await expect(p.locator("main")).toHaveCount(1);
      await expect(p.locator("h1")).toHaveCount(1);
      const nav = p.locator("nav");
      await expect(nav).toHaveCount(1);
      for (const target of PAGES) {
        await expect(nav.locator(`a[href$="${target}"]`)).toHaveCount(1);
      }
    });
  }

  test("navigation links work", async ({ page }) => {
    await page.goto("index.html");
    await page.locator('nav a[href$="contact.html"]').click();
    await expect(page).toHaveURL(/contact\.html$/);
    await page.locator('nav a[href$="products.html"]').click();
    await expect(page).toHaveURL(/products\.html$/);
  });
});

test.describe("products", () => {
  test("renders one card per product from the API", async ({ page }) => {
    await page.goto("products.html");
    await expect(page.getByTestId("product-card")).toHaveCount(12);
    await expect(page.getByTestId("product-name").first()).toHaveText("Sourdough loaf");
  });

  test("search finds products by name, ignoring case", async ({ page }) => {
    await page.goto("products.html");
    await page.locator("#search").fill("CAKE");
    await expect(page.getByTestId("product-name")).toHaveText(["Carrot cake", "Chocolate cake"]);
  });

  test("filtering by category", async ({ page }) => {
    await page.goto("products.html");
    await page.locator("#category").selectOption("Pastries");
    await expect(page.getByTestId("product-card")).toHaveCount(3);
    for (const card of await page.getByTestId("product-card").all()) {
      await expect(card).toHaveAttribute("data-category", "Pastries");
    }
  });

  test("no results shows a message", async ({ page }) => {
    await page.goto("products.html");
    await page.locator("#search").fill("pizza");
    await expect(page.getByTestId("product-card")).toHaveCount(0);
    await expect(page.locator("#product-status")).not.toBeEmpty();
  });

  test("a failed API request shows a useful error", async ({ page }) => {
    await page.route("**/data/products.json", (route) => route.abort());
    await page.goto("products.html");
    await expect(page.locator("#product-status")).not.toBeEmpty();
    await expect(page.getByTestId("product-card")).toHaveCount(0);
  });
});

test.describe("enquiry form", () => {
  test("an empty form shows a message for every field", async ({ page }) => {
    await page.goto("contact.html");
    await page.getByRole("button", { name: /send/i }).click();
    for (const field of ["name", "email", "message"]) {
      await expect(page.locator(`#${field}-error`)).toBeVisible();
      await expect(page.locator(`#${field}`)).toHaveAttribute("aria-invalid", "true");
    }
    await expect(page.locator("#form-success")).toBeHidden();
  });

  test("an invalid email is rejected", async ({ page }) => {
    await page.goto("contact.html");
    await page.locator("#name").fill("Thandi");
    await page.locator("#email").fill("not-an-email");
    await page.locator("#message").fill("Do you bake gluten-free bread?");
    await page.getByRole("button", { name: /send/i }).click();
    await expect(page.locator("#email-error")).toBeVisible();
    await expect(page.locator("#name-error")).toBeHidden();
  });

  test("a valid form shows a confirmation", async ({ page }) => {
    await page.goto("contact.html");
    await page.locator("#name").fill("Thandi");
    await page.locator("#email").fill("thandi@example.test");
    await page.locator("#message").fill("Do you bake gluten-free bread?");
    await page.getByRole("button", { name: /send/i }).click();
    await expect(page.locator("#form-success")).toBeVisible();
    await expect(page.locator("#form-success")).not.toBeEmpty();
  });
});

test("the theme preference is saved", async ({ page }) => {
  await page.goto("index.html");
  await page.locator("#theme-toggle").click();
  await expect(page.locator("html")).toHaveAttribute("data-theme", "dark");
  await page.reload();
  await expect(page.locator("html")).toHaveAttribute("data-theme", "dark");
});

test.describe("mobile layout", () => {
  test.use({ viewport: { width: 375, height: 740 } });
  for (const p of PAGES) {
    test(`${p} does not overflow horizontally at 375px`, async ({ page }) => {
      await page.goto(p);
      await page.waitForLoadState("networkidle");
      const overflow = await page.evaluate(
        () => document.documentElement.scrollWidth - document.documentElement.clientWidth);
      expect(overflow).toBeLessThanOrEqual(0);
    });
  }
});
