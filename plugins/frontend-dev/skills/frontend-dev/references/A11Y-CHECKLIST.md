# Accessibility Checklist Reference
## W3C/WAI, Heydon Pickering

> **Source Attribution:** All accessibility criteria in this reference are derived
> from the W3C Web Accessibility Initiative (WAI) Web Content Accessibility
> Guidelines (WCAG) 2.2, a W3C Recommendation (October 2023, updated December
> 2024). Inclusive component patterns are derived from primary sources by Heydon
> Pickering (inclusive-components.design). ARIA implementation patterns follow
> WAI-ARIA Authoring Practices 1.2. The testing checklist is [AGGREGATED] from
> established accessibility testing conventions.

---

## § 1. WCAG 2.2 Overview

**Source:**
- **Author:** W3C Web Accessibility Initiative (WAI)
- **Work:** Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation
- **URL:** https://www.w3.org/TR/WCAG22/

**Core Concept:**
WCAG 2.2 organizes 86 success criteria under four principles (POUR): Perceivable, Operable, Understandable, Robust. Each criterion has a conformance level (A, AA, AAA). Level AA is the standard compliance target for frontend implementation. WCAG 2.2 adds 9 new success criteria to the 2.1 standard, with particular focus on cognitive accessibility, mobile input, and authentication usability.

**Conformance Levels:**
- **Level A:** Minimum baseline. If these fail, the content is fundamentally inaccessible.
- **Level AA:** Standard target. Legal compliance threshold in most jurisdictions. This is what this checklist targets.
- **Level AAA:** Enhanced. Not required for full conformance but recommended where feasible.

### § 1.1 Quick Reference

| Requirement | Standard | Level | Test Method |
|-------------|----------|-------|-------------|
| Color contrast (body text) | 4.5:1 minimum | AA | Contrast checker tool |
| Color contrast (large text) | 3:1 minimum | AA | Contrast checker tool |
| UI component contrast | 3:1 minimum | AA | Contrast checker tool |
| Focus visible | Visible indicator | AA | Tab through page |
| Focus not obscured (minimum) | Not fully hidden | AA | Tab with sticky headers/footers |
| Touch targets | 24x24px minimum | AA | Measure elements |
| Keyboard operable | All interactive elements | A | Tab + Enter/Space |
| Screen reader | Proper announcements | A | VoiceOver/NVDA test |

---

## § 2. Perceivable

**Source:**
- **Author:** W3C/WAI
- **Work:** WCAG 2.2, Principle 1
- **URL:** https://www.w3.org/TR/WCAG22/#perceivable

### § 2.1 Text Alternatives (1.1)

**1.1.1 Non-text Content (Level A)**

| Element | Requirement | Implementation |
|---------|-------------|----------------|
| Images | Alt text describing content | `<img alt="Description">` |
| Decorative images | Empty alt | `<img alt="" role="presentation">` |
| Icons (informative) | Accessible label | `<svg aria-label="Search">` or `<span class="sr-only">` |
| Icons (decorative) | Hidden from AT | `<svg aria-hidden="true">` |
| Complex images | Long description | `aria-describedby` pointing to description |

```html
<!-- Informative image -->
<img src="chart.png" alt="Sales increased 25% in Q4 2024">

<!-- Decorative image -->
<img src="decorative-line.svg" alt="" role="presentation">

<!-- Icon button (icon hidden, label on button) -->
<button aria-label="Close dialog">
  <svg aria-hidden="true">...</svg>
</button>

<!-- Icon with visible text (icon hidden, text provides name) -->
<button>
  <svg aria-hidden="true">...</svg>
  <span>Search</span>
</button>
```

### § 2.2 Adaptable (1.3)

**1.3.1 Info and Relationships (Level A)**

| Element | Requirement | Implementation |
|---------|-------------|----------------|
| Headings | Proper hierarchy | h1 > h2 > h3 (no skipping levels) |
| Lists | Semantic markup | `<ul>`, `<ol>`, `<dl>` |
| Tables | Headers with scope | `<th scope="col/row">` |
| Forms | Labels linked to inputs | `<label for="id">` or `aria-label` |
| Regions | Landmark roles | `<main>`, `<nav>`, `<aside>`, `<header>`, `<footer>` |

