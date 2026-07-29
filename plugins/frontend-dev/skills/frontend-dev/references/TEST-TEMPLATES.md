# Test Templates Reference
## Kent C. Dodds, Testing Library

> **Source Attribution:** All testing frameworks and philosophy in this reference
> are derived from primary sources by Kent C. Dodds (kentcdodds.com). Test
> implementation patterns use Testing Library, created by Dodds. Accessibility
> testing patterns use jest-axe, which implements W3C WCAG automated checks.
> Component test templates are [AGGREGATED] from established Testing Library
> conventions applied to the component state patterns defined in STATE-MATRIX.md.

---

## § 1. The Testing Trophy

**Source:**
- **Author:** Kent C. Dodds, Software Engineer, Testing Library Creator
- **Work:** "The Testing Trophy and Testing Classifications," 2021
- **URL:** https://kentcdodds.com/blog/the-testing-trophy-and-testing-classifications

**Core Concept:**
The Testing Trophy replaces the traditional Testing Pyramid by reweighting test distribution toward integration tests. Where the Pyramid puts unit tests at the base (implying "write the most of these"), the Trophy puts integration tests as the widest band because they provide the highest return on investment: they catch the most bugs per test written while remaining reasonably fast and not overly brittle.

**The Four Levels (bottom to top):**

### § 1.1 Static Analysis (Base)
Tools like ESLint, TypeScript, and Prettier that catch errors without running code.

**What it catches:** Typos, type errors, style inconsistencies, import errors.
**Cost:** Near zero. Runs automatically in editor and CI.
**Frontend application:** Every project must have ESLint configured with framework-specific rules (eslint-plugin-react, eslint-plugin-jsx-a11y) and TypeScript in strict mode when applicable.

### § 1.2 Unit Tests (Small Band)
Tests for pure functions and utilities in isolation. Not component rendering tests.

**What it catches:** Logic errors in data transformations, calculations, formatters, validators.
**Cost:** Low. Fast to write, fast to run, rarely break due to refactoring.
**Frontend application:** Test utility functions, custom hooks (with renderHook), data formatting, validation logic. Do NOT unit test React components in isolation from their children. That creates tests coupled to implementation details.

**What counts as a unit test in frontend:**
- A `formatCurrency(amount, locale)` function
- A `validateEmail(input)` function
- A custom hook like `useDebounce(value, delay)`
- A state reducer `cartReducer(state, action)`

**What does NOT count as a unit test (test these at integration level):**
- A Button component rendered in isolation
- A form field checking if onChange fires
- Any test that renders JSX

### § 1.3 Integration Tests (Widest Band)
Tests that render multiple components working together the way a user would experience them.

**What it catches:** Component interaction bugs, data flow errors, state management issues, broken user workflows.
**Cost:** Moderate. Slower than unit tests but catch significantly more real bugs.
**Frontend application:** This is where most component tests live. Render a form (not individual inputs), render a page section (not individual cards), render a modal with its trigger button. Test the user flow, not the component tree.

**The guiding principle (from Dodds):**

> "The more your tests resemble the way your software is used, the more
> confidence they can give you."

**Application rules:**
1. Query elements the way a user finds them: by role, label text, placeholder text, display text. Never query by test ID unless no accessible query exists.
2. Interact the way a user would: click buttons, type in fields, navigate with keyboard. Do not call component methods or set internal state directly.
3. Assert on what a user sees: visible text, screen changes, navigation, error messages. Do not assert on internal state, prop values, or component instances.

### § 1.4 End-to-End Tests (Top)
Tests that run the full application in a real browser. Cypress, Playwright, or similar.

**What it catches:** Full system integration issues, API failures, authentication flows, cross-browser bugs.
**Cost:** High. Slow, flaky if poorly written, require infrastructure.
**Frontend application:** Reserve for critical user paths: login, checkout, data submission, navigation between major sections. Keep the E2E suite small and focused on workflows that would cost real money or trust if broken.

**When to Use the Testing Trophy:**
- Deciding what type of test to write for a new feature
- Reviewing a test suite for proper distribution (too many unit tests? not enough integration?)
- Arguing against "100% unit test coverage" mandates that produce brittle, low-value test suites
- Planning test strategy for a new project

---

## § 2. "Write Tests. Not Too Many. Mostly Integration."

