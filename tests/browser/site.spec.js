import { test, expect } from "@playwright/test";

test("Lao input produces visible Ukrainian and IPA results", async ({ page }) => {
  await page.goto("/");
  await page.locator("#lao-input").fill("ຂາ");
  await expect(page.locator("#results")).toBeVisible();
  await expect(page.locator("#output")).toHaveText("к'а");
  await expect(page.locator("#ipa")).toHaveText("kʰaː");
  await expect(page.locator("#analysis-status")).toContainText("Готово");
});

test("mixed-script input preserves visible text and renders supported Lao spans", async ({ page }) => {
  await page.goto("/");
  await page.locator("#lao-input").fill("ຂາ — українська 08:05 🙂");
  await expect(page.locator("#results")).toBeVisible();
  await expect(page.locator("#analysis-status")).toContainText("Частковий аналіз");
  await expect(page.locator("#output")).toHaveText("к'а — українська 08:05 🙂");
  await expect(page.locator("#warnings")).toContainText("Непідтримуваний символ");
  await page.locator("#mode-romanization").click();
  await expect(page.locator("#mode-romanization")).toHaveAttribute("aria-pressed", "true");
  await expect(page.locator("#romanization-trace")).toBeVisible();
  await expect(page.locator("#output")).not.toContainText("не пройшов перевірку");
  await expect(page.locator("#output")).not.toBeEmpty();
});

test("Lao numerals do not desynchronize the romanization-to-Lao crosswalk", async ({ page }) => {
  await page.goto("/");
  await page.locator("#lao-input").fill("ຂາ ໑໕ ຂາ ໑໑ ຂາ");
  await page.locator("#mode-romanization").click();
  await expect(page.locator("#output")).toHaveText("к'а ໑໕ к'а ໑໑ к'а");
  await expect(page.locator("#output")).not.toContainText("⟦");
});

test("IPA display omits passthrough numerals and marks unresolved Lao explicitly", async ({ page }) => {
  await page.goto("/");
  await page.locator("#lao-input").fill("ຂາ ໑໕ ຂາ");
  await expect(page.locator("#ipa")).toHaveText("kʰaː sip haː kʰaː");
  await page.locator("#lao-input").fill("ຂາ ເດືອນ");
  await expect(page.locator("#ipa")).not.toContainText("—");
});

test("clear control restores the empty state", async ({ page }) => {
  await page.goto("/");
  await page.locator("#lao-input").fill("ຂາ");
  await expect(page.locator("#output")).toHaveText("к'а");
  await page.locator("#clear").click();
  await expect(page.locator("#results")).toBeHidden();
  await expect(page.locator("#empty-state")).toBeVisible();
});

test("romanization mode is explicitly separate from IPA-first mode", async ({ page }) => {
  await page.goto("/");
  await page.locator("#lao-input").fill("ຂາ");
  await page.locator("#mode-romanization").click();
  await expect(page.locator("#mode-romanization")).toHaveAttribute("aria-pressed", "true");
  await expect(page.locator("#romanization-trace")).toBeVisible();
  await page.locator("#mode-phonetic").click();
  await expect(page.locator("#mode-phonetic")).toHaveAttribute("aria-pressed", "true");
  await expect(page.locator("#output")).toHaveText("к'а");
});


test("keyboard users can reach the main tool through the skip link", async ({ page }) => {
  await page.goto("/");
  await page.keyboard.press("Tab");
  const skipLink = page.getByRole("link", { name: "Перейти до інструмента" });
  await expect(skipLink).toBeFocused();
  await expect(skipLink).toBeVisible();
  await page.keyboard.press("Enter");
  await expect(page.locator("#lao-input")).toBeFocused();
  await page.keyboard.type("ຂາ");
  await expect(page.locator("#output")).toHaveText("к'а");
  for (const selector of ["#example", "#example-complex", "#clear", "#copy", "#mode-phonetic", "#mode-romanization"]) {
    await page.keyboard.press("Tab");
    await expect(page.locator(selector)).toBeFocused();
  }
  await page.keyboard.press("Enter");
  await expect(page.locator("#mode-romanization")).toHaveAttribute("aria-pressed", "true");
});