```html
<!-- Heading hierarchy -->
<h1>Page Title</h1>
  <h2>Section</h2>
    <h3>Subsection</h3>
  <h2>Another Section</h2>

<!-- Form field with hint text -->
<label for="email">Email address</label>
<input type="email" id="email" aria-describedby="email-hint">
<span id="email-hint">We'll never share your email</span>

<!-- Data table with proper headers -->
<table>
  <thead>
    <tr>
      <th scope="col">Name</th>
      <th scope="col">Email</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>John Doe</td>
      <td>john@example.com</td>
    </tr>
  </tbody>
</table>
```

**1.3.2 Meaningful Sequence (Level A)**

DOM order must match visual order. CSS layout must not reorder content in a way that changes reading sequence.

```css
/* AVOID: changes reading order for keyboard and screen reader users */
.container {
  display: flex;
  flex-direction: row-reverse;
}

/* BETTER: use DOM order that matches visual presentation */
```

### § 2.3 Distinguishable (1.4)

**1.4.1 Use of Color (Level A)**

Never use color as the sole indicator of meaning, state, or required action.

```html
<!-- BAD: only color indicates error -->
<span style="color: red">Error</span>

<!-- GOOD: icon + text + color together -->
<span style="color: red">
  <svg aria-hidden="true"><!-- error icon --></svg>
  Error: This field is required
</span>
```

**1.4.3 Contrast Minimum (Level AA)**

| Text Type | Minimum Ratio |
|-----------|---------------|
| Normal text (under 18px, or under 14px bold) | 4.5:1 |
| Large text (18px+ or 14px+ bold) | 3:1 |
| UI components and graphical objects | 3:1 |

**1.4.4 Resize Text (Level AA)**

Text must be resizable up to 200% without loss of content or functionality.

```css
/* Use relative units */
font-size: 1rem;     /* correct */
font-size: 16px;     /* avoid: does not scale with user preferences */

/* Containers must not clip resized text */
overflow: visible;   /* or auto/scroll, never hidden on text containers */
```

**1.4.10 Reflow (Level AA)**

Content must reflow at 320px CSS width (equivalent to 1280px at 400% zoom) without requiring horizontal scrolling. Exceptions: data tables, maps, diagrams, video.

```css
/* Mobile-first responsive */
.container {
  width: 100%;
  max-width: 1200px;
  padding: 0 var(--space-4);
}
```

**1.4.11 Non-text Contrast (Level AA)**

UI components and meaningful graphics must have 3:1 contrast against adjacent colors.

```css
/* Input border must contrast with background */
.input {
  border: 1px solid #767676; /* 4.54:1 against white */
}

/* Focus ring must be visible against background */
.input:focus {
  outline: 2px solid #0066cc;
}
```

**1.4.12 Text Spacing (Level AA)**

No loss of content or functionality when user adjusts text spacing to:
- Line height: 1.5x font size
- Paragraph spacing: 2x font size
- Letter spacing: 0.12x font size
- Word spacing: 0.16x font size

Build with relative units and flexible containers to pass this without extra work.

---

## § 3. Operable

**Source:**
- **Author:** W3C/WAI
- **Work:** WCAG 2.2, Principle 2
- **URL:** https://www.w3.org/TR/WCAG22/#operable

### § 3.1 Keyboard Accessible (2.1)

**2.1.1 Keyboard (Level A)**

All functionality must be operable via keyboard.

| Action | Keys |
|--------|------|
| Navigate forward | Tab |
| Navigate backward | Shift+Tab |
| Activate button | Enter or Space |
| Activate link | Enter |
| Close modal/dropdown | Escape |
| Navigate tabs | Arrow keys (Left/Right or Up/Down) |
| Select option in listbox | Arrow keys + Enter |
| Navigate menu | Arrow keys + Enter |
| Toggle checkbox | Space |
| Scroll | Arrow keys, Page Up/Down, Home/End |

