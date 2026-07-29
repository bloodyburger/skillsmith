# Component State Matrix Reference
## Brad Frost, W3C/WAI

> **Source Attribution:** All frameworks in this reference are derived from
> primary sources by the named authors. Component hierarchy follows Brad Frost's
> Atomic Design methodology (atomicdesign.bradfrost.com). State management
> patterns follow W3C WAI-ARIA Authoring Practices. CSS implementation patterns
> are [AGGREGATED] from established frontend conventions with no single authority.

---

## § 1. Atomic Design Component Hierarchy

**Source:**
- **Author:** Brad Frost, Web Designer and Design Systems Consultant
- **Work:** *Atomic Design*, 2017 (Chapter 2: Atomic Design Methodology)
- **URL:** https://atomicdesign.bradfrost.com/chapter-2/

**Core Concept:**
User interfaces are built from five distinct levels of component granularity, each with increasing complexity and context. The hierarchy determines which states a component must implement, how state cascades between levels, and where responsibility for state management belongs.

**The Five Levels:**

### § 1.1 Atoms
The smallest functional units. HTML elements that cannot be broken down further without losing meaning: buttons, inputs, labels, icons, headings.

**State responsibility:** Atoms own their own interactive states (hover, focus, active, disabled, error, loading). Every interactive atom must implement all 7 mandatory states defined in § 2.

**Application rules:**
1. An atom's state must be self-contained. A button does not depend on its parent to render its disabled state.
2. Atoms define the visual language of states. If a button uses `opacity: 0.6` for disabled, that convention propagates upward through molecules and organisms.
3. Non-interactive atoms (labels, icons, headings) do not require interactive states but must respond to inherited state changes (e.g., a label changing color when its parent input enters error state).

### § 1.2 Molecules
Simple groups of atoms functioning as a unit. A search form (input + button + label) is a molecule. A form field (label + input + error message) is a molecule.

**State responsibility:** Molecules coordinate state across their child atoms. The molecule does not duplicate atom-level states but orchestrates them.

**Application rules:**
1. When a molecule enters an error state, it activates error states on the relevant child atoms and displays the error message atom.
2. Molecules handle state dependencies: disabling a form field molecule disables the input atom AND grays out the label atom.
3. Loading state at the molecule level means showing skeleton placeholders for all child atoms simultaneously.

### § 1.3 Organisms
Complex, distinct sections of an interface built from molecules and atoms. A header (logo + nav + search form + user menu) is an organism. A product card grid is an organism.

**State responsibility:** Organisms manage section-level state and data flow. They contain the logic that determines which molecules are visible, which are loading, and how user actions in one molecule affect another.

**Application rules:**
1. Organisms own data-fetching state. A product grid organism manages loading/error/empty states for the collection, while individual product card molecules manage their own interaction states.
2. Organisms handle layout state changes: responsive breakpoints, expanded/collapsed sections, filter states.
3. Error boundaries belong at the organism level. A failing product card should not crash the entire page.

### § 1.4 Templates
Page-level layout structures with placeholder content. Templates define the content structure and component placement without real data.

**State responsibility:** Templates define which organisms appear at each breakpoint and how the page layout responds to global state (authenticated vs. guest, loading vs. loaded, error vs. success).

**Application rules:**
1. Templates are where responsive layout decisions live. Mobile-first breakpoint progression (per Wroblewski, see PERFORMANCE-PATTERNS.md § 1) is implemented at this level.
2. Templates define skeleton loading states for full pages.
3. Authentication-dependent layout changes (show/hide nav items, redirect guards) are template concerns.

### § 1.5 Pages
Specific instances of templates with real content. The final rendered interface users interact with.

**State responsibility:** Pages provide real data to templates, handle route-level state (URL params, query strings), and manage page lifecycle (initial load, data hydration, error recovery).

**Application rules:**
1. Pages are where integration testing focuses (per Kent C. Dodds, see test-templates.md § 1). Test at the page level to verify organisms, molecules, and atoms work together with real data flows.
2. Page-level error states must provide recovery paths (retry, navigate away, contact support).
3. Pages handle the full loading sequence: skeleton > progressive content fill > interactive.

**When to Use:**
- Determining which component level owns a particular state
- Deciding where to place error boundaries
- Planning component API boundaries (what props to expose vs. manage internally)
- Establishing state management architecture for a new feature
- Reviewing component hierarchy during code review