test("the service exposes named landmarks, controls, and live result announcements", async ({ page }) => {
  await page.goto("/");
  await expect(page.getByRole("banner")).toBeVisible();
  await expect(page.getByRole("navigation", { name: "Основна навігація" })).toBeVisible();
  await expect(page.getByRole("main")).toBeVisible();
  await expect(page.getByRole("textbox", { name: "Введення лаоського тексту" })).toBeVisible();
  await expect(page.getByRole("group", { name: "Швидкі приклади" })).toBeVisible();
  await page.locator("#lao-input").fill("ຂາ");
  await expect(page.getByRole("group", { name: "Метод українського запису" })).toBeVisible();
  await expect(page.locator("#output")).toHaveAttribute("aria-live", "polite");
  await expect(page.locator("#status")).toHaveAttribute("role", "status");
  await expect(page.locator(".trace-summary")).toHaveCount(2);
});

test("mobile and tablet reflow layouts do not overflow horizontally", async ({ page }) => {
  for (const width of [320, 390, 640, 768, 1024, 1440]) {
    await page.setViewportSize({ width, height: 900 });
    await page.goto("/");
    await page.locator("#lao-input").fill("ຂາ");
    await expect(page.locator("#output")).toHaveText("к'а");
    const layout = await page.evaluate(() => ({
      viewport: window.innerWidth,
      document: document.documentElement.scrollWidth,
      body: document.body.scrollWidth,
      output: document.querySelector("#output").getBoundingClientRect().right
    }));
    expect(layout.document, `document overflows at ${width}px`).toBeLessThanOrEqual(layout.viewport);
    expect(layout.body, `body overflows at ${width}px`).toBeLessThanOrEqual(layout.viewport);
    expect(layout.output, `output exceeds viewport at ${width}px`).toBeLessThanOrEqual(layout.viewport);
  }
});

test("200-percent text zoom keeps the input and result usable without horizontal overflow", async ({ page }) => {
  await page.setViewportSize({ width: 1280, height: 900 });
  await page.goto("/");
  await page.locator("#lao-input").fill("ຂາ");
  await page.addStyleTag({ content: "html { zoom: 2; }" });
  await expect(page.locator("#output")).toHaveText("к'а");
  const layout = await page.evaluate(() => ({
    viewport: document.documentElement.clientWidth,
    document: document.documentElement.scrollWidth,
    input: document.querySelector("#lao-input").getBoundingClientRect(),
    output: document.querySelector("#output").getBoundingClientRect()
  }));
  expect(layout.document).toBeLessThanOrEqual(layout.viewport);
  expect(layout.input.width).toBeGreaterThan(0);
  expect(layout.output.width).toBeGreaterThan(0);
  expect(layout.input.right).toBeLessThanOrEqual(layout.viewport);
  expect(layout.output.right).toBeLessThanOrEqual(layout.viewport);
});



test("touch emulation can use quick examples and switch output methods", async ({ browser }) => {
  const context = await browser.newContext({
    viewport: { width: 390, height: 844 },
    isMobile: true,
    hasTouch: true
  });
  const page = await context.newPage();
  await page.goto("/");
  await page.locator("#example").tap();
  await expect(page.locator("#output")).toHaveText("к'а");
  await page.locator("#mode-romanization").tap();
  await expect(page.locator("#mode-romanization")).toHaveAttribute("aria-pressed", "true");
  await context.close();
});


test("browser UI renders provisional Ukrainian output and labels its low confidence", async ({ page }) => {
  await page.goto("/");
  const directEngineResult = await page.evaluate(async () => {
    const engine = await import("/web/engine.js?v=20261110-grapheme-confidence-2");
    const result = engine.analyze("ກາລ", { ipaProfile: "hybrid-deterministic" });
    const syllable = result.syllables[0];
    return {
      output: result.output,
      status: result.status,
      syllableStatus: syllable.status,
      ukrainian: syllable.ukrainian ?? null,
      ipa: syllable.ipa ?? null,
      phoneticStatus: syllable.phoneticResult?.status ?? null,
      previewStatus: syllable.graphemePreview?.status ?? null,
      previewIpa: syllable.graphemePreview?.ipaPreview ?? null,
      segmentCount: syllable.phoneticResult?.segments?.length ?? 0,
    };
  });
  expect(directEngineResult.output, JSON.stringify(directEngineResult)).toBe("кал???");
  await page.locator("#lao-input").fill("ກາລ");
  await expect(page.locator(".grapheme-preview")).toContainText("Попередня IPA-підказка");
  await expect(page.locator(".grapheme-preview")).toContainText("kaː");
  await expect(page.locator("#output")).toHaveText("кал???");
  await expect(page.locator(".grapheme-preview")).toContainText("ລ");
  await expect(page.locator(".grapheme-confidence")).toContainText("Низька впевненість");
  await expect(page.locator(".grapheme-confidence")).toContainText("«?»");
});