**2.1.2 No Keyboard Trap (Level A)**

Users must be able to navigate away from any component using the keyboard. The only acceptable focus trap is a modal dialog, and it must release focus on Escape.

```javascript
// Modal focus trap with Escape exit
useEffect(() => {
  const handleKeyDown = (e) => {
    if (e.key === 'Escape') {
      onClose();
      return;
    }
    if (e.key === 'Tab') {
      // Cycle focus within modal boundaries
      const focusableElements = modalRef.current.querySelectorAll(
        'button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])'
      );
      const first = focusableElements[0];
      const last = focusableElements[focusableElements.length - 1];

      if (e.shiftKey && document.activeElement === first) {
        e.preventDefault();
        last.focus();
      } else if (!e.shiftKey && document.activeElement === last) {
        e.preventDefault();
        first.focus();
      }
    }
  };
  document.addEventListener('keydown', handleKeyDown);
  return () => document.removeEventListener('keydown', handleKeyDown);
}, [onClose]);
```

### § 3.2 Navigable (2.4)

**2.4.1 Bypass Blocks (Level A)**

Provide skip links to bypass repeated content blocks (headers, navigation).

```html
<body>
  <a href="#main-content" class="skip-link">
    Skip to main content
  </a>
  <header>...</header>
  <main id="main-content">...</main>
</body>
```

```css
.skip-link {
  position: absolute;
  top: -40px;
  left: 0;
  z-index: 100;
  background: var(--color-primary);
  color: white;
  padding: var(--space-2) var(--space-4);
}
.skip-link:focus {
  top: 0;
}
```

**2.4.3 Focus Order (Level A)**

Focus order must be logical and match visual layout order.

```html
<!-- Tab order follows DOM: 1 > 2 > 3 -->
<button>First</button>
<button>Second</button>
<button>Third</button>

<!-- NEVER use positive tabindex values -->
<button tabindex="3">Third</button>  <!-- WRONG -->
```

**2.4.6 Headings and Labels (Level AA)**

Headings and labels must describe the content or purpose they introduce.

```html
<!-- BAD: meaningless heading -->
<h2>Click Here</h2>

<!-- GOOD: describes content -->
<h2>Pricing Plans</h2>
```

**2.4.7 Focus Visible (Level AA)**

Focus indicator must be visible on all interactive elements.

```css
/* Visible focus for keyboard users */
:focus-visible {
  outline: 2px solid var(--color-primary);
  outline-offset: 2px;
}

/* NEVER do this globally */
:focus {
  outline: none; /* NEVER: removes focus for keyboard users */
}
```

**2.4.11 Focus Not Obscured (Minimum) (Level AA) [NEW IN WCAG 2.2]**

**Source:**
- **Author:** W3C/WAI
- **Work:** WCAG 2.2, Success Criterion 2.4.11
- **URL:** https://www.w3.org/TR/WCAG22/#focus-not-obscured-minimum

When a component receives keyboard focus, it must not be entirely hidden by other author-created content (sticky headers, footers, cookie banners, chat widgets). Partially obscured is acceptable at Level AA; fully visible is required at Level AAA (2.4.12).

```css
/* Account for sticky header height in scroll-to targets */
:target {
  scroll-margin-top: 80px; /* height of sticky header */
}

/* Ensure focused elements scroll clear of sticky elements */
[tabindex]:focus {
  scroll-margin-top: 80px;
  scroll-margin-bottom: 60px; /* height of sticky footer/banner */
}
```

### § 3.3 Input Modalities (2.5)

**2.5.7 Dragging Movements (Level AA) [NEW IN WCAG 2.2]**

**Source:**
- **Author:** W3C/WAI
- **Work:** WCAG 2.2, Success Criterion 2.5.7
- **URL:** https://www.w3.org/TR/WCAG22/#dragging-movements

Any functionality that uses dragging must have a single-pointer alternative (click/tap). Users with motor impairments cannot perform drag operations reliably.

