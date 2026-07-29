# Framework Index
## Frontend Developer Skill: Cross-Reference Routing Table

> This index maps every framework, methodology, and concept across all reference
> files in the Frontend Developer skill. Use it to locate specific frameworks by
> name, acronym, expert, or natural language query.

---

## Reference File Directory

| File | Expert(s) | Sections | Lines |
|------|-----------|----------|-------|
| STATE-MATRIX.md | Brad Frost | § 1-6 | 682 |
| TEST-TEMPLATES.md | Kent C. Dodds | § 1-8 | 808 |
| A11Y-CHECKLIST.md | W3C/WAI, Heydon Pickering | § 1-8 | 782 |
| SECURITY.md | OWASP | § 1.1-9.1 | 960 |
| GUARDRAILS.md | Multiple [AGGREGATED] | 1-6 | 507 |
| PERFORMANCE-PATTERNS.md | Addy Osmani, Luke Wroblewski | 1.1-4.1 | 655 |

---

## Master Framework Table

### Component Architecture (STATE-MATRIX.md)

| Framework / Concept | Author | Location |
|---------------------|--------|----------|
| Atomic Design Methodology | Brad Frost | STATE-MATRIX.md § 1 |
| Atoms (definition, examples) | Brad Frost | STATE-MATRIX.md § 1.1 |
| Molecules (definition, examples) | Brad Frost | STATE-MATRIX.md § 1.2 |
| Organisms (definition, examples) | Brad Frost | STATE-MATRIX.md § 1.3 |
| Templates (definition, examples) | Brad Frost | STATE-MATRIX.md § 1.4 |
| Pages (definition, examples) | Brad Frost | STATE-MATRIX.md § 1.5 |
| 7 Mandatory Component States | [AGGREGATED] | STATE-MATRIX.md § 2 |
| Default State | [AGGREGATED] | STATE-MATRIX.md § 2 |
| Hover State | [AGGREGATED] | STATE-MATRIX.md § 2 |
| Focus State (`:focus-visible`) | [AGGREGATED] | STATE-MATRIX.md § 2 |
| Active State | [AGGREGATED] | STATE-MATRIX.md § 2 |
| Disabled State (`aria-disabled`) | [AGGREGATED] | STATE-MATRIX.md § 2 |
| Error State (`aria-invalid`) | [AGGREGATED] | STATE-MATRIX.md § 2 |
| Loading State (`aria-busy`) | [AGGREGATED] | STATE-MATRIX.md § 2 |
| Button State Specification | Brad Frost + [AGGREGATED] | STATE-MATRIX.md § 3.1 |
| Input State Specification | Brad Frost + [AGGREGATED] | STATE-MATRIX.md § 3.2 |
| Checkbox/Radio State Specification | Brad Frost + [AGGREGATED] | STATE-MATRIX.md § 3.3 |
| Link State Specification | Brad Frost + [AGGREGATED] | STATE-MATRIX.md § 3.4 |
| Card State Specification | Brad Frost + [AGGREGATED] | STATE-MATRIX.md § 3.5 |
| Toggle/Switch State Specification | Brad Frost + [AGGREGATED] | STATE-MATRIX.md § 3.6 |
| Modal/Dialog State Specification | Brad Frost + [AGGREGATED] | STATE-MATRIX.md § 3.7 |
| Tab State Specification | Brad Frost + [AGGREGATED] | STATE-MATRIX.md § 3.8 |
| State Conflict Resolution | [AGGREGATED] | STATE-MATRIX.md § 4 |
| State Implementation Checklist | [AGGREGATED] | STATE-MATRIX.md § 5 |
| State Cascade by Atomic Level | Brad Frost | STATE-MATRIX.md § 6 |

### Testing (TEST-TEMPLATES.md)