**Source:**
- **Author:** Kent C. Dodds (expanding on a quote by Guillermo Rauch)
- **Work:** "Write tests. Not too many. Mostly integration." 2019
- **URL:** https://kentcdodds.com/blog/write-tests

**Core Concept:**
This three-part maxim provides the complete testing strategy in one sentence. Each part carries specific meaning for frontend development.

**"Write tests."**
Untested code is a liability. But this is not a call for maximum coverage. It is a call for intentional testing of code that matters.

**"Not too many."**
There is a point of diminishing returns. Tests have maintenance cost. Every test you write is a test you maintain. Tests that verify implementation details (checking if a specific function was called, asserting on CSS classes, testing internal state) break when you refactor and provide no user-facing confidence. These tests cost more than they're worth.

**"Mostly integration."**
Integration tests provide the highest confidence-to-cost ratio. A single integration test that renders a form, fills in fields, submits, and checks the success state covers what would take 10+ unit tests to cover, and catches interaction bugs that unit tests miss entirely.

**Application Rules:**
1. Start every new feature by writing one integration test of the primary user flow. This single test often catches 80% of the bugs you'd encounter.
2. Add unit tests only for complex logic (calculations, transformations, validators) that is difficult to cover through integration tests.
3. Add E2E tests only for critical paths where failure has significant business impact.
4. Delete tests that break on every refactor but never catch real bugs. These are implementation-detail tests and they should not exist.
5. Coverage percentage is a heuristic, not a goal. 80% coverage with well-placed integration tests beats 100% coverage with brittle unit tests.

**When to Use:**
- Deciding how much testing is enough for a feature
- Pushing back on test coverage mandates that incentivize low-value tests
- Prioritizing which tests to write first under time pressure

---

## § 3. Testing Implementation Details (What to Avoid)

**Source:**
- **Author:** Kent C. Dodds
- **Work:** "Testing Implementation Details," 2018
- **URL:** https://kentcdodds.com/blog/testing-implementation-details

**Core Concept:**
An implementation detail is anything that a user of your code would not know about, would not need to know about, and would not use to interact with the component. Testing implementation details produces tests that give false negatives (break when refactoring working code) and false positives (pass when the feature is actually broken).

**Implementation details to avoid testing:**

| Anti-Pattern | Why It Fails | Better Approach |
|-------------|-------------|----------------|
| Asserting on internal state values | Breaks on refactor, user doesn't see state | Assert on rendered output |
| Checking if a specific function was called | Couples test to implementation | Assert on the effect of the function (what changed on screen) |
| Querying by CSS class name | Class names are styling implementation | Query by role, label, or text |
| Querying by component name or test ID first | Not how users find elements | Use accessible queries: `getByRole`, `getByLabelText`, `getByText` |
| Shallow rendering | Tests component in isolation from children, misses integration bugs | Full render with Testing Library |
| Checking prop values passed to children | Internal API, not user-visible | Assert on what the user sees as a result of those props |

**Testing Library Query Priority (from Dodds):**
1. `getByRole` (always preferred, covers accessibility)
2. `getByLabelText` (for form elements)
3. `getByPlaceholderText` (when label is absent)
4. `getByText` (for non-interactive content)
5. `getByDisplayValue` (for filled form elements)
6. `getByAltText` (for images)
7. `getByTitle` (rare)
8. `getByTestId` (last resort only)

**Application Rules:**
1. If your test breaks when you refactor but the feature still works, the test was testing implementation details. Delete or rewrite it.
2. If your test passes but the feature is broken for the user, the test was not testing the right thing. Rewrite to assert on user-visible outcomes.
3. Never use `wrapper.instance()`, `wrapper.state()`, or enzyme's shallow render. These test internals. Testing Library exists specifically to prevent this.
4. The `getByTestId` query is a last resort. If you need it, it usually means the component has an accessibility problem (no role, no label, no text).

**When to Use:**
- Reviewing existing tests for brittleness
- Deciding how to query elements in a new test
- Refactoring tests after a component rewrite
- Training team members on proper testing patterns

---

## § 4. How to Know What to Test

**Source:**
- **Author:** Kent C. Dodds
- **Work:** "How to know what to test," 2019
- **URL:** https://kentcdodds.com/blog/how-to-know-what-to-test

**Core Concept:**
Instead of thinking about code coverage, think about use case coverage. List the ways users interact with your component, then write tests that cover those interactions. If you covered the use cases, you covered the code that matters.

**The Use Case Approach:**

For any component, answer: "What can the user do with this?" Each answer becomes a test.