```html
<!-- Sortable list: drag AND click-to-move buttons -->
<li draggable="true">
  <span>Item 1</span>
  <button aria-label="Move Item 1 up">↑</button>
  <button aria-label="Move Item 1 down">↓</button>
</li>
```

**2.5.8 Target Size (Minimum) (Level AA) [NEW IN WCAG 2.2]**

**Source:**
- **Author:** W3C/WAI
- **Work:** WCAG 2.2, Success Criterion 2.5.8
- **URL:** https://www.w3.org/TR/WCAG22/#target-size-minimum

Interactive targets must be at least 24x24 CSS pixels, or have sufficient spacing so the target plus spacing reaches 24px in all directions. This replaces the WCAG 2.1 AAA recommendation of 44x44px with an enforceable AA minimum.

```css
/* Minimum per WCAG 2.2 AA */
.button {
  min-height: 24px;
  min-width: 24px;
}

/* Recommended for touch: 44x44px */
.button {
  min-height: 44px;
  min-width: 44px;
  padding: 12px 16px;
}

/* Icon-only buttons */
.icon-button {
  width: 44px;
  height: 44px;
  display: flex;
  align-items: center;
  justify-content: center;
}
```

---

## § 4. Understandable

**Source:**
- **Author:** W3C/WAI
- **Work:** WCAG 2.2, Principle 3
- **URL:** https://www.w3.org/TR/WCAG22/#understandable

### § 4.1 Readable (3.1)

**3.1.1 Language of Page (Level A)**

```html
<html lang="en">
```

**3.1.2 Language of Parts (Level AA)**

```html
<p>The French word <span lang="fr">bonjour</span> means hello.</p>
```

### § 4.2 Predictable (3.2)

**3.2.1 On Focus (Level A)**

Focus must not trigger unexpected context changes (navigation, form submission, modal opening).

```javascript
// BAD: submits on focus
<input onFocus={handleSubmit} />

// GOOD: requires explicit user action
<input />
<button onClick={handleSubmit}>Submit</button>
```

**3.2.2 On Input (Level A)**

Changing a form control's value must not cause unexpected context changes without prior warning.

```javascript
// BAD: auto-submits on selection change
<select onChange={handleSubmit}>

// GOOD: requires explicit submit action
<select onChange={setSelection}>
<button onClick={handleSubmit}>Apply</button>
```

**3.2.6 Consistent Help (Level A) [NEW IN WCAG 2.2]**

**Source:**
- **Author:** W3C/WAI
- **Work:** WCAG 2.2, Success Criterion 3.2.6
- **URL:** https://www.w3.org/TR/WCAG22/#consistent-help

If help mechanisms (contact info, chat widget, FAQ link) appear on multiple pages, they must appear in the same relative order on each page. Users with cognitive disabilities rely on consistent placement to find help.

### § 4.3 Input Assistance (3.3)

**3.3.1 Error Identification (Level A)**

Errors must be identified and described in text, not just indicated by color or icon.

```html
<input
  type="email"
  aria-invalid="true"
  aria-describedby="email-error"
>
<span id="email-error" role="alert">
  Please enter a valid email address
</span>
```

**3.3.2 Labels or Instructions (Level A)**

Every input must have an accessible label.

```html
<!-- Explicit label (preferred) -->
<label for="name">Full name</label>
<input type="text" id="name">

<!-- Implicit label -->
<label>
  Full name
  <input type="text">
</label>

<!-- aria-label for icon-only or visually hidden label -->
<input type="search" aria-label="Search products">
```

**3.3.3 Error Suggestion (Level AA)**

When an error is detected and suggestions for correction are known, provide them to the user.

```html
<span id="password-error" role="alert">
  Password must be at least 8 characters and include a number
</span>
```

**3.3.7 Redundant Entry (Level A) [NEW IN WCAG 2.2]**

**Source:**
- **Author:** W3C/WAI
- **Work:** WCAG 2.2, Success Criterion 3.3.7
- **URL:** https://www.w3.org/TR/WCAG22/#redundant-entry

