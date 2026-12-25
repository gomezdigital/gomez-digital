# Gomez Digital 2.0 — Ecosystem Architecture

**Status:** Approved direction; staged implementation  
**Repository:** `gomezdigital/gomez-digital`  
**Working branch:** `gomez-digital-2.0-foundation`  
**Public website currently in use:** `https://gomezdigital.github.io/gomez-digital/`

## 1. Purpose and operating principles

Gomez Digital 2.0 is the evolution of the existing Gomez Digital website, brand and repository. It is not a separate website, a restart or a replacement for working services.

The goal is to grow one connected digital business ecosystem that helps businesses and individuals build, automate, sell, learn and collaborate.

### Non-negotiable principles

1. **Reuse before rebuilding.** Inspect and integrate existing platforms, services, tools and working code before proposing custom replacements.
2. **Preserve working foundations.** Keep the existing brand identity, portfolio, service pages, SEO, contact routes, responsive design and useful tools unless a verified reason requires a change.
3. **One central ecosystem.** Gomez Digital has two active divisions within one brand and website: Digital Services and Digital Products. They are not separate businesses or websites. Affiliate marketing is a possible later expansion; learning resources and partner collaboration are supporting initiatives, not additional active divisions.
4. **Free-first and budget-aware.** Prefer reliable free tiers and existing services. No paid domain, subscription, course, advertising or infrastructure purchase is assumed.
5. **Honest availability labels.** Planned, demo and building features must not be represented as live customer services.
6. **Verify before activation.** Test customer journeys, eligibility, permissions, product rights, payment settlement, delivery and support before accepting money or publishing partner offers.
7. **Build incrementally.** Work on a feature branch, inspect diffs, validate changes and merge only after review. Keep the production branch stable.

## 2. The two current divisions

The website's ecosystem section and this document use the same two-division focus. Affiliate marketing is reserved as a later expansion and is not currently an active division.

### Division 01 — Digital Services

**Purpose:** The core client-services business.

**Scope:**
- Business websites and landing pages
- Website redesign and mobile-first improvements
- Brand presentation and digital content support
- Search-friendly website foundations
- Conversion-focused page improvements
- Practical marketing and growth implementation

**Existing foundation:** The current website, service descriptions, website-design page, portfolio/work section, process, contact routes and client-acquisition playbook.

**Current status:** ACTIVE as the core service division. Individual service availability, delivery scope, pricing and capacity must still be confirmed with the business before quoting a client.

### Digital Services — AI and Automation

**Purpose:** Help clients apply AI and automation to useful business tasks.

**Scope:**
- AI readiness and workflow assessments
- Business assistants and chatbot solutions
- Lead-management and follow-up automation
- AI-supported content and productivity workflows
- Integrations with existing third-party AI services
- Future proprietary tools where a real need is validated

**Existing foundation:** The Gomez AI Studio interface and its four browser-based tools: Business Name, Website Concept, Content Spark and AI Roadmap.

**Current status:** BUILDING. The current tools use browser-based demonstration logic and are not connected to an external AI API. Do not describe them as production AI services until a provider, secure server-side integration, usage limits, privacy handling and error paths are implemented and tested.

### Division 02 — Digital Products

**Purpose:** Present and distribute digital resources with clear ownership, terms and delivery.

**Scope:**
- Original Gomez Digital guides, workbooks and templates
- Small-business launch and marketing resources
- Creator, freelancer and productivity toolkits
- Properly licensed third-party digital products, if later approved
- Product updates and bundles when justified

**Existing foundation:** The Digital Store section, product catalogue and Small Business Digital Launch Kit page.

**Current status:** BUILDING. The Small Business Digital Launch Kit is an early tester edition, not a finished commercial product. The catalogue includes planned concepts. No active checkout or verified automated delivery is currently claimed.

**Release gate:** Complete and quality-check the product; publish exact contents, format, licence, price and currency, refund/support terms; verify a suitable Botswana-compatible checkout and payout route; test successful and failed payment, refund and delivery before accepting orders.

### Future expansion — Affiliate Marketing

**Purpose:** Recommend useful third-party products and services and earn commissions where the relevant programme permits it.

