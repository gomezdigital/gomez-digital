# GD09 — Botswana Payment Provider Readiness

**Status:** Research completed; provider onboarding and transaction tests not started  
**Research date:** 15 December 2026  
**Repository:** `gomezdigital/gomez-digital`  
**Working branch:** `gomez-digital-2.0-foundation`

## 1. Purpose

Identify plausible ways for Gomez Digital to accept payments for an original digital product while based in Botswana. This is a desk-research record, not a provider approval, legal opinion, account verification or recommendation to activate checkout.

**Current operating constraints:** zero-startup-budget, no paid subscriptions or setup, no domain purchase, and no production checkout until all release gates are verified.

## 2. Candidate routes

### A. Gumroad — strongest first candidate for a digital product

**What official documentation currently says**
- Botswana is listed for direct bank payouts in Botswana pula (BWP).
- The standard minimum payout balance is US$100; the help page notes higher local minimums only where explicitly shown in the country table. Botswana is listed as BWP without a higher local minimum.
- Bank payouts are made to a local bank account in local currency; Gumroad says bank transfers can take 2–7 business days.
- Weekly, monthly and quarterly payouts have a minimum seven-day holding period for sales.
- Gumroad requires identity and payout verification. Its payout settings say users aged 18 or older complete the settings themselves. It allows an individual account for someone operating under their own name or without business registration documents; a business account requires business registration documents.
- Gumroad's help page says it does not pay creators through Payoneer or Wise.

**Implication:** This is the clearest documented route found for a Botswana-based creator selling a digital download. It may allow an individual creator account, but the actual account must pass Gumroad/processor verification. The US$100 minimum means small early sales may remain unpaid until the threshold is reached.

**Still verify before relying on it**
1. Complete eligibility and identity checks using truthful Botswana details.
2. Confirm the user's own bank account is accepted for BWP payouts.
3. Check the live fee schedule, refund/chargeback rules and any product restrictions.
4. Confirm whether the product format and proposed licence are allowed.
5. Test a real low-value purchase and a refund only after the account is approved and the product is release-ready.

Official references:
- https://gumroad.com/help/article/13-getting-paid
- https://gumroad.com/help/article/260-your-payout-settings-page
- https://gumroad.com/help/article/223-payoneer-and-gumroad

### B. PayPal Business + FNB Botswana withdrawal

