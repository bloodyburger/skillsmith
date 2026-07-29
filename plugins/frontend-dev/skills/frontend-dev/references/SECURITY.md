# Frontend Security Reference
## OWASP (Open Worldwide Application Security Project)

> **Source Attribution:** All frameworks in this reference are derived from
> primary organizational sources published by OWASP (Open Worldwide Application
> Security Project), a nonprofit foundation dedicated to improving software
> security. Sources include the OWASP Cheat Sheet Series, OWASP Top 10, and
> OWASP community documentation. Framework-specific implementation patterns
> (React, Vue, Vanilla JS) are derived from OWASP guidance on modern framework
> security gaps. No secondary interpretations by other authors are included.

---

## Part 1: XSS Prevention

### § 1.1 Cross-Site Scripting (XSS) Overview

**Source:**
- **Author:** OWASP Foundation
- **Work:** Cross Site Scripting Prevention Cheat Sheet
- **URL:** https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html

**Core Concept:**
XSS attacks inject malicious scripts into trusted websites. They account for a significant share of frontend security vulnerabilities. An attacker inserts content that executes in the victim's browser, enabling session theft, credential harvesting, UI manipulation, and malware delivery.

Three types exist, and frontend developers must defend against all three:

1. **Reflected XSS** (server-side injection, reflected back in response)
2. **Stored XSS** (server-side injection, persisted in database)
3. **DOM-based XSS** (client-side injection, never touches the server)

OWASP's defense model treats an HTML page as a template with defined slots where untrusted data can safely go. This is a whitelist model: anything not explicitly allowed is denied.

**The Three Primary Defenses (OWASP-recommended order):**

1. Framework Security Protections (auto-escaping in React, Vue, Angular)
2. Output Encoding (context-aware encoding for HTML, JS, URL, CSS contexts)
3. HTML Sanitization (DOMPurify for cases requiring rich HTML rendering)

OWASP states that these three combined provide the strongest protection. Cookie attributes, CSP, and WAFs are supplementary layers, not primary defenses.

**When to Use:**
- Every component that renders any data not hardcoded by the developer
- Every form, search field, URL parameter display, or user-generated content area
- Every API response rendered in the UI

---

### § 1.2 Framework Auto-Escaping and Security Gaps

**Source:**
- **Author:** OWASP Foundation
- **Work:** Cross Site Scripting Prevention Cheat Sheet (Framework Security section)
- **URL:** https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html

**Core Concept:**
Modern frameworks (React, Vue, Angular) auto-escape output by default. This prevents the majority of XSS. But no framework is perfect. OWASP documents specific gaps where auto-escaping is bypassed.

**Application Rules:**

1. **Default rendering is safe.** Use framework interpolation for all user data.
2. **Never bypass escaping without sanitization.** The escape hatches exist for legitimate use cases but require DOMPurify or equivalent.
3. **Know your framework's gaps.** Each framework has specific danger points.

**React Security Gaps:**

```jsx
// SAFE: React auto-escapes by default
<div>{userInput}</div>

// DANGEROUS: Bypasses React's escaping entirely
<div dangerouslySetInnerHTML={{__html: userInput}} />

// SAFE: Sanitize before bypassing escape
import DOMPurify from 'dompurify';
<div dangerouslySetInnerHTML={{__html: DOMPurify.sanitize(userInput)}} />
```

Additional React gaps:
- `href` attributes accept `javascript:` protocol (validate URLs)
- Server-side rendering can serialize user data into `<script>` tags
- `ref.current.innerHTML` bypasses React's virtual DOM protection

**Vue Security Gaps:**

```vue
<!-- SAFE: Vue auto-escapes interpolation -->
<div>{{ userInput }}</div>

<!-- DANGEROUS: Renders raw HTML -->
<div v-html="userInput"></div>

<!-- SAFE: Sanitize first -->
<div v-html="DOMPurify.sanitize(userInput)"></div>
```

Additional Vue gaps:
- Template compilation from user strings (`Vue.compile()`) is dangerous
- Dynamic component names from user input can load arbitrary components
- Server-side rendering has the same serialization risks as React

**Vanilla JS Gaps:**

