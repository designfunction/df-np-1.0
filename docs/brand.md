# Brand

Fill this in from the company's public website. It's public, so keep it to what's already public. Call the company **NP** in this repo.

The current theme is in `theme/tweakcn.css` (exported from tweakcn). Colours below are what it uses now.

## Colours mapped to shadcn tokens
| Token | Used for | Brand colour | Value now (light) |
| --- | --- | --- | --- |
| `--primary` | Main buttons, links, active states | Brand violet | `oklch(0.4985 0.2702 279.48)` |
| `--primary-foreground` | Text on primary | White | `oklch(0.985 0 0)` |
| `--secondary` | Secondary buttons | | `oklch(0.97 0 0)` |
| `--accent` | Hover and selected rows | | `oklch(0.97 0 0)` |
| `--muted` / `--muted-foreground` | Quiet backgrounds, helper text | | `oklch(0.97 0 0)` / `oklch(0.556 0 0)` |
| `--destructive` | Errors, delete | | `oklch(0.577 0.245 27.33)` |
| `--border`, `--input` | Lines and field borders | | `oklch(0.922 0 0)` |
| `--ring` | Focus ring | | `oklch(0.708 0 0)` |
| `--chart-1` … `--chart-5` | Data series, in order | Blue ramp | `0.81/0.10/252` → `0.42/0.18/266` |

Notes: in dark mode this theme uses a light grey primary, not violet.

## Type
- Sans (UI): **Montserrat**
- Serif (headlines, optional): **Playfair Display**
- Mono: system monospace
- Sizes: Tailwind scale. Page title `text-2xl font-semibold`, card title `font-semibold`, body `text-sm`.

## Radius
`--radius: 0.625rem` (10px). Buttons and inputs use `radius - 2px`.

## Tone of voice
_From the website: three adjectives, and words they use or avoid._
- Plain, confident, specific. UK English.
- Say what happened and what to do next.

## UI copy examples
| Situation | Copy |
| --- | --- |
| Empty list | "No companies yet. Add one to start tracking." |
| Success toast | "Report saved." |
| Error | "We couldn't load the data. Try again." |
| Destructive confirm | "Delete this view? You can't undo this." |
| Button | Verb first: "Export report", not "Report export" |

## Imagery
_Photography or illustration? Icon style (Lucide, 2px stroke)? Use of data visualisation?_

---

## Building the theme in tweakcn (10 minutes)
1. Open https://tweakcn.com/editor/theme and start from "Default" or the closest preset.
2. **Colours tab:** set Primary to the main brand colour and Primary foreground to white or black, whichever passes contrast. Set Ring to the primary or a lighter tint.
3. Keep Background, Card and Popover white (light) and near-black (dark) unless the brand clearly uses a tint. Keep Muted, Accent and Secondary as soft neutrals.
4. Set Chart 1 to 5 as a ramp or a set of the brand's data colours.
5. **Typography tab:** pick the brand's font, or the closest Google Font.
6. **Other tab:** set Radius (0 for sharp, 0.5rem for soft, 1rem for round).
7. Check dark mode with the toggle at the top.
8. Click **Code**, choose **Tailwind v4** and **oklch**, and copy.
9. Paste it into `theme/tweakcn.css`, replacing everything, and ask Claude to run `/apply-theme`.