| Framework / Concept | Author | Location |
|---------------------|--------|----------|
| Testing Trophy | Kent C. Dodds | TEST-TEMPLATES.md § 1 |
| Static Analysis (Trophy base) | Kent C. Dodds | TEST-TEMPLATES.md § 1.1 |
| Unit Tests (Trophy band) | Kent C. Dodds | TEST-TEMPLATES.md § 1.2 |
| Integration Tests (Trophy widest band) | Kent C. Dodds | TEST-TEMPLATES.md § 1.3 |
| End-to-End Tests (Trophy top) | Kent C. Dodds | TEST-TEMPLATES.md § 1.4 |
| "Write Tests. Not Too Many. Mostly Integration." | Kent C. Dodds (expanding Guillermo Rauch) | TEST-TEMPLATES.md § 2 |
| Testing Implementation Details (anti-patterns) | Kent C. Dodds | TEST-TEMPLATES.md § 3 |
| Implementation Detail vs. User Behavior | Kent C. Dodds | TEST-TEMPLATES.md § 3 |
| How to Know What to Test | Kent C. Dodds | TEST-TEMPLATES.md § 4 |
| Use Case Testing Approach | Kent C. Dodds | TEST-TEMPLATES.md § 4 |
| Button Test Template | Kent C. Dodds (Testing Library) | TEST-TEMPLATES.md § 5.1 |
| Input Test Template | Kent C. Dodds (Testing Library) | TEST-TEMPLATES.md § 5.2 |
| Modal Test Template | Kent C. Dodds (Testing Library) | TEST-TEMPLATES.md § 5.3 |
| Accessibility Test Template | Kent C. Dodds (Testing Library) + W3C/WAI | TEST-TEMPLATES.md § 6 |
| Test Coverage Strategy | Kent C. Dodds | TEST-TEMPLATES.md § 7 |
| Coverage Thresholds | Kent C. Dodds | TEST-TEMPLATES.md § 7.1 |
| Critical Path Coverage | Kent C. Dodds | TEST-TEMPLATES.md § 7.2 |
| Test File Conventions | Kent C. Dodds | TEST-TEMPLATES.md § 7.3 |
| Test Decision Framework | Kent C. Dodds | TEST-TEMPLATES.md § 8 |

### Accessibility (A11Y-CHECKLIST.md)

