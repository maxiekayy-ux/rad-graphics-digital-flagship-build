// Rad Graphics store settings. Edit this one file, then re-upload the site.
// storeUrl is the ONE place the store address lives. When the store gets its own domain, change it here.
// A tee gets a working Buy button only when onSale is true, meaning it exists and is Active in the Shopify store.
// The buy link is storeUrl + "/products/" + the tee's handle (the handle matches the slug below).
// currency must match what the store charges today. Change it here, with the "from" prices, when the store currency changes.
// from: the lowest price in that currency (a number). Leave it out or set null to show no price.
window.RAD_STORE = {
  // Newsletter: paste the form address ("action" URL) from your email provider's signup form.
  // emailField is the name that provider uses for the email box (often "email", "EMAIL" or "email_address").
  // While action is empty the signup box stays hidden.
  newsletter: { action: "", emailField: "email" },
  storeUrl: "https://1iwrv9-w1.myshopify.com",
  productPath: "/products/",
  currency: "TWD",
  products: {
    "after-dark-sounds-better-tee": { onSale: false },
    "bad-influence-club-tee": { onSale: false },
    "bad-odds-tee": { onSale: false },
    "christmas-vibes-truck-tee": { onSale: false },
    "class-is-perched-tee": { onSale: true, from: 1060 },
    "donkey-tee": { onSale: false },
    "i-can-handle-it-tee": { onSale: false },
    "merry-christmas-checkerboard-santa-tee": { onSale: false },
    "merry-christmas-peace-santa-tee": { onSale: false },
    "merry-christmas-santa-tee": { onSale: false },
    "merry-christmas-sparkle-santa-tee": { onSale: false },
    "moth-tee": { onSale: false },
    "nothing-to-see-here-tee": { onSale: false },
    "peace-wasnt-available-tee": { onSale: false },
    "seems-fine-tee": { onSale: false },
    "stag-beetle-tee": { onSale: false },
  }
};
