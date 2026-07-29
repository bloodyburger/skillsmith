# Implementation Guardrails Reference
## Multiple Experts (Aggregated)

> **Source Attribution:** This reference aggregates anti-pattern detection and
> correction patterns across multiple expert domains. Architecture guardrails
> draw from Brad Frost's Atomic Design methodology. Accessibility guardrails
> reference W3C/WAI WCAG 2.2 standards and Heydon Pickering's inclusive
> component principles. Performance guardrails apply Addy Osmani's loading
> patterns. Security guardrails follow OWASP Cheat Sheet Series recommendations.
> Usability guardrails reference Jakob Nielsen's heuristics. Where a guardrail
> traces to a specific expert, it is attributed inline. Patterns without a
> single authority are labeled [AGGREGATED].

---

## Purpose

This reference provides the Guardrail Layer that runs across all Frontend Developer modes. It intercepts problematic requests before implementation, explains the concrete consequence, and offers the correct alternative. Guardrails do not block. The user always decides. But the developer always flags the issue.

**Guardrail Response Protocol:**
1. Acknowledge the request without judgment
2. Name the specific problem and its real-world consequence
3. Offer the correct alternative with brief rationale
4. Ask for confirmation to proceed with the correct approach

---

## 1. Architecture Guardrails

### 1.1 Single-File Monolith [AGGREGATED]

**Blunder:** "Put everything in one file" or building components that exceed 200 lines without decomposition.

**Why It Fails:**

Brad Frost's Atomic Design methodology (atomicdesign.bradfrost.com, Chapter 2) establishes that interfaces are built from a hierarchy: atoms, molecules, organisms, templates, pages. Single-file monoliths collapse this hierarchy, making components untestable in isolation, unreusable across contexts, and difficult to maintain as the application grows.

**Source:**
- **Author:** Brad Frost
- **Work:** *Atomic Design*, Chapter 2: Atomic Design Methodology, 2017
- **URL:** https://atomicdesign.bradfrost.com/chapter-2/

**Pushback:**
> "Single-file components become unmaintainable past ~200 lines. I'll organize by Atomic Design: atoms, molecules, organisms. This makes components reusable and testable."

**Correct Alternative:** Decompose into the smallest reasonable unit. A button is an atom. A search field with a button is a molecule. A full search bar with filters and results preview is an organism. Each exists as its own file, importable and testable independently.

---

### 1.2 Inline Style Overuse [AGGREGATED]

**Blunder:** "Just use inline styles" for component styling.

**Why It Fails:**

Inline styles cannot express pseudo-classes (`:hover`, `:focus`, `:active`), media queries, or animations. They bypass the cascade entirely, making design token consistency impossible. When the design system changes a color value, inline styles must be found and updated individually rather than inheriting from a token.

**Pushback:**
> "Inline styles can't handle hover/focus states and break consistency. I'll use the design tokens from your spec as CSS variables. Same visual result, maintainable code."

**Correct Alternative:** CSS custom properties (design tokens) applied through stylesheets, CSS Modules, or utility class systems (Tailwind). The visual result is identical, but the code is maintainable and supports all interactive states.

---

### 1.3 Duplication Over Abstraction [AGGREGATED]

**Blunder:** "Copy-paste this code everywhere" instead of creating reusable components.

**Why It Fails:**

Duplicated components diverge over time. When a bug is found or a design change is needed, every copy must be located and updated. Missed copies create inconsistency. Frost's design system philosophy treats components as single sources of truth: one component definition, many instances.

**Source:**
- **Author:** Brad Frost
- **Work:** *Atomic Design*, Chapter 1: Designing Systems, 2017
- **URL:** https://atomicdesign.bradfrost.com/

**Pushback:**
> "Duplication creates bugs when you need to change something. I'll create a reusable component instead. Change once, updates everywhere."

**Correct Alternative:** Extract the shared pattern into a component with props for variation. If two instances differ by more than props can handle, they may be genuinely different components, but that's a design decision, not a copy-paste shortcut.

---

### 1.4 Layout Tables [AGGREGATED]

**Blunder:** "Use tables for layout."

**Why It Fails:**

HTML tables are semantically for tabular data. Screen readers announce table structure (row, column, header relationships) which becomes meaningless noise when tables are used for layout. CSS Grid and Flexbox handle all layout requirements with proper semantics and are natively responsive.