| Framework / Concept | Author | Location |
|---------------------|--------|----------|
| WCAG 2.2 Overview | W3C/WAI | A11Y-CHECKLIST.md § 1 |
| POUR Principles | W3C/WAI | A11Y-CHECKLIST.md § 1.1 |
| Conformance Levels (A, AA, AAA) | W3C/WAI | A11Y-CHECKLIST.md § 1 |
| **Perceivable** | | |
| Text Alternatives (1.1) | W3C/WAI | A11Y-CHECKLIST.md § 2.1 |
| Adaptable (1.3) | W3C/WAI | A11Y-CHECKLIST.md § 2.2 |
| Distinguishable (1.4) | W3C/WAI | A11Y-CHECKLIST.md § 2.3 |
| Contrast Ratios (4.5:1 / 3:1) | W3C/WAI | A11Y-CHECKLIST.md § 2.3 |
| **Operable** | | |
| Keyboard Accessible (2.1) | W3C/WAI | A11Y-CHECKLIST.md § 3.1 |
| No Keyboard Trap (2.1.2) | W3C/WAI | A11Y-CHECKLIST.md § 3.1 |
| Navigable (2.4) | W3C/WAI | A11Y-CHECKLIST.md § 3.2 |
| Focus Not Obscured (2.4.11/2.4.12) | W3C/WAI | A11Y-CHECKLIST.md § 3.2 |
| Input Modalities (2.5) | W3C/WAI | A11Y-CHECKLIST.md § 3.3 |
| Dragging Movements (2.5.7) | W3C/WAI | A11Y-CHECKLIST.md § 3.3 |
| Target Size Minimum (2.5.8) | W3C/WAI | A11Y-CHECKLIST.md § 3.3 |
| **Understandable** | | |
| Readable (3.1) | W3C/WAI | A11Y-CHECKLIST.md § 4.1 |
| Predictable (3.2) | W3C/WAI | A11Y-CHECKLIST.md § 4.2 |
| Consistent Help (3.2.6) | W3C/WAI | A11Y-CHECKLIST.md § 4.2 |
| Input Assistance (3.3) | W3C/WAI | A11Y-CHECKLIST.md § 4.3 |
| Redundant Entry (3.3.7) | W3C/WAI | A11Y-CHECKLIST.md § 4.3 |
| Accessible Authentication (3.3.8/3.3.9) | W3C/WAI | A11Y-CHECKLIST.md § 4.3 |
| **Robust** | | |
| Compatible (4.1) | W3C/WAI | A11Y-CHECKLIST.md § 5.1 |
| **Inclusive Component Patterns** | | |
| Toggle Buttons (inclusive) | Heydon Pickering | A11Y-CHECKLIST.md § 6.1 |
| Menus and Menu Buttons (inclusive) | Heydon Pickering | A11Y-CHECKLIST.md § 6.2 |
| Tabbed Interfaces (inclusive) | Heydon Pickering | A11Y-CHECKLIST.md § 6.3 |
| Tooltips and Toggletips (inclusive) | Heydon Pickering | A11Y-CHECKLIST.md § 6.4 |
| Notification Patterns (inclusive) | Heydon Pickering | A11Y-CHECKLIST.md § 6.5 |
| Accordions/Disclosure Widgets (inclusive) | Heydon Pickering | A11Y-CHECKLIST.md § 6.6 |
| Data Tables (inclusive) | Heydon Pickering | A11Y-CHECKLIST.md § 6.7 |
| **ARIA Reference** | | |
| ARIA Roles for Custom Components | W3C/WAI | A11Y-CHECKLIST.md § 7.1 |
| Common ARIA Attributes | W3C/WAI | A11Y-CHECKLIST.md § 7.2 |
| **Testing** | | |
| Automated A11y Testing | W3C/WAI | A11Y-CHECKLIST.md § 8.1 |
| Manual Keyboard Testing | W3C/WAI | A11Y-CHECKLIST.md § 8.2 |
| Screen Reader Testing Script | W3C/WAI | A11Y-CHECKLIST.md § 8.3 |
| Visual and Responsive Testing | W3C/WAI | A11Y-CHECKLIST.md § 8.4 |

### Security (SECURITY.md)

| Framework / Concept | Author | Location |
|---------------------|--------|----------|
| XSS Overview (Reflected, Stored, DOM-based) | OWASP | SECURITY.md § 1.1 |
| Three Primary XSS Defenses | OWASP | SECURITY.md § 1.1 |
| Framework Auto-Escaping and Gaps | OWASP | SECURITY.md § 1.2 |
| React Security Gaps (`dangerouslySetInnerHTML`) | OWASP | SECURITY.md § 1.2 |
| Vue Security Gaps (`v-html`) | OWASP | SECURITY.md § 1.2 |
| Vanilla JS Gaps (`innerHTML`) | OWASP | SECURITY.md § 1.2 |
| DOM-based XSS (Source/Sink Model) | OWASP | SECURITY.md § 1.3 |
| Dangerous Sinks List | OWASP | SECURITY.md § 1.3 |
| Safe DOM Alternatives | OWASP | SECURITY.md § 1.3 |
| DOMPurify Configuration | OWASP | SECURITY.md § 1.4 |
| HTML Sanitization | OWASP | SECURITY.md § 1.4 |
| CSP Fundamentals | OWASP | SECURITY.md § 2.1 |
| Strict CSP (Nonce-based, Hash-based) | OWASP | SECURITY.md § 2.2 |
| `strict-dynamic` Directive | OWASP | SECURITY.md § 2.2 |
| Frontend Secrets Are Public | OWASP | SECURITY.md § 3.1 |
| Backend Proxy Pattern | OWASP | SECURITY.md § 3.1 |
| Auth Token Storage Comparison | OWASP | SECURITY.md § 3.2 |
| httpOnly + SameSite Cookies | OWASP | SECURITY.md § 3.2 |
| CSRF Token Implementation | OWASP | SECURITY.md § 3.2 |
| Client-Side Input Validation | OWASP | SECURITY.md § 4.1 |
| URL Validation (Protocol Check) | OWASP | SECURITY.md § 4.2 |
| `javascript:` Protocol Prevention | OWASP | SECURITY.md § 4.2 |
| Supply Chain Security / `npm audit` | OWASP | SECURITY.md § 5.1 |
| Subresource Integrity (SRI) | OWASP | SECURITY.md § 5.2 |
| OWASP Top 10 Frontend Relevance Map | OWASP | SECURITY.md § 6.1 |
| React Security Patterns (full) | OWASP | SECURITY.md § 7.1 |
| Vue Security Patterns (full) | OWASP | SECURITY.md § 7.2 |
| Vanilla JS Security Patterns (full) | OWASP | SECURITY.md § 7.3 |
| Security Audit Checklist | OWASP | SECURITY.md § 8.1 |
| "I Need To..." Security Decision Table | OWASP | SECURITY.md § 9.1 |

