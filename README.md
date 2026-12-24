# AnyLabel Legal

Support, privacy and terms pages for the **AnyLabel** app for iPhone and Mac, which prints labels on the label printer
people already own, over Bluetooth, AirPrint or, on a Mac, a printer set up there.

- **Support:** <https://hadicuet.github.io/anylabel-legal/>
- **Privacy Policy:** <https://hadicuet.github.io/anylabel-legal/privacy.html>
- **Terms of Use:** <https://hadicuet.github.io/anylabel-legal/terms.html>
- [`support.md`](support.md), [`privacy-policy.md`](privacy-policy.md) and [`terms-of-use.md`](terms-of-use.md) are the
  Markdown sources; `index.html`, `privacy.html` and `terms.html` are the hosted pages, built from them with
  `python3 build.py`. Change a source, then build and commit both.

The app links `privacy.html` and `terms.html` by name, so keep those file names. The privacy policy has to match what
the app sends in its failure reports (`docs/2026-12-21-failure-logs.md` in the AnyLabel repo): change both together.

Hosted with GitHub Pages (served from the repository root). Maintained by Abdullah Al Hadi (Mukashi). Contact:
mukashi.dev@gmail.com