test("long unresolved Lao input still exposes provisional IPA and bounded uncertainty", async ({ page }) => {
  await page.goto("/");
  await page.locator("#lao-input").fill("ພຣະຣາຊອານາຈັກຣ໌ລາວ");
  const ipaText = await page.locator("#ipa").textContent();
  expect(ipaText).toMatch(/[a-zɐ-ʔːə̯]/u);
  const ukrainian = await page.locator("#output").textContent();
  expect(ukrainian).not.toMatch(/\?{4,}/u);
  await expect(page.locator("#ipa")).not.toHaveText("?");
  await expect(page.locator("#output-method-note")).toContainText("попередню підказку з низькою впевненістю");
});

test("every interactive control has a programmatic accessible name", async ({ page }) => {
  await page.goto("/");
  const unnamed = await page.locator("button, a, textarea, summary").evaluateAll((elements) =>
    elements.filter((element) => {
      const labelledBy = element.getAttribute("aria-labelledby");
      const labelledByText = labelledBy
        ? labelledBy.split(/\s+/).map((id) => document.getElementById(id)?.textContent || "").join(" ").trim()
        : "";
      const label = element.labels ? Array.from(element.labels).map((node) => node.textContent || "").join(" ").trim() : "";
      const name = element.getAttribute("aria-label") || labelledByText || label ||
        element.getAttribute("title") || element.textContent?.trim() || "";
      return !name;
    }).map((element) => element.outerHTML)
  );
  expect(unnamed, "interactive elements without accessible names").toEqual([]);
});

