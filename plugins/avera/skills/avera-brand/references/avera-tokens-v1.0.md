# Avera Co design tokens v1.0 (CSS)

Copy of `Avera-Co-Website-Tokens-V1.0-2026-07-27.css` from Avera Co / 01 Brand on Google Drive. Do not edit here; update from the source file.

```css
:root {
  --avera-colour-onyx-500: #0f0f0f;
  --avera-colour-green-500: #01452c;
  --avera-colour-green-600: #013d27;
  --avera-colour-green-700: #013421;
  --avera-colour-gold-500: #e2c044;
  --avera-colour-silver-100: #e8e8e8;
  --avera-colour-silver-200: #d6d6d6;
  --avera-colour-silver-500: #a3a3a3;
  --avera-colour-white-50: #fefefe;
  --avera-colour-white-500: #f0f0f0;
  --avera-colour-surface-default: var(--avera-colour-white-500);
  --avera-colour-surface-elevated: var(--avera-colour-white-50);
  --avera-colour-surface-inverse: var(--avera-colour-onyx-500);
  --avera-colour-text-default: var(--avera-colour-onyx-500);
  --avera-colour-text-muted: #636363;
  --avera-colour-text-inverse: var(--avera-colour-white-500);
  --avera-colour-text-action: var(--avera-colour-green-500);
  --avera-colour-border-default: var(--avera-colour-silver-500);
  --avera-colour-border-subtle: var(--avera-colour-silver-200);
  --avera-colour-border-strong: var(--avera-colour-onyx-500);
  --avera-colour-action-primary: var(--avera-colour-green-500);
  --avera-colour-action-primary-hover: var(--avera-colour-green-600);
  --avera-colour-action-primary-active: var(--avera-colour-green-700);
  --avera-colour-action-on-primary: var(--avera-colour-white-500);
  --avera-colour-focus-ring: var(--avera-colour-green-500);

  --avera-font-display: "Poppins", Arial, sans-serif;
  --avera-font-editorial: "Maitree", Georgia, serif;
  --avera-font-body: "Oxygen", Arial, sans-serif;
  --avera-weight-regular: 400;
  --avera-weight-semibold: 600;
  --avera-weight-bold: 700;
  --avera-type-display-size: clamp(2.75rem, 2.33rem + 2.08vw, 3.5rem);
  --avera-type-h1-size: clamp(2.25rem, 2rem + 1.25vw, 2.75rem);
  --avera-type-h2-size: clamp(1.75rem, 1.5625rem + 0.9375vw, 2.125rem);
  --avera-type-h3-size: clamp(1.375rem, 1.3125rem + 0.3125vw, 1.5rem);
  --avera-type-body-large-size: 1.125rem;
  --avera-type-body-size: 1rem;
  --avera-type-small-size: 0.875rem;

  --avera-space-1: 4px; --avera-space-2: 8px; --avera-space-3: 12px; --avera-space-4: 16px;
  --avera-space-6: 24px; --avera-space-8: 32px; --avera-space-12: 48px; --avera-space-16: 64px; --avera-space-24: 96px;
  --avera-radius-small: 4px; --avera-radius-medium: 6px; --avera-radius-large: 12px; --avera-radius-pill: 999px;
  --avera-shadow-raised: 0 4px 16px rgb(15 15 15 / 12%);
  --avera-shadow-overlay: 0 12px 32px rgb(15 15 15 / 16%);
  --avera-container-max: 1200px;
  --avera-text-measure-min: 55ch; --avera-text-measure-max: 75ch;
  --avera-control-min-height: 44px;
  --avera-motion-short: 150ms; --avera-motion-moderate: 250ms;
  --avera-ease-standard: cubic-bezier(0.2, 0, 0, 1);
}
@media (prefers-reduced-motion: reduce) { :root { --avera-motion-short: 0ms; --avera-motion-moderate: 0ms; } }
```
