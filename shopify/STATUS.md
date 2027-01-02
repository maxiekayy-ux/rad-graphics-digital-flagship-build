# Shopify store status (written overnight, 28 Dec 2026)

## Done
- 21 tees created as DRAFT products (price 0.00, one default variant, mockup photos with "illustrative mockup" alt text).
- Theme (Horizon) restyled: cream / near-black / burnt orange, Archivo + IBM Plex Mono, square corners.
- Home page rebuilt to follow the site: statement hero, "Printed to order" strip, two image-led sections.
- First restyle was published to the live theme. The home page rebuild is committed but NOT yet published.

## Waiting on Maxine
- A Shopify permission prompt was left unanswered, so the banner/footer wording edit did not run:
  banner still reads "Welcome to our store"; footer signup still says "Join our email list / Get exclusive deals...".
- Publish the committed home page (needs a yes).
- Real prices, and the sizes/colours Gelato offers, before activating any tee.
- Store name ("My Store") and currency (currently TWD, wanted USD) are set in Shopify admin settings.
- Pick a plan, set up payments, add the Gelato app. Order one sample.
- Save the preview store to a Shopify account if it is still a preview.

## Not done on purpose
- No products activated (they would show 0.00).
- Nothing posted, paid for or published overnight.

## Site (this repo)
- Rad Club now shows the Daily Groove streak.

## Update 29 Dec
- Hero now uses the stag beetle + moth artwork (desktop and mobile checked).
- Banner and footer wording fixed.
- Main menu changed to Shop / Contact (store data, live immediately).
- Placeholder tee lists removed from cart and 404 pages (re-add once products are active).
- All theme changes above are committed but NOT published.
- Product pages not visually checked: draft products cannot be previewed.

## Update 2 Jan 2027
Store (read from Shopify on 2 Jan):
- Gelato is connected. Class Is Perched Tee arrived from Gelato: Active, 23 variants, NT$1,060 to NT$1,390.
- The 21 older tees are still drafts at price 0. Nine more tees exist in Gelato but are not in Shopify yet.
- Store is still named "My Store" and charges in TWD. Payments and the store password are unverified.

Website (this repo, merged to main, not deployed):
- The store address is one setting: `site/assets/site-config.js` (`storeUrl`, `currency`).
- Only tees marked `onSale: true` there get a working Buy button, and only Class Is Perched Tee is marked. Every other tee shows "Coming soon".
- Dashery links and wording removed. Class Is Perched Tee has its own page and shop card, with "From NT$1,060" from the config.
- The new logo is merged (favicon and header mark).

To put the next tee on sale: publish it from Gelato to Shopify, then set `onSale: true` and `from` for it in the config and add its page.

Waiting on Maxine: rename the store and switch to USD, payments, remove the store password, refund/shipping/terms policies, then a domain for the site.
