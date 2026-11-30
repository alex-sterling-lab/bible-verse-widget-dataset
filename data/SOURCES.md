# Sources and licenses

## Bible text: World English Bible (WEB), 2020 stable text edition

- Source: eBible.org, `engwebp_vpl` (verse-per-line plain text), https://eBible.org/web/ and https://WorldEnglish.Bible
- Status: **Public Domain**. The WEB publisher states: "You may copy, publish, proclaim, distribute, redistribute, sell, give away, quote, memorize, read publicly, broadcast, transmit, share, back up, post on the Internet, print, reproduce, preach, teach from, and use the World English Bible as much as you want."
- Condition from the publisher: if you CHANGE the actual text, do not call the result "World English Bible". "World English Bible" is a trademark of eBible.org. The texts in this repo were checked character by character against the source and are unmodified. If you edit them, rename the translation.

## King James Version (KJV)

Not included in the dataset. The KJV is in the Public Domain in the US and most countries, but in the United Kingdom it is under a perpetual Crown patent (Cambridge University Press, Oxford University Press, Collins). To keep the repo free of that caveat, only WEB is shipped.

## What is original here (CC0)

The selection of verses, the 8 theme labels (Comfort, Anxiety, Gratitude, Family, Work, Forgiveness, Hope, Faith) and the `fits_*` flags. The flags come from `scripts/check_fit.py` (Literata metrics, see docs/widget-design-guide.md).

## Fonts

Literata is licensed under the SIL Open Font License 1.1 (https://fonts.google.com/specimen/Literata). It is not redistributed in this repo.
