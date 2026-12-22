---
name: less-ui
description: Less UI. App screens that show only what the user acts on. Use when building or redesigning a product screen (page, dashboard, form, table, settings), or when one looks busy or AI-generated. Product UI only, so landing pages and ads are out of scope.
metadata:
  source: https://x.com/gwevans6/status/2135441238375489556
---

# Less UI

Everything on a product screen **earns its place**. The user acts on it, or needs it to act. Cut the rest.

Where the project's design system or brand guide says something different from a rule here, follow the project.

## Steps

To clean up an existing screen, start at step 3.

1. **Settle the direction.** For a large redesign, study how good products handle the same screen (Mobbin or similar). Then draw about three structurally different options in the project's design tool, or as static mockups if it has none. Write code only after the user picks one. For a smaller change, go straight to step 2.
2. **Build.** Start from the project's existing components and shared page container, and follow the rules below.
3. **Cut.** Do this before showing the screen to the user. Open it rendered at 14-inch laptop size and at a narrow width. Go through it element by element and name what the user does with each one. Cut every element that has no answer, then clear the tells. This step is done when every remaining element has earned its place and every rule below holds at both widths.
4. **Carry it through.** Make the same change on every sibling page. Remove the code that only served what you cut, such as components, props, queries, and styles. This step is done when the siblings match and a search for the removed names comes back empty.

## Text

- Cut any text the user can act without. Sublabels go first.
- Put helpful but secondary explanation in a tooltip.
- Give an input one label. A second line appears only to show an error.
- Use the customer's words, with one term per concept across the whole product. Codebase names and technical jargon stay out of the UI.
- State each fact once per page.
- Write headings and copy that say literally what is there.
- Name the exact action on a button, such as "Create invoice" where a default would say "Submit".

## What earns a place

- A count, timestamp, KPI tile, or share bar stays only if the user can act on it.
- A badge marks an exception the user must notice. The default case and plain metadata go without one.
- Color appears only where it means something.
- Borders are the fewest that work, and only one level deep. Spacing does the rest of the grouping.
- A section that doesn't apply is hidden. An empty state with a call to action appears only when the user can add the missing data.
- Brands, dependencies, and integrations show as logos wherever a logo exists.

## Layout

- Give each view one dominant element. It is the visual anchor that keeps a simple page from looking bland.
- Set related items close together and leave larger gaps between groups.
- Put each control next to the thing it changes.
- Keep the main content above the fold on a 14-inch laptop.
- Use the container's full width before wrapping or truncating. The container is the only max width text needs.
- Align items exactly, and make sibling controls the same size.
- Reserve space for loading, hover, and selected states so nothing shifts. Font weight stays the same on selection.

## Behavior

- Make the whole row the click target, with a cue that is visible before hover.
- Show a summary first, and cap long lists with "Show more".
- Load with one skeleton shaped like the final layout, then go straight to the content. An empty state waits until loading has finished.
- Use one filled primary button per view.
- Keep modals one deep. When a flow calls for a second, find or propose a different mechanism.
- Keep tabs and filters in the URL so a view can be shared and survives a refresh.

## Type and charts

- Monospace is for literal machine text, meaning code, commands, and IDs. Buttons and badges use it only if their existing theme does. Dropdown and menu options use the body font.
- Draw charts with straight lines and square marks. A data point with no neighbors still gets drawn.

## Tells

Each of these marks a screen as AI-generated. Replace every one you find.

| Tell | Use instead |
| --- | --- |
| Eyebrow label above a heading | The heading alone |
| Zero-padded numbers ("01", "02") | Plain numbers, or none |
| All caps | Normal case |
| Words joined by a separator character (a middle dot or a pipe) | A layout that fits the content |
| Slogan, cute heading, or "X, not Y" phrasing | The literal statement |
| Colored left border as an accent | Spacing |
| Glow, gradient, or pulsing dot | A flat, still surface |
| Decorative icon, above all sparkles (`IconSparkles`) | An icon that matches the meaning, or none |
