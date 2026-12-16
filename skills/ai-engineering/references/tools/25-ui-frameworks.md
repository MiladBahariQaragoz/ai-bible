# Card: UI frameworks & component libraries (pick by platform, then theme)

**Trigger:** the user asks to build or restyle a UI (web app, landing page, desktop app, mobile app, slides) and no framework has been chosen yet — or the project already has one and a second is being considered.

**Rule zero:** if the project already uses a UI framework, use it — never add a second. Only when nothing exists, pick by platform below. No hand-written component CSS from scratch; custom CSS only overrides the framework's tokens (colour, font, spacing, radius) from the brand. Untouched library defaults (stock shadcn/Tailwind look) count as the AI look — always theme with the brand's real colours and fonts, and never invent product facts to fill the page.

## Pick by scenario

| Scenario | Pick | Why | License | Maturity (GitHub, 2026-12-16) | Docs |
|---|---|---|---|---|---|
| Web app (React/Next/Vue) | **shadcn/ui** on Radix primitives + Tailwind, themed via CSS variables | Copy-in components, full ownership, themable design tokens | MIT | shadcn-ui/ui 130.8k★ (shadcn@4.24.1, 2026-12-04); radix-ui/primitives 19.8k★ [V] | ui.shadcn.com/docs/theming [V] |
| Web app, want batteries included | **Mantine** (or MUI themed via its design tokens) | Complete component set + hooks, one theme object | MIT | mantinedev/mantine 32.1k★ (2026-12-15); mui/material-ui 99.5k★ v9.6.0 (2026-11-23) [V] | mantine.dev/theming/theming-context/ ; mui.com/material-ui/customization/theming/ [V] |
| Simple static page / landing page | **Pico CSS** (semantic HTML, classless) — alt: Water.css, Bulma | No JS, no build step; theme by overriding Pico's CSS variables | MIT | picocss/pico 16.8k★ v2.1.1; jgthms/bulma 50.0k★ 1.0.4 [V] | picocss.com/docs [V] |
| Linux desktop (GNOME) | **libadwaita / GTK4** with Adwaita widgets | Native look, HIG-compliant by default | LGPL-2.1 | GNOME/libadwaita 125★ (active 2026-12-16) [V] | gnome.pages.gitlab.gnome.org/libadwaita/doc/ [V] |
| Android | **Jetpack Compose + Material 3** theme | Material You theming from brand colour | Apache-2.0 | material-components-android 17.5k★ (2026-12-14) [V] | m3.material.io/develop/android/jetpack-compose [V] |
| iOS / macOS | **SwiftUI** | Native, system appearance free | Apple SDK license | developer.apple.com/documentation/swiftui [V] | developer.apple.com/documentation/swiftui [V] |
| Slides / docs site | Reveal.js or Marp for slides; VitePress/MkDocs for docs | Markdown-first, versionable | MIT | hakimel/reveal.js 72.8k★; marp-team/marp-cli 4.0k★ [V] | revealjs.com; marp.app [V] |

## Minimal themed examples (from official docs)

```html
<!-- Static page: Pico CSS, themed with brand tokens (official theming docs).
     GOTCHA: Pico 2 declares its tokens on :root:not([data-theme=dark]),
     [data-theme=light] — specificity (0,2,0) beats a plain :root override,
     which is then silently ignored (page stays default blue/white).
     Either set <html data-theme="light"> and use the same selector, or copy
     the selector exactly as below. -->
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@picocss/pico@2/css/pico.min.css">
<style>
  :root:not([data-theme=dark]), [data-theme=light] {
    --pico-primary: #1F4D3A;            /* brand logo green */
    --pico-primary-background: #1F4D3A;
    --pico-background-color: #FAF6EF;  /* brand paper */
    --pico-color: #22271F;              /* brand ink */
    --pico-font-family: "Public Sans", sans-serif;
  }
  h1, h2, h3 { --pico-font-family: "Fraunces", serif; }  /* brand display face */
</style>
<main class="container"><h1>Fernwood</h1><p>One shared list per household.</p></main>
```
```tsx
// Web app: shadcn/ui theme = CSS variables in globals.css (ui.shadcn.com/docs/theming)
:root {
  --background: 48 33% 97%;   /* #FAF6EF */
  --primary: 152 45% 21%;     /* #1F4D3A */
  --font-display: "Fraunces", serif;
}
```
```tsx
// Mantine: one theme object (mantine.dev theming docs)
const theme = createTheme({
  colors: { brand: ["#FAF6EF", "#…", "#1F4D3A", "#…"] },
  fontFamily: "Public Sans, sans-serif",
  headings: { fontFamily: "Fraunces, serif" },
  primaryColor: "brand",
});
<MantineProvider theme={theme}>…</MantineProvider>
```
```kotlin
// Android Compose Material 3: brand colour → dynamic/static color scheme
val FernwoodColors = lightColorScheme(
    primary = Color(0xFF1F4D3A), background = Color(0xFFFAF6EF))
MaterialTheme(colorScheme = FernwoodColors) { … }
```