```javascript
// SAFE: Text content only, no HTML parsing
element.textContent = userInput;

// DANGEROUS: Parses and executes HTML/scripts
element.innerHTML = userInput;
document.write(userInput);
```

**When to Use:**
- Reference this section before writing any component that displays dynamic data
- Mandatory review when any `dangerouslySetInnerHTML`, `v-html`, or `.innerHTML` appears in code

---

### § 1.3 Dangerous DOM Manipulation Patterns

**Source:**
- **Author:** OWASP Foundation
- **Work:** DOM based XSS Prevention Cheat Sheet
- **URL:** https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html

**Core Concept:**
DOM-based XSS occurs entirely in the browser. The malicious payload never reaches the server. It exploits "sources" (where untrusted data enters JS) flowing into "sinks" (DOM methods that execute or render content). OWASP's DOM XSS cheat sheet extends the main XSS Prevention cheat sheet specifically for client-side injection.

The fundamental fix: use the right output method (sink). Use `textContent` instead of `innerHTML`. Use `JSON.parse()` instead of `eval()`.

**Dangerous Sinks (Never Use With Untrusted Data):**

```javascript
// DOM manipulation sinks
element.innerHTML = untrustedData;
element.outerHTML = untrustedData;
document.write(untrustedData);
document.writeln(untrustedData);

// Code execution sinks
eval(untrustedData);
new Function(untrustedData)();
setTimeout(untrustedData, 0);    // string argument form
setInterval(untrustedData, 0);   // string argument form

// URL sinks
window.location = untrustedData;
window.location.href = untrustedData;
window.location.assign(untrustedData);
window.location.replace(untrustedData);
document.location = untrustedData;

// Attribute sinks (when value could contain javascript: protocol)
element.setAttribute('href', untrustedData);
element.setAttribute('src', untrustedData);
element.setAttribute('action', untrustedData);
```

**Safe Alternatives:**

```javascript
// Text content: safe, no HTML parsing
element.textContent = untrustedData;

// Creating elements programmatically: safe
const el = document.createElement('div');
el.textContent = untrustedData;
parent.appendChild(el);

// JSON parsing: safe, no code execution
const data = JSON.parse(untrustedData);

// URL validation before assignment
function safeSetUrl(element, attr, url) {
  try {
    const parsed = new URL(url);
    if (['http:', 'https:'].includes(parsed.protocol)) {
      element.setAttribute(attr, url);
    }
  } catch {
    // Invalid URL, do nothing
  }
}
```

**Application Rules:**

1. Never pass user-controlled data to any dangerous sink without sanitization
2. Use `textContent` as the default for displaying user text
3. Use `JSON.parse()` for all JSON deserialization (never `eval`)
4. Validate URL protocol before any URL assignment (allow only `http:` and `https:`)
5. When programmatic DOM creation is needed, create elements and set `textContent`

**When to Use:**
- Any SPA or client-side rendered component
- Any component that reads from URL parameters, hash fragments, or `postMessage`
- Any code that manipulates the DOM outside framework control

---

### § 1.4 HTML Sanitization with DOMPurify

**Source:**
- **Author:** OWASP Foundation
- **Work:** Cross Site Scripting Prevention Cheat Sheet (HTML Sanitization section)
- **URL:** https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html

**Core Concept:**
When an application must render user-provided HTML (rich text editors, markdown preview, CMS content), output encoding alone is insufficient because it would escape the legitimate HTML. HTML sanitization strips dangerous elements and attributes while preserving safe markup. OWASP recommends DOMPurify as the go-to client-side sanitization library.

**DOMPurify Configuration Patterns:**

```javascript
import DOMPurify from 'dompurify';

// Basic: Remove all dangerous content
const clean = DOMPurify.sanitize(dirty);

// Strict: Allow only specific tags and attributes
const clean = DOMPurify.sanitize(dirty, {
  ALLOWED_TAGS: ['b', 'i', 'em', 'strong', 'a', 'p', 'br', 'ul', 'ol', 'li'],
  ALLOWED_ATTR: ['href', 'title', 'target']
});

// Text only: Strip ALL HTML
const clean = DOMPurify.sanitize(dirty, { ALLOWED_TAGS: [] });

// Block javascript: URIs
const clean = DOMPurify.sanitize(dirty, {
  ALLOWED_URI_REGEXP: /^(?:(?:https?|mailto):|[^a-z]|[a-z+.\-]+(?:[^a-z+.\-:]|$))/i
});

// Hook: Add custom sanitization rules
DOMPurify.addHook('afterSanitizeAttributes', (node) => {
  if (node.tagName === 'A') {
    node.setAttribute('rel', 'noopener noreferrer');
    node.setAttribute('target', '_blank');
  }
});
```