### Performance (PERFORMANCE-PATTERNS.md)

| Framework / Concept | Author | Location |
|---------------------|--------|----------|
| Mobile First Principle | Luke Wroblewski | PERFORMANCE-PATTERNS.md 1.1 |
| Three Arguments (Growth, Focus, Innovation) | Luke Wroblewski | PERFORMANCE-PATTERNS.md 1.1 |
| Content Priority Strategy | Luke Wroblewski | PERFORMANCE-PATTERNS.md 1.2 |
| Dynamic Import | Addy Osmani | PERFORMANCE-PATTERNS.md 2.1 |
| Import on Interaction | Addy Osmani | PERFORMANCE-PATTERNS.md 2.2 |
| Import on Visibility | Addy Osmani | PERFORMANCE-PATTERNS.md 2.3 |
| Code Splitting (Route-Based, Bundle) | Addy Osmani | PERFORMANCE-PATTERNS.md 2.4 |
| PRPL Pattern (Push, Render, Pre-cache, Lazy-load) | Addy Osmani | PERFORMANCE-PATTERNS.md 2.5 |
| List Virtualization (Windowing) | Addy Osmani | PERFORMANCE-PATTERNS.md 2.6 |
| Tree Shaking | Addy Osmani | PERFORMANCE-PATTERNS.md 2.7 |
| Client-Side Rendering (CSR) | Addy Osmani | PERFORMANCE-PATTERNS.md 3.1 |
| Server-Side Rendering (SSR) | Addy Osmani | PERFORMANCE-PATTERNS.md 3.2 |
| Static Site Generation (SSG) | Addy Osmani | PERFORMANCE-PATTERNS.md 3.3 |
| Incremental Static Regeneration (ISR) | Addy Osmani | PERFORMANCE-PATTERNS.md 3.4 |
| Streaming SSR | Addy Osmani | PERFORMANCE-PATTERNS.md 3.5 |
| Progressive Hydration | Addy Osmani | PERFORMANCE-PATTERNS.md 3.6 |
| Islands Architecture | Addy Osmani | PERFORMANCE-PATTERNS.md 3.7 |
| React Server Components (RSC) | Addy Osmani | PERFORMANCE-PATTERNS.md 3.8 |
| Rendering Pattern Selection Guide | [AGGREGATED] | PERFORMANCE-PATTERNS.md 4.1 |

### Guardrails (GUARDRAILS.md)

