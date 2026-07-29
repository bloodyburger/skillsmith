# Performance & Rendering Patterns Reference
## Addy Osmani, Luke Wroblewski

> **Source Attribution:** All frameworks in this reference are derived from
> primary sources by the named authors. Addy Osmani's patterns come from
> *Learning JavaScript Design Patterns* (2nd ed., O'Reilly, 2023), the free
> online edition at patterns.addy.ie, and the companion resource Patterns.dev
> (co-authored with Lydia Hallie). Luke Wroblewski's Mobile First framework
> comes from his original 2009 blog post and the *Mobile First* book
> (A Book Apart, 2011). No secondary interpretations by other authors are
> included unless explicitly labeled.

---

## Part 1: Mobile First Strategy

### 1.1 Mobile First Principle

**Source:**
- **Author:** Luke Wroblewski, Product Director at Google (formerly VP Product Design at Yahoo, co-founder of Polar acquired by Google)
- **Work:** "Mobile First" (blog post, November 3, 2009); *Mobile First* (A Book Apart, 2011)
- **URL:** https://www.lukew.com/ff/entry.asp?933

**Core Concept:**

Mobile First is the practice of designing and building for mobile devices before building for desktops or larger screens. Instead of treating mobile as a degraded afterthought that strips features from a "full" desktop site, Mobile First starts with the most constrained environment and progressively enhances upward.

Wroblewski's argument rests on three pillars:

**Growth.** Mobile usage has surpassed desktop. Mobile internet adoption outpaced desktop adoption by a factor of eight. Smartphone shipments passed PC shipments. Users spend more than 30 minutes per day using mobile applications. Building for mobile first means building for where the users actually are.

**Focus.** Mobile screens force ruthless prioritization. There is no room for secondary features, decorative navigation, or content that doesn't serve the user's core task. This constraint produces better design decisions. Wroblewski calls this "the great reduction" because everything that survives the mobile cut is what actually matters. When you later expand to larger screens, you're adding to a strong foundation rather than trying to cram everything in and then strip it back out.

**Capabilities.** Mobile devices provide capabilities desktops do not: GPS, accelerometers, cameras, multi-touch gestures, voice input. Building mobile first means treating these as primary interaction modes rather than secondary additions. This unlocks innovation paths that a desktop-first approach would never discover.

**Application Rules:**

1. Start every build with the smallest supported viewport. Write mobile CSS and markup first.
2. Use `min-width` media queries to add layout for larger screens. Never start with desktop and use `max-width` to override for mobile.
3. Force a content priority exercise before writing any code. List every element on the page and rank by user necessity. If it doesn't survive the mobile cut, question whether it belongs on any viewport.
4. Treat touch as the primary input mode. Minimum tap target of 44x44px (Apple HIG) or 48x48dp (Material Design). Hover states are enhancements, not defaults.
5. Assume constrained bandwidth and processing power. Optimize asset loading for 3G-equivalent connections as the baseline, then progressively load richer assets for faster connections.
6. Progressive enhancement, not graceful degradation. Start with a functional baseline and layer on capabilities. Never build the full-feature version first and then try to make it work on lesser devices.

**When to Use:**
- Starting any new frontend build (this should be the default approach)
- Responsive redesign of an existing desktop-first site
- Building components that must work across viewport sizes
- Making layout and content hierarchy decisions during the planning phase
- Any project where the team defaults to designing in a desktop browser first (this is the signal that Mobile First needs to be enforced)

---

### 1.2 Content Priority Strategy

**Source:**
- **Author:** Luke Wroblewski
- **Work:** *Mobile First* (A Book Apart, 2011); "Notes on Mobile First!" (lukew.com, 2010)
- **URL:** https://www.lukew.com/resources/mobile_first.asp

**Core Concept:**

Mobile constraints force a content hierarchy that desktop design often avoids. When you have a 320px-wide screen, there is no sidebar. There is no three-column layout. Everything exists in a single column, and the order of that column is the order of importance.

Content Priority Strategy means establishing what content and actions matter most before touching any layout. The mobile screen acts as a litmus test: if a piece of content doesn't earn its place in a single-column view under constrained conditions, it is either secondary content that should be deferred, or unnecessary content that should be removed entirely.

This produces a ranked content stack that becomes the source of truth for all viewport sizes. Larger screens get more room to display this content, but the hierarchy doesn't change. A sidebar on desktop holds the same secondary content that lives below the fold on mobile.

**Application Rules:**

1. Before building any component, define its content priority tier: Primary (visible in mobile viewport), Secondary (accessible but below fold or behind interaction), or Tertiary (hidden on mobile, visible on larger screens only).
2. Use the single-column test: lay out all content in one column at 320px. The vertical order is the priority order.
3. Navigation must be evaluated against content. If navigation occupies more than 44px of vertical space on mobile, it is taking space from primary content and should collapse.
4. Actions follow the same priority ranking. The primary action is always visible. Secondary actions go behind a menu or below the fold.
5. Apply this hierarchy to the responsive breakpoint plan. Larger viewports add columns and reveal deferred content, they do not reorder the hierarchy.

**When to Use:**
- Planning page layout before writing CSS
- Deciding what goes in a mobile navigation vs. what gets promoted to the page surface
- Resolving disagreements about "above the fold" content
- Evaluating whether a component is earning its viewport space

---

## Part 2: Performance Loading Patterns

### 2.1 Dynamic Import

**Source:**
- **Author:** Addy Osmani, Engineering Leader, Google Chrome
- **Work:** *Learning JavaScript Design Patterns* (2nd ed., O'Reilly, 2023), Chapter 12; Patterns.dev
- **URL:** https://patterns.addy.ie/ | https://www.patterns.dev/vanilla/dynamic-import/

**Core Concept:**

Static imports load every module at startup, regardless of whether the user needs them. Dynamic imports use the `import()` expression to load modules on demand, returning a Promise that resolves when the module is ready. This defers non-critical code until the moment it is actually needed.

In React, `React.lazy()` combined with `<Suspense>` provides the component-level API for dynamic imports. The lazy-loaded component is split into a separate bundle automatically by the bundler (Webpack, Vite, etc.), and only fetched when the component renders.

```javascript
const EmojiPicker = React.lazy(() => import('./EmojiPicker'));

// Render with fallback
<Suspense fallback={<Loader />}>
  {showPicker && <EmojiPicker />}
</Suspense>
```

The result: a smaller initial bundle (faster First Contentful Paint) with the deferred module loaded only when triggered.

**Application Rules:**

1. Identify components that are not visible on initial render: modals, drawers, tabs other than the default, below-fold sections, feature-gated UI.
2. Wrap each deferred component with `React.lazy()` and `<Suspense>` with an appropriate fallback.
3. Always provide a visible loading state. Users should never see a blank gap where a component will appear.
4. Do not lazy-load components that are critical to the initial viewport. If a user sees it on first paint, it should be in the initial bundle.
5. For SSR applications, use `loadable-components` or framework-specific equivalents (Next.js `dynamic()`) since `React.Suspense` SSR support has only recently stabilized.
6. Measure the impact: compare initial bundle size before and after splitting. A dynamic import that saves less than 10KB is not worth the complexity.

**When to Use:**
- Component is hidden behind user interaction (click, hover, toggle)
- Component is below the viewport fold on initial load
- Component includes a heavy dependency (chart library, rich text editor, date picker)
- Feature is gated behind user role or permission level

---

### 2.2 Import on Interaction

**Source:**
- **Author:** Addy Osmani
- **Work:** *Learning JavaScript Design Patterns* (2nd ed., 2023); Patterns.dev
- **URL:** https://www.patterns.dev/vanilla/import-on-interaction/

**Core Concept:**

Import on Interaction is a specialized form of dynamic import where the trigger is an explicit user action: a click, a hover, a form focus. The module is not loaded until the user demonstrates intent to use the feature it powers.

The canonical example from Google's production usage: on Google Hotels, the map component is not loaded until a user selects a destination. On YouTube (via the YouTube Lite Embed pattern by Paul Irish), the full YouTube embed script is not loaded until the user clicks the play button. A lightweight "facade" (a static thumbnail with a play icon) stands in for the full component until activation.

This pattern is especially valuable for third-party scripts. Chat widgets, video players, social embeds, and analytics dashboards can all defer their heavy JavaScript until the user actually interacts with them.

**Application Rules:**

1. Identify interactive elements that are not engaged by every user on every page load. These are candidates for interaction-triggered loading.
2. Build a facade: a lightweight visual placeholder that looks like the full component but contains no functional JavaScript. The facade should match the component's dimensions to prevent layout shift.
3. Attach the import trigger to the first interaction event: `onClick`, `onFocus`, `onMouseEnter` (with caution, as hover doesn't exist on touch).
4. Pre-connect to third-party origins if the component will fetch resources on activation. Use `<link rel="preconnect">` for known third-party domains.
5. Handle the loading gap. Between click and component ready, show a loading indicator. If the module loads fast enough (under 200ms), skip the indicator to avoid flash.
6. For third-party scripts specifically: replace default embeds with facades. One YouTube embed can add 600KB+ of JavaScript. A facade adds zero until clicked.

**When to Use:**
- Embedding third-party widgets (video players, chat, social feeds, maps)
- Components triggered by button clicks (modals, calculators, configurators)
- Heavy interactive features that only a subset of users will engage with
- Any component where the full JavaScript cost is disproportionate to the frequency of use

---

### 2.3 Import on Visibility

**Source:**
- **Author:** Addy Osmani, Lydia Hallie
- **Work:** Patterns.dev; *Learning JavaScript Design Patterns* (2nd ed., 2023)
- **URL:** https://www.patterns.dev/vanilla/import-on-visibility/

**Core Concept:**

Import on Visibility defers module loading until the component enters (or is about to enter) the browser viewport. This uses the Intersection Observer API to detect when an element becomes visible, then triggers the dynamic import at that point.

Unlike Import on Interaction (which waits for a click), Import on Visibility is passive. The user just scrolls, and components below the fold load as they approach the viewport. This is the programmatic equivalent of lazy-loading images, but applied to entire components and their JavaScript.

In React, the `react-intersection-observer` hook provides a clean API:

```javascript
import { useInView } from 'react-intersection-observer';

const LazyComponent = React.lazy(() => import('./HeavyComponent'));

function Page() {
  const { ref, inView } = useInView({ triggerOnce: true });
  return (
    <div ref={ref}>
      {inView && (
        <Suspense fallback={<Skeleton />}>
          <LazyComponent />
        </Suspense>
      )}
    </div>
  );
}
```

**Application Rules:**

1. Apply to components that are below the initial viewport fold and do not require interaction to trigger.
2. Use `triggerOnce: true` to prevent re-triggering. Once a component loads, it stays loaded.
3. Set a `rootMargin` to start loading slightly before the element enters the viewport. A margin of `200px` gives enough lead time for most network conditions.
4. Provide a skeleton or placeholder that matches the component's expected dimensions to prevent Cumulative Layout Shift (CLS).
5. Do not use for components critical to SEO. If a search engine needs to index the content, it must be in the initial HTML (server-rendered), not behind an Intersection Observer trigger.
6. Combine with dynamic import at the route level: route-based splitting handles page-level bundles, and Import on Visibility handles within-page component deferral.

**When to Use:**
- Content-heavy pages where below-fold components are heavyweight (carousels, data tables, charts)
- Long scrolling pages (feeds, product listings, dashboards)
- Components with heavy dependencies that are not visible on initial viewport
- Any scenario where lazy-loading images works conceptually, but the target is a component rather than an image

---

### 2.4 Code Splitting (Route-Based and Bundle Splitting)

**Source:**
- **Author:** Addy Osmani
- **Work:** *Learning JavaScript Design Patterns* (2nd ed., 2023), Chapter 12; Patterns.dev
- **URL:** https://patterns.addy.ie/ | https://www.patterns.dev/vanilla/bundle-splitting/

**Core Concept:**

Code splitting divides an application's JavaScript into multiple bundles that are loaded on demand rather than in a single monolithic file. The two primary strategies are:

**Route-Based Splitting:** Each route (page) gets its own bundle. When a user navigates to `/about`, only the code for the About page downloads. Code for `/dashboard` stays unfetched until the user navigates there. In React with React Router, this is achieved by wrapping route components with `React.lazy()`. In Next.js, this is automatic at the page level.

**Bundle Splitting (Vendor/Common Chunks):** Shared dependencies (React, utility libraries) are extracted into a separate "vendor" or "commons" bundle. This bundle is cached by the browser and reused across route transitions. Route-specific code lives in its own smaller bundle.

The goal: the user downloads only what they need for the current view, and shared code is cached for reuse.

**Application Rules:**

1. Split at the route level as the first optimization. Every distinct URL path should produce its own bundle.
2. Extract shared vendor code into a commons chunk using your bundler's configuration (Webpack's `SplitChunksPlugin`, Vite's `manualChunks`, etc.).
3. Monitor bundle sizes with analysis tools (Webpack Bundle Analyzer, `source-map-explorer`). Set a budget: each route bundle should target under 50KB gzipped for JavaScript.
4. Avoid over-splitting. Each additional chunk incurs HTTP overhead. Splitting a 5KB module into its own chunk costs more in request overhead than it saves in payload.
5. For frameworks with automatic code splitting (Next.js, Remix, Nuxt), verify that the automatic splitting is working as expected. Check that shared components aren't being duplicated across route bundles.
6. Preload the next likely route. If analytics show that 80% of users go from the landing page to `/pricing`, add a `<link rel="prefetch">` for the pricing bundle.

**When to Use:**
- Any application with more than one route (this should be the default)
- Applications where the initial bundle exceeds 100KB gzipped
- When Lighthouse flags "Reduce unused JavaScript" as a performance issue
- Multi-page applications with distinct feature areas (dashboard vs. settings vs. public pages)

---

### 2.5 PRPL Pattern

**Source:**
- **Author:** Addy Osmani (evangelist); originated by Google's Polymer team (2016)
- **Work:** Patterns.dev; web.dev; Google I/O 2016
- **URL:** https://www.patterns.dev/vanilla/prpl/ | https://web.dev/apply-instant-loading-with-prpl/

**Core Concept:**

PRPL is an architectural pattern for loading web applications as fast as possible, especially on mobile and constrained networks. The acronym stands for:

**P - Push (or Preload) critical resources** for the initial route. Minimize round trips to the server by using `<link rel="preload">` for CSS, fonts, and JavaScript that the initial route needs. With HTTP/2, the server can push these resources before the browser even parses the HTML far enough to request them.

**R - Render the initial route as soon as possible.** Inline critical CSS. Defer non-critical JavaScript. The goal is First Contentful Paint with zero blocking resources. The app shell (minimal HTML + CSS + router JS) should render before any feature code loads.

**P - Pre-cache remaining routes.** After the initial route is interactive, use a Service Worker to fetch and cache the bundles for other frequently visited routes in the background. The user doesn't notice this fetching because it happens after they're already using the page.

**L - Lazy-load remaining routes on demand.** Routes that weren't pre-cached load dynamically when the user navigates to them. Between route-based code splitting and Service Worker caching, no route should require a full network round-trip from a cold start after the initial page load.

The PRPL pattern often uses an **app shell** model as its entry point: a minimal file containing the router and shared UI chrome, with everything else loaded on demand.

**Application Rules:**

1. Identify the critical resource chain for the initial route. Every resource in this chain must be preloaded or inlined.
2. Use an app shell architecture: the shell renders instantly, then populates with route-specific content.
3. Set up a Service Worker with a caching strategy. After initial load, the Service Worker pre-caches bundles for the top 3-5 most visited routes (determined by analytics).
4. Apply route-based code splitting so each route has its own discrete bundle that the Service Worker can cache individually.
5. For HTTP/2 environments: use server push for critical resources. For HTTP/1.1: use `<link rel="preload">` as the fallback.
6. Do not preload everything. Only preload resources for the current route and pre-cache resources for likely-next routes. Over-preloading wastes bandwidth and can compete with critical resource loading.
7. Measure with Lighthouse: audit against "Preload key requests," "Reduce unused JavaScript," and "Time to Interactive."

**When to Use:**
- Progressive Web Apps (PWAs) targeting mobile and constrained networks
- Single-page applications with multiple routes
- Applications where Time to Interactive is a critical metric
- Offline-capable applications that need to work after initial load without a network connection
- Any application where the gap between First Contentful Paint and Time to Interactive is too wide

---

### 2.6 List Virtualization (Windowing)

**Source:**
- **Author:** Addy Osmani
- **Work:** *Learning JavaScript Design Patterns* (2nd ed., 2023); Patterns.dev
- **URL:** https://patterns.addy.ie/

**Core Concept:**

List Virtualization (also called windowing) renders only the items currently visible in the viewport, plus a small overscan buffer. Instead of creating DOM nodes for all 10,000 items in a list, it creates nodes for only the 20-30 visible at any time. As the user scrolls, offscreen nodes are recycled and repopulated with new data.

This pattern prevents the DOM from growing unbounded, which directly impacts memory usage, scroll performance, and paint times. Libraries like `react-window` (Brian Vaughn) and `@tanstack/react-virtual` provide production-ready implementations.

**Application Rules:**

1. Apply virtualization when rendering lists or tables with more than 100 items. Below that threshold, the DOM can usually handle it without performance issues.
2. Every item must have a predictable height (fixed or measurable). Variable-height items require a measurement pass or estimated heights with correction.
3. Provide an overscan of 3-5 items above and below the viewport to prevent blank flashes during fast scrolling.
4. Do not virtualize lists where SEO matters. Virtualized content is not in the DOM until scrolled into view, which means search engines may not index it. If SEO is required, render all items on the server and virtualize only on the client.
5. Maintain scroll position on navigation. If a user clicks into a detail view and returns, the list should restore to the previous scroll offset.
6. Combine with pagination or infinite scroll for data fetching. Virtualization handles DOM performance; pagination or cursor-based loading handles data volume.

**When to Use:**
- Rendering lists or grids with 100+ items (product catalogs, data tables, feeds, log viewers)
- Any scrollable container where adding items causes visible jank or high memory usage
- Mobile views where DOM node count directly impacts scroll frame rate
- Dashboards or admin panels with large data sets displayed in tables

---

### 2.7 Tree Shaking

**Source:**
- **Author:** Addy Osmani
- **Work:** Patterns.dev; *Learning JavaScript Design Patterns* (2nd ed., 2023)
- **URL:** https://www.patterns.dev/vanilla/tree-shaking/

**Core Concept:**

Tree shaking is a dead-code elimination technique that removes unused exports from the final bundle during the build process. If a module exports five functions but the application only imports two, the other three are "shaken off" and excluded from the output bundle.

Tree shaking relies on ES Module (ESM) static analysis. Because `import` and `export` are statically analyzable (unlike CommonJS `require()`), the bundler can trace exactly which exports are referenced and remove the rest.

**Application Rules:**

1. Use ES Module syntax (`import`/`export`) everywhere. CommonJS (`require`/`module.exports`) is not tree-shakable.
2. Avoid side effects in modules. If a module executes code at import time (not just exporting functions), bundlers cannot safely remove it. Mark side-effect-free packages with `"sideEffects": false` in `package.json`.
3. Import only what you need: `import { debounce } from 'lodash-es'` instead of `import _ from 'lodash'`. The latter imports the entire library and prevents tree shaking.
4. Verify tree shaking is working by analyzing the output bundle. Look for code from libraries you didn't import. If it is there, the library may not be tree-shakable (likely using CommonJS internally).
5. For your own modules: keep exports granular. One export per function is more tree-shakable than a single default export of an object containing all functions.
6. Use `-es` or ESM-native versions of libraries when available (e.g., `lodash-es` instead of `lodash`, `date-fns` instead of `moment`).

**When to Use:**
- Every production build (this should be enabled by default in any modern bundler)
- When bundle analysis reveals code from libraries that the application doesn't use
- When switching from a monolithic library import to named imports
- Any project where reducing bundle size is a goal

---

## Part 3: Rendering Patterns

### 3.1 Client-Side Rendering (CSR)

**Source:**
- **Author:** Addy Osmani, Lydia Hallie
- **Work:** Patterns.dev; *Learning JavaScript Design Patterns* (2nd ed., 2023), Chapter 13
- **URL:** https://www.patterns.dev/react/client-side-rendering/

**Core Concept:**

In Client-Side Rendering, the server sends a minimal HTML shell (often just a `<div id="root"></div>`) and a JavaScript bundle. The browser downloads, parses, and executes the JavaScript, which then generates the full page content in the DOM.

CSR produces a fast experience after initial load (navigations are instant because no server round-trip is needed), but the initial load is slow because nothing is visible until the JavaScript executes. This creates a blank screen or spinner until the bundle is ready.

CSR is the default behavior of a plain Create React App, vanilla Vue CLI, or Angular CLI application.

**Trade-offs:**
- Fast subsequent navigation (no server round-trip)
- Poor First Contentful Paint (blank screen until JS executes)
- Poor SEO without additional configuration (search engines may not execute JS)
- Full JavaScript bundle downloaded upfront
- Good for authenticated/internal tools where SEO and initial load speed are less critical

**Application Rules:**

1. Use CSR for authenticated dashboards, admin panels, and internal tools where SEO is irrelevant and users expect a loading state on first visit.
2. Keep the initial JavaScript budget under 100-170KB gzipped to maintain acceptable Time to Interactive on mid-range mobile devices.
3. Implement an app shell pattern: server-render the layout chrome (header, sidebar skeleton) and CSR the page content within it.
4. Use code splitting aggressively. In a pure CSR app, the entire bundle blocks rendering. Splitting by route means only the current route blocks.
5. Add `<link rel="preload">` for the JavaScript bundle in the HTML head to start the download as early as possible.
6. Do not use pure CSR for public-facing, content-rich pages. Search engines and social media crawlers need server-rendered HTML.

**When to Use:**
- Internal dashboards and admin tools behind authentication
- Complex interactive applications (IDEs, design tools, real-time collaboration) where the interaction model is fundamentally client-driven
- Prototypes and MVPs where development speed trumps load performance

---

### 3.2 Server-Side Rendering (SSR)

**Source:**
- **Author:** Addy Osmani, Lydia Hallie
- **Work:** Patterns.dev; *Learning JavaScript Design Patterns* (2nd ed., 2023), Chapter 13
- **URL:** https://www.patterns.dev/vanilla/rendering-patterns/

**Core Concept:**

In Server-Side Rendering, the server generates the full HTML for each page request. The browser receives complete, displayable HTML immediately, then downloads JavaScript to "hydrate" the page and make it interactive. This produces a fast First Contentful Paint because the user sees content before JavaScript executes.

The hydration step is the critical bottleneck: the browser must download the JavaScript bundle, parse it, and execute the hydration logic before any interactive elements work. During this gap, buttons and links may appear clickable but don't respond. Osmani and others call this the "uncanny valley" of SSR.

**Trade-offs:**
- Fast First Contentful Paint (HTML available immediately)
- Better SEO (full HTML available to crawlers)
- Slower Time to First Byte (server must generate HTML per request)
- Hydration cost creates gap between visible and interactive
- Higher server infrastructure cost (every request runs server-side rendering)

**Application Rules:**

1. Use SSR for public-facing pages where SEO and fast First Contentful Paint matter: landing pages, product pages, content pages.
2. Minimize the hydration bundle. Every byte of JavaScript shipped for hydration extends the uncanny valley.
3. Consider Streaming SSR (see 3.5) to start sending HTML chunks before the full page is rendered.
4. Cache SSR output where possible. If the same page is requested 1,000 times per hour with the same content, use a CDN cache or in-memory cache instead of re-rendering.
5. Be intentional about what hydrates. Not every element on a server-rendered page needs client-side JavaScript. Static content (headers, footers, text blocks) should not incur hydration cost.
6. Monitor Time to First Byte as the primary SSR health metric. If TTFB exceeds 200ms, investigate server rendering bottlenecks.

**When to Use:**
- Public-facing pages with SEO requirements
- Content that changes per request (personalized pages, search results)
- Pages where fast First Contentful Paint is the primary metric
- E-commerce product pages, marketing landing pages, news articles

---

### 3.3 Static Site Generation (SSG)

**Source:**
- **Author:** Addy Osmani, Lydia Hallie
- **Work:** Patterns.dev; *Learning JavaScript Design Patterns* (2nd ed., 2023), Chapter 13
- **URL:** https://www.patterns.dev/vanilla/rendering-patterns/

**Core Concept:**

Static Site Generation pre-renders every page to HTML at build time. The resulting HTML files are deployed to a CDN and served directly with no server-side computation per request. This produces the fastest possible Time to First Byte because the CDN serves a pre-built file.

The trade-off is freshness: content changes require a new build and deploy. For sites with thousands of pages, build times can become a bottleneck.

In Next.js, SSG uses `getStaticProps` and `getStaticPaths` to generate pages at build time.

**Application Rules:**

1. Use SSG for content that changes infrequently: blog posts, documentation, marketing pages, help centers.
2. Combine SSG with client-side data fetching for dynamic sections. Render the page structure statically, then fetch live data (pricing, inventory, user-specific content) on the client.
3. For sites with thousands of pages, evaluate build time. If builds exceed 5 minutes, consider Incremental Static Regeneration (3.4).
4. Deploy to a CDN. SSG pages that are not CDN-cached lose their primary performance advantage.
5. Set appropriate `Cache-Control` headers. Static pages can have long max-age values since content is controlled at build time.
6. Do not use SSG for highly personalized pages where every user sees different content. That's an SSR or CSR use case.

**When to Use:**
- Blogs, documentation sites, help centers
- Marketing and landing pages with infrequent content changes
- Any page where the same HTML is served to every visitor
- Sites where maximum performance and minimum infrastructure cost are priorities

---

### 3.4 Incremental Static Regeneration (ISR)

**Source:**
- **Author:** Addy Osmani, Lydia Hallie
- **Work:** Patterns.dev; *Learning JavaScript Design Patterns* (2nd ed., 2023), Chapter 13
- **URL:** https://www.patterns.dev/vanilla/rendering-patterns/

**Core Concept:**

ISR is a hybrid between SSG and SSR. Pages are pre-rendered at build time like SSG, but can be regenerated on the server after deployment at defined intervals. When a user requests a page after its revalidation period has expired, the server serves the stale (cached) page immediately and regenerates a fresh version in the background. The next visitor gets the updated page.

In Next.js, ISR is configured by adding a `revalidate` property to `getStaticProps`:

```javascript
export async function getStaticProps() {
  const data = await fetchCMSData();
  return {
    props: { data },
    revalidate: 60, // Regenerate at most every 60 seconds
  };
}
```

On-Demand ISR extends this by allowing programmatic revalidation triggered by webhooks (e.g., a CMS publish event triggers regeneration of the affected page).

**Application Rules:**

1. Use ISR when content updates more frequently than you can rebuild and deploy, but not so frequently that every request needs fresh data.
2. Set the `revalidate` interval based on content freshness requirements. 60 seconds for news. 3600 seconds (1 hour) for product listings. 86400 seconds (1 day) for relatively static content.
3. Implement On-Demand ISR for event-driven content updates. A CMS "publish" webhook should trigger regeneration of only the affected pages, not a full-site rebuild.
4. Understand the stale-while-revalidate behavior: the first visitor after the interval expires gets the stale page. The regenerated page is ready for the next visitor. This means content updates are not instant for the triggering visitor.
5. Combine with fallback behavior for new pages that didn't exist at build time. `fallback: 'blocking'` generates the page on first request and caches it; `fallback: true` shows a loading state while generating.
6. Monitor revalidation frequency and build performance. If most pages are revalidating on every request, you effectively have SSR with extra caching complexity.

**When to Use:**
- E-commerce product pages (pricing and inventory change, but not on every request)
- Content sites with CMS-driven updates (editorial publishes throughout the day)
- Sites with thousands of pages where full rebuilds are too slow for SSG
- Any page that benefits from CDN caching but needs content updates without redeployment

---

### 3.5 Streaming SSR

**Source:**
- **Author:** Addy Osmani, Lydia Hallie
- **Work:** Patterns.dev; *Learning JavaScript Design Patterns* (2nd ed., 2023), Chapter 13
- **URL:** https://www.patterns.dev/vanilla/rendering-patterns/

**Core Concept:**

Streaming SSR sends HTML to the browser in chunks as the server generates them, rather than waiting for the complete page to be ready. The browser begins parsing and rendering the first chunk while the server is still generating later sections. This reduces Time to First Byte because the first bytes arrive before the entire page is computed.

React 18 introduced `renderToPipeableStream` (Node) and `renderToReadableStream` (Web Streams) to enable streaming. Combined with `<Suspense>` boundaries, sections of the page that depend on slow data sources can show a fallback while the rest of the page renders and streams to the browser. When the slow data resolves, the server streams the completed section with inline JavaScript that swaps out the fallback.

**Application Rules:**

1. Place `<Suspense>` boundaries around sections that depend on slow data sources (API calls, database queries, third-party services).
2. Prioritize above-fold content in the stream. The server should resolve and send header, hero, and primary content before below-fold sections.
3. Use streaming for pages with multiple independent data sources that resolve at different speeds. A product page might stream the product info immediately while waiting for reviews and recommendations.
4. Combine with Selective Hydration (React 18): as each streamed chunk arrives, React can hydrate it independently. If the user interacts with a section that hasn't hydrated yet, React prioritizes hydrating that section.
5. Monitor the time between first byte and last byte. If the stream takes too long to complete, users see partial pages for extended periods.
6. Not all hosting platforms support streaming. Verify that your deployment target (Vercel, AWS Lambda, Cloudflare Workers) supports streamed responses.

**When to Use:**
- Pages with multiple data sources that have different response times
- Any SSR page where Time to First Byte needs to be faster than traditional SSR
- Pages where above-fold content can render independently of below-fold content
- React 18+ applications using `<Suspense>` for data fetching

---

### 3.6 Progressive Hydration

**Source:**
- **Author:** Addy Osmani, Lydia Hallie
- **Work:** Patterns.dev
- **URL:** https://www.patterns.dev/react/progressive-hydration/

**Core Concept:**

Progressive Hydration addresses the "uncanny valley" problem in SSR. Instead of hydrating the entire page at once (which blocks the main thread and delays interactivity), Progressive Hydration hydrates components incrementally based on priority.

The strategy: hydrate visible, interactive components first. Hydrate below-fold components when they scroll into view. Hydrate low-priority components during idle time. This reduces the Time to Interactive because the user can interact with above-fold elements before the full page hydration completes.

Progressive Hydration promotes code splitting because each hydration unit needs its own chunk of JavaScript. It also reduces the main thread blocking time because hydration work is distributed across multiple smaller tasks instead of one large task.

React Concurrent Mode (and its successors in React 18+) enables this by allowing React to pause hydration work, handle user input, and resume hydration. If a user clicks a button that hasn't been hydrated yet, React can prioritize hydrating that specific component.

**Application Rules:**

1. Identify hydration priority tiers: Critical (above-fold interactive elements), Standard (below-fold interactive elements), Low (footer, rarely-used features).
2. Critical components hydrate immediately after the initial HTML renders.
3. Standard components hydrate on visibility (using Intersection Observer) or on idle (`requestIdleCallback`).
4. Low-priority components hydrate only if the user scrolls to them or on extended idle.
5. Use framework-specific APIs where available. Next.js App Router with React Server Components handles much of this automatically. For Pages Router, use libraries like `react-lazy-hydration`.
6. Never delay hydration of components the user is likely to interact with in the first 3 seconds. Navigation, search bars, and primary call-to-action buttons must be in the Critical tier.

**When to Use:**
- SSR applications where Time to Interactive is significantly worse than First Contentful Paint
- Pages with large amounts of server-rendered HTML where full hydration blocks the main thread for 200ms+
- Mobile-targeted applications where main thread blocking causes visible jank
- Pages with clear above-fold/below-fold separation

---

### 3.7 Islands Architecture

**Source:**
- **Author:** Addy Osmani (documentation); concept originated by Katie Sylor-Miller and Jason Miller (2019/2020)
- **Work:** Patterns.dev; *Learning JavaScript Design Patterns* (2nd ed., 2023), Chapter 13
- **URL:** https://www.patterns.dev/vanilla/islands-architecture/

**Core Concept:**

Islands Architecture treats a server-rendered page as a sea of static HTML with discrete "islands" of interactivity. Each island is an independent component with its own JavaScript that hydrates independently. The static HTML between islands ships zero JavaScript.

This is a fundamentally different model from traditional SPA hydration where the entire page is one React tree that hydrates as a unit. In Islands Architecture, each interactive component is its own self-contained application. The static parts of the page (text, images, layout) are pure HTML with no hydration cost.

Astro is the primary framework implementing this pattern. It renders all components to static HTML by default, and only ships JavaScript for components explicitly marked as interactive (using `client:load`, `client:idle`, `client:visible` directives).

Jason Miller described Islands as "progressive hydration for free" because the architecture naturally produces isolated hydration units without requiring the developer to manually configure hydration boundaries.

**Application Rules:**

1. Default to static. Every component renders as static HTML unless it contains client-side interactivity that requires JavaScript.
2. Identify true islands: elements that need event handlers, state management, or dynamic rendering. Navigation menus, search bars, interactive forms, carousels, and data visualization are islands. Headers, footers, text content, and static images are not.
3. Each island hydrates independently. A performance issue in one island (slow API call, heavy computation) does not block hydration of other islands.
4. Islands cannot easily share React context or state with each other. If two interactive regions need shared state, they should be one island or use a global state mechanism external to the component tree.
5. Best suited for content-heavy sites with sprinkles of interactivity. If your page is 80% static content and 20% interactive widgets, Islands Architecture is ideal. If your page is 80% interactive, a traditional SPA with progressive hydration is more appropriate.
6. Evaluate with framework support: Astro, Fresh (Deno), and Marko support Islands natively. Using Islands in a React/Next.js context requires React Server Components, which provide a similar (but not identical) mental model.

**When to Use:**
- Content-heavy sites (blogs, docs, marketing pages) with isolated interactive features
- Pages where most content is static and JavaScript should be minimized
- Sites targeting Core Web Vitals scores where reducing Total Blocking Time is critical
- Multi-framework sites (Astro allows mixing React, Vue, Svelte islands on the same page)

---

### 3.8 React Server Components (RSC)

**Source:**
- **Author:** Addy Osmani
- **Work:** addyosmani.com blog; Patterns.dev (updated 2024/2025)
- **URL:** https://addyosmani.com/blog/react-server-components-app-router/ | https://www.patterns.dev/

**Core Concept:**

React Server Components allow components to render on the server without shipping their JavaScript to the client. Unlike SSR (which renders HTML on the server but still sends component JavaScript for hydration), Server Components send a serialized description that React uses on the client without re-executing the component code.

In the Next.js App Router, all components are Server Components by default. Client Components are opt-in via the `"use client"` directive. This inverts the traditional model: instead of everything being client-side with SSR as an optimization, everything is server-side with client interactivity as an explicit addition.

Server Components can directly access databases, file systems, and server-only APIs. Their dependencies (heavy parsing libraries, data transformation utilities) never enter the client bundle. The client bundle contains only the JavaScript for components that need interactivity.

Osmani frames RSC as a convergence of rendering strategies: the boundaries between SSR, SSG, and CSR dissolve because the framework handles the rendering decision per component rather than per page.

**Application Rules:**

1. Default to Server Components. Only add `"use client"` when a component needs browser APIs, event handlers, `useState`, `useEffect`, or other client-side React features.
2. Keep client boundaries as low in the component tree as possible. A `"use client"` directive applies to the component and all its children. Push interactivity into leaf components.
3. Server Components can render Client Components (by importing them), but Client Components cannot import Server Components. Pass Server Component output as `children` props instead.
4. Move data fetching into Server Components. Database queries, API calls to internal services, and CMS fetches should happen in Server Components where they don't affect client bundle size.
5. Heavy dependencies (markdown parsers, syntax highlighters, data transformation libraries) belong in Server Components. If a library is only used for rendering, it should never reach the client.
6. Streaming and Suspense work with RSC: wrap async Server Components in `<Suspense>` to stream their output as it resolves.

**When to Use:**
- Next.js App Router applications (RSC is the default architecture)
- Any application where reducing client JavaScript bundle is a primary goal
- Pages that mix data-heavy rendering (server) with interactive widgets (client)
- Applications migrating from Pages Router to App Router in Next.js
- When the distinction between "should this render on the server or client?" is a per-component decision rather than a per-page decision

---

## Part 4: Rendering Pattern Selection Guide

### 4.1 Decision Framework [AGGREGATED]

> **Note:** This decision framework is aggregated from Osmani's rendering pattern
> comparisons in Patterns.dev and the *Learning JavaScript Design Patterns*
> rendering chapter. It synthesizes his guidance into a selection matrix.

| Requirement | Recommended Pattern | Rationale |
|---|---|---|
| SEO critical, content rarely changes | SSG | Pre-built HTML, fastest TTFB, CDN-cacheable |
| SEO critical, content updates daily | ISR | Static performance with background regeneration |
| SEO critical, content personalized per request | SSR or Streaming SSR | Server-generated HTML per request |
| No SEO, complex interactive tool | CSR | Simplest architecture for purely interactive apps |
| Content-heavy with isolated interactivity | Islands Architecture | Zero JS for static content, targeted hydration |
| SSR with slow Time to Interactive | Progressive Hydration | Prioritized hydration reduces TTI gap |
| SSR with multiple slow data sources | Streaming SSR | Chunks render as data resolves |
| Next.js App Router (default) | React Server Components | Server by default, client opt-in, smallest bundles |
| Mixed: some pages static, some dynamic | Hybrid (SSG + SSR + CSR) | Modern frameworks (Next.js, Nuxt, SvelteKit) support per-route rendering strategy |

**Application Rules:**

1. No single rendering pattern is correct for an entire application. Evaluate per route and per component.
2. Start with the most static approach (SSG) and move toward more dynamic patterns only when the content requirements demand it.
3. Use the metrics to guide the decision: if First Contentful Paint is the bottleneck, SSR or SSG. If Time to Interactive is the bottleneck, Progressive Hydration or RSC. If both are fine but the bundle is too large, code splitting and tree shaking.
4. For new projects in 2024+, the default recommendation is: Next.js App Router with React Server Components (handles most patterns automatically), or Astro for content-heavy sites with Islands Architecture.
5. Always measure before optimizing. Run Lighthouse, check Core Web Vitals in the field (CrUX data), and identify the actual bottleneck before applying a pattern.