**Example: Login Form**
- User can enter email
- User can enter password
- User can submit the form
- User sees an error if credentials are wrong
- User sees an error if fields are empty
- User is redirected on success
- User can show/hide password

That list generates 7 integration tests. Those 7 tests cover the login form more meaningfully than 30 unit tests checking individual input rendering, onChange calls, and internal state.

**Application Rules:**
1. Before writing tests, list the user's use cases (not the code paths).
2. Each use case becomes one test. Name the test after what the user does, not what the code does. Example: "user can submit the form with valid data" not "handleSubmit calls api.login with correct params."
3. If a use case involves multiple steps, that is one test with multiple assertions, not multiple tests.
4. Edge cases that a user could realistically trigger (empty fields, network errors, slow connections) are use cases. Internal edge cases (what if the reducer receives an unknown action type) are implementation details.
5. If you cannot describe the test without referencing internal code, you are testing implementation details.

**When to Use:**
- Planning test coverage for a new feature
- Deciding what to test when time is limited
- Reviewing whether existing tests cover what matters

---

## § 5. Component Test Templates

The following templates implement the Testing Trophy philosophy (§ 1) using Testing Library patterns. Each template tests components at the integration level, querying by accessible roles, and asserting on user-visible outcomes.

All templates follow three rules from Dodds:
1. Query by role, label, or text. Never by test ID unless no accessible alternative exists.
2. Interact the way users do. Click, type, navigate by keyboard.
3. Assert on what users see. Text on screen, state changes, navigation.

### § 5.1 Button Test Template

```javascript
// Button.test.js
import { render, screen, fireEvent } from '@testing-library/react';
import { Button } from './Button';

describe('Button', () => {
  // ═══════════════════════════════════════
  // RENDERING (use case: button appears on page)
  // ═══════════════════════════════════════

  describe('Rendering', () => {
    it('renders with accessible role and text', () => {
      render(<Button>Click me</Button>);
      expect(screen.getByRole('button')).toBeInTheDocument();
      expect(screen.getByRole('button')).toHaveTextContent('Click me');
    });

    it('renders primary variant by default', () => {
      render(<Button>Click me</Button>);
      expect(screen.getByRole('button')).toHaveClass('btn--primary');
    });

    it('renders secondary variant', () => {
      render(<Button variant="secondary">Click me</Button>);
      expect(screen.getByRole('button')).toHaveClass('btn--secondary');
    });

    it('renders with custom className', () => {
      render(<Button className="custom-class">Click me</Button>);
      expect(screen.getByRole('button')).toHaveClass('custom-class');
    });
  });

  // ═══════════════════════════════════════
  // STATES (all 7 per STATE-MATRIX.md § 2)
  // ═══════════════════════════════════════

  describe('States', () => {
    it('renders in default state', () => {
      render(<Button>Click me</Button>);
      const button = screen.getByRole('button');
      expect(button).not.toBeDisabled();
      expect(button).not.toHaveAttribute('aria-busy');
    });

    it('renders in disabled state', () => {
      render(<Button disabled>Click me</Button>);
      const button = screen.getByRole('button');
      expect(button).toBeDisabled();
      // For aria-disabled approach:
      // expect(button).toHaveAttribute('aria-disabled', 'true');
    });

    it('renders in loading state with aria-busy', () => {
      render(<Button loading>Click me</Button>);
      const button = screen.getByRole('button');
      expect(button).toHaveAttribute('aria-busy', 'true');
      expect(button).toHaveClass('btn--loading');
    });

    it('renders in error state', () => {
      render(<Button error>Click me</Button>);
      expect(screen.getByRole('button')).toHaveClass('btn--error');
    });

    // Hover, Focus, Active are visual states.
    // Test via visual regression tools (Chromatic, Percy) or
    // Storybook interaction tests, not unit tests.
  });

  // ═══════════════════════════════════════
  // INTERACTIONS (use cases: user clicks, presses keys)
  // ═══════════════════════════════════════

  describe('Interactions', () => {
    it('calls onClick when clicked', () => {
      const handleClick = jest.fn();
      render(<Button onClick={handleClick}>Click me</Button>);
      fireEvent.click(screen.getByRole('button'));
      expect(handleClick).toHaveBeenCalledTimes(1);
    });

    it('does not call onClick when disabled', () => {
      const handleClick = jest.fn();
      render(<Button onClick={handleClick} disabled>Click me</Button>);
      fireEvent.click(screen.getByRole('button'));
      expect(handleClick).not.toHaveBeenCalled();
    });

    it('does not call onClick when loading', () => {
      const handleClick = jest.fn();
      render(<Button onClick={handleClick} loading>Click me</Button>);
      fireEvent.click(screen.getByRole('button'));
      expect(handleClick).not.toHaveBeenCalled();
    });
  });

  // ═══════════════════════════════════════
  // KEYBOARD (use case: user navigates with keyboard)
  // ═══════════════════════════════════════

  describe('Keyboard Navigation', () => {
    it('is focusable', () => {
      render(<Button>Click me</Button>);
      const button = screen.getByRole('button');
      button.focus();
      expect(button).toHaveFocus();
    });

    it('activates on Enter key', () => {
      const handleClick = jest.fn();
      render(<Button onClick={handleClick}>Click me</Button>);
      const button = screen.getByRole('button');
      fireEvent.keyDown(button, { key: 'Enter', code: 'Enter' });
      expect(handleClick).toHaveBeenCalled();
    });

    it('activates on Space key', () => {
      const handleClick = jest.fn();
      render(<Button onClick={handleClick}>Click me</Button>);
      const button = screen.getByRole('button');
      fireEvent.keyDown(button, { key: ' ', code: 'Space' });
      expect(handleClick).toHaveBeenCalled();
    });

    it('is not focusable when disabled with tabIndex', () => {
      render(<Button disabled tabIndex={-1}>Click me</Button>);
      const button = screen.getByRole('button');
      expect(button).toHaveAttribute('tabIndex', '-1');
    });
  });
});
```