---

## § 2. The 7 Mandatory States

**Source:**
- **Author:** [AGGREGATED] Established from W3C WAI-ARIA Authoring Practices and frontend implementation conventions
- **Work:** WAI-ARIA Authoring Practices 1.2, W3C
- **URL:** https://www.w3.org/WAI/ARIA/apg/

**Core Concept:**
Every interactive component must implement seven states to meet accessibility requirements and provide adequate user feedback. Skipping any of these creates gaps in the user experience for keyboard users, screen reader users, or users on slow connections.

| State | Trigger | Purpose | ARIA Relevance |
|-------|---------|---------|----------------|
| **Default** | Initial render | Base appearance | Baseline semantics |
| **Hover** | Mouse enters target | Feedback that element is interactive | Visual only (not relied on for a11y) |
| **Focus** | Tab navigation or programmatic focus | Keyboard accessibility indicator | WCAG 2.4.7 Focus Visible (Level AA) |
| **Active** | Mouse down or key press | Immediate feedback on activation | Confirms action registration |
| **Disabled** | Programmatic condition | Prevent interaction, communicate unavailability | `aria-disabled="true"` |
| **Error** | Validation failure or operation failure | Communicate problem, guide resolution | `aria-invalid="true"`, `aria-describedby` |
| **Loading** | Async operation in progress | Prevent duplicate actions, show progress | `aria-busy="true"` |

**Application Rules:**
1. All 7 states are mandatory for interactive components at the atom level. Non-interactive elements (headings, paragraphs, images) are exempt.
2. Hover must never be the only indicator of interactivity. Touch devices and keyboard users cannot hover. Always pair hover feedback with focus feedback.
3. Focus styles must be visible. WCAG 2.4.7 requires focus indicators at Level AA. Use `focus-visible` to show focus only on keyboard navigation.
4. Disabled state must be communicated to assistive technology. Use `aria-disabled="true"` (preserves focusability for screen readers) rather than the HTML `disabled` attribute alone when the component needs to remain in the tab order.
5. Error states must include a text explanation, not just a color change. WCAG 1.4.1 requires information not conveyed by color alone.
6. Loading states must prevent duplicate submissions and communicate progress to screen readers via `aria-busy="true"` on the relevant region.
7. State transitions should use 150ms to 300ms duration. Respect `prefers-reduced-motion` by reducing or removing animations.

**When to Use:**
- Building any new interactive component
- Auditing existing components for state coverage
- Writing component acceptance criteria
- Reviewing pull requests for completeness

---

## § 3. Component State Specifications

The following sections provide CSS and ARIA implementation patterns for common component types. Each specification implements all 7 mandatory states from § 2.

### § 3.1 Button States

```css
/* Default */
.btn {
  background: var(--color-primary);
  color: white;
  cursor: pointer;
  opacity: 1;
}

/* Hover */
.btn:hover:not(:disabled) {
  background: var(--color-primary-dark);
  transform: translateY(-1px);
}

/* Focus */
.btn:focus-visible {
  outline: 2px solid var(--color-primary);
  outline-offset: 2px;
}

/* Active */
.btn:active:not(:disabled) {
  transform: scale(0.98);
  background: var(--color-primary-darker);
}

/* Disabled */
.btn:disabled,
.btn[aria-disabled="true"] {
  background: var(--color-neutral-300);
  color: var(--color-neutral-500);
  cursor: not-allowed;
  opacity: 0.6;
}

/* Error (variant) */
.btn--error {
  background: var(--color-error);
}

/* Loading */
.btn--loading {
  position: relative;
  color: transparent;
  pointer-events: none;
}
.btn--loading::after {
  content: "";
  position: absolute;
  /* spinner styles */
}
```

**ARIA Requirements:**
- `aria-disabled="true"` when disabled (preserves focusability for screen readers)
- `aria-busy="true"` when loading
- `aria-pressed="true|false"` for toggle buttons
- `aria-expanded="true|false"` for buttons that control expandable regions

### § 3.2 Input States