**What official documentation currently says**
- PayPal's Botswana business page advertises international payment acceptance, invoicing, payment links/buttons and checkout.
- FNB Botswana documents a PayPal withdrawal service for qualifying FNB customers. It says the service is exclusive to FNB customers in Botswana and requires an active, verified (KYC'd) FNB account belonging to the same individual or business.
- The FNB withdrawal page describes withdrawals from PayPal in US dollars into a qualifying FNB account.

**Implication:** This may be useful for international customers and payment links, but it depends on PayPal account features and an eligible FNB account. Do not assume any bank account can receive the withdrawal.

**Still verify before relying on it**
1. Confirm that a Botswana-registered PayPal Business account can create the intended checkout/payment-link product.
2. Confirm account limitations, supported currencies, transaction fees and currency conversion costs.
3. Confirm FNB eligibility, withdrawal fees, limits, processing times and the exact account requirements.
4. Ensure the PayPal and FNB account holder details match.
5. Test a payment and withdrawal before publishing checkout.

Official references:
- https://www.paypal.com/bw/business
- https://www.fnbwithdraw.com/ppaweb/pages/about/about-withdraw-service.xhtml
- https://www.paypal.com/bw/legalhub/paypal/useragreement-full

### C. Pata — local Botswana payment links and gateway

**What the provider currently advertises**
- Payment links for WhatsApp, email and social media.
- Online payment gateway and e-commerce integration.
- Mobile-money methods including Orange, Smega, MyZaka and POSO.
- Its published Starter plan advertises no monthly fee and 2.6% per transaction. The pricing page also displays other transaction rates, so the exact applicable fee for each payment method must be confirmed.

**Implication:** A promising local option, especially if customers pay in Botswana. However, the public pricing page does not establish that every applicant or business type will be approved, nor does it confirm all settlement and integration conditions for this specific use.

**Still verify before relying on it**
1. Ask whether an individual/sole proprietor without CIPA registration can onboard, and what documents are required.
2. Get written confirmation of fees for cards and each mobile-money method, including any VAT or other charges.
3. Confirm settlement bank, settlement timing, refunds, disputes, chargebacks and limits.
4. Confirm whether payment links can be used for digital downloads and what delivery workflow is permitted.
5. Confirm whether an API or hosted checkout can be used without putting secrets in the public GitHub Pages site.

Official references:
- https://www.pata.co.bw/online-payments
- https://www.pata.co.bw/pricing
- https://www.pata.co.bw/about

### D. Network (formerly DPO Pay) — local gateway alternative

Network's Botswana page advertises online payments, multi-currency collection, local payment methods, payment links and integrations. Its site lists a Botswana office in Gaborone. The provider announced a DPO Pay rebrand to Network across Botswana and other markets in 2026.

**Implication:** A credible local gateway to request a merchant quote from if Gumroad or Pata is unsuitable. Public pages reviewed did not establish a zero-cost onboarding arrangement or exact fees for this project.

Official references:
- https://dpogroup.com/online-payments/botswana/
- https://dpogroup.com/blog/dpo-pay-rebrand-2026/

## 3. Routes not selected yet

Do not build around Stripe directly on the assumption that a Botswana-based account can open a standard Stripe merchant account. Re-check Stripe's current supported-country list if circumstances change.

A third-party comparison site lists several merchant-of-record services as available in Botswana, but this research has not independently confirmed their current onboarding, product scope, payout route and eligibility against each provider's own documentation. They are not selected for this milestone.

Cryptocurrency-only payment methods are not a preferred route for this first product.

## 4. Current ranking for further verification

| Candidate | Main advantage | Main blocker / uncertainty | Current position |
|---|---|---|---|
| Gumroad | Official Botswana BWP bank payout listing; built for digital products | US$100 payout threshold; identity/bank/product approval and fees must be checked | First to investigate |
| PayPal + FNB | International payments and documented Botswana withdrawal route | Requires eligible verified FNB account; fees and checkout fit need confirmation | Second |
| Pata | Local mobile money and payment links; published no-monthly-fee Starter plan | Onboarding documents, exact method fees, settlement and digital-product workflow need confirmation | Third |
| Network | Botswana gateway, local and international payment methods, payment links | Pricing, onboarding requirements and integration conditions need a quote | Alternative |

This ranking is provisional and based on fit with the first digital product and current published documentation, not on a live account test.

## 5. Non-negotiable launch checks

Before accepting a customer payment, Gomez Digital must:
- confirm the provider accepts the real account holder and business arrangement;
- complete KYC and verify the actual payout destination;
- calculate the full fee and currency-conversion cost;
- publish the exact product contents, price, currency, licence, delivery method, support and refund terms;
- test successful, failed, duplicate and refunded transactions;
- verify digital delivery and customer support end-to-end;
- keep API keys and payment secrets off public HTML, CSS, JavaScript and Git history;
- never collect or store raw card details on the static website;
- review applicable Botswana tax, business, consumer and data-protection obligations.

## 6. Decision and next action

**Decision:** No provider is activated or approved for launch at this stage. Gumroad is the first route to investigate because its own help centre explicitly lists Botswana BWP bank payouts. Pata and PayPal/FNB remain credible alternatives.

**Next action:** Verify the real account and payout requirements, then compare fees and product-delivery capability. Do not create checkout code or publish a buy button until one route passes these checks.

**No paid action authorised:** No subscriptions, domain, paid setup, merchant onboarding fee, paid hosting or test purchase is authorised by this document.