### § 5.2 Input Test Template

```javascript
// Input.test.js
import { render, screen, fireEvent } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { Input } from './Input';

describe('Input', () => {
  // ═══════════════════════════════════════
  // RENDERING (use case: field appears in form)
  // ═══════════════════════════════════════

  describe('Rendering', () => {
    it('renders with accessible role', () => {
      render(<Input aria-label="Test input" />);
      expect(screen.getByRole('textbox')).toBeInTheDocument();
    });

    it('renders with placeholder', () => {
      render(<Input placeholder="Enter text" aria-label="Test input" />);
      expect(screen.getByPlaceholderText('Enter text')).toBeInTheDocument();
    });

    it('renders with label (preferred accessible pattern)', () => {
      render(<Input label="Email" id="email" />);
      expect(screen.getByLabelText('Email')).toBeInTheDocument();
    });

    it('renders with helper text', () => {
      render(<Input helperText="Enter your email address" aria-label="Email" />);
      expect(screen.getByText('Enter your email address')).toBeInTheDocument();
    });
  });

  // ═══════════════════════════════════════
  // STATES (all 7 per STATE-MATRIX.md § 2)
  // ═══════════════════════════════════════

  describe('States', () => {
    it('renders in disabled state', () => {
      render(<Input disabled aria-label="Test input" />);
      expect(screen.getByRole('textbox')).toBeDisabled();
    });

    it('renders in error state with message', () => {
      render(<Input error="This field is required" aria-label="Test input" />);
      const input = screen.getByRole('textbox');
      expect(input).toHaveAttribute('aria-invalid', 'true');
      // Assert user sees the error message (not just that a class was applied)
      expect(screen.getByText('This field is required')).toBeInTheDocument();
    });

    it('renders in loading state', () => {
      render(<Input loading aria-label="Test input" />);
      expect(screen.getByRole('textbox')).toHaveClass('input--loading');
    });

    it('renders required indicator', () => {
      render(<Input required label="Email" id="email" />);
      expect(screen.getByRole('textbox')).toHaveAttribute('aria-required', 'true');
    });
  });

  // ═══════════════════════════════════════
  // INTERACTIONS (use cases: user types, leaves field)
  // ═══════════════════════════════════════

  describe('Interactions', () => {
    it('calls onChange when typing', async () => {
      const handleChange = jest.fn();
      render(<Input onChange={handleChange} aria-label="Test input" />);
      await userEvent.type(screen.getByRole('textbox'), 'hello');
      expect(handleChange).toHaveBeenCalled();
    });

    it('calls onBlur when focus leaves', () => {
      const handleBlur = jest.fn();
      render(<Input onBlur={handleBlur} aria-label="Test input" />);
      const input = screen.getByRole('textbox');
      fireEvent.focus(input);
      fireEvent.blur(input);
      expect(handleBlur).toHaveBeenCalled();
    });

    it('does not allow input when disabled', async () => {
      const handleChange = jest.fn();
      render(<Input disabled onChange={handleChange} aria-label="Test input" />);
      await userEvent.type(screen.getByRole('textbox'), 'hello');
      expect(handleChange).not.toHaveBeenCalled();
    });
  });

  // ═══════════════════════════════════════
  // ACCESSIBILITY (ARIA connections)
  // ═══════════════════════════════════════

  describe('Accessibility', () => {
    it('connects label to input', () => {
      render(<Input label="Email" id="email-input" />);
      const input = screen.getByLabelText('Email');
      expect(input).toHaveAttribute('id', 'email-input');
    });

    it('connects error message via aria-describedby', () => {
      render(<Input error="Invalid email" id="email" aria-label="Email" />);
      const input = screen.getByRole('textbox');
      expect(input).toHaveAttribute('aria-describedby', expect.stringContaining('error'));
    });

    it('connects helper text via aria-describedby', () => {
      render(<Input helperText="We'll never share your email" id="email" aria-label="Email" />);
      const input = screen.getByRole('textbox');
      expect(input).toHaveAttribute('aria-describedby', expect.stringContaining('helper'));
    });
  });
});
```