```css
/* Default */
.input {
  border: 1px solid var(--color-neutral-300);
  background: white;
  padding: var(--space-2) var(--space-3);
}

/* Hover */
.input:hover:not(:disabled):not(:focus) {
  border-color: var(--color-neutral-400);
}

/* Focus */
.input:focus {
  border-color: var(--color-primary);
  outline: none;
  box-shadow: 0 0 0 3px var(--color-primary-alpha);
}

/* Active (typing) */
.input:active {
  /* Same as focus for inputs */
}

/* Disabled */
.input:disabled {
  background: var(--color-neutral-100);
  border-color: var(--color-neutral-200);
  color: var(--color-neutral-400);
  cursor: not-allowed;
}

/* Error */
.input[aria-invalid="true"],
.input--error {
  border-color: var(--color-error);
  background: var(--color-error-bg);
}
.input[aria-invalid="true"]:focus {
  box-shadow: 0 0 0 3px var(--color-error-alpha);
}

/* Loading */
.input--loading {
  background-image: linear-gradient(
    90deg,
    var(--color-neutral-100) 0px,
    var(--color-neutral-200) 40px,
    var(--color-neutral-100) 80px
  );
  background-size: 200% 100%;
  animation: shimmer 1.5s infinite;
}
```

**ARIA Requirements:**
- `aria-invalid="true"` when validation fails
- `aria-describedby` pointing to error message element
- `aria-required="true"` for required fields
- `aria-errormessage` (WCAG 2.2) as alternative to `aria-describedby` for error-specific messaging

### § 3.3 Checkbox and Radio States

```css
/* Default (unchecked) */
.checkbox {
  width: 20px;
  height: 20px;
  border: 2px solid var(--color-neutral-400);
  border-radius: 4px; /* 50% for radio */
  background: white;
}

/* Hover */
.checkbox:hover:not(:disabled) {
  border-color: var(--color-primary);
  background: var(--color-primary-bg);
}

/* Focus */
.checkbox:focus-visible {
  outline: 2px solid var(--color-primary);
  outline-offset: 2px;
}

/* Active (pressing) */
.checkbox:active:not(:disabled) {
  transform: scale(0.95);
}

/* Checked */
.checkbox:checked,
.checkbox[aria-checked="true"] {
  background: var(--color-primary);
  border-color: var(--color-primary);
}

/* Disabled */
.checkbox:disabled {
  border-color: var(--color-neutral-200);
  background: var(--color-neutral-100);
  cursor: not-allowed;
}

/* Disabled + Checked */
.checkbox:disabled:checked {
  background: var(--color-neutral-300);
}

/* Error */
.checkbox[aria-invalid="true"] {
  border-color: var(--color-error);
}

/* Indeterminate (checkbox only) */
.checkbox:indeterminate,
.checkbox[aria-checked="mixed"] {
  background: var(--color-primary);
  /* minus icon instead of check */
}
```

**ARIA Requirements:**
- `role="checkbox"` or `role="radio"` (when using custom elements, not needed on native `<input>`)
- `aria-checked="true|false|mixed"` (mixed is checkbox only, for parent checkboxes in tree structures)
- `aria-labelledby` or `aria-label` for accessible name
- Radio buttons must be grouped with `role="radiogroup"` on the container

### § 3.4 Link States

```css
/* Default */
.link {
  color: var(--color-primary);
  text-decoration: underline;
  text-underline-offset: 2px;
}

/* Hover */
.link:hover {
  color: var(--color-primary-dark);
  text-decoration-thickness: 2px;
}

/* Focus */
.link:focus-visible {
  outline: 2px solid var(--color-primary);
  outline-offset: 2px;
  border-radius: 2px;
}

/* Active */
.link:active {
  color: var(--color-primary-darker);
}

/* Visited */
.link:visited {
  color: var(--color-visited);
}

/* Disabled (rare for links) */
.link[aria-disabled="true"] {
  color: var(--color-neutral-400);
  pointer-events: none;
  text-decoration: none;
}
```

**ARIA Requirements:**
- Links opening in new windows must indicate this: `aria-label` including "(opens in new tab)" or visible icon with text equivalent
- `aria-current="page"` for the current page link in navigation
- `aria-disabled="true"` for disabled links (since `<a>` elements have no `disabled` attribute)

### § 3.5 Card States