**Application Rules:**

1. Use the strictest `ALLOWED_TAGS` list that meets the feature requirement
2. Always restrict `ALLOWED_ATTR` alongside tags (unrestricted attributes on allowed tags can still enable attacks)
3. Lock DOMPurify to an exact version in `package.json` (not `^` or `~`)
4. Sanitize on render, not on storage (sanitizer updates catch new vectors)
5. If you don't need HTML rendering, use `textContent` instead

**When to Use:**
- Rich text editors, markdown previews, CMS content display
- Email template previews
- Any feature where users create formatted content that other users view

---

## Part 2: Content Security Policy (CSP)

### § 2.1 CSP Fundamentals

**Source:**
- **Author:** OWASP Foundation
- **Work:** Content Security Policy Cheat Sheet
- **URL:** https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html

**Core Concept:**
Content Security Policy is a browser-enforced allowlist that restricts which resources (scripts, styles, images, fonts, frames) can load on a page. It provides a second layer of defense against XSS. Even if an attacker finds an injection point, CSP can prevent the injected script from executing. CSP is delivered via the `Content-Security-Policy` HTTP response header or a `<meta>` tag.

OWASP is clear: CSP supplements proper coding practices. It does not replace input validation, output encoding, or sanitization.

**CSP Headers:**

- `Content-Security-Policy` (enforced, blocks violations)
- `Content-Security-Policy-Report-Only` (non-enforced, reports violations)
- Do NOT use `X-Content-Security-Policy` or `X-WebKit-CSP` (obsolete, buggy)

**Application Rules:**

1. Start with `Content-Security-Policy-Report-Only` to detect issues before enforcing
2. Use a Strict CSP (nonce-based or hash-based) rather than allowlist-based
3. Avoid `unsafe-inline` and `unsafe-eval` in production policies
4. Set `frame-ancestors` to prevent clickjacking (replaces `X-Frame-Options`)
5. Use `upgrade-insecure-requests` when migrating HTTP to HTTPS

**When to Use:**
- Every production web application
- CSP configuration is typically backend/DevOps responsibility, but frontend developers must write CSP-compatible code

---

### § 2.2 Strict CSP Implementation

**Source:**
- **Author:** OWASP Foundation
- **Work:** Content Security Policy Cheat Sheet (Strict CSP section)
- **URL:** https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html

**Core Concept:**
OWASP recommends a "Strict" CSP over a granular allowlist-based CSP. Strict CSP is easier to deploy, harder to bypass, and more secure. It uses nonces or hashes to authorize inline scripts instead of trusting entire domains.

**Nonce-Based Strict CSP:**

```
Content-Security-Policy:
  script-src 'nonce-{RANDOM}' 'strict-dynamic';
  object-src 'none';
  base-uri 'none';
```

The nonce must be cryptographically random, generated per request, and added to every `<script>` tag:

```html
<script nonce="r4nd0mV4lu3">
  // This script executes because nonce matches CSP header
</script>
```

`strict-dynamic` propagates trust: if a nonced script creates child scripts, those children are also trusted without needing their own nonces.

**Hash-Based Strict CSP (for static scripts):**

```
Content-Security-Policy:
  script-src 'sha256-{HASH_OF_SCRIPT}' 'strict-dynamic';
  object-src 'none';
  base-uri 'none';
```

**Frontend Developer Implications:**

1. No inline `onclick`, `onmouseover`, or other event handler attributes (move to `.addEventListener()` or framework event binding)
2. No inline `<style>` blocks unless nonced or hashed
3. No `eval()`, `new Function()`, `setTimeout(string)`, or `setInterval(string)`
4. External scripts loaded dynamically by trusted scripts inherit trust via `strict-dynamic`
5. Test CSP with `Report-Only` header first, fix violations, then enforce

**Starter Policy for Development:**