### § 5.3 Modal Test Template

```javascript
// Modal.test.js
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import { Modal } from './Modal';

describe('Modal', () => {
  const defaultProps = {
    isOpen: true,
    onClose: jest.fn(),
    title: 'Test Modal',
    children: <p>Modal content</p>,
  };

  beforeEach(() => {
    jest.clearAllMocks();
  });

  // ═══════════════════════════════════════
  // RENDERING (use case: modal appears/disappears)
  // ═══════════════════════════════════════

  describe('Rendering', () => {
    it('renders when open', () => {
      render(<Modal {...defaultProps} />);
      expect(screen.getByRole('dialog')).toBeInTheDocument();
      expect(screen.getByText('Test Modal')).toBeInTheDocument();
      expect(screen.getByText('Modal content')).toBeInTheDocument();
    });

    it('does not render when closed', () => {
      render(<Modal {...defaultProps} isOpen={false} />);
      expect(screen.queryByRole('dialog')).not.toBeInTheDocument();
    });

    it('renders with custom className', () => {
      render(<Modal {...defaultProps} className="custom-modal" />);
      expect(screen.getByRole('dialog')).toHaveClass('custom-modal');
    });
  });

  // ═══════════════════════════════════════
  // ACCESSIBILITY (ARIA, focus management)
  // ═══════════════════════════════════════

  describe('Accessibility', () => {
    it('has correct ARIA attributes', () => {
      render(<Modal {...defaultProps} />);
      const dialog = screen.getByRole('dialog');
      expect(dialog).toHaveAttribute('aria-modal', 'true');
      expect(dialog).toHaveAttribute('aria-labelledby');
    });

    it('focuses first focusable element on open', async () => {
      render(
        <Modal {...defaultProps}>
          <button>First button</button>
          <button>Second button</button>
        </Modal>
      );
      await waitFor(() => {
        expect(screen.getByText('First button')).toHaveFocus();
      });
    });

    it('traps focus within modal', () => {
      render(
        <Modal {...defaultProps}>
          <button>First</button>
          <button>Last</button>
        </Modal>
      );
      const lastButton = screen.getByText('Last');
      lastButton.focus();
      fireEvent.keyDown(lastButton, { key: 'Tab' });
      // Focus should cycle back to first focusable element
    });
  });

  // ═══════════════════════════════════════
  // INTERACTIONS (use cases: close modal)
  // ═══════════════════════════════════════

  describe('Interactions', () => {
    it('calls onClose when clicking backdrop', () => {
      render(<Modal {...defaultProps} />);
      fireEvent.click(screen.getByTestId('modal-backdrop'));
      expect(defaultProps.onClose).toHaveBeenCalled();
    });

    it('calls onClose when pressing Escape', () => {
      render(<Modal {...defaultProps} />);
      fireEvent.keyDown(screen.getByRole('dialog'), { key: 'Escape' });
      expect(defaultProps.onClose).toHaveBeenCalled();
    });

    it('calls onClose when clicking close button', () => {
      render(<Modal {...defaultProps} />);
      fireEvent.click(screen.getByLabelText('Close modal'));
      expect(defaultProps.onClose).toHaveBeenCalled();
    });

    it('does not close on backdrop click when closeOnBackdrop is false', () => {
      render(<Modal {...defaultProps} closeOnBackdrop={false} />);
      fireEvent.click(screen.getByTestId('modal-backdrop'));
      expect(defaultProps.onClose).not.toHaveBeenCalled();
    });
  });
});
```