test("methodology page exposes keyboard-accessible navigation and a named main landmark", async ({ page }) => {
  await page.goto("/system.html");
  await expect(page.getByRole("banner")).toBeVisible();
  await expect(page.getByRole("navigation", { name: "Основна навігація" })).toBeVisible();
  await expect(page.getByRole("navigation", { name: "Навігація методологією" })).toBeVisible();
  await expect(page.getByRole("main")).toBeVisible();
  await expect(page.getByRole("heading", { level: 1 })).toHaveCount(1);
  await page.keyboard.press("Tab");
  await expect(page.getByRole("link", { name: "Перейти до методології" })).toBeFocused();
  await page.keyboard.press("Enter");
  await expect(page).toHaveURL(/#main$/);
});

test("forced-colors and reduced-motion preferences retain visible focus and suppress motion", async ({ page }) => {
  await page.goto("/");
  await page.emulateMedia({ forcedColors: "active" });
  await page.keyboard.press("Tab");
  const forced = await page.locator(".skip-link").evaluate((element) => ({
    active: matchMedia("(forced-colors: active)").matches,
    outlineStyle: getComputedStyle(element).outlineStyle
  }));
  expect(forced.active).toBe(true);
  expect(forced.outlineStyle).not.toBe("none");
  await page.emulateMedia({ reducedMotion: "reduce" });
  const reduced = await page.locator("html").evaluate((element) => ({
    active: matchMedia("(prefers-reduced-motion: reduce)").matches,
    scrollBehavior: getComputedStyle(element).scrollBehavior
  }));
  expect(reduced.active).toBe(true);
  expect(reduced.scrollBehavior).toBe("auto");
});


test("screen-reader roles expose the service controls and output state", async ({ page }) => {
  await page.goto("/");
  await expect(page.getByRole("heading", { level: 1, name: "Від лаоського складу — до українського читання." })).toBeVisible();
  await expect(page.getByRole("textbox", { name: "Введення лаоського тексту" })).toBeVisible();
  await expect(page.getByRole("button", { name: "Приклад: ຂາ" })).toBeVisible();
  await expect(page.getByRole("button", { name: "Приклад: ເຂົ້າໜຽວ" })).toBeVisible();
  await expect(page.getByRole("button", { name: "Очистити" })).toBeVisible();
  await page.getByRole("textbox", { name: "Введення лаоського тексту" }).fill("ຂາ");
  await expect(page.getByRole("group", { name: "Метод українського запису" })).toBeVisible();
  await expect(page.getByRole("button", { name: "За вимовою" })).toHaveAttribute("aria-pressed", "true");
  await expect(page.getByRole("button", { name: "За романізацією" })).toHaveAttribute("aria-pressed", "false");
  await expect(page.locator("#analysis-status")).toContainText("Готово");
  await expect(page.locator("#copy")).toBeEnabled();
  await expect(page.locator("#copy")).toHaveAccessibleName("Копіювати");
  await expect(page.locator("#output")).toHaveAttribute("aria-atomic", "true");
});

test("analysis disclosure is operable by keyboard and exposes expanded state", async ({ page }) => {
  await page.goto("/");
  await page.locator("#lao-input").fill("ຂາ");
  const summary = page.locator("summary.trace-summary").first();
  await summary.focus();
  await expect(summary).toBeFocused();
  await page.keyboard.press("Space");
  await expect(page.locator(".trace-disclosure").first()).toHaveAttribute("open", "");
  await page.keyboard.press("Space");
  await expect(page.locator(".trace-disclosure").first()).not.toHaveAttribute("open", "");
});

test("400-percent equivalent 320 CSS-pixel viewport reflows the service", async ({ page }) => {
  // Actual browser zoom reduces the CSS viewport; use 320 CSS px rather than CSS zoom.
  await page.setViewportSize({ width: 320, height: 1000 });
  await page.goto("/");
  await page.locator("#lao-input").fill("ຂາ");
  await expect(page.locator("#output")).toHaveText("к'а");
  const layout = await page.evaluate(() => ({
    viewport: document.documentElement.clientWidth,
    document: document.documentElement.scrollWidth,
    input: document.querySelector("#lao-input").getBoundingClientRect(),
    output: document.querySelector("#output").getBoundingClientRect(),
    buttons: [...document.querySelectorAll("button")].filter((button) => !button.disabled)
      .map((button) => button.getBoundingClientRect())
  }));
  expect(layout.document).toBeLessThanOrEqual(layout.viewport);
  expect(layout.input.width).toBeGreaterThan(0);
  expect(layout.output.width).toBeGreaterThan(0);
  expect(layout.input.right).toBeLessThanOrEqual(layout.viewport);
  expect(layout.output.right).toBeLessThanOrEqual(layout.viewport);
  expect(layout.buttons.every((rect) => rect.width > 0 && rect.right <= layout.viewport)).toBe(true);
});


test("primary navigation, buttons, and analysis disclosures meet 44-pixel touch-target dimensions", async ({ page }) => {
  for (const width of [320, 390, 768, 1280]) {
    await page.setViewportSize({ width, height: 900 });
    await page.goto("/");
    await page.locator("#lao-input").fill("ຂາ");
    const targets = await page.locator(".site-header a, .skip-link, button, summary").evaluateAll((elements) =>
      elements.filter((element) => element.getClientRects().length > 0).map((element) => ({
        selector: element.id || element.className || element.tagName,
        width: element.getBoundingClientRect().width,
        height: element.getBoundingClientRect().height
      }))
    );
    expect(targets.length).toBeGreaterThan(0);
    for (const target of targets) {
      expect(target.width, `${target.selector} is narrower than 44px at ${width}px`).toBeGreaterThanOrEqual(44);
      expect(target.height, `${target.selector} is shorter than 44px at ${width}px`).toBeGreaterThanOrEqual(44);
    }
  }
});


test("the public service does not expose a neural model download or run panel", async ({ page }) => {
  await page.goto("/");
  await expect(page.locator("#run-hybrid-v2")).toHaveCount(0);
  await expect(page.locator("[data-result-panel='hybrid-v2']")).toHaveCount(0);
  await expect(page.getByText(/40 МБ ваг моделі|WASM-рушія|Завантажити й запустити Hybrid v2/)).toHaveCount(0);
  await page.locator("#lao-input").fill("ຂາ");
  await expect(page.locator("#output")).toHaveText("к'а");
});


test("methodology reading rail remains usable without page overflow at every target width", async ({ page }) => {
  for (const width of [320, 390, 768, 1024, 1440]) {
    await page.setViewportSize({ width, height: 900 });
    await page.goto("/system.html");
    const rail = page.getByRole("navigation", { name: "Навігація методологією" });
    await expect(rail).toBeVisible();
    await expect(page.getByRole("heading", { level: 1, name: /Від лаоського письма/ })).toBeVisible();
    const layout = await page.evaluate(() => ({
      viewport: window.innerWidth,
      document: document.documentElement.scrollWidth,
      body: document.body.scrollWidth,
      rail: document.querySelector(".reading-rail").getBoundingClientRect()
    }));
    expect(layout.document, `methodology document overflows at ${width}px`).toBeLessThanOrEqual(layout.viewport);
    expect(layout.body, `methodology body overflows at ${width}px`).toBeLessThanOrEqual(layout.viewport);
    expect(layout.rail.width).toBeGreaterThan(0);
    expect(layout.rail.right).toBeLessThanOrEqual(layout.viewport);
  }
});


test("input window is completely free of copy while the field remains accessible", async ({ page }) => {
  await page.goto("/");
  const input = page.locator("#lao-input");
  const shell = page.locator(".input-shell");
  await expect(input).not.toHaveAttribute("placeholder", /.+/);
  await expect(input).toHaveAttribute("aria-label", "Введення лаоського тексту");
  await expect(shell.locator(".input-hint")).toHaveCount(0);
  await expect(shell).toHaveText("");
  await expect(page.getByRole("textbox", { name: "Введення лаоського тексту" })).toBeVisible();
});



test("mode switch buttons meet WCAG AA text and control-boundary contrast in both states", async ({ page }) => {
  await page.goto("/");
  await page.locator("#lao-input").fill("ຂາ");
  await expect(page.locator("#results")).toBeVisible();
  const result = await page.locator(".output-method-switch").evaluate((group) => {
    const luminance = (value) => {
      const channels = value.match(/[\d.]+/g).slice(0, 3).map(Number).map((channel) => {
        const normalized = channel / 255;
        return normalized <= 0.04045 ? normalized / 12.92 : ((normalized + 0.055) / 1.055) ** 2.4;
      });
      return channels[0] * 0.2126 + channels[1] * 0.7152 + channels[2] * 0.0722;
    };
    const contrast = (first, second) => {
      const a = luminance(first);
      const b = luminance(second);
      return (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05);
    };
    const parentBackground = getComputedStyle(group).backgroundColor;
    return [...group.querySelectorAll("button")].map((button) => {
      const style = getComputedStyle(button);
      return {
        name: button.textContent.trim(),
        pressed: button.getAttribute("aria-pressed"),
        textContrast: contrast(style.color, style.backgroundColor),
        boundaryContrast: contrast(style.borderTopColor, parentBackground),
        background: style.backgroundColor,
        color: style.color,
        border: style.borderTopColor
      };
    });
  });
  expect(result).toHaveLength(2);
  for (const button of result) {
    expect(button.textContrast, button.name + " text contrast").toBeGreaterThanOrEqual(4.5);
    expect(button.boundaryContrast, button.name + " control boundary contrast").toBeGreaterThanOrEqual(3);
  }
  expect(result.find((button) => button.name === "За вимовою").pressed).toBe("true");
  expect(result.find((button) => button.name === "За романізацією").pressed).toBe("false");

  await page.locator("#mode-romanization").click();
  await expect(page.locator("#mode-romanization")).toHaveAttribute("aria-pressed", "true");
  await expect(page.locator("#mode-phonetic")).toHaveAttribute("aria-pressed", "false");
  const toggled = await page.locator(".output-method-switch").evaluate((group) =>
    [...group.querySelectorAll("button")].map((button) => ({
      name: button.textContent.trim(),
      pressed: button.getAttribute("aria-pressed"),
      activeClass: button.classList.contains("is-active"),
      background: getComputedStyle(button).backgroundColor
    }))
  );
  expect(toggled.find((button) => button.name === "За романізацією").activeClass).toBe(true);
  await expect.poll(() => page.locator("#mode-romanization").evaluate((button) => getComputedStyle(button).backgroundColor)).not.toBe("rgb(255, 252, 245)");
  expect(toggled.find((button) => button.name === "За романізацією").pressed).toBe("true");
  expect(toggled.find((button) => button.name === "За вимовою").pressed).toBe("false");
});


test("romanization can be entered directly and converted without Lao-script input", async ({ page }) => {
  await page.goto("/");
  await page.getByRole("button", { name: "Романізація латинкою" }).click();
  const input = page.locator("#lao-input");
  await expect(input).toHaveAttribute("lang", "lo-Latn");
  await expect(input).toHaveAttribute("aria-label", "Введення лаоської романізації латинкою");
  await input.fill("Viangchan");
  await expect(page.locator("#output")).toHaveText("Віангчан");
  await expect(page.locator("#status")).toContainText("Готово");
  await expect(page.locator('[data-result-panel="ipa"]')).toBeHidden();
  await expect(page.locator("#romanization-trace")).toBeVisible();
  await expect(page.locator("#copy-romanization")).toBeEnabled();
});

test("direct romanization input exposes ALA-LC profile selection and partial diagnostics", async ({ page }) => {
  await page.goto("/");
  await page.locator("#input-kind-romanization").click();
  await page.locator("#romanization-profile").selectOption("ala-lc");
  await page.locator("#lao-input").fill("nyā");
  await expect(page.locator("#output")).toHaveText("ньа");
  await expect(page.locator("#romanization-analysis-status")).toContainText("Готово");
  await page.locator("#lao-input").fill("ʻīk");
  await expect(page.locator("#output")).toContainText("⟦ʻīk⟧");
  await expect(page.locator("#romanization-analysis-status")).toContainText("Частковий аналіз");
});

test("ALA-LC direct input respects short/long u and table-specific final spelling", async ({ page }) => {
  await page.goto("/");
  await page.locator("#input-kind-romanization").click();
  await page.locator("#romanization-profile").selectOption("ala-lc");
  const input = page.locator("#lao-input");
  await input.fill("ku");
  await expect(page.locator("#output")).toHaveText("ки");
  await input.fill("kū");
  await expect(page.locator("#output")).toHaveText("ку");
  await input.fill("kāt");
  await expect(page.locator("#output")).toHaveText("кат");
  await input.fill("kās");
  await expect(page.locator("#output")).toContainText("⟦kās⟧");
  await expect(page.locator("#romanization-analysis-status")).toContainText("Частковий аналіз");
});

test("switching back from romanization input restores the Lao IPA-first workflow", async ({ page }) => {
  await page.goto("/");
  await page.locator("#input-kind-romanization").click();
  await page.locator("#lao-input").fill("Viangchan");
  await expect(page.locator("#output")).toHaveText("Віангчан");
  await page.locator("#input-kind-lao").click();
  await expect(page.locator("#lao-input")).toHaveAttribute("lang", "lo");
  await page.locator("#lao-input").fill("ຂາ");
  await expect(page.locator("#output")).toHaveText("к'а");
  await expect(page.locator('[data-result-panel="ipa"]')).toBeVisible();
});

test("Lao-script input is withheld when the direct romanization mode expects Latin text", async ({ page }) => {
  await page.goto("/");
  await page.locator("#lao-input").fill("ຄິຼສຕຽນ");
  await page.locator("#mode-romanization").click();
  await expect(page.locator("#mode-romanization")).toHaveAttribute("aria-pressed", "true");
  await expect(page.locator("#romanization-trace")).toBeVisible();
  await expect(page.locator("#romanization-analysis-status")).toContainText("Частковий аналіз");
  await expect(page.locator("#output")).toContainText("⟦");
});


test("ALA-LC Note 8 converts Lao digits in a separate source-script output", async ({ page }) => {
  await page.goto("/");
  const input = "ຂາ ໐໑໒໓໔໕໖໗໘໙, ABC-42!\\t໒";
  await page.locator("#lao-input").fill(input);
  await expect(page.locator("#ala-lc-numeral-panel")).toBeVisible();
  await expect(page.locator("#ala-lc-numerals")).toHaveText("ຂາ 0123456789, ABC-42!\\t2");
  await expect(page.locator("#copy-ala-lc-numerals")).toBeEnabled();
  await page.locator("#input-kind-romanization").click();
  await expect(page.locator("#ala-lc-numeral-panel")).toBeHidden();
});