Do not require users to re-enter information they have already provided in the same session. Auto-populate previously entered data, or provide a way to select it. This reduces cognitive burden and error rates.

```html
<!-- If user entered shipping address, pre-fill billing address -->
<label>
  <input type="checkbox" checked> Billing address same as shipping
</label>
```

**3.3.8 Accessible Authentication (Minimum) (Level AA) [NEW IN WCAG 2.2]**

**Source:**
- **Author:** W3C/WAI
- **Work:** WCAG 2.2, Success Criterion 3.3.8
- **URL:** https://www.w3.org/TR/WCAG22/#accessible-authentication-minimum

Authentication must not require cognitive function tests (CAPTCHAs, memorizing passwords, solving puzzles) unless an alternative is provided. Users must be able to paste passwords (for password managers) and use autofill.

```html
<!-- Allow paste and autofill on login forms -->
<input
  type="password"
  autocomplete="current-password"
  id="password"
>
<!-- NEVER: autocomplete="off" on password fields -->
<!-- NEVER: onpaste="return false" -->
```

---

## § 5. Robust

**Source:**
- **Author:** W3C/WAI
- **Work:** WCAG 2.2, Principle 4
- **URL:** https://www.w3.org/TR/WCAG22/#robust

### § 5.1 Compatible (4.1)

**4.1.2 Name, Role, Value (Level A)**

Custom interactive components must expose proper name, role, and state to assistive technology.

```html
<!-- Custom button (when <button> cannot be used) -->
<div
  role="button"
  tabindex="0"
  aria-pressed="false"
  onKeyDown={handleKeyDown}
  onClick={handleClick}
>
  Toggle Feature
</div>

<!-- Custom checkbox -->
<div
  role="checkbox"
  tabindex="0"
  aria-checked="false"
  aria-labelledby="label-id"
  onKeyDown={handleSpaceKey}
  onClick={handleToggle}
>
```

**Rule:** Always prefer native HTML elements (`<button>`, `<input>`, `<select>`) over custom ARIA implementations. Native elements include keyboard handling, role, and state management for free. Only use ARIA when the native element cannot achieve the required design.

---

## § 6. Inclusive Component Patterns

**Source:**
- **Author:** Heydon Pickering, Front-end Developer and Accessibility Specialist
- **Work:** *Inclusive Components*, 2019 (Smashing Magazine); inclusive-components.design blog
- **URL:** https://inclusive-components.design/

**Core Concept:**
Inclusive design is a spectrum from bad to better, not a binary of wrong vs. right. Every component decision involves trade-offs between different user needs. Pickering's patterns provide the accessible implementation for common UI components, showing how to build them so they work for keyboard users, screen reader users, and users with cognitive or motor impairments.

### § 6.1 Toggle Buttons

**Source URL:** https://inclusive-components.design/toggle-button/

The distinction between a checkbox and a toggle button is semantic. A checkbox is a form control for selecting options. A toggle button is an action that switches a state on or off immediately.

**Implementation rules:**
1. Use `aria-pressed="true|false"` for buttons that toggle state (not `aria-checked`; that belongs to checkboxes and switches).
2. The button label must not change between states. "Enable notifications" with `aria-pressed="true"` is correct. Swapping the label between "Enable" and "Disable" confuses screen reader users who lose context of what changed.
3. For on/off settings that take effect immediately, use `role="switch"` with `aria-checked` instead of a toggle button.

### § 6.2 Menus and Menu Buttons

**Source URL:** https://inclusive-components.design/menus-menu-buttons/

A "menu" in ARIA (`role="menu"`) is specifically for application menus (like a File menu in a text editor). Most web navigation dropdowns should NOT use `role="menu"`.

**Implementation rules:**
1. Navigation dropdowns: Use a `<button>` with `aria-expanded` controlling a list of links. Do NOT use `role="menu"` or `role="menuitem"`.
2. Action menus (right-click, toolbar overflow): Use `role="menu"` with `role="menuitem"` children and arrow key navigation.
3. The trigger button needs `aria-expanded="true|false"` and `aria-haspopup="true"` (for true menus) or `aria-haspopup="dialog"` (for popover content).