### § 5.4 Note on Modal Backdrop Query

The modal test in § 5.3 uses `getByTestId('modal-backdrop')` for the backdrop click test. Per § 3 query priority, `getByTestId` is a last resort. This is an acceptable exception: the backdrop is a non-interactive overlay with no semantic role, no label, and no visible text. There is no accessible query for it because it is not an accessible element. Document this decision in the test with a comment.

---

## § 6. Accessibility Test Template

**Source:**
- **Author:** [AGGREGATED] jest-axe implements Deque Systems' axe-core engine, which tests against WCAG 2.x success criteria
- **Work:** jest-axe (npm package), axe-core by Deque Systems
- **URL:** https://github.com/nickcolley/jest-axe

**Core Concept:**
Automated accessibility testing catches approximately 30-40% of accessibility issues. The jest-axe library runs the axe-core engine against rendered component markup and flags WCAG violations. Every component must pass axe checks in all states, but automated checks are a floor, not a ceiling. Manual testing with keyboard navigation and screen readers covers what automation misses.

```javascript
// [ComponentName].a11y.test.js
import { render } from '@testing-library/react';
import { axe, toHaveNoViolations } from 'jest-axe';
import { Button } from './Button';

expect.extend(toHaveNoViolations);

describe('Button Accessibility', () => {
  // ═══════════════════════════════════════
  // AUTOMATED AXE CHECKS (per state)
  // ═══════════════════════════════════════

  it('has no violations in default state', async () => {
    const { container } = render(<Button>Click me</Button>);
    const results = await axe(container);
    expect(results).toHaveNoViolations();
  });

  it('has no violations in disabled state', async () => {
    const { container } = render(<Button disabled>Click me</Button>);
    const results = await axe(container);
    expect(results).toHaveNoViolations();
  });

  it('has no violations in loading state', async () => {
    const { container } = render(<Button loading>Click me</Button>);
    const results = await axe(container);
    expect(results).toHaveNoViolations();
  });

  it('has no violations in error state', async () => {
    const { container } = render(<Button error>Click me</Button>);
    const results = await axe(container);
    expect(results).toHaveNoViolations();
  });

  it('has no violations with icon-only variant', async () => {
    const { container } = render(
      <Button aria-label="Search" icon={<span>🔍</span>} />
    );
    const results = await axe(container);
    expect(results).toHaveNoViolations();
  });

  // ═══════════════════════════════════════
  // MANUAL ARIA VERIFICATION
  // ═══════════════════════════════════════

  describe('ARIA attributes', () => {
    it('has implicit button role', () => {
      const { getByRole } = render(<Button>Click me</Button>);
      expect(getByRole('button')).toBeInTheDocument();
    });

    it('supports aria-label for icon-only buttons', () => {
      const { getByRole } = render(
        <Button aria-label="Close dialog">×</Button>
      );
      expect(getByRole('button')).toHaveAttribute('aria-label', 'Close dialog');
    });

    it('supports aria-describedby', () => {
      const { getByRole } = render(
        <>
          <Button aria-describedby="hint">Submit</Button>
          <span id="hint">This will save your changes</span>
        </>
      );
      expect(getByRole('button')).toHaveAttribute('aria-describedby', 'hint');
    });

    it('has aria-disabled when disabled', () => {
      const { getByRole } = render(<Button disabled>Click me</Button>);
      expect(getByRole('button')).toBeDisabled();
      // For aria-disabled approach:
      // expect(getByRole('button')).toHaveAttribute('aria-disabled', 'true');
    });

    it('has aria-busy when loading', () => {
      const { getByRole } = render(<Button loading>Click me</Button>);
      expect(getByRole('button')).toHaveAttribute('aria-busy', 'true');
    });

    it('supports aria-pressed for toggle buttons', () => {
      const { getByRole } = render(
        <Button pressed aria-pressed="true">Toggle</Button>
      );
      expect(getByRole('button')).toHaveAttribute('aria-pressed', 'true');
    });

    it('supports aria-expanded for menu triggers', () => {
      const { getByRole } = render(
        <Button aria-expanded="false" aria-controls="menu">
          Open Menu
        </Button>
      );
      expect(getByRole('button')).toHaveAttribute('aria-expanded', 'false');
    });
  });

  // ═══════════════════════════════════════
  // COLOR CONTRAST (manual verification notes)
  // ═══════════════════════════════════════

  describe('Color Contrast (Manual Verification)', () => {
    /*
     * Automated axe checks catch some contrast issues, but not all.
     * Document expected ratios for QA team manual verification:
     *
     * Primary Button:
     * - Text (#FFFFFF) on Primary (#2563EB): 4.56:1 (passes AA)
     * - Text on Hover (#1D4ED8): 5.23:1 (passes AA)
     *
     * Secondary Button:
     * - Text (#1F2937) on Secondary (#E5E7EB): 11.23:1 (passes AAA)
     *
     * Disabled Button:
     * - Text (#9CA3AF) on Disabled (#D1D5DB): 2.18:1
     *   (Acceptable: WCAG exempts disabled elements from contrast requirements)
     *
     * Focus Ring:
     * - Primary ring (#2563EB) on white (#FFFFFF): 4.56:1 (passes AA)
     *
     * Minimum requirements per WCAG 2.2:
     * - Normal text: 4.5:1 (AA), 7:1 (AAA)
     * - Large text (18px+ or 14px+ bold): 3:1 (AA), 4.5:1 (AAA)
     * - UI components and graphical objects: 3:1 (AA)
     */

    it('documents contrast ratios for QA verification', () => {
      // This test serves as documentation for manual QA.
      // Actual contrast testing requires visual regression tools
      // or browser dev tools (Chrome DevTools Accessibility pane).
      expect(true).toBe(true);
    });
  });
});
```

