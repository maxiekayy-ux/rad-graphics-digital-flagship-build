// Rad Graphics store settings. Edit this one file, then re-upload the site.
// storeUrl is the ONE place the store address lives. When the store gets its own domain, change it here.
// A tee gets a working Buy button only when onSale is true, meaning it exists and is Active in the Shopify store.
// The buy link is storeUrl + "/products/" + the tee's handle (the handle matches the slug below).
// price: leave "" to show no price. Prices come from the store and may change (the store currency is not final).
window.RAD_STORE = {
  // Newsletter: paste the form address ("action" URL) from your email provider's signup form.
  // emailField is the name that provider uses for the email box (often "email", "EMAIL" or "email_address").
  // While action is empty the signup box stays hidden.
  newsletter: { action: "", emailField: "email" },
  storeUrl: "https://1iwrv9-w1.myshopify.com",
  productPath: "/products/",
  products: {
    "after-dark-sounds-better-tee": { onSale: false, price: "" },
    "bad-influence-club-tee": { onSale: false, price: "" },
    "bad-odds-tee": { onSale: false, price: "" },
    "christmas-vibes-truck-tee": { onSale: false, price: "" },
    "class-is-perched-tee": { onSale: true, price: "" },
    "donkey-tee": { onSale: false, price: "" },
    "i-can-handle-it-tee": { onSale: false, price: "" },
    "merry-christmas-checkerboard-santa-tee": { onSale: false, price: "" },
    "merry-christmas-peace-santa-tee": { onSale: false, price: "" },
    "merry-christmas-santa-tee": { onSale: false, price: "" },
    "merry-christmas-sparkle-santa-tee": { onSale: false, price: "" },
    "moth-tee": { onSale: false, price: "" },
    "nothing-to-see-here-tee": { onSale: false, price: "" },
    "peace-wasnt-available-tee": { onSale: false, price: "" },
    "seems-fine-tee": { onSale: false, price: "" },
    "stag-beetle-tee": { onSale: false, price: "" },
  }
};
