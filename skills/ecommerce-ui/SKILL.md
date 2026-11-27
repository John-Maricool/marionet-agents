---
name: ecommerce-ui
description: UI and UX patterns for e-commerce, food delivery and marketplace apps — catalogue, product pages, cart, checkout, delivery addresses, order tracking, and the customer, vendor and rider apps of a marketplace. Use when designing or building shopping, ordering or delivery products.
---

# E-commerce and marketplace UI

## Browsing
- Search first: search bar visible on the home screen, with recent and suggested searches.
- Product cards: image, name (two lines max), price, key badge (discount, fast delivery). Consistent image ratio.
- Filters and sort that show the number of results; filters stay applied when returning from a product.

## Product page
- Large images with swipe; price and main action above the fold.
- Options (size, colour, add-ons) with unavailable options shown as disabled, not hidden.
- Delivery estimate and fee as early as possible; reviews summary with real counts.
- Sticky "Add to cart" on long pages.

## Cart
- Editable quantities, item removal with undo, and a running total including fees.
- Show savings and minimum order rules clearly; never surprise fees at the last step.

## Checkout
- Guest checkout or fast sign-in; as few steps as possible (address, delivery option, payment, review).
- **Addresses for Nigeria and similar markets:** free-text address plus **landmark** and phone number; map pin for riders; saved addresses.
- Order review shows items, delivery address, fee, total and payment method before paying.
- Payment through the provider's checkout; disable Pay after the first tap; clear processing state.

## After ordering
- Confirmation with order number and what happens next.
- Tracking timeline: confirmed, preparing, picked up, on the way (live map where available), delivered.
- Easy reorder, receipt, and help with a specific order.

## Marketplace apps (customer, vendor, rider)
- **Customer:** discover, order, pay, track, rate.
- **Vendor:** incoming orders with sound alert and accept/reject timer, menu or stock management with out-of-stock toggles, payout history.
- **Rider:** large touch targets and high contrast for outdoor use, one-tap status updates, navigation hand-off to maps, earnings; works with poor network.
- Shared design system across the apps, with each app's main action optimised for its user.

## Trust and conversion
- Clear return or refund policy near the Pay button; real reviews only.
- Empty states that suggest what to do next (popular items, reorder).

## Checklist
- [ ] Fees visible before checkout, no surprises
- [ ] Address with landmark and phone; map pin for delivery
- [ ] Every order state designed, including cancelled and failed payment
- [ ] Vendor and rider apps usable one-handed, outdoors, on slow networks