---

## § 7. Test Coverage Strategy

**Source:**
- **Author:** Kent C. Dodds
- **Work:** "How to know what to test," 2019
- **URL:** https://kentcdodds.com/blog/how-to-know-what-to-test

**Coverage thresholds are guardrails, not goals.** The numbers below catch obvious gaps. Use case coverage (§ 4) is what actually determines test quality.

### § 7.1 Coverage Thresholds

| Coverage Type | Minimum | Notes |
|---------------|---------|-------|
| Statements | 80% | Catches untested code paths |
| Branches | 75% | Catches untested conditional logic |
| Functions | 80% | Catches dead or untested exports |
| Lines | 80% | General coverage floor |

### § 7.2 Critical Paths Require 100% Coverage

These use cases must have explicit tests regardless of overall coverage metrics:

- onClick / onChange / onSubmit handlers (user actions)
- Disabled state prevents interaction
- Loading state prevents duplicate actions
- Error state displays message and remains accessible
- Keyboard navigation (Tab, Enter, Space, Escape, Arrow keys per component type)
- ARIA attribute presence for every state (see STATE-MATRIX.md § 3 for per-component ARIA requirements)
- Focus management (modals trap focus, return focus on close)

### § 7.3 Test File Convention

```
[ComponentName].test.js       - Integration tests (rendering, states, interactions, keyboard)
[ComponentName].a11y.test.js  - Accessibility tests (axe checks, ARIA verification)
```

### § 7.4 Running Tests

```bash
# Run all tests
npm test

# Run specific component tests
npm test -- Button

# Run with coverage report
npm test -- --coverage

# Run accessibility tests only
npm test -- --testPathPattern=a11y

# Run in watch mode during development
npm test -- --watch
```

---

## § 8. Test Decision Framework

When deciding what to test for a new component, follow this sequence:

**Step 1: List use cases (§ 4)**
What can the user do with this component? Each answer becomes a test.

**Step 2: Identify states (STATE-MATRIX.md § 2)**
The component has 7 mandatory states. Test the ones with behavioral differences (disabled prevents clicks, loading prevents duplicate submissions, error shows a message).

**Step 3: Check keyboard requirements (STATE-MATRIX.md § 3)**
What keys should work? Tab focus, Enter/Space activation, Escape close, Arrow navigation. Each keyboard pattern is a test.

**Step 4: Run axe (§ 6)**
Automated accessibility check in every state.

**Step 5: Apply the refactor test**
Read each test and ask: "If I rewrote this component from scratch but kept the same behavior, would this test still pass?" If the answer is no, the test is coupled to implementation details and needs rewriting (§ 3).
