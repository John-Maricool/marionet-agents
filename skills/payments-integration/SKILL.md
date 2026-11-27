---
name: payments-integration
description: Safe card and bank payments with Paystack, Flutterwave and Stripe across mobile apps and backends — server-side initialisation, verification, webhook signatures, amounts and currency units, idempotency, refunds and test mode. Use for any feature that takes or refunds money.
---

# Payments integration (Paystack, Flutterwave, Stripe)

Provider APIs change. Check the provider's current documentation and the API version your account uses before coding; the rules below are the stable part.

## The safe flow (all providers)
1. **App** asks **your server** to start a payment for an order ID. The app never sends the price; the server reads it from the order.
2. **Server** initialises the transaction with the provider using the **secret key** (server only) and a unique **reference** tied to the order.
3. **App** completes payment with the provider's checkout or SDK (public/publishable key only).
4. **Server** confirms the result: verify the transaction by reference with the provider's API **and/or** receive a signed webhook.
5. **Server** marks the order paid only if status is successful **and** amount and currency match the order. The app then shows success.

The app's SDK callback alone never marks an order paid: it can be faked or interrupted.

## Amounts and currency
- **Paystack:** amounts in the **subunit** (kobo for NGN): ₦2,500 is sent as `250000`.
- **Stripe:** amounts in the **smallest currency unit** (cents, kobo).
- **Flutterwave (v3 API):** amounts in the **main unit** (₦2,500 is `2500`). Confirm for the API version you use.
- Store money as integers in the smallest unit in your own database, with an ISO currency code. Convert only at the provider boundary.

## Webhooks
- **Paystack:** verify the `x-paystack-signature` header: HMAC-SHA512 of the raw request body using your secret key.
- **Flutterwave (v3):** compare the `verif-hash` header with the secret hash you set in the dashboard; then still verify the transaction by ID through the API.
- **Stripe:** verify the `Stripe-Signature` header with the endpoint's signing secret using the official SDK (`constructEvent`), on the raw body.
- Respond 200 quickly; do slow work in a background job.
- Never log full webhook headers or secrets.

## Idempotency
- Webhooks and retries can arrive more than once. Process each provider event or reference once (store processed IDs; unique constraint).
- Use idempotency keys when creating charges or refunds where the provider supports them (Stripe does).

## In the app
- Disable the Pay button after the first tap; show a "processing" state until the server confirms.
- Handle: success, failure, cancelled, network lost mid-payment (re-check with the server by reference), and app killed during payment.
- Only public/publishable keys in the app. Secret keys only on the server, from environment variables or a secret manager.

## Refunds and disputes
- Refunds are created by the server, with an approval step for amounts above a threshold. Record who approved and why.
- Keep provider references on every order for support and reconciliation.

## Testing
- Use test mode keys and the provider's test cards and bank details. Never test with real cards.
- Test cases: success, decline, insufficient funds, abandoned checkout, duplicate webhook, forged webhook (bad signature), amount mismatch, network loss after payment.

## Compliance notes
- Use the provider's hosted checkout or SDK so card data never touches your servers; this keeps PCI DSS scope small.
- In-app digital goods on iOS and Android may require the stores' own billing; physical goods and services can use these providers. Check store rules for the product type.

## Review checklist
- [ ] Price decided by the server, not the app
- [ ] Verification or signed webhook before marking paid; amount and currency matched
- [ ] Webhook signature verified on the raw body
- [ ] Duplicate events have no extra effect
- [ ] Correct amount unit for the provider
- [ ] Secret keys only on the server; test mode in development
