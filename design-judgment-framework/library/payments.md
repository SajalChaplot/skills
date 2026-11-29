# Payments

Payment flows can require authentication, continue asynchronously or fail after a person has acted. People should be able to tell what happened and which next action is safe. These policy uses are inferences from the documented lifecycle.

## STRIPE-INTENT — Stripe Payment Intents

**Documented mechanism.** Payment Intents have a lifecycle with states for required action, processing, successful completion and cancellation. Failed attempts can require a new payment method. [Stripe documentation: How Payment Intents and Setup Intents work](https://docs.stripe.com/payments/paymentintents/lifecycle)

**Policy candidates.** Transaction state clarity and failure recovery. If a payment outcome is asynchronous, communicate processing and confirmed completion as distinct states. Show the available next action when authentication, retry or another payment method is required. Surface only differences that affect a person's next action. Check whether people correctly identify the outcome and avoid repeating the payment unnecessarily.

**Evidence boundary.** This source describes a technical state model. It does not prescribe a specific presentation or establish user comprehension. Source consulted 29 November 2026.