```
Content-Security-Policy-Report-Only:
  default-src 'self';
  script-src 'self' 'nonce-{RANDOM}';
  style-src 'self' 'nonce-{RANDOM}';
  img-src 'self' data: https:;
  font-src 'self';
  connect-src 'self' https://api.yourdomain.com;
  frame-ancestors 'none';
  object-src 'none';
  base-uri 'none';
  report-uri /csp-report;
```

**Application Rules:**

1. Write CSP-compatible code from the start (no inline handlers, no `eval`)
2. Use nonce-based CSP for dynamic applications
3. Use hash-based CSP for static sites with known scripts
4. Always set `object-src 'none'` and `base-uri 'none'`
5. Set `frame-ancestors` to control embedding

**When to Use:**
- Production deployment configuration
- Development environments should mirror production CSP to catch violations early

---

## Part 3: Secrets Management

### § 3.1 Frontend Secrets Are Public

**Source:**
- **Author:** OWASP Foundation
- **Work:** OWASP Top 10:2021 (A01: Broken Access Control, A07: Identification and Authentication Failures)
- **URL:** https://cheatsheetseries.owasp.org/IndexTopTen.html

**Core Concept:**
Any value embedded in frontend code is public. JavaScript bundles are downloaded to the client, viewable in browser DevTools, and indexable by automated scanners. API keys, tokens, database credentials, and internal URLs placed in frontend code will be discovered and exploited.

This is the single most common security mistake non-programmers make when requesting frontend features.

**Application Rules:**

1. **Never embed secrets in frontend code.** No API keys, no database credentials, no private tokens. Not in source files, not in environment variables bundled at build time, not in comments.

2. **Use a backend proxy.** The frontend calls your backend. Your backend holds the API key and forwards requests to the third-party service.

```
WRONG:  Browser → Third-Party API (API key in JS)
RIGHT:  Browser → Your Backend (no key) → Third-Party API (key on server)
```

3. **Audit build output.** Check `dist/` or `build/` bundles for leaked secrets before deployment. Tools like `trufflehog` or `gitleaks` can scan for common patterns.

4. **Environment variables in frontend are NOT secret.** `REACT_APP_*`, `VITE_*`, and `NEXT_PUBLIC_*` variables are compiled into the bundle. They are visible to anyone.

5. **`.env` files must be in `.gitignore`.** Even though frontend env vars are public, `.env` files may contain backend secrets on the same machine.

**When to Use:**
- Any feature that calls external APIs, payment processors, or third-party services
- Any feature involving authentication or user identity
- Any deployment pipeline review

---

### § 3.2 Authentication Token Storage

**Source:**
- **Author:** OWASP Foundation
- **Work:** Session Management Cheat Sheet, Cross-Site Request Forgery Prevention Cheat Sheet
- **URL:** https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html

**Core Concept:**
Where authentication tokens are stored determines their exposure to XSS attacks. `localStorage` and `sessionStorage` are accessible to any JavaScript running on the page. If an XSS vulnerability exists, tokens stored there can be stolen in a single line of code.

**Storage Comparison:**

| Storage | XSS Accessible | CSRF Vulnerable | Recommended |
|---------|---------------|-----------------|-------------|
| `localStorage` | Yes (any JS can read) | No | No |
| `sessionStorage` | Yes (any JS can read) | No | No |
| Cookie (default) | Yes (JS can read via `document.cookie`) | Yes | No |
| Cookie (`httpOnly`) | No (JS cannot read) | Yes | Partial |
| Cookie (`httpOnly` + `SameSite=Strict`) | No | No (same-site only) | Yes |
| Cookie (`httpOnly` + `SameSite=Lax` + CSRF token) | No | No (with token) | Yes |

**Application Rules:**

1. Use `httpOnly` cookies for auth tokens (JavaScript cannot access them)
2. Set `SameSite=Strict` or `SameSite=Lax` to prevent CSRF
3. If using `SameSite=Lax`, add CSRF tokens for state-changing POST requests
4. Set `Secure` flag so cookies only transmit over HTTPS
5. Never store tokens in `localStorage` or `sessionStorage`
6. For SPAs needing token-based auth (e.g., JWTs for API calls), use the Backend-for-Frontend (BFF) pattern: the BFF holds the token in a server-side session and proxies authenticated API calls