## How to theme (the anti-"AI look" step)

1. Take colour, font, spacing and radius tokens from the brand assets (brand.md, logo file, existing app) — not from the framework default.
2. Set them once at the framework's token layer — and at the exact selector the framework uses (see gotchas below; a plain `:root` override loses to a higher-specificity library selector and is silently dropped).
3. Never leave stock defaults visible (default blue, Inter/Roboto, default radius/shadows = the template look).
4. Custom CSS beyond token overrides is a smell — delete it instead of growing it.
5. Verify the RENDER, not the source: open the page in a headless browser and read the computed styles (3-line check, devtools console or a probe script):

```js
// 3-line computed-style check — values must be the brand's, not the library default:
const b = getComputedStyle(document.body), btn = getComputedStyle(document.querySelector('a[role=button],button,[role=button]'));
console.log('bg:', b.backgroundColor, '| button:', btn.backgroundColor, '| h1 font:', getComputedStyle(document.querySelector('h1')).fontFamily);
console.log('font actually loaded:', document.fonts.check('600 16px Fraunces'), document.fonts.check('16px "Public Sans"'));
```

## Per-framework theming method and known gotcha (official docs)

| Framework | Theme where (exact) | Known gotcha |
|---|---|---|
| **Pico CSS 2** | Override the token vars on `:root:not([data-theme=dark]), [data-theme=light]`, or set `<html data-theme="light">` and use that same selector | A plain `:root { --pico-primary: … }` override has lower specificity than Pico's own selector and is silently ignored — the page renders with default blue/white even though the hex is in your source. Verify via computed style. (picocss.com/docs) |
| **Bootstrap 5.3** | Global vars on `:root` (`--bs-primary`, `--bs-body-bg`, `--bs-body-color`, `--bs-body-font-family`, `--bs-font-sans`); per-component vars on the component class | `.btn-primary` & friends declare their own `--bs-btn-bg: #0d6efd` on the class, so overriding `--bs-primary` on `:root` recolors text/links but leaves buttons blue. Override `--bs-btn-bg`/`--bs-btn-hover-bg` on `.btn-primary` too, or change the Sass `$primary` at build. (getbootstrap.com/docs/5.3/customize/css-variables) |
| **shadcn/ui + Tailwind v4** | Raw tokens in `:root` in globals.css, then map them into Tailwind's theme namespace: `@theme inline { --color-primary: var(--primary); --color-background: var(--background); --font-display: var(--font-display); }` | Without the `@theme inline` mapping, `bg-primary`/`text-primary` utilities do not exist and components silently fall back to defaults; in v4 also drop the old hsl() wrappers (values are raw). (ui.shadcn.com/docs/theming, tailwindcss.com/docs/colors) |
| **Mantine** | One `createTheme({ colors, fontFamily, headings, primaryColor })` object in `<MantineProvider theme={theme}>`; it generates the `--mantine-color-*` / `--mantine-font-family` CSS variables | The generated variant variables only reach components that read them: an explicit `color="blue"` prop or a hardcoded `sx` value does not follow `primaryColor` — change those call sites too. (mantine.dev/theming) |
| **MUI** | `createTheme({ palette: { primary: { main } }, typography })` + `<ThemeProvider>`; or `cssVariables: true` and override `--mui-palette-primary-main` on `:root` | Components with hardcoded colors or emotion styles with literal values do not pick up the palette; with `cssVariables: true`, component-level generated styles can still win over a `:root` var — check the computed style. (mui.com/material-ui/customization/theming, /css-theme-variables) |

## Existing skill for de-slopping a UI
- **unslop** (github.com/heydamir/unslop, CC-BY-4.0, 30.9k stars): Claude Code / Codex / Antigravity skill that redesigns AI-looking UI pass by pass in any of these frameworks. Install commands in `references/no-slop-ui.md` section 0.

## Edge uses (non-obvious builds, 2025-2026)

- Internal tools/dashboards — Mantine/MUI data tables beat hand-rolled grids [U].
- Email HTML — frameworks don't apply; use table-based templates (MJML) [U].
- Web components without a JS framework — Lit (BSD-3-Clause, lit/lit 21.9k★ [V]) + Shoelace (MIT) [U].
- Terminal UI — Textual (Python, MIT) or Rich [U].

## When NOT to use a framework

- The platform already mandates one (native iOS/Android/desktop) — use the platform kit, don't wrap it in a webview.
- A single static page with no components and no brand system — Pico-class minimal CSS is enough; don't pull in React + Tailwind for one hero.
- Existing project with a framework — always extend that one; a second framework is the bug, not the fix.

---
*[V] = verified 2026-12-16 via api.github.com (stars, license, last push / latest release tag) and the official docs linked. [U] = secondhand; re-verify before quoting.*