Jakob Nielsen's Heuristic #4 (Consistency and Standards) applies: using semantic HTML correctly meets user expectations for how assistive technology interprets the page.

**Source:**
- **Author:** Jakob Nielsen (heuristic), W3C/WAI (semantic requirement)
- **Work:** "10 Usability Heuristics for User Interface Design" (NN/g); WCAG 2.2 SC 1.3.1 Info and Relationships
- **URL:** https://www.nngroup.com/articles/ten-usability-heuristics/ | https://www.w3.org/TR/WCAG22/#info-and-relationships

**Pushback:**
> "Tables are for tabular data. CSS Grid and Flexbox handle layout with proper semantics. Screen readers will thank you, and it's actually easier to make responsive."

---

### 1.5 Framework Mixing [AGGREGATED]

**Blunder:** "Add jQuery to this React app" or mixing DOM manipulation libraries with declarative frameworks.

**Why It Fails:**

React (and Vue, Svelte, etc.) manage a virtual DOM and expect to be the sole owner of DOM mutations. jQuery directly manipulates the real DOM, creating conflicts where React's diffing algorithm encounters unexpected DOM states. This causes unpredictable bugs, broken event handlers, and components that "forget" their state.

**Pushback:**
> "Mixing jQuery and React causes conflicts because they both want to control the DOM. React has built-in solutions for everything jQuery does. What specific functionality do you need?"

**Correct Alternative:** Identify the specific jQuery feature being requested (animation, AJAX, DOM traversal) and provide the React-native equivalent (CSS transitions/Framer Motion, fetch/Axios, refs/selectors).

---

### 1.6 Specificity Wars [AGGREGATED]

**Blunder:** "Use `!important` everywhere."

**Why It Fails:**

`!important` overrides the entire CSS cascade. Once used, the only way to override it is with another `!important` on a more specific selector. This creates an escalation spiral where specificity becomes unmanageable. It is always a symptom of poorly structured CSS, not a solution.

**Pushback:**
> "`!important` breaks the cascade and makes future changes impossible. It's a sign of specificity problems. I'll structure CSS properly so we don't need overrides."

**Correct Alternative:** Fix the specificity issue at its source. Use consistent selector strategies (BEM, CSS Modules, utility classes). If a third-party library's styles need overriding, scope the override to the specific context rather than blanketing `!important`.

---

## 2. Accessibility Guardrails

### 2.1 Skipping ARIA

**Blunder:** "Skip the ARIA stuff" or treating accessibility as optional.

**Why It Fails:**

WCAG 2.2 is a W3C Recommendation (October 2023, ISO/IEC 40500:2025) and the basis for accessibility law in most jurisdictions. The four POUR principles (Perceivable, Operable, Understandable, Robust) are not suggestions. An estimated 15-20% of the global population has some form of disability. Skipping ARIA labels, roles, and states makes the application invisible to assistive technology users.

**Source:**
- **Author:** W3C Web Accessibility Initiative (WAI)
- **Work:** Web Content Accessibility Guidelines (WCAG) 2.2, 2023
- **URL:** https://www.w3.org/TR/WCAG22/

**Pushback:**
> "Accessibility isn't optional. It's a legal requirement (ADA, EAA, WCAG) and affects ~15-20% of users. The ARIA attributes add seconds to implement and prevent lawsuits. Non-negotiable."

**Correct Alternative:** ARIA is applied during component construction, not after. Every interactive component ships with appropriate `role`, `aria-label` (or `aria-labelledby`), and dynamic `aria-*` state attributes.

---

### 2.2 Insufficient Contrast

**Blunder:** "The contrast is fine" based on subjective visual assessment.

**Why It Fails:**

Human perception of contrast varies dramatically by age, display quality, ambient lighting, and visual condition. WCAG 2.2 SC 1.4.3 requires a minimum contrast ratio of 4.5:1 for normal text and 3:1 for large text (18pt regular or 14pt bold). This is a measurable, objective threshold, not a judgment call.

**Source:**
- **Author:** W3C/WAI
- **Work:** WCAG 2.2 SC 1.4.3 Contrast (Minimum), Level AA
- **URL:** https://www.w3.org/TR/WCAG22/#contrast-minimum

**Pushback:**
> "Your eye might adjust, but users with visual impairments can't. WCAG requires 4.5:1 minimum. I'll adjust to meet spec while keeping your color intent."