**CSRF Token Implementation (Frontend):**

```javascript
// Read CSRF token from meta tag (server renders it)
const csrfToken = document.querySelector('meta[name="csrf-token"]')?.content;

// Include in fetch requests
fetch('/api/action', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    'X-CSRF-Token': csrfToken
  },
  credentials: 'same-origin',
  body: JSON.stringify(data)
});
```

**When to Use:**
- Any application with user authentication
- Any application that makes authenticated API requests
- Any feature involving sessions, login, or user identity

---

## Part 4: Input Validation and URL Handling

### § 4.1 Client-Side Input Validation

**Source:**
- **Author:** OWASP Foundation
- **Work:** Input Validation Cheat Sheet
- **URL:** https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html

**Core Concept:**
Client-side validation improves UX (immediate feedback) but provides zero security. An attacker can bypass any client-side check by modifying the request directly. All input must be validated on both client and server. The frontend's job is user guidance; the backend's job is enforcement.

**Application Rules:**

1. **Validate on input, sanitize on output.** Check format/type on input. Encode/sanitize when rendering.

2. **Use built-in HTML validation attributes** for basic constraints:

```html
<input type="email" required maxlength="254" />
<input type="url" required pattern="https?://.+" />
<input type="number" min="0" max="100" step="1" />
<input type="text" required minlength="2" maxlength="100" pattern="[A-Za-z\s]+" />
```

3. **Validate programmatically for complex rules:**

```javascript
function validateInput(value, rules) {
  const errors = [];

  if (rules.required && !value.trim()) {
    errors.push('This field is required');
  }
  if (rules.maxLength && value.length > rules.maxLength) {
    errors.push(`Must be ${rules.maxLength} characters or fewer`);
  }
  if (rules.pattern && !rules.pattern.test(value)) {
    errors.push('Invalid format');
  }

  return errors;
}
```

4. **Never trust client-side validation alone.** Always enforce on the server.

5. **Validate type, length, range, and format.** Reject unexpected input early.

**When to Use:**
- Every form, every input field, every search box
- Any component accepting user data

---

### § 4.2 URL Validation

**Source:**
- **Author:** OWASP Foundation
- **Work:** DOM based XSS Prevention Cheat Sheet (URL handling sections)
- **URL:** https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html

**Core Concept:**
User-provided URLs are a common XSS vector. The `javascript:` protocol in `href` or `src` attributes executes code when clicked or loaded. Data URIs (`data:text/html,...`) can also embed executable content. Every URL from user input must be validated before use.

**URL Validation Pattern:**

```javascript
function isValidUrl(string) {
  try {
    const url = new URL(string);
    return ['http:', 'https:'].includes(url.protocol);
  } catch {
    return false;
  }
}

// Usage in React
function SafeLink({ url, children }) {
  const safeUrl = useMemo(() => {
    return isValidUrl(url) ? url : '#';
  }, [url]);

  return (
    <a href={safeUrl} rel="noopener noreferrer">
      {children}
    </a>
  );
}

// Usage in vanilla JS
function setSafeHref(element, url) {
  if (isValidUrl(url)) {
    element.setAttribute('href', url);
  } else {
    element.removeAttribute('href');
  }
}
```

**Application Rules:**

1. Validate protocol before any URL assignment (allow only `http:` and `https:`)
2. Use `rel="noopener noreferrer"` on all external links
3. Never put user input directly into `href`, `src`, `action`, or `formaction` attributes
4. For internal navigation, use relative URLs or validate against known paths
5. Never place sensitive data (user IDs, tokens, session info) in URL parameters. URL parameters appear in browser history, server logs, referrer headers, and analytics.

**When to Use:**
- Any component that renders links from user data or API responses
- Profile pages with user-submitted website URLs
- Comment systems, rich text editors, or any UGC with links
- Redirect or navigation logic using URL parameters

---

## Part 5: Dependency Security

### § 5.1 Supply Chain Security

**Source:**
- **Author:** OWASP Foundation
- **Work:** OWASP Top 10:2021 (A06: Vulnerable and Outdated Components)
- **URL:** https://cheatsheetseries.owasp.org/IndexTopTen.html

