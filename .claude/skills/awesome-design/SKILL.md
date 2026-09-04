---
name: awesome-design
description: "Curated catalog of 68 ready-to-use DESIGN.md style presets modeled on well known products (Claude, Linear, Vercel, Stripe, Notion, Supabase, Figma and more). Use when the user wants to scaffold a UI in the visual style of a specific brand or aesthetic family, or asks for a DESIGN.md to seed a project. Each entry links to a hosted DESIGN.md that describes color, typography, layout and tone for that style."
---

# Awesome Design

A catalog of brand-grade `DESIGN.md` presets. Each preset is a design spec (color, typography, layout, motion, tone) that a coding agent expands into a full UI scaffold.

## When to use

- The user asks for a UI "in the style of" a known product (for example "make it look like Linear", "Vercel-style landing page", "Notion aesthetic").
- The user wants a `DESIGN.md` to drop into a project as a starting design system.
- The user wants to browse aesthetic families for inspiration before building.

## How to use

1. Open `reference/catalog.md` and find the preset that matches the requested brand or aesthetic. Each entry lists the product, a one-line style summary, and a link of the form `https://getdesign.md/<name>/design-md`.
2. Fetch that URL to retrieve the full `DESIGN.md` content (requires network access).
3. Save it as `DESIGN.md` at the project root, or adapt its tokens (color, type scale, spacing, motion) into the project's own design system.
4. Build the UI following that spec. Keep choices consistent with the preset rather than mixing several.

If no exact brand match exists, pick the closest aesthetic family from the catalog and adapt it.

## Source

Catalog compiled from `VoltAgent/awesome-claude-design`. The hosted `DESIGN.md` files live at `getdesign.md`.