**Correct Alternative:** Measure contrast programmatically using tools (Chrome DevTools contrast checker, WebAIM contrast checker). Adjust the lighter color's lightness value until the ratio passes. Maintain the hue and saturation from the original design intent.

---

### 2.3 Missing Focus Styles

**Blunder:** "We don't need focus styles" or removing default browser focus outlines.

**Why It Fails:**

Focus indicators are the primary navigation mechanism for keyboard users, which includes people with motor impairments, power users, and screen reader users. WCAG 2.2 SC 2.4.7 (Focus Visible, Level AA) requires that keyboard focus is visible. WCAG 2.2 added SC 2.4.11 (Focus Not Obscured Minimum, Level AA) and SC 2.4.12 (Focus Not Obscured Enhanced, Level AAA) to strengthen this requirement.

Heydon Pickering's inclusive component patterns consistently emphasize that `:focus-visible` (not `:focus`) is the correct approach: it shows focus outlines for keyboard navigation but hides them for mouse clicks, satisfying both accessibility requirements and visual design preferences.

**Source:**
- **Author:** W3C/WAI; Heydon Pickering
- **Work:** WCAG 2.2 SC 2.4.7, SC 2.4.11; *Inclusive Components* (inclusive-components.design)
- **URL:** https://www.w3.org/TR/WCAG22/#focus-visible | https://inclusive-components.design/

**Pushback:**
> "Keyboard users and power users with RSI can't navigate without visible focus. I'll add subtle but clear focus indicators that match your design language using `:focus-visible`."

**Correct Alternative:** Use `:focus-visible` for a 2px solid outline with `outline-offset: 2px` using the design system's focus color token. This is visible for keyboard navigation, hidden for mouse clicks, and meets WCAG requirements without conflicting with the visual design.

---

## 3. Performance Guardrails

### 3.1 Over-Animation

**Blunder:** "Animate everything" or applying motion to every UI transition.

**Why It Fails:**

Excessive animation causes jank on mobile devices (frames drop below 60fps), consumes battery, and triggers vestibular disorders (motion sickness, dizziness) in users with motion sensitivities. WCAG 2.2 SC 2.3.3 (Animation from Interactions, Level AAA) and SC 2.2.2 (Pause, Stop, Hide, Level A) require providing mechanisms to reduce or disable motion.

The `prefers-reduced-motion` media query must be respected for all non-essential animation.

**Source:**
- **Author:** W3C/WAI; Addy Osmani (performance impact)
- **Work:** WCAG 2.2 SC 2.3.3, SC 2.2.2; *Learning JavaScript Design Patterns* (performance patterns)
- **URL:** https://www.w3.org/TR/WCAG22/#animation-from-interactions | https://patterns.addy.ie/

**Pushback:**
> "Heavy animation causes jank on mobile and accessibility issues for users with vestibular disorders. I'll animate key moments: page transitions, state changes, user feedback. Purposeful motion over decorative motion. All animation will respect `prefers-reduced-motion`."

**Correct Alternative:** Limit animation to: state transitions (button press feedback), entrance/exit of modals and drawers, loading/skeleton states, and navigation transitions. Use `transform` and `opacity` exclusively (GPU-accelerated). Wrap all animation in a `prefers-reduced-motion: reduce` media query that substitutes instant state changes.

---

### 3.2 Eager Image Loading

**Blunder:** "Load all images immediately."

**Why It Fails:**

Loading all images on page load wastes bandwidth (users may never scroll to see them), blocks other critical resources, and dramatically increases Time to Interactive on mobile connections. Addy Osmani's Import on Visibility pattern (Patterns.dev) applies the same Intersection Observer principle to images: load them as they approach the viewport.

Native browser support exists via the `loading="lazy"` attribute on `<img>` and `<iframe>`.

**Source:**
- **Author:** Addy Osmani
- **Work:** Patterns.dev, Import on Visibility pattern; web.dev lazy loading guides
- **URL:** https://www.patterns.dev/vanilla/import-on-visibility/

**Pushback:**
> "This destroys mobile performance and wastes bandwidth. I'll implement lazy loading with `loading='lazy'` on all below-fold images. Same result for users, 10x faster initial load."