**Core Concept:**
Third-party dependencies introduce code that you did not write and may not have audited. A single compromised package in your dependency tree can inject malicious code into your application. OWASP ranks vulnerable components as a Top 10 risk.

**Application Rules:**

1. **Run `npm audit` regularly.** Treat high/critical findings as blockers.

```bash
npm audit                    # Show vulnerabilities
npm audit fix                # Auto-fix where possible
npm audit --audit-level=high # CI pipeline gate
```

2. **Use exact versions for security-critical packages:**

```json
{
  "dependencies": {
    "dompurify": "3.0.6"
  }
}
```

Using `^` or `~` allows automatic minor/patch upgrades that could introduce supply chain attacks.

3. **Automate scanning in CI/CD:**

```yaml
# GitHub Actions example
name: Security Audit
on:
  schedule:
    - cron: '0 0 * * 0'  # Weekly
  push:
    branches: [main]
jobs:
  audit:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: npm audit --audit-level=high
```

4. **Minimize dependency count.** Every package is attack surface. Before adding a dependency, ask: can this be done with native APIs or existing packages?

5. **Review `package-lock.json` changes in PRs.** Unexpected dependency additions or version changes could indicate compromise.

---

### § 5.2 Subresource Integrity (SRI)

**Source:**
- **Author:** OWASP Foundation
- **Work:** Content Security Policy Cheat Sheet (SRI section)
- **URL:** https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html

**Core Concept:**
When loading scripts or stylesheets from CDNs or third-party hosts, Subresource Integrity (SRI) ensures the file hasn't been tampered with. The browser compares a hash in the `integrity` attribute against the downloaded file. If they don't match, the resource is blocked.

**Implementation:**

```html
<script
  src="https://cdn.example.com/library.min.js"
  integrity="sha384-oqVuAfXRKap7fdgcCY5uykM6+R9GqQ8K/uxxx..."
  crossorigin="anonymous">
</script>

<link
  rel="stylesheet"
  href="https://cdn.example.com/styles.min.css"
  integrity="sha384-..."
  crossorigin="anonymous">
```

**Generating SRI Hashes:**

```bash
# Generate hash for a local file
cat library.min.js | openssl dgst -sha384 -binary | openssl base64 -A

# Or use srihash.org for remote files
```

**Application Rules:**

1. Use SRI for every external script and stylesheet
2. Use `sha384` as the minimum hash algorithm
3. Include `crossorigin="anonymous"` for CORS-enabled resources
4. Regenerate hashes whenever upgrading CDN-hosted dependencies
5. CSP's `require-sri-for` directive can enforce SRI at the policy level

**When to Use:**
- Any external CDN-hosted script or stylesheet
- Analytics, font, or widget scripts from third parties
- Any resource loaded from a domain you don't control

---

## Part 6: OWASP Top 10 Frontend Relevance Map

### § 6.1 Frontend Relevance of OWASP Top 10:2021

**Source:**
- **Author:** OWASP Foundation
- **Work:** OWASP Top 10:2021
- **URL:** https://cheatsheetseries.owasp.org/IndexTopTen.html

**Core Concept:**
The OWASP Top 10 is primarily oriented toward full-stack and backend security, but several categories have direct frontend implications. This section maps each category to frontend-specific actions.

