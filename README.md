# Rad Graphics digital flagship build

A luxury-retro storefront for Rad Graphics: a static site, a small arcade, and a social content kit.
Buying always happens on the Shopify store (printed and shipped by Gelato). The site itself takes no payments. The store address and which tees are on sale live in `site/assets/site-config.js`.

## Layout

- `site/` is the deployable site (plain static HTML, CSS and JS). Drag this folder onto vercel.com/drop, then run `python3 set-domain.py https://your-domain` from inside it.
  - `site/assets/site-config.js` holds the product links and prices. Real values still need filling in.
  - `site/rad-world/match/` is Rad Match (4 rounds, Chill / Disco Rush / Daily Groove modes, golden pairs, jukebox).
  - `site/rad-club/` shows Rad Points, the sticker book, badges and the free wallpapers.
  - `site/LAUNCH-KIT.md` is the launch checklist.
- `social-kit/` holds posts, stories and short clips for each design, plus `CAPTIONS.md`.
- `tools/` holds the build, fix and audit scripts (Python and Playwright/axe checks) used to produce and verify the site. They have hard-coded paths from the original session and need adjusting to run elsewhere.

## Honest-storefront rules

- No prices or reviews are invented. Generated images are labelled illustrative.
- Rad Points have no cash value and are stored only in the visitor's browser.
- The newsletter form stays hidden until a provider is configured.

## Still to do (needs the owner)

Prices, deploy and domain, newsletter provider, social links, real fabric and size details, and real photos of a sample shirt.