**Scope:**
- Software and productivity tools
- Website, hosting and creator tools
- AI services and learning resources
- Honest comparisons, tutorials and recommendations
- Affiliate links with clear disclosures

**Existing foundation:** The website's contact and content infrastructure can support initial enquiries and educational content. A live affiliate catalogue or tracking system has not been verified.

**Current status:** PLANNED.

**Release gate:** Verify each programme's current terms, Botswana eligibility, age and identity rules, traffic restrictions, commission attribution, refund reversals, payout method and minimum threshold. Apply and receive approval before publishing affiliate links. Disclose material connections clearly beside recommendations. Never imply Gomez Digital owns or created a third-party product unless that is true.

### Supporting initiative — Learning Resources

**Purpose:** Help people develop practical digital skills and understand legitimate ways to build experience and income.

**Scope:**
- Free beginner-friendly digital skills lessons
- Website, design, AI and marketing tutorials
- Freelancing and portfolio-building guidance
- Practical projects and learning roadmaps
- Carefully vetted opportunities and programme directories

**Existing foundation:** The website's educational/content direction and the existing Launch Kit can provide starting material. A structured learning platform or member area has not been verified.

**Current status:** PLANNED.

**Release gate:** Publish genuinely useful learning material, identify prerequisites and costs, distinguish education from paid programmes, and verify any earning opportunity before recommending it. Do not promise income or imply that participation guarantees work. Respect age restrictions; never advise users to misstate their age or identity. Where a programme requires a parent or guardian, state that requirement.

### Supporting capability — Partner Collaboration

**Purpose:** Connect suitable clients and projects with vetted independent digital specialists and collaborators.

**Scope:**
- Designers, developers and website specialists
- Content creators, editors and copywriters
- Social media and marketing specialists
- AI workflow and automation specialists
- Project collaboration and referrals

**Existing foundation:** The current service and contact journey can collect initial partnership enquiries. A verified member directory, matching system or transaction marketplace has not been implemented.

**Current status:** PLANNED.

**Release gate:** Define partner criteria, identity and portfolio checks, service standards, client consent, referral terms, conflict handling and payment responsibilities before listing partners or promising project allocation. Start with a manually reviewed referral process rather than building a custom marketplace prematurely.

## 3. How the two divisions work together

The two current divisions are connected, not isolated:

- **Digital Services** attracts and serves clients with website, AI, automation, branding and digital-growth needs.
- AI and automation are part of the Digital Services offer, not a separate active division.
- **Digital Products** turns validated Gomez Digital expertise into reusable workbooks, ebooks, templates and toolkits.
- **Affiliate Marketing** is a possible future expansion, subject to programme approval, eligibility and clear disclosures; it is not an active division or current revenue stream.
- Learning resources support the two divisions: practical educational material may be published free or included in Digital Products where it adds value. They are not a separate division or member platform.
- Partner collaboration supports delivery of suitable Digital Services projects through individually reviewed specialists and clear agreements. It is not a live directory, marketplace or separate division.

A person may discover Gomez Digital through a free lesson, use a planning tool, request a website, buy an original guide or apply to collaborate. Each journey should have a clear next step without forcing users into unrelated offers.

## 4. Shared platform capabilities

Build or configure these capabilities once and reuse them across divisions where appropriate:

- Consistent mobile-first navigation and the approved charcoal, white and orange-gold design system
- Accessible forms, validation, clear success and error states
- Reusable service, product, learning and partner cards
- Clear calls to action and enquiry routes
- Search-friendly page titles, descriptions, canonical URLs and structured content
- Privacy notice, consent and data-minimisation practices appropriate to each feature
- Secure server-side handling for API keys, payment events and sensitive integrations
- Analytics only when transparently configured and appropriate
- Maintainable documentation, testing and deployment procedures

Prefer existing trusted services and integrations over custom systems. A new database, authentication layer, email platform, checkout or member dashboard should only be introduced when the actual workflow requires it and a suitable free-first option has been checked.

## 5. Commercial, privacy and operational safeguards