| Framework / Concept | Author | Location |
|---------------------|--------|----------|
| **Architecture Guardrails** | | |
| Single-File Monolith (anti-pattern) | [AGGREGATED] | GUARDRAILS.md 1.1 |
| Inline Style Overuse (anti-pattern) | [AGGREGATED] | GUARDRAILS.md 1.2 |
| Duplication Over Abstraction (anti-pattern) | [AGGREGATED] | GUARDRAILS.md 1.3 |
| Layout Tables (anti-pattern) | [AGGREGATED] | GUARDRAILS.md 1.4 |
| Framework Mixing (anti-pattern) | [AGGREGATED] | GUARDRAILS.md 1.5 |
| Specificity Wars (anti-pattern) | [AGGREGATED] | GUARDRAILS.md 1.6 |
| **Accessibility Guardrails** | | |
| Skipping ARIA (blunder) | W3C/WAI | GUARDRAILS.md 2.1 |
| Insufficient Contrast (blunder) | W3C/WAI | GUARDRAILS.md 2.2 |
| Missing Focus Styles (blunder) | W3C/WAI, Heydon Pickering | GUARDRAILS.md 2.3 |
| **Performance Guardrails** | | |
| Over-Animation (blunder) | Addy Osmani | GUARDRAILS.md 3.1 |
| Eager Image Loading (blunder) | Addy Osmani | GUARDRAILS.md 3.2 |
| Bundle Size Neglect (blunder) | Addy Osmani | GUARDRAILS.md 3.3 |
| **Spec Drift Guardrails** | | |
| Mid-Build Design Changes (blunder) | [AGGREGATED] | GUARDRAILS.md 4.1 |
| Unspecified Feature Additions (blunder) | [AGGREGATED] | GUARDRAILS.md 4.2 |
| External Reference Copying (blunder) | [AGGREGATED] | GUARDRAILS.md 4.3 |
| **State Management Guardrails** | | |
| Missing Error States (blunder) | [AGGREGATED] | GUARDRAILS.md 5.1 |
| Missing Loading States (blunder) | [AGGREGATED] | GUARDRAILS.md 5.2 |
| Global State Abuse (blunder) | [AGGREGATED] | GUARDRAILS.md 5.3 |
| **Security Guardrails (Critical)** | | |
| Frontend Secret Exposure (blunder) | OWASP | GUARDRAILS.md 6.1 |
| localStorage for Auth Tokens (blunder) | OWASP | GUARDRAILS.md 6.2 |
| innerHTML with User Content (blunder) | OWASP | GUARDRAILS.md 6.3 |
| Disabling CORS (blunder) | OWASP | GUARDRAILS.md 6.4 |
| Sensitive Data in URLs (blunder) | OWASP | GUARDRAILS.md 6.5 |
| eval() for Data Parsing (blunder) | OWASP | GUARDRAILS.md 6.6 |
| Missing CSRF Protection (blunder) | OWASP | GUARDRAILS.md 6.7 |

---

## Acronym Lookup

| Acronym | Full Name | Location |
|---------|-----------|----------|
| ARIA | Accessible Rich Internet Applications | A11Y-CHECKLIST.md § 7 |
| BFF | Backend-for-Frontend (auth pattern) | SECURITY.md § 3.2 |
| CSP | Content Security Policy | SECURITY.md § 2.1-2.2 |
| CSR | Client-Side Rendering | PERFORMANCE-PATTERNS.md 3.1 |
| CSRF | Cross-Site Request Forgery | SECURITY.md § 3.2 |
| DOM XSS | DOM-based Cross-Site Scripting | SECURITY.md § 1.3 |
| ISR | Incremental Static Regeneration | PERFORMANCE-PATTERNS.md 3.4 |
| OWASP | Open Worldwide Application Security Project | SECURITY.md (all) |
| POUR | Perceivable, Operable, Understandable, Robust | A11Y-CHECKLIST.md § 1.1 |
| PRPL | Push, Render, Pre-cache, Lazy-load | PERFORMANCE-PATTERNS.md 2.5 |
| RSC | React Server Components | PERFORMANCE-PATTERNS.md 3.8 |
| SRI | Subresource Integrity | SECURITY.md § 5.2 |
| SSG | Static Site Generation | PERFORMANCE-PATTERNS.md 3.3 |
| SSR | Server-Side Rendering | PERFORMANCE-PATTERNS.md 3.2 |
| WCAG | Web Content Accessibility Guidelines | A11Y-CHECKLIST.md § 1 |
| XSS | Cross-Site Scripting | SECURITY.md § 1.1 |

---

## Common Search Terms to Framework Mapping

Use this table to route natural language queries to the correct reference file and section.