### § 6.3 Tabbed Interfaces

**Source URL:** https://inclusive-components.design/tabbed-interfaces/

**Implementation rules:**
1. Use `role="tablist"`, `role="tab"`, and `role="tabpanel"` with proper `aria-selected`, `aria-controls`, and `aria-labelledby` relationships.
2. Arrow keys navigate between tabs. Tab key moves focus from the tablist to the active tabpanel content.
3. Only the active tab has `tabindex="0"`. All other tabs get `tabindex="-1"`.
4. Tab panels that are not active should be hidden with `hidden` attribute or `display: none`, not just visually hidden. Screen reader users should not encounter inactive panel content.

### § 6.4 Tooltips and Toggletips

**Source URL:** https://inclusive-components.design/tooltips-toggletips/

**The distinction matters:**
- **Tooltip:** Appears on hover/focus, provides supplementary description. Uses `aria-describedby`.
- **Toggletip:** Appears on click, provides additional content or actions. Uses `aria-expanded` and is a disclosure pattern.

**Implementation rules:**
1. Tooltips must appear on both hover AND focus (keyboard users need them too).
2. Tooltip content must be accessible via `aria-describedby` linking to the tooltip element.
3. Toggletips are buttons with `aria-expanded` that reveal content. They are NOT tooltips and should not use tooltip ARIA.
4. Never put interactive content (links, buttons) inside a tooltip. If you need interactive content, use a toggletip or popover.

### § 6.5 Notification Patterns

**Source URL:** https://inclusive-components.design/notifications/

**Implementation rules:**
1. Status messages (success, info) use `role="status"` (implicitly `aria-live="polite"`).
2. Error messages and urgent alerts use `role="alert"` (implicitly `aria-live="assertive"`).
3. Do not overuse `aria-live="assertive"`. It interrupts whatever the screen reader is currently announcing. Reserve for errors and time-sensitive information.
4. Toast notifications must remain visible long enough to be read. Auto-dismissing toasts must persist for at least 5 seconds, and users must be able to pause or dismiss them.

### § 6.6 Accordions (Disclosure Widgets)

**Source URL:** https://inclusive-components.design/collapsible-sections/

**Implementation rules:**
1. Each accordion header is a `<button>` (or contains a `<button>`) with `aria-expanded="true|false"`.
2. The button controls the panel via `aria-controls` pointing to the panel ID.
3. Use the `<details>` and `<summary>` native HTML elements when possible. They provide expand/collapse behavior with no JavaScript.
4. Multiple open panels should be the default. "Only one open at a time" accordion behavior removes user control and violates the principle that users should be able to compare content across sections.

### § 6.7 Data Tables

**Source URL:** https://inclusive-components.design/data-tables/

**Implementation rules:**
1. Use `<table>`, `<thead>`, `<tbody>`, `<th scope="col">`, `<th scope="row">`. Never fake tables with `<div>` grids unless you need responsive reflow (and then add full ARIA table roles).
2. Sortable columns: the sort button is inside the `<th>`. Use `aria-sort="ascending|descending|none"` on the `<th>`.
3. Provide a `<caption>` or `aria-label` on the `<table>` so screen readers announce the table's purpose.
4. For responsive tables on small screens, consider a stacked card layout pattern rather than horizontal scrolling, which is harder to navigate.

---

## § 7. ARIA Quick Reference

### § 7.1 Roles for Custom Components

| Component | Role | Notes |
|-----------|------|-------|
| Custom button | `role="button"` | Prefer native `<button>` |
| Toggle button | `role="button"` + `aria-pressed` | State toggles on click |
| Switch | `role="switch"` + `aria-checked` | On/off, takes effect immediately |
| Link styled as button | Keep as `<a>` with `role="link"` | Do not change semantic role |
| Tab | `role="tab"` | Inside `role="tablist"` |
| Tab panel | `role="tabpanel"` | Linked via `aria-labelledby` |
| Modal | `role="dialog"` + `aria-modal="true"` | Focus trapped |
| Alert modal | `role="alertdialog"` | Requires immediate response |
| Navigation menu | No menu role needed | Use `<nav>` with links |
| Action menu | `role="menu"` | With `role="menuitem"` children |
| Listbox | `role="listbox"` | With `role="option"` children |
| Combobox | `role="combobox"` | With `aria-expanded`, `aria-autocomplete` |