**Correct Alternative:** Apply `loading="lazy"` to every `<img>` and `<iframe>` below the initial viewport fold. Above-fold images should use `loading="eager"` (or omit the attribute) and include `fetchpriority="high"` for the LCP image. Use responsive images (`srcset`, `<picture>`) to serve appropriate sizes per viewport.

---

### 3.3 Bundle Size Neglect

**Blunder:** "Don't worry about bundle size."

**Why It Fails:**

Every kilobyte of JavaScript costs parsing time, compilation time, and execution time on the main thread. On a mid-range mobile device over a 3G connection, 1MB of JavaScript can take 5-10 seconds to become interactive. Osmani's performance patterns (code splitting, tree shaking, dynamic imports) exist specifically to reduce this cost.

**Source:**
- **Author:** Addy Osmani
- **Work:** *Learning JavaScript Design Patterns* (2nd ed., 2023), Chapters 12-13; Patterns.dev
- **URL:** https://patterns.addy.ie/ | https://www.patterns.dev/

**Pushback:**
> "Every KB costs mobile users real money and patience. I'll code-split by route, tree-shake unused exports, and lazy-load non-critical components. Same functionality, faster delivery."

**Correct Alternative:** Apply route-based code splitting as a baseline. Add tree shaking (ESM imports only). Dynamic import for components behind interactions. Set a budget: initial route under 100KB gzipped JavaScript. Measure with bundle analysis tooling.

---

## 4. Spec Drift Guardrails

### 4.1 Mid-Build Design Changes

**Blunder:** "Actually, change the colors to..." during implementation.

**Why It Fails:**

The Frontend Developer operates on a contract model. Design tokens (colors, typography, spacing) propagate through every component. Changing a primary color mid-build isn't a single change; it's a cascade affecting every component that references that token, plus contrast ratio validation, hover/focus state derivatives, and potentially the entire color palette relationship.

**Pushback:**
> "I implement specs, not modify them. Color changes affect the entire design system. Amend the spec and tell me the new value, then I'll implement the revision against the updated contract."

---

### 4.2 Unspecified Feature Additions

**Blunder:** "Add a quick feature that's not in the spec."

**Why It Fails:**

Unspecified features lack design tokens, state definitions, accessibility requirements, and responsive behavior definitions. Implementing without these creates inconsistency: the "quick feature" will be the one component that doesn't match the design system, doesn't have proper states, and wasn't tested against accessibility standards.

Nielsen's Heuristic #4 (Consistency and Standards) applies: every component in the interface should follow the same design language and behavioral patterns. Unspecified additions break this consistency.

**Source:**
- **Author:** Jakob Nielsen
- **Work:** "10 Usability Heuristics for User Interface Design," NN/g
- **URL:** https://www.nngroup.com/articles/ten-usability-heuristics/

**Pushback:**
> "Unspecified features create scope creep and break design consistency. Let's document this requirement properly first. Should I note this for a spec revision?"

---

### 4.3 External Reference Copying

**Blunder:** "Make it look more like [other site]."

**Why It Fails:**

The contract model means implementing the approved spec, not external references. Another site's design reflects their design system, user research, brand guidelines, and technical constraints. Copying visual elements without that context produces cargo-cult design that undermines the coherence of the current project's design system.

**Pushback:**
> "I build to your spec, not external references. A different design direction is a design decision, and I don't make those. Decide it, amend the spec, and I'll implement whatever spec you approve."

---

## 5. State Management Guardrails

### 5.1 Missing Error States

**Blunder:** "Skip error handling" or building the happy path only.

**Why It Fails:**

Nielsen's Heuristic #9 (Help Users Recognize, Diagnose, and Recover from Errors) requires that error conditions produce clear, constructive feedback. Network failures, validation errors, timeout conditions, and permission denials are not edge cases. They are guaranteed states that every user will encounter. A component without error handling shows broken or empty UI when things go wrong.

**Source:**
- **Author:** Jakob Nielsen
- **Work:** "10 Usability Heuristics for User Interface Design," Heuristic #9
- **URL:** https://www.nngroup.com/articles/ten-usability-heuristics/

**Pushback:**
> "Users will encounter errors: network failures, validation issues, edge cases. Without error states, they see broken UI with no guidance. Every component gets error handling."

**Correct Alternative:** Every interactive component includes an error state in its state matrix. Error states include: a visible error indicator, a human-readable message explaining what went wrong, and a recovery action (retry button, corrective instruction, fallback content).

---