```css
/* Default */
.card {
  background: white;
  border: 1px solid var(--color-neutral-200);
  border-radius: var(--radius-md);
  padding: var(--space-4);
}

/* Hover (if interactive) */
.card--interactive:hover {
  border-color: var(--color-neutral-300);
  box-shadow: var(--shadow-md);
  transform: translateY(-2px);
}

/* Focus (if interactive) */
.card--interactive:focus-visible {
  outline: 2px solid var(--color-primary);
  outline-offset: 2px;
}

/* Active (if clickable) */
.card--interactive:active {
  transform: translateY(0);
  box-shadow: var(--shadow-sm);
}

/* Selected */
.card[aria-selected="true"],
.card--selected {
  border-color: var(--color-primary);
  background: var(--color-primary-bg);
}

/* Disabled */
.card[aria-disabled="true"],
.card--disabled {
  opacity: 0.6;
  pointer-events: none;
}

/* Error */
.card--error {
  border-color: var(--color-error);
  background: var(--color-error-bg);
}

/* Loading (skeleton) */
.card--loading {
  background: linear-gradient(
    90deg,
    var(--color-neutral-100) 0px,
    var(--color-neutral-200) 40px,
    var(--color-neutral-100) 80px
  );
  background-size: 200% 100%;
  animation: shimmer 1.5s infinite;
}
```

**ARIA Requirements:**
- Interactive cards that act as links should use `<a>` wrapping or `role="link"` with `tabindex="0"`
- Selectable cards in a group need `role="option"` within a `role="listbox"` container, or `aria-selected` with appropriate group role
- Cards with multiple interactive children (links, buttons) should not make the entire card clickable (conflicting click targets)

### § 3.6 Toggle / Switch States

```css
/* Default (off) */
.toggle {
  width: 44px;
  height: 24px;
  background: var(--color-neutral-300);
  border-radius: 12px;
  position: relative;
}
.toggle__thumb {
  width: 20px;
  height: 20px;
  background: white;
  border-radius: 50%;
  position: absolute;
  left: 2px;
  top: 2px;
  transition: transform 0.2s;
}

/* Hover */
.toggle:hover:not(:disabled) {
  background: var(--color-neutral-400);
}

/* Focus */
.toggle:focus-visible {
  outline: 2px solid var(--color-primary);
  outline-offset: 2px;
}

/* Active (pressing) */
.toggle:active:not(:disabled) .toggle__thumb {
  width: 24px; /* stretch effect */
}

/* Checked (on) */
.toggle[aria-checked="true"] {
  background: var(--color-primary);
}
.toggle[aria-checked="true"] .toggle__thumb {
  transform: translateX(20px);
}

/* Disabled */
.toggle:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

/* Error (rare) */
.toggle[aria-invalid="true"] {
  background: var(--color-error-light);
}

/* Loading */
.toggle--loading .toggle__thumb {
  animation: pulse 1s infinite;
}
```

**ARIA Requirements:**
- `role="switch"` (distinct from checkbox; indicates an on/off state)
- `aria-checked="true|false"` (required, not optional)
- `aria-label` or visible associated label
- Must be operable with Space key (not just Enter)

### § 3.7 Modal / Dialog States

```css
/* Default (closed) */
.modal {
  display: none;
  opacity: 0;
}

/* Open */
.modal[open],
.modal--open {
  display: flex;
  opacity: 1;
}

/* Opening animation */
.modal--entering {
  animation: fadeIn 0.2s ease-out;
}

/* Closing animation */
.modal--exiting {
  animation: fadeOut 0.2s ease-in;
}

/* Loading (content loading) */
.modal--loading .modal__content {
  min-height: 200px;
  display: flex;
  align-items: center;
  justify-content: center;
}

/* Error (action failed) */
.modal--error .modal__footer {
  background: var(--color-error-bg);
}
```

**ARIA Requirements:**
- `role="dialog"` or `role="alertdialog"` (alertdialog for confirmations requiring immediate response)
- `aria-modal="true"` (tells assistive tech that content behind is inert)
- `aria-labelledby` pointing to the dialog title element
- `aria-describedby` pointing to the dialog description or main content
- Focus trap: focus must cycle within the modal while open
- Return focus: on close, focus returns to the element that triggered the modal
- Escape key must close the dialog (WCAG 2.1.1 Keyboard, Level A)

### § 3.8 Tab States

