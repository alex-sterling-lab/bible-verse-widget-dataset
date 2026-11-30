# Widget design guide

Rules behind a verse widget that stays readable and never cuts a verse mid-sentence. Numbers are the ones we ship with; they are starting points, not law.

## 1. Sizes and margins (iOS, points)

| Family | Size (pt) | Our padding | Text box (after 8% safety) | Notes |
|--------|-----------|-------------|----------------------------|-------|
| Small (Home) | 155 x 155 | 12 | ~125 wide x 112 high | 19 pt of height reserved for the reference line |
| Medium (Home) | 329 x 155 | 12 | ~285 wide x 112 high | same reserve |
| Lock Screen, rectangular | 172 x 76 | 0 | ~158 wide x 76 high | reference not shown, one tint colour only |

**Margins matter more than font size.** The system default content margin (16 pt per side) leaves only about 11% of a short-verse corpus fitting the small widget. Turning default margins off and using 12 pt padding raised that to about 85% (measured with `scripts/check_fit.py`). In the WidgetKit-style setup this means `contentMarginsDisabled` plus your own padding.

## 2. Type

- Verse: **Literata Regular** (serif, designed for long reading on screens; OFL license).
- Sizes: small 13 pt, medium 14 pt, Lock Screen 12 pt.
- Line limit: 7 lines (home), 5 lines (Lock Screen).
- Shrink instead of ellipsis: allow scale down to 0.85 (home) / 0.92 (Lock Screen). Effective size should not fall below about 11 pt.
- Reference: Literata Medium, 10 pt, UPPERCASE, letter-spacing 0.6, in warm brass `#C9A25E` (home only).
- Line height: about 1.3 x font size for the serif.
- Never ellipsize a verse: pick verses that fit (`fits_small`, `fits_lock` flags) rather than truncating.

## 3. Contrast for text on photos

Target for body text: WCAG AA, **4.5 : 1**. Photos vary, so put a dark scrim (`#0C1014`, RGB 12,16,20) between photo and text and choose its opacity per photo, not globally.

Procedure: take the 99th percentile brightness of the photo, find the lowest scrim opacity that gives white text 4.5 : 1, and store it per photo. Computed minimums for white text (sRGB grey level of the brightest area):

| Photo brightest area (0-255) | Min scrim opacity for 4.5 : 1 |
|------------------------------|-------------------------------|
| 60 to 100 | 0 |
| 140 | 0.18 |
| 180 | 0.38 |
| 220 | 0.50 |
| 255 (pure white sky) | 0.57 |

Practical range we use: 0.10 to 0.60 (night skies low, sunlit scenes high). Re-compute after replacing any photo.

Gradient: lighter at the top (the base opacity), denser at the bottom (+0.18, capped at 0.92) where the reference sits.

Honest caveat: the brass reference (`#C9A25E`, 10 pt) reaches about 4 : 1 over the densest case and about 4.1 : 1 on mid-brightness photos, slightly under AA for small text. If you need strict AA on the reference, use white or increase the bottom scrim.

## 4. Content rules

- One verse, no commentary, no promises about outcomes.
- Prefer a verse that is a complete thought in under about 150 characters.
- The same verse for everyone on a given date, with the same background every time that verse appears.
- No network calls from the widget; the app pushes a timeline.

## 5. Checking your own text

```bash
pip install Pillow
python scripts/check_fit.py --font Literata-Regular.ttf --text "The LORD is my shepherd; I shall lack nothing."
python scripts/check_fit.py --font Literata-Regular.ttf --json data/verses-web.json
```
