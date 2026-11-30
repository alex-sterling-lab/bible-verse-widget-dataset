# Short Bible verses that fit a phone widget

An open dataset of **767 short verses (World English Bible, public domain)** that fit an iPhone widget without being cut off, plus the design rules we use for the widget (margins, Literata type, contrast).

This is the data and the design notes behind [Bible Verse Widget](https://versling.com/), a quiet daily-verse widget for the iPhone Home Screen and Lock Screen: no account, no ads, no clutter. [Get it on the App Store](https://apps.apple.com/app/id6835112106). (The app's source code is not part of this repo.)

## What is inside

| Path | What | License |
|------|------|---------|
| `data/verses-web.json`, `data/verses-web.csv` | 767 verses: reference, theme, text, length, and whether it fits a small widget / medium widget / Lock Screen rectangle | CC0 |
| `data/themes.json` | 8 themes: Comfort, Anxiety, Gratitude, Family, Work, Forgiveness, Hope, Faith | CC0 |
| `data/SOURCES.md` | where the text comes from and its license terms | - |
| `docs/widget-design-guide.md` | widget sizes, padding, Literata sizes, contrast math for text on photos | MIT |
| `scripts/check_fit.py` | measures whether any text fits a widget family (needs Pillow and a Literata .ttf) | MIT |
| `scripts/validate_dataset.py` | sanity checks for the dataset | MIT |

## Dataset fields

`ref`, `book`, `chapter`, `verse`, `theme`, `text`, `chars`, `fits_small`, `fits_medium`, `fits_lock`, `translation` (always `WEB`).

- 765 of 767 verses fit the small widget, all 767 fit the medium widget and the Lock Screen rectangle.
- Verse length: 35 to 152 characters (average about 97).
- Fit flags are an estimate from font metrics (Literata, greedy word wrap), not a render on a device.

## Use it

```python
import json
verses = json.load(open("data/verses-web.json"))
short = [v for v in verses if v["fits_small"] and v["theme"] == "hope"]
```

## Licenses

- `data/`: CC0 1.0 (`LICENSE-DATA`). The Bible text is the World English Bible, public domain; "World English Bible" is a trademark of eBible.org, so do not edit the text and keep the name (details in `data/SOURCES.md`).
- `docs/` and `scripts/`: MIT (`LICENSE-CODE`).

No tracking, no API keys, no personal data in this repo.