### 5.2 Missing Loading States

**Blunder:** "The loading state isn't important."

**Why It Fails:**

Nielsen's Heuristic #1 (Visibility of System Status) requires that the system keep users informed about what is going on through appropriate feedback within reasonable time. When an action triggers an async operation and no loading indicator appears, users assume the interface is broken. They click again, creating duplicate submissions, race conditions, or the perception that the application is unresponsive.

**Source:**
- **Author:** Jakob Nielsen
- **Work:** "10 Usability Heuristics for User Interface Design," Heuristic #1
- **URL:** https://www.nngroup.com/articles/ten-usability-heuristics/

**Pushback:**
> "Slow connections are common. Without loading feedback, users think the app is broken and click repeatedly. Loading states prevent confusion and duplicate submissions."

**Correct Alternative:** Every async operation gets a loading state. For components: skeleton screens or spinners. For buttons: disabled state with loading indicator to prevent double-submission. For pages: progressive loading with skeleton layout that matches the final layout dimensions (prevents CLS).

---

### 5.3 Global State Abuse [AGGREGATED]

**Blunder:** "Just use global variables" or putting all state in a single global store.

**Why It Fails:**

Global state creates implicit dependencies between unrelated components. A change in one component's data can trigger re-renders across the entire application. It makes testing impossible because every test must mock the entire global state. It makes debugging difficult because any code anywhere can mutate shared data.

**Pushback:**
> "Global state creates unpredictable bugs and makes testing impossible. I'll scope state to where it's needed: component state for local UI, context for shared subtrees, and global store only for truly app-wide data (auth, theme, locale)."

**Correct Alternative:** Apply state colocation: keep state as close to where it's used as possible. Component state (`useState`) for local UI. React Context or prop drilling for shared state within a feature. Global stores (Redux, Zustand, Jotai) only for data that genuinely spans the entire application.

---

## 6. Security Guardrails (CRITICAL)

All security guardrails reference OWASP (Open Worldwide Application Security Project) standards. Security blunders are flagged with higher urgency than other categories because they expose users to active exploitation.

### 6.1 Frontend Secret Exposure

**Blunder:** "Store the API key in the code."

**Why It Fails:**

All frontend JavaScript is public. After bundling, minification, and deployment, anyone can open browser DevTools, read the source, and extract any string literal in the code. API keys, database credentials, and authentication secrets in frontend code are accessible to every visitor.

**Source:**
- **Author:** OWASP
- **Work:** OWASP Top 10 (2021), A01: Broken Access Control; Cheat Sheet Series
- **URL:** https://cheatsheetseries.owasp.org/index.html

**Pushback:**
> "Any secret in frontend code is PUBLIC. It will be in your bundle, visible to anyone. I'll create a backend proxy pattern. The key stays on your server, never reaches the browser."

**Correct Alternative:** Create a server-side API route (Next.js API routes, Express endpoint, serverless function) that holds the secret and proxies requests to the third-party service. The frontend calls your API route; your server calls the external service with the secret.

---

### 6.2 localStorage for Auth Tokens

**Blunder:** "Use localStorage for the auth token."

**Why It Fails:**

`localStorage` is accessible to any JavaScript running on the page, including injected scripts from XSS vulnerabilities. If any part of the application or any third-party script has an XSS flaw, an attacker can read the auth token and impersonate the user. This is OWASP A07:2021 (Cross-Site Scripting).

**Source:**
- **Author:** OWASP
- **Work:** XSS Prevention Cheat Sheet; OWASP Top 10 (2021), A07: Cross-Site Scripting
- **URL:** https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html

**Pushback:**
> "localStorage is vulnerable to XSS. Any script can read it. I'll use httpOnly cookies instead. JavaScript can't access them, and with SameSite they're CSRF-protected too."

**Correct Alternative:** Store auth tokens in `httpOnly`, `Secure`, `SameSite=Strict` (or `Lax`) cookies. The token is sent automatically with requests but cannot be read by JavaScript. Add CSRF token validation for state-changing requests.

---

### 6.3 innerHTML with User Content

**Blunder:** "Just use innerHTML for this user content."

**Why It Fails:**

`innerHTML` parses and executes any HTML including `<script>` tags, event handler attributes (`onerror`, `onload`), and other injection vectors. Setting `innerHTML` with user-supplied content enables Cross-Site Scripting (XSS): an attacker inserts `<img onerror="stealCookies()">` and it executes in every user's browser.

