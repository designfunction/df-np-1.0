# Components cheat sheet (Basecoat 1.4.5, Vega style)

Basecoat is shadcn/ui as plain HTML classes. Full docs: https://basecoatui.com/llms.txt (one Markdown page per component). Working examples of everything below are in the **component gallery** at the bottom of `template.html`.

**The big difference from React shadcn:** variants and sizes are attributes, not class names.
`<button class="btn" data-variant="outline" data-size="sm">`, not `btn-outline btn-sm`.

## Which component for which need

| Need | Use | Markup starts with |
| --- | --- | --- |
| Main action | Button | `<button class="btn">` |
| Secondary actions | Button variants | `data-variant="secondary \| outline \| ghost \| link \| destructive"` |
| Icon-only button | Button | `data-size="icon"` or `"icon-sm"` plus `aria-label` |
| Status or tag | Badge | `<span class="badge" data-variant="secondary">` |
| Grouped content, KPI tile | Card | `<div class="card"><header><h2>…</h2><p>…</p></header><section>…</section><footer>…</footer></div>` |
| Text field with label, hint, error | Field | `<div role="group" class="field"><label>…</label><input>…<p>hint</p></div>`; add `data-invalid` and `aria-invalid="true"` for errors |
| Bare input | Input | `<input class="input">` |
| Dropdown filled from data | Native select | `<select class="select">` (works with Alpine `x-for` and `x-model`) |
| Styled dropdown with fixed options | Select | `<div class="select">` (JS, see gallery) |
| Type-to-search picker | Combobox | `<div class="combobox">` (JS) |
| Switch views on one page | Tabs | `<div class="tabs">` with `role="tablist"` (JS) |
| Confirm or short form | Dialog | `<dialog class="dialog">`, open with `.showModal()` |
| Are-you-sure | Alert dialog | `<dialog class="alert-dialog">` |
| Detail panel or filters | Sheet | `<dialog class="sheet" data-side="right">`, open with `.showModal()` |
| Row actions menu | Dropdown menu | `<div class="dropdown-menu">` (JS) |
| Confirmation after an action | Toast | `document.getElementById('toaster').toast({category:'success', title, description})` |
| Nothing to show yet | Empty | `<section class="empty"><header><figure>icon</figure><h3>…</h3><p>…</p></header><footer>…</footer></section>` |
| Loading | Skeleton | `<div class="skeleton h-4 w-48"></div>` |
| Data grid | Table | `<div class="table-container"><table class="table">…</table></div>` |
| App navigation | Sidebar | `<aside id="sidebar" class="sidebar">` then `<main>` as the very next sibling |
| Chart | Chart | `window.basecoat.chart('#id', {type, labelKey, data, series})`, colours `var(--chart-1..5)` |
| Inline message | Alert | `<div class="alert">` (`data-variant="destructive"` for errors) |
| Progress | Progress | `<div class="progress" role="progressbar" aria-valuenow="40" aria-valuemin="0" aria-valuemax="100">` (see docs) |
| Yes/no setting | Switch | `<input type="checkbox" role="switch">` inside a `.field` |
| Hint on hover | Tooltip | `data-tooltip="Text" data-side="top"` on any element |
| Expand/collapse | Accordion or native `<details>` | `<details>` is simplest |
| Paging | Pagination | `<nav role="navigation" aria-label="pagination">` with `.btn` links (see docs) |
| Avatars, breadcrumbs, separators, kbd | Avatar, Breadcrumb, Separator, Kbd | see llms.txt |

## Layout patterns
- **Dashboard:** sidebar + sticky header + `max-w-7xl` content; KPI row `grid gap-4 sm:grid-cols-2 lg:grid-cols-4`; chart card; table card.
- **List and detail:** table on the page, row click opens a right-hand sheet.
- **Multi-step flow:** one Alpine `step` variable, `x-show="step === 2"` per step, Back and Continue buttons in a footer, progress shown as "Step 2 of 4".
- **Single feature:** delete the `<aside>` and keep `<main>`.
- Spacing: `gap-2` inside controls, `gap-4` between cards, `gap-6` between sections, `p-4 md:p-6` on the page.

## Do
- Copy markup from the gallery or the Basecoat docs and keep its element order, roles and ARIA attributes.
- Give every repeated component a unique `id` and update `aria-controls` and `aria-labelledby` to match.
- Use theme tokens for colour: `bg-primary`, `text-muted-foreground`, `border`, `bg-accent`, `text-destructive`, `var(--chart-1)`.
- Use `tabular-nums` on numbers that line up.

## Don't
- Hard-code colours (`#5b21b6`, `bg-violet-600`) or use arbitrary values (`w-[317px]`). Use Tailwind's scale and tokens.
- Put Basecoat JS components (custom select, combobox, dropdown, tabs) inside Alpine `x-for` or `x-if` when their options change. Use native `<select class="select">` for data-driven options. If you must, call `window.basecoat.initAll()` after Alpine renders.
- Load a second Tailwind or Basecoat stylesheet.

## Gaps compared with React shadcn, and the fallback
| shadcn (React) | In this setup |
| --- | --- |
| Data Table (TanStack) | Alpine table pattern in `template.html`: search, filter, sort, blanks last. Add paging with `slice()` if needed. |
| Date Picker and Calendar | Need Flatpickr, not loaded. Use `<input class="input" type="date">`. |
| Form with validation (react-hook-form + zod) | `.field` + `data-invalid` + `aria-invalid`, with Alpine checking the values. |
| Sonner toast | Basecoat toast (same look); call `toaster.toast()` from JS. |
| Chart (Recharts) | Basecoat chart helper on Chart.js. Labelled beta: if it misbehaves, use Chart.js directly with `getComputedStyle(document.documentElement).getPropertyValue('--chart-1')`. |
| Drawer (Vaul, swipe) | Sheet with `data-side="bottom"`. No swipe gestures. |
| Hover card, context menu, menubar, command palette | Available in Basecoat; copy from the docs. |
| Lucide React icons | Inline SVG from https://lucide.dev (copy SVG). |