1. Do not activate checkout until provider eligibility for the business's location, currency, settlement and withdrawal route is verified.
2. Never collect or store raw payment-card details on the static website.
3. Do not put API keys, payment secrets or privileged credentials in public HTML, CSS, JavaScript or repository history.
4. Do not treat browser local storage as a secure customer database.
5. Do not promise automated delivery, refunds, email follow-up or member access until the complete journey has been tested.
6. Publish clear prices, currency, inclusions, licence, delivery method, refund/support terms and any recurring charges before purchase.
7. Publish affiliate offers only after approval and clearly disclose commission relationships.
8. Distribute third-party products, images, templates or course material only where the applicable licence or permission allows it.
9. Minimise personal data collected; explain its purpose and retention, protect access, and obtain appropriate consent.
10. Verify local legal, tax, business-registration and data-protection obligations before commercial launch.
11. Never promise guaranteed income, guaranteed business results or guaranteed client work.
12. Keep planned features visibly marked as planned until they are genuinely available.

## 6. Hosting and deployment approach

The existing public GitHub repository remains the source of truth for code and version history. The current GitHub Pages website is an existing development/presentation foundation, not an automatic assumption for future commercial transactions.

Before activating transactional business functionality, review the current hosting provider's terms and choose a compliant hosting arrangement for the actual use case. Keep domain purchase and paid infrastructure out of scope until the business validates the need and can afford them.

All code changes should follow this sequence:

1. Inspect the current implementation and dependencies.
2. Create or use a feature branch.
3. Make a focused change that preserves existing behaviour.
4. Review the diff and check links, accessibility and mobile layout.
5. Run available checks and verify the relevant customer journey.
6. Review the result before merging to the production branch.
7. Confirm the deployed result after merge.

## 7. Staged delivery roadmap

### Stage A — Foundation and audit
- Preserve the existing website and customer journeys.
- Audit the actual repository, pages, tools, integrations and deployment.
- Keep the site and documentation aligned to the two active divisions: Digital Services and Digital Products; describe affiliate marketing only as a possible future expansion, with learning and partner collaboration as supporting initiatives.
- Establish branch-based, incremental change and verification.

### Stage B — Core experience
- Refine the existing homepage and division entry points.
- Improve service clarity and the first customer enquiry journey.
- Keep existing AI tools clearly labelled as demonstrations until integrated.
- Complete and user-test the first original digital product.

### Stage C — Commercial readiness
- Verify a Botswana-compatible payment and payout route.
- Select suitable compliant hosting for any transactional features.
- Configure secure checkout and product delivery using existing services where possible.
- Test orders, failed payments, refunds, support and delivery end-to-end.

### Stage D — Audience and partner growth
- Publish useful free learning resources that support the two active divisions.
- Verify affiliate programmes individually before considering approved, clearly disclosed offers.
- Establish a manually reviewed partner referral process only when suitable projects require it.
- Measure real user interest and operational workload before activating or automating any expansion.

### Stage E — Scale only when validated
- Add member accounts, dashboards, custom AI tools or a transaction marketplace only when user demand and revenue justify the complexity and ongoing cost.
- Expand internationally while checking local eligibility, payment, privacy and consumer requirements.

## 8. Verified implementation snapshot

This snapshot describes the repository inspection for the current development work. It is not a claim that every feature is commercially operational.

| Area | Observed state |
|---|---|
| Existing website, branding and core service pages | Present |
| Digital Studio | Existing core service foundation |
| AI Studio interface | Present; browser-based demonstration logic |
| Digital Store catalogue | Present; includes planned entries |
| Small Business Digital Launch Kit | Early tester edition; not commercially released |
| Affiliate-related features | No live approved affiliate system verified; future expansion only |
| Learning resources | No structured learning platform verified; supporting initiative only |
| Partner collaboration | No vetted directory or matching system verified; supporting capability only |
| Payment checkout and automated product delivery | Not verified as implemented |
| Secure member accounts/dashboard | Not verified as implemented |

**Current website work:** The two-division ecosystem section (Digital Services and Digital Products) is present in `index.html` on the `gomez-digital-2.0-foundation` feature branch. The production `main` branch has not been changed by that work.

**Architecture status:** This document defines the intended structure and release safeguards. It is a plan, not evidence that planned integrations or services are live.