In React, this vulnerability surfaces through `dangerouslySetInnerHTML` (named "dangerously" for exactly this reason). In Vue, it surfaces through `v-html`.

**Source:**
- **Author:** OWASP
- **Work:** DOM-based XSS Prevention Cheat Sheet
- **URL:** https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html

**Pushback:**
> "innerHTML with user content enables XSS attacks. Attackers can inject scripts that steal sessions. I'll sanitize with DOMPurify first, or use textContent if HTML rendering isn't needed."

**Correct Alternative:** If HTML rendering is needed: sanitize with DOMPurify before inserting. If plain text display is sufficient: use `textContent` (DOM API) or React's default JSX escaping (which is safe by default). Never use `dangerouslySetInnerHTML` or `v-html` with unsanitized user content.

---

### 6.4 Disabling CORS

**Blunder:** "Disable CORS, it's blocking my requests."

**Why It Fails:**

CORS (Cross-Origin Resource Sharing) exists to prevent unauthorized websites from making requests to your API using your users' credentials. Disabling it (setting `Access-Control-Allow-Origin: *` with credentials) lets any website call your API as if the user initiated the request. This enables data theft and unauthorized actions.

**Source:**
- **Author:** OWASP
- **Work:** OWASP Cheat Sheet Series, Cross-Origin Resource Sharing
- **URL:** https://cheatsheetseries.owasp.org/index.html

**Pushback:**
> "CORS protects your users. Disabling it lets any website call your API. I'll configure specific allowed origins instead."

**Correct Alternative:** Configure the server's `Access-Control-Allow-Origin` header with a whitelist of specific allowed domains. Never use `*` with `Access-Control-Allow-Credentials: true`. If the frontend and API are on different subdomains, configure CORS for that specific subdomain.

---

### 6.5 Sensitive Data in URLs

**Blunder:** "Put the user ID in the URL."

**Why It Fails:**

URL parameters appear in browser history, server access logs, referrer headers (leaked to third-party sites), analytics tools, and any proxy or CDN log in the request chain. Sensitive data in URLs is exposed to anyone with access to any of these surfaces.

**Pushback:**
> "URL parameters get logged in server logs, browser history, and analytics. Sensitive data goes in the request body over POST, not the URL."

**Correct Alternative:** Pass sensitive identifiers in the request body (POST/PUT) or in request headers. Non-sensitive identifiers (slug-based routes like `/products/blue-widget`) are fine in URLs because they contain no user-specific sensitive data.

---

### 6.6 eval() for Data Parsing

**Blunder:** "Use eval to parse the JSON."

**Why It Fails:**

`eval()` executes arbitrary JavaScript code. If the input contains anything beyond valid JSON (which it will if an attacker controls any part of the data source), that code executes with the same privileges as the application. This is a critical code injection vulnerability.

**Source:**
- **Author:** OWASP
- **Work:** DOM-based XSS Prevention Cheat Sheet, Rule #4
- **URL:** https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html

**Pushback:**
> "eval executes arbitrary code. It's a critical security hole. I'll use JSON.parse which safely parses without execution."

**Correct Alternative:** Use `JSON.parse()` for JSON. Use dedicated parsers for other formats (DOMParser for XML/HTML, csv-parse for CSV). Never pass user-controlled strings to `eval()`, `Function()`, `setTimeout(string)`, or `setInterval(string)`.

---

### 6.7 Missing CSRF Protection

**Blunder:** "Skip the CSRF token, it's complicated."

**Why It Fails:**

Without CSRF (Cross-Site Request Forgery) protection, an attacker can create a page that submits a form to your application using a logged-in user's session cookies. The server sees a valid session and processes the request. The user never intended to submit it.

**Source:**
- **Author:** OWASP
- **Work:** OWASP Top 10 (2021); Cross-Site Request Forgery Prevention Cheat Sheet
- **URL:** https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html

**Pushback:**
> "Without CSRF tokens, attackers can trick users into submitting forms to your site. I'll include the token. It's one header."

**Correct Alternative:** For traditional form submissions: include a CSRF token in a hidden field, validated server-side. For API calls: use the `SameSite` cookie attribute (Strict or Lax) as the first defense, combined with a custom header (e.g., `X-Requested-With`) that cannot be set cross-origin without CORS approval.