| # | Category | Frontend Relevance | Frontend Action |
|---|----------|-------------------|-----------------|
| A01 | Broken Access Control | Medium | Don't rely on UI-hiding for authorization. Disable buttons/links but enforce on server. Never expose admin routes in client bundles without server-side gating. |
| A02 | Cryptographic Failures | Low | Don't implement crypto in the browser. Use HTTPS. Don't store sensitive data in `localStorage`. |
| A03 | Injection | **High** | XSS is injection. Follow all Part 1 rules. Sanitize, encode, validate. |
| A04 | Insecure Design | Medium | Implement rate limiting UI (disable buttons after submit). Show security indicators (HTTPS padlock, password strength). |
| A05 | Security Misconfiguration | Medium | CSP headers (Part 2). CORS configuration. Proper error messages (don't expose stack traces). |
| A06 | Vulnerable Components | **High** | Dependency auditing (Part 5). SRI for external resources. Lock versions. |
| A07 | Auth Failures | **High** | Token storage (§ 3.2). CSRF protection. Session handling. Never log credentials client-side. |
| A08 | Software/Data Integrity | **High** | SRI (§ 5.2). CSP. Verify build pipeline integrity. Review `package-lock.json` changes. |
| A09 | Logging/Monitoring Failures | Low | Don't log sensitive data in `console.log`. Remove debug logging before production. CSP `report-uri` for violation monitoring. |
| A10 | SSRF | Low | Primarily server-side. Frontend role: validate URLs before passing to backend for server-side fetching. |

**When to Use:**
- Security audits and code reviews
- Sprint planning when security stories need prioritization
- Onboarding developers to frontend security responsibilities

---

## Part 7: Framework-Specific Security Patterns

### § 7.1 React Security Patterns

**Source:**
- **Author:** OWASP Foundation
- **Work:** Cross Site Scripting Prevention Cheat Sheet (Framework Security section)
- **URL:** https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html

**Safe Patterns:**

```jsx
// Default rendering (auto-escaped)
<div>{userContent}</div>

// Safe URL handling
function SafeLink({ url, children }) {
  const safeUrl = useMemo(() => {
    try {
      const parsed = new URL(url);
      return ['http:', 'https:'].includes(parsed.protocol) ? url : '#';
    } catch {
      return '#';
    }
  }, [url]);

  return <a href={safeUrl} rel="noopener noreferrer">{children}</a>;
}

// Safe HTML rendering (when rich content is required)
import DOMPurify from 'dompurify';

function SafeHtml({ content }) {
  const clean = useMemo(() => ({
    __html: DOMPurify.sanitize(content, {
      ALLOWED_TAGS: ['b', 'i', 'em', 'strong', 'a', 'p', 'br', 'ul', 'ol', 'li'],
      ALLOWED_ATTR: ['href', 'title']
    })
  }), [content]);

  return <div dangerouslySetInnerHTML={clean} />;
}

// Event handlers (React auto-protects)
<button onClick={handleClick}>Click</button>
```

**Dangerous Patterns to Flag:**

- `dangerouslySetInnerHTML` without DOMPurify
- `ref.current.innerHTML = ...`
- `javascript:` in `href` props
- String concatenation in `href` with user data
- Serializing user data into `<script>` tags in SSR

---

### § 7.2 Vue Security Patterns

**Source:**
- **Author:** OWASP Foundation
- **Work:** Cross Site Scripting Prevention Cheat Sheet (Framework Security section)
- **URL:** https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html

**Safe Patterns:**

```vue
<template>
  <!-- Default interpolation (auto-escaped) -->
  <div>{{ userContent }}</div>

  <!-- Safe HTML rendering -->
  <div v-html="sanitizedContent"></div>

  <!-- Safe URL binding -->
  <a :href="safeUrl" rel="noopener noreferrer">{{ linkText }}</a>
</template>

<script setup>
import DOMPurify from 'dompurify';
import { computed } from 'vue';

const props = defineProps(['userContent', 'userUrl', 'linkText']);

const sanitizedContent = computed(() =>
  DOMPurify.sanitize(props.userContent, {
    ALLOWED_TAGS: ['b', 'i', 'em', 'strong', 'a', 'p', 'br'],
    ALLOWED_ATTR: ['href', 'title']
  })
);

const safeUrl = computed(() => {
  try {
    const url = new URL(props.userUrl);
    return ['http:', 'https:'].includes(url.protocol) ? props.userUrl : '#';
  } catch {
    return '#';
  }
});
</script>
```

**Dangerous Patterns to Flag:**

- `v-html` without DOMPurify
- `Vue.compile()` with user-provided template strings
- Dynamic component names from user input
- `v-bind:href` with unvalidated user URLs

---

### § 7.3 Vanilla JS Security Patterns

**Source:**
- **Author:** OWASP Foundation
- **Work:** DOM based XSS Prevention Cheat Sheet
- **URL:** https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html

**Safe Patterns:**

```javascript
// Text content (no HTML parsing)
element.textContent = userInput;

// Programmatic element creation
const link = document.createElement('a');
link.textContent = linkText;
link.rel = 'noopener noreferrer';
if (isValidUrl(userUrl)) {
  link.href = userUrl;
}
parent.appendChild(link);

// Safe attribute setting
element.setAttribute('data-id', encodeURIComponent(userValue));

// Safe JSON parsing
try {
  const data = JSON.parse(responseText);
} catch (e) {
  console.error('Invalid JSON');
}
```

**Dangerous Patterns to Flag:**

- `element.innerHTML = userInput`
- `document.write()` with any dynamic data
- `eval()`, `new Function()`, `setTimeout(string)`, `setInterval(string)`
- Direct assignment to `window.location` from user input
- `element.setAttribute('onclick', userInput)`

---

## Part 8: Security Audit Checklist

### § 8.1 Component-Level Security Review

Run this checklist during Quality Auditor mode (Mode 3) for every component.

**XSS Prevention:**

| Check | Pass/Fail |
|-------|-----------|
| No `innerHTML` with unsanitized user data | |
| No `dangerouslySetInnerHTML` / `v-html` without DOMPurify | |
| No `eval()`, `new Function()`, `setTimeout(string)` | |
| No `document.write()` with dynamic data | |
| User-provided URLs validated (protocol check) | |
| External links have `rel="noopener noreferrer"` | |
| Framework auto-escaping not bypassed without sanitization | |

**Secrets and Auth:**

| Check | Pass/Fail |
|-------|-----------|
| No API keys, tokens, or credentials in frontend code | |
| No secrets in environment variables that get bundled | |
| Auth tokens not stored in `localStorage` or `sessionStorage` | |
| Cookies use `httpOnly`, `Secure`, and `SameSite` flags | |
| CSRF tokens present on state-changing requests (if using cookies) | |
| No sensitive data in URL parameters | |

**Dependencies:**

| Check | Pass/Fail |
|-------|-----------|
| `npm audit` returns no high/critical vulnerabilities | |
| Security-critical packages pinned to exact versions | |
| External CDN scripts use SRI hashes | |
| No unnecessary dependencies | |

**CSP Compatibility:**

| Check | Pass/Fail |
|-------|-----------|
| No inline event handlers (`onclick`, `onmouseover` in HTML) | |
| No inline `<script>` blocks without nonces | |
| No `eval()` or equivalent | |
| CSP header configured (or `Report-Only` in development) | |

**Data Handling:**

| Check | Pass/Fail |
|-------|-----------|
| All forms have client-side validation (UX, not security) | |
| Server-side validation confirmed for all inputs | |
| No `console.log` of sensitive data | |
| Error messages don't expose internal details | |

---

## Part 9: Quick Decision Reference

### § 9.1 "I Need To..." Decision Table

| I need to... | Safe approach |
|--------------|--------------|
| Display user text | `textContent` or framework default interpolation |
| Display user HTML | DOMPurify.sanitize() then `dangerouslySetInnerHTML` / `v-html` |
| Link to user URL | Validate protocol (`http:` / `https:` only), add `rel="noopener noreferrer"` |
| Call third-party API | Backend proxy (never embed API key in frontend) |
| Store auth token | `httpOnly` + `Secure` + `SameSite` cookie |
| Parse JSON | `JSON.parse()` (never `eval()`) |
| Load external script | SRI hash + `crossorigin="anonymous"` |
| Handle form input | Validate client-side (UX) + validate server-side (security) |
| Create elements dynamically | `document.createElement()` + `textContent` |
| Set CSP | Nonce-based strict policy, start with `Report-Only` |
| Prevent clickjacking | `frame-ancestors 'none'` in CSP |
| Prevent CSRF | `SameSite` cookies + CSRF token header |

---

## Sources

All content in this reference file is derived from the following OWASP publications:

1. **OWASP XSS Prevention Cheat Sheet** - https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html
2. **OWASP DOM-based XSS Prevention Cheat Sheet** - https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html
3. **OWASP Content Security Policy Cheat Sheet** - https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html
4. **OWASP Cross-Site Request Forgery Prevention Cheat Sheet** - https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html
5. **OWASP Input Validation Cheat Sheet** - https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html
6. **OWASP HTTP Headers Cheat Sheet** - https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html
7. **OWASP Top 10:2021** - https://cheatsheetseries.owasp.org/IndexTopTen.html
8. **OWASP XSS Attacks Reference** - https://owasp.org/www-community/attacks/xss/