```css
/* Default (inactive) */
.tab {
  padding: var(--space-2) var(--space-4);
  border-bottom: 2px solid transparent;
  color: var(--color-neutral-600);
}

/* Hover */
.tab:hover:not([aria-selected="true"]):not(:disabled) {
  color: var(--color-neutral-900);
  background: var(--color-neutral-100);
}

/* Focus */
.tab:focus-visible {
  outline: 2px solid var(--color-primary);
  outline-offset: -2px;
}

/* Active (clicking) */
.tab:active {
  background: var(--color-neutral-200);
}

/* Selected */
.tab[aria-selected="true"] {
  color: var(--color-primary);
  border-bottom-color: var(--color-primary);
  font-weight: 600;
}

/* Disabled */
.tab:disabled,
.tab[aria-disabled="true"] {
  color: var(--color-neutral-400);
  cursor: not-allowed;
}
```

**ARIA Requirements:**
- `role="tab"` on each tab element
- `role="tablist"` on the tab container
- `role="tabpanel"` on each content panel
- `aria-selected="true|false"` on each tab
- `aria-controls` on each tab, pointing to its panel
- `aria-labelledby` on each panel, pointing to its tab
- Arrow key navigation between tabs (Left/Right for horizontal, Up/Down for vertical)
- Only the selected tab is in the tab order (`tabindex="0"`), others get `tabindex="-1"`

---

## § 4. State Conflict Resolution

When multiple states apply simultaneously, follow this precedence order:

| Priority | State | Reason |
|----------|-------|--------|
| 1 (highest) | Disabled | Overrides all interaction states. Nothing happens when disabled. |
| 2 | Loading | Prevents new interactions. Visual loading indicator takes precedence. |
| 3 | Error | Must remain visible even during hover/focus. |
| 4 | Focus | Keyboard accessibility must always be visible. |
| 5 | Hover | Lowest interactive state. Yields to everything above. |
| 6 | Active | Momentary, only during press. |
| 7 (lowest) | Default | Baseline. Active when no other state applies. |

**Application Rules:**
1. Disabled + Hover: Show disabled state. Hover effect is suppressed via `:not(:disabled)`.
2. Error + Focus: Show both. The focus ring appears around the error-styled component.
3. Loading + Click: Ignore click. The loading state prevents duplicate actions via `pointer-events: none`.
4. Error + Loading: Loading takes visual precedence. The error clears when the retry operation begins.
5. Focus + Hover: Show both. Focus ring remains, hover background/shadow also applies.

---

## § 5. State Implementation Checklist

For every interactive component, verify all of the following before considering the component complete:

**State Coverage:**
- [ ] Default state renders correctly
- [ ] Hover provides visual feedback (and is not the sole interactivity indicator)
- [ ] Focus is visible with keyboard navigation (`:focus-visible`)
- [ ] Active provides immediate feedback on press
- [ ] Disabled prevents interaction and looks inactive
- [ ] Error state communicates the problem with text, not just color
- [ ] Loading state prevents duplicate actions

**State Interactions:**
- [ ] States don't conflict (review § 4 precedence table)
- [ ] Disabled suppresses all interactive states
- [ ] Error + Focus displays both simultaneously

**Motion and Accessibility:**
- [ ] Transitions use 150ms to 300ms duration
- [ ] Reduced motion is respected via `prefers-reduced-motion`
- [ ] All ARIA attributes listed in the component's section are implemented

```css
@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
```

---

## § 6. State Cascade by Atomic Level

This table maps which states are managed at each level of the Atomic Design hierarchy (§ 1), showing where responsibility lives.

| State | Atom | Molecule | Organism | Template | Page |
|-------|------|----------|----------|----------|------|
| Hover | Owns | Inherits | N/A | N/A | N/A |
| Focus | Owns | Coordinates | N/A | N/A | N/A |
| Active | Owns | Inherits | N/A | N/A | N/A |
| Disabled | Owns | Orchestrates (disables children) | Orchestrates (disables sections) | N/A | N/A |
| Error | Owns visual | Orchestrates (shows error message) | Owns error boundary | N/A | Owns page-level error |
| Loading | Owns visual | Owns skeleton | Owns data-fetch loading | Owns page skeleton | Owns route loading |
| Empty | N/A | N/A | Owns (no items in collection) | N/A | Owns (no content for route) |

**Reading the table:**
- "Owns" means this level renders the state directly.
- "Orchestrates" means this level triggers the state on its children.
- "Inherits" means the child atom's own state implementation is used, triggered by user interaction.
- "N/A" means this state is not typically managed at this level.