### § 7.2 Common ARIA Attributes

| Attribute | Purpose | Values |
|-----------|---------|--------|
| `aria-label` | Accessible name (when no visible text) | String |
| `aria-labelledby` | Points to element(s) providing the name | Space-separated ID(s) |
| `aria-describedby` | Points to element(s) providing description | Space-separated ID(s) |
| `aria-expanded` | Expanded/collapsed state | true / false |
| `aria-selected` | Selection state (tabs, options) | true / false |
| `aria-checked` | Checked state (checkboxes, switches) | true / false / mixed |
| `aria-pressed` | Toggle button state | true / false |
| `aria-disabled` | Disabled but focusable | true / false |
| `aria-invalid` | Validation failure | true / false |
| `aria-required` | Required field | true / false |
| `aria-hidden` | Hidden from assistive technology | true / false |
| `aria-live` | Live region update behavior | polite / assertive / off |
| `aria-busy` | Region is loading | true / false |
| `aria-controls` | This element controls that element | ID |
| `aria-owns` | DOM ownership (when parent-child relationship breaks) | Space-separated ID(s) |
| `aria-haspopup` | Indicates popup type | true / menu / dialog / listbox / grid |
| `aria-current` | Current item in a set | page / step / location / date / time / true |
| `aria-errormessage` | Points to error message element | ID |
| `aria-sort` | Sort direction on table column | ascending / descending / none |

---

## § 8. Testing Checklist

### § 8.1 Automated Testing

- [ ] Run axe-core / jest-axe on all component states (see TEST-TEMPLATES.md § 6)
- [ ] Run Lighthouse accessibility audit (target 100 score)
- [ ] Validate HTML (no duplicate IDs, proper nesting, closed tags)
- [ ] Run eslint-plugin-jsx-a11y (catches missing alt text, missing labels, incorrect roles)

### § 8.2 Manual Keyboard Testing

- [ ] Navigate entire page with Tab key only
- [ ] Verify all interactive elements receive focus
- [ ] Verify all focus indicators are visible (no `outline: none` without replacement)
- [ ] Verify focus order matches visual layout
- [ ] Verify Escape closes modals, dropdowns, popovers
- [ ] Verify arrow keys work in tabs, menus, listboxes
- [ ] Verify no keyboard traps (can always Tab or Escape away)

### § 8.3 Screen Reader Testing Script

Test with at least one screen reader (VoiceOver on macOS, NVDA on Windows).

1. **Page load:** Page title announced correctly
2. **Landmarks:** Can navigate by landmark (main, nav, header, footer)
3. **Headings:** Can navigate by heading, hierarchy is logical (no skipped levels)
4. **Links:** Purpose is clear from link text alone (no "click here" or "read more" without context)
5. **Forms:** Labels announced when field receives focus, required state announced, errors announced
6. **Images:** Alt text announced for informative images, decorative images skipped
7. **Buttons:** Name and state announced (pressed, expanded, disabled)
8. **Dynamic content:** Toast notifications, error messages, and status changes announced via live regions
9. **Modals:** Focus moves into modal on open, content is announced, focus returns on close

### § 8.4 Visual and Responsive Testing

- [ ] Test at 200% browser zoom (no content loss or overlap)
- [ ] Test at 320px viewport width (content reflows, no horizontal scroll)
- [ ] Test with high contrast mode (Windows) or increased contrast (macOS)
- [ ] Test with `prefers-reduced-motion: reduce` (animations stop or reduce)
- [ ] Test with text spacing override (bookmarklet available at https://www.html5accessibility.com/tests/tsbookmarklet.html)
- [ ] Verify focus not obscured by sticky headers/footers (§ 3.2, criterion 2.4.11)