| If the user mentions... | Route to |
|------------------------|----------|
| "component hierarchy" / "atomic design" / "atoms molecules organisms" | STATE-MATRIX.md § 1 |
| "button states" / "input states" / "hover focus disabled" | STATE-MATRIX.md § 3 |
| "7 states" / "mandatory states" / "state coverage" | STATE-MATRIX.md § 2 |
| "loading state" / "error state" / "skeleton" | STATE-MATRIX.md § 2 + § 3 |
| "state conflicts" / "disabled + loading" / "error + hover" | STATE-MATRIX.md § 4 |
| "testing" / "test strategy" / "what to test" | TEST-TEMPLATES.md § 1-4 |
| "testing trophy" / "integration tests" / "unit vs integration" | TEST-TEMPLATES.md § 1 |
| "implementation details" / "testing anti-patterns" | TEST-TEMPLATES.md § 3 |
| "test template" / "button test" / "modal test" / "input test" | TEST-TEMPLATES.md § 5 |
| "test coverage" / "coverage threshold" / "how much testing" | TEST-TEMPLATES.md § 7 |
| "accessibility" / "a11y" / "WCAG" / "ADA" | A11Y-CHECKLIST.md § 1 |
| "contrast ratio" / "color contrast" / "4.5:1" | A11Y-CHECKLIST.md § 2.3 |
| "keyboard navigation" / "tab order" / "focus trap" | A11Y-CHECKLIST.md § 3.1 |
| "focus visible" / "focus indicator" / "focus not obscured" | A11Y-CHECKLIST.md § 3.2 |
| "touch target" / "target size" / "44px" | A11Y-CHECKLIST.md § 3.3 |
| "screen reader" / "ARIA" / "role" / "aria-label" | A11Y-CHECKLIST.md § 7 |
| "inclusive component" / "accessible toggle" / "accessible tabs" | A11Y-CHECKLIST.md § 6 |
| "accessible modal" / "dialog" / "focus management" | A11Y-CHECKLIST.md § 6 + STATE-MATRIX.md § 3.7 |
| "accessible form" / "error messages" / "input assistance" | A11Y-CHECKLIST.md § 4.3 |
| "WCAG 2.2" / "new criteria" / "dragging movements" | A11Y-CHECKLIST.md § 3.3 |
| "authentication accessibility" / "accessible auth" | A11Y-CHECKLIST.md § 4.3 |
| "security" / "XSS" / "cross-site scripting" | SECURITY.md § 1 |
| "innerHTML" / "dangerouslySetInnerHTML" / "v-html" | SECURITY.md § 1.2 |
| "sanitize" / "DOMPurify" / "HTML sanitization" | SECURITY.md § 1.4 |
| "eval" / "unsafe code" / "dynamic script execution" | SECURITY.md § 1.3 |
| "CSP" / "content security policy" / "nonce" | SECURITY.md § 2 |
| "API key" / "secret" / "credential" / "environment variable" | SECURITY.md § 3.1 |
| "auth token" / "localStorage" / "session storage" / "cookies" | SECURITY.md § 3.2 |
| "CSRF" / "cross-site request forgery" | SECURITY.md § 3.2 |
| "URL validation" / "javascript: protocol" / "safe link" | SECURITY.md § 4.2 |
| "npm audit" / "dependency security" / "supply chain" | SECURITY.md § 5.1 |
| "SRI" / "subresource integrity" / "CDN security" | SECURITY.md § 5.2 |
| "OWASP Top 10" / "security audit" / "security review" | SECURITY.md § 6.1 + § 8.1 |
| "React security" / "React XSS" | SECURITY.md § 7.1 |
| "Vue security" / "Vue XSS" | SECURITY.md § 7.2 |
| "mobile first" / "responsive strategy" / "start with mobile" | PERFORMANCE-PATTERNS.md 1.1 |
| "lazy loading" / "dynamic import" / "code splitting" | PERFORMANCE-PATTERNS.md 2.1-2.4 |
| "PRPL" / "push render pre-cache" | PERFORMANCE-PATTERNS.md 2.5 |
| "virtualization" / "windowing" / "long list" | PERFORMANCE-PATTERNS.md 2.6 |
| "tree shaking" / "dead code" / "bundle optimization" | PERFORMANCE-PATTERNS.md 2.7 |
| "SSR" / "server-side rendering" / "hydration" | PERFORMANCE-PATTERNS.md 3.2 + 3.6 |
| "SSG" / "static site" / "pre-render" | PERFORMANCE-PATTERNS.md 3.3 |
| "ISR" / "incremental static" / "revalidation" | PERFORMANCE-PATTERNS.md 3.4 |
| "islands" / "partial hydration" / "Astro" | PERFORMANCE-PATTERNS.md 3.7 |
| "React Server Components" / "RSC" | PERFORMANCE-PATTERNS.md 3.8 |
| "which rendering pattern" / "CSR vs SSR" / "when to use SSG" | PERFORMANCE-PATTERNS.md 4.1 |
| "blunder" / "common mistake" / "non-programmer error" | GUARDRAILS.md (all) |
| "inline styles" / "single file" / "copy paste code" | GUARDRAILS.md 1 |
| "skip accessibility" / "contrast fine" / "no focus styles" | GUARDRAILS.md 2 |
| "animate everything" / "load all images" / "bundle size" | GUARDRAILS.md 3 |
| "change the design" / "add a feature" / "scope creep" | GUARDRAILS.md 4 |
| "skip error handling" / "global variables" | GUARDRAILS.md 5 |
| "store API key" / "disable CORS" / "put user ID in URL" | GUARDRAILS.md 6 |

