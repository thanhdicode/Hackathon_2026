# Hero Demo Specification

## Demo application

A local Next.js checkout application with seeded catalog data and a Node API. The defect: applying a valid voucher displays a discounted line item but submits the pre-discount total because the checkout handler reads stale state.

## Exact flow

1. Load authorized repository at defective commit.
2. Build and start the app in a disposable environment.
3. Create persona: first-time budget-conscious buyer.
4. Open browser and add a product to cart.
5. Apply voucher and observe displayed discount.
6. Submit checkout and capture incorrect charged total.
7. Freeze screenshot, DOM, network request, console, and trace evidence.
8. Generate deterministic Playwright reproduction that fails on total mismatch.
9. Rank source candidates and show causal path to `CheckoutForm`/pricing handler.
10. Patch the stale-state access in the approved file.
11. Rebuild from a clean workspace.
12. Replay the same journey with the independent verifier.
13. Show green assertion, before/after totals, code diff, trace, and verdict.

## Target timing

- Discovery and reproduction: 45–60 seconds.
- Localization and patch: 30–45 seconds.
- Rebuild and verification: 30–45 seconds.
- Explanation: 30 seconds.

## Failure recovery

A reset script restores the defective commit and seed data. If exploratory discovery fails, a preapproved journey definition starts the same real browser flow. If model APIs fail, the deterministic reproduction, stored evidence, localizer output, patch, and clean replay remain demonstrable. A complete recorded run is available as backup.

## Judge-facing explanation

“This is not a chatbot response. The system controlled a browser, captured a failing network payload, created a deterministic reproduction, traced the symptom to source, modified a disposable repository, rebuilt it, and independently replayed the original journey.”