---

## Multi-Reference Scenarios

Some tasks require loading multiple reference files simultaneously. These are the most common combinations:

| Scenario | Reference Files to Load |
|----------|------------------------|
| Building a new component from spec | STATE-MATRIX.md + A11Y-CHECKLIST.md |
| Building a component with user input | STATE-MATRIX.md + A11Y-CHECKLIST.md + SECURITY.md |
| Building a form component | STATE-MATRIX.md + A11Y-CHECKLIST.md § 4.3 + SECURITY.md § 4.1 |
| Building an authenticated feature | SECURITY.md § 3 + GUARDRAILS.md 6 |
| Full security audit | SECURITY.md § 8.1 + GUARDRAILS.md 6 |
| Full quality audit (Mode 3) | STATE-MATRIX.md § 5 + A11Y-CHECKLIST.md § 8 + SECURITY.md § 8.1 |
| Generating tests for a component | TEST-TEMPLATES.md § 5 + TEST-TEMPLATES.md § 6 |
| Choosing a rendering strategy | PERFORMANCE-PATTERNS.md 3 + 4.1 |
| Performance optimization | PERFORMANCE-PATTERNS.md 2 + GUARDRAILS.md 3 |
| Responding to a blunder request | GUARDRAILS.md (matched category) + relevant deep reference |
| Accessible component implementation | A11Y-CHECKLIST.md § 6 (Pickering patterns) + STATE-MATRIX.md § 3 |

---

## Expert Authority Index

| Expert | Domain | Primary Source | Reference Files |
|--------|--------|---------------|-----------------|
| Brad Frost | Component Architecture | *Atomic Design* (2017), atomicdesign.bradfrost.com | STATE-MATRIX.md |
| Kent C. Dodds | Testing | kentcdodds.com blog series, Testing Library | TEST-TEMPLATES.md |
| W3C/WAI | Accessibility Standards | WCAG 2.2 W3C Recommendation | A11Y-CHECKLIST.md |
| Heydon Pickering | Inclusive Component Design | *Inclusive Components* (2019), inclusive-components.design | A11Y-CHECKLIST.md § 6 |
| OWASP Foundation | Web Security | Cheat Sheet Series (cheatsheetseries.owasp.org) | SECURITY.md, GUARDRAILS.md 6 |
| Addy Osmani | Performance/Rendering | *Learning JS Design Patterns* 2e (2023), patterns.dev | PERFORMANCE-PATTERNS.md |
| Luke Wroblewski | Mobile First / Responsive | *Mobile First* (2011), lukew.com | PERFORMANCE-PATTERNS.md 1 |
| Jakob Nielsen | Usability Heuristics | 10 Usability Heuristics (NN/g) | Referenced in SKILL.md Mode 3 |
