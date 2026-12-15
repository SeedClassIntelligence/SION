# Seed Signature Ecosystem Architecture and SEED-Product Integration Contract

**Version:** 1.0-draft  
**Status:** Founder-intent draft; requires founder ratification before becoming frozen authority  
**Applies to:** SCIA, Seed Signature, SRT-1 Code, Atmosphyre, and every current or future SEED-born or approved external product integration  
**Evidence basis:** Seed Signature active Platform B (`creator_platform` + `multiplatform`) at repository commit `ce6b849`; SCIA canonical freeze A02

**Founder-ratified boundary (2026-07-19):** The standalone Seed Signature private signing service is the production custody authority. SION must offer optional Seed Signature connection or consented identity/wallet creation before substantive cognition. SCIA signs admitted source occurrences as system evidence; it may attach a person's signature only after authenticated explicit authorization. Declining enrollment does not block native SCIA operation, and system attestation may never be represented as the person's signature. This ruling is authoritative even while the remainder of this ecosystem-wide draft awaits separate ratification.

## 1. Founding principle

Everything has an origin. Every origin deserves attribution. Every contribution preserves lineage. Every participant can hold identity and value. Every SEED-born product speaks the same provenance language.

Seed Signature began as SCIA's attribution and lineage principle. The standalone Seed Signature platform extends that principle beyond internal intelligence artifacts to creators, code, audio, image, video, text, likeness, projects, products, services, rights, licenses, collaboration, exchange, settlement, detection, and enforcement.

Seed Signature is therefore all of the following without collapsing them into one deployment:

1. a constitutional SEED provenance principle;
2. a native signing protocol available inside every SEED-born product;
3. a standalone creator and enterprise platform;
4. a shared identity, attribution, rights, and exchange network;
5. an optional integration surface for SEED-born and approved external products.

## 2. Integration, not intelligence dependency

A SEED-born product must remain capable of performing its native purpose when the standalone Seed Signature platform is unavailable or not selected. SCIA must reason and generate intelligence without Seed Signature network access and without an LLM.

Integration with the standalone platform is activated only when wanted or needed for portable creator identity, public attribution, cross-platform verification, content fingerprinting, embedded provenance, rights, licensing, wallets, exchange, settlement, monitoring, detection, or enforcement.

The standalone platform extends ecosystem reach. It does not supply SCIA's cognition, confirm intent, authorize a mission, approve execution, determine truth, or become a prerequisite for native product operation.

## 3. Three distinct architectural surfaces

### 3.1 Native Seed Signature Protocol

Every SEED-born product may locally sign its code, releases, contracts, artifacts, decisions, outputs, and lineage. The native protocol owns cryptographic signing, verification, and lineage binding only.

Native protocol artifacts include:

- `SignatureReference`;
- `SignatureRecord`;
- `SignatureVerificationResult`;
- product-local lineage and verification evidence.

The native protocol must not decide truth, readiness, permission, ownership disputes, licensing consequences, or workflow outcomes.

### 3.2 Standalone Seed Signature Platform

The standalone platform owns the creator-facing and ecosystem-facing capabilities that extend attribution into durable identity, content awareness, rights, and value exchange. The active product is Platform B: `creator_platform`, `multiplatform`, its frontend, and its private signing service.

Its bounded domains are:

| Domain | Constitutional responsibility |
|---|---|
| Creator identity | Establish or resolve a durable creator identity, public keys, verification status, recovery/rotation state, and audit trail |
| Wallet identity | Create or link the participant's ecosystem wallet and record bounded value-exchange authority |
| Asset attribution | Bind creator, content hash, content type, signature, parent/previous lineage, platform, and certificate |
| Fingerprinting | Produce content-aware raw, perceptual, semantic, audio, image, video, text, and consented likeness evidence |
| Collaboration | Preserve co-signers, roles, attribution, parent-child structure, revenue splits, and approval evidence |
| Rights and licensing | Bind permitted/prohibited use, attribution terms, license type, price/royalty terms, territory, duration, and payment instructions |
| Exchange and settlement | Record signed project/product/service transfers, wallet instructions, settlement references, and split distribution evidence |
| Detection | Observe potential usage and produce match evidence, confidence, source, and limitations |
| Enforcement | Produce reviewable notification, licensing, or legal evidence workflows without fabricating ownership or certainty |
| Enterprise | Support governed teams, bulk signing, compliance evidence, licensing visibility, and organization-scoped access |
| Platform network | Register products, map external users to ecosystem creators, expose embedded signing, and prevent disconnected attribution silos |

### 3.3 SEED-Product Integration Boundary

Each product remains an independent product and an independently bounded authority domain. Integration gives the product access to selected Seed Signature ecosystem capabilities. It never grants Seed Signature control over the product's intelligence or grants the product custody of a creator's private keys, wallet, or unrelated records.

## 4. Ecosystem identity and wallet law

### 4.1 Participant outcome

A person who registers through a participating SEED platform must end with:

1. a product-local account;
2. an ecosystem creator identity created or resolved through Seed Signature;
3. a product-to-creator identity mapping;
4. a Seed Signature wallet created or linked for that creator;
5. explicit consent and recovery information;
6. auditable attribution for signatures and exchanges performed through that product.

### 4.2 One person, resolvable ecosystem identity

Participating products must resolve an existing creator identity when sufficiently verified rather than silently creating disconnected creator identities and wallets. Email alone must not merge identities without verification. Ambiguous or conflicting identity evidence must stop automatic resolution and require a recovery or human-resolution path.

### 4.3 Product-specific authority

A shared creator identity does not create shared unlimited access. Every product integration must have separately revocable authority defining:

- which creator fields it may read;
- which asset types it may submit;
- whether it may request signing;
- whether it may request wallet operations;
- permitted transaction scope and limits;
- permitted callback and webhook destinations;
- retention, privacy, and deletion obligations;
- whether the creator must approve each operation.

### 4.4 Key and wallet custody

Products receive identity references, public verification material, and bounded operation authority. They do not receive creator private keys or unrestricted wallet authority by default. Private-key display, backup, recovery, rotation, delegation, and revocation require explicit custody policy and auditable user action.

## 5. Product integration levels

Integration is capability-selected, not all-or-nothing.

| Level | Capabilities | Required product behavior |
|---|---|---|
| L0 Native | Local signature and lineage only | Product remains operational without platform network access |
| L1 Identity | Platform registration, creator resolution, wallet create/link | Consent, verified mapping, recovery, no silent duplicate identity |
| L2 Attribution | Asset registration, fingerprinting, signing, embedding, public verification | Idempotency, content-type handling, provenance, duplicate disclosure |
| L3 Collaboration and rights | Co-signing, hierarchy, attribution terms, licenses, splits | All contributors consent; terms versioned and signed |
| L4 Exchange | Wallet operations, project/product/service transfer, royalties, settlement | Separate transaction authority, two-party evidence where required, reconciliation |
| L5 Stewardship | Monitoring, detection, usage evidence, licensing offers, enforcement packages | Confidence disclosed; human/legal gates; no automatic ownership conclusion |

A product may activate one level without activating later levels. Seed Signature availability at L1-L5 must not alter the product's L0 native operation.

## 6. Canonical integration contracts

### 6.1 `SeedProductRegistration`

Registers a product as an ecosystem participant.

Required meaning:

- product canonical ID, name, owner, version, and environment;
- callback origins and public keys;
- requested integration levels and capabilities;
- permitted content and data classes;
- credential reference, never raw credential persistence in the contract;
- security equivalence and privacy declarations;
- status, suspension, rotation, and revocation state;
- agreement and authority references.

### 6.2 `EcosystemIdentityResolutionRequest`

Requests creation or resolution of a creator identity.

Required meaning:

- product and external-user references;
- verified identity claims and verification method;
- display and entity type information;
- consent, privacy, and recovery context;
- requested wallet create/link behavior;
- correlation, idempotency, and expiry.

Email or display-name similarity alone cannot authorize an identity merge.

### 6.3 `EcosystemIdentityResolutionResult`

Returns:

- ecosystem creator ID;
- product identity-map ID;
- created, resolved, ambiguous, refused, or recovery-required status;
- wallet ID/address reference and create/link status;
- public key and verification references permitted to the product;
- consent and authority scope;
- limitations and next required human action.

### 6.4 `AttributionRegistrationRequest`

Requests attribution for code, audio, image, video, text, likeness, project, product, service, contract, or other governed asset.

Required meaning:

- creator and product authority references;
- asset identity, type, title, source, and version;
- raw content hash and available perceptual/semantic fingerprints;
- parent, prior-version, project, collaborator, and source lineage;
- consent evidence for likeness and shared works;
- requested embedding and certificate behavior;
- requested contract terms;
- idempotency key and prohibited-data declaration.

### 6.5 `AttributionRegistrationResult`

Returns:

- signature and content IDs;
- creator and platform references;
- cryptographic signature and protocol version;
- raw/perceptual/semantic fingerprint references;
- duplicate status and existing attribution evidence;
- parent/previous signature chain;
- certificate and embedded-provenance status;
- contract-term hash/reference;
- limitations, failures, and storage/audit references.

Duplicate detection must not silently create a competing signature.

### 6.6 `AttributionVerificationRequest` and `AttributionVerificationResult`

Verification distinguishes:

- cryptographic validity;
- exact content-hash match;
- perceptual/semantic similarity;
- creator/key status;
- lineage-chain status;
- contract-term status;
- platform and certificate status.

A similarity match is evidence, not proof of infringement or ownership. A cryptographically valid signature proves integrity and attribution to a key, not the truth of every attached claim.

### 6.7 `RightsAndLicenseTerms`

Versioned, signed terms may include:

- license type and custom terms;
- permitted and prohibited uses, including AI training and derivatives;
- attribution requirements;
- territory and duration;
- pricing and royalty terms;
- collaborator splits;
- payment and wallet references;
- enforcement preference;
- governing-law and dispute references;
- effective, superseded, withdrawn, or expired status.

No mutable term update may rewrite the terms attached to an existing signature. A change produces a new version and lineage link.

### 6.8 `SignedExchangeRequest` and `SignedExchangeResult`

Supports exchange of projects, products, services, licenses, and other signed value.

Required meaning:

- asset/service and rights references;
- sender, receiver, product, and wallet references;
- price, currency, fee, royalty, and split instructions;
- sender authorization and receiver acceptance where required;
- settlement provider and custody classification;
- idempotency and expiration;
- pending, completed, refused, failed, reversed, or disputed status;
- reconciliation, webhook, and audit evidence.

A wallet record does not itself authorize a transfer. Transaction authority is separate and operation-specific.

### 6.9 `UsageDetectionEvidence`

Records observed source, matched signature, fingerprint method/version, similarity score, capture time, permitted-use comparison, uncertainty, and evidence custody. It cannot itself declare infringement.

### 6.10 `EnforcementCasePackage`

Contains verified attribution, rights terms, detection evidence, confidence, human/legal review, proposed action, notices, responses, and disposition. Automatic external legal action requires separately ratified legal and human-approval policy; confidence thresholds alone are insufficient authority.

### 6.11 `SeedSignatureCapabilityManifest`

Declares platform/API/protocol versions, supported integration levels, content types, algorithms, fingerprint methods, size/rate limits, authorization requirements, optional capabilities, unavailable capabilities, deprecations, and security-equivalence state.

Products negotiate against the manifest and must fail closed on an unsupported required major version.

## 7. Runtime interaction pattern

```text
Product operates under its own architecture and authority
        |
        | optional, consented integration request
        v
Product integration boundary
        |
        +--> validate product registration and capability scope
        +--> resolve creator identity and wallet when required
        +--> submit bounded attribution/rights/exchange operation
        v
Standalone Seed Signature Platform
        |
        +--> fingerprint / detect duplicate
        +--> call isolated signer
        +--> persist attribution and audit evidence
        +--> embed certificate when requested and supported
        +--> perform only separately authorized wallet/stewardship work
        v
Signed integration result
        |
        v
Owning product validates result and decides its own workflow consequence
```

Seed Signature must not call back into a product's cognition, governance, execution, or memory internals. Products consume signed results through their public integration boundary.

## 8. Failure and offline behavior

| Condition | Required behavior |
|---|---|
| Standalone platform unavailable | Product continues native operation; requested ecosystem operation is pending/refused, never falsely completed |
| Private signer unavailable | Return explicit retry-safe unavailable status; do not persist a completed signature |
| Creator identity ambiguous | Stop automatic resolution; require recovery/human verification |
| Duplicate content detected | Return existing attribution evidence and conflict status; do not silently overwrite |
| Embedding fails after signature commit | Preserve valid signature; disclose embedding failure and permit bounded retry |
| Wallet/settlement unavailable | Preserve attribution and agreement; transaction remains pending/failed with no false balance mutation |
| Detection uncertainty | Record confidence and limitations; do not auto-conclude infringement |
| Product suspended/revoked | Reject new network operations while preserving historical verification |
| Key revoked | Reject new signing; preserve historical signature with revocation/time context |
| Contract version unsupported | Fail closed or use explicitly declared compatible adapter; never discard unknown rights fields |

## 9. Security, privacy, and custody requirements

1. Private keys are never placed in ordinary product integration contracts, logs, callbacks, analytics, or browser code.
2. Platform credentials and creator credentials remain distinct.
3. Product registration, creator authentication, and operation authorization are separate checks.
4. Likeness fingerprinting requires explicit consent and purpose limitation.
5. Wallet creation does not imply transfer authority.
6. Database superuser tampering cannot be represented as impossible; chain-integrity sweeps and custody logs provide detection and evidence.
7. Break-glass access requires logged justification and non-self-approval where the configured team permits it; inability to satisfy the two-person rule is an explicit limitation.
8. Audit and signature history is append-only or versioned; correction never erases original evidence.
9. External settlement providers retain their actual custody classification; Seed Signature cannot claim custody it does not possess.
10. Public verification exposes only fields authorized for public attribution.

## 10. Versioning and evolution

- The native `SignatureRecord` and `SignatureVerificationResult` retain their narrow meanings.
- Platform integration contracts have independent semantic versions.
- New business capabilities receive new contracts or additive optional fields; they do not overload cryptographic validity.
- A required meaning change creates a new major version.
- Products preserve unknown compatible fields when relaying a supported minor version.
- Historical signatures remain verifiable under their original algorithm, key version, and policy context.
- Platform A records require an explicit compatibility adapter or migration contract; Platform A is not silently treated as Platform B.

## 11. Repository-observed implementation evidence

The following are observed in the cloned Seed Signature repository and support this contract direction:

- Platform B is explicitly designated the active product.
- Platform registration, hashed API keys, suspension, and reactivation exist.
- Cross-platform creator identity mapping exists.
- A shared bridge/embed flow performs fingerprinting, duplicate detection, storage, signing, persistence, and best-effort embedding.
- Audio, image, video, text, and likeness fingerprinting families exist.
- Creator registration, identity verification surface, key rotation, wallets, transfers, enterprise teams, bulk signing, licensing views, and compliance metrics exist.
- Contract terms model permitted/prohibited use, AI training, derivatives, attribution, pricing, royalties, splits, payments, and enforcement preference.
- Detection connectors, enforcement, royalty/payment, Stripe, Circle, and PRO interface families exist at different maturity levels.
- Custody documentation explicitly distinguishes tamper detection from impossible tamper prevention.

These observations prove code presence and, where repository tests demonstrate it, tested behavior. They do not by themselves prove every deployment or business capability is production-ready.

## 12. Current conflicts and required reconciliation

1. Platform A and Platform B remain independent implementations. Platform B is active; Platform A requires an explicit retention/deprecation/migration decision.
2. The active platform uses a private network signer. That is valid internal platform architecture, but SCIA/product integration remains optional and must degrade truthfully when the signer is unavailable.
3. The repository contains multiple signature models and versions. A compatibility matrix is required before importing historical records.
4. Ecosystem identity resolution exists, but the one-person/one-resolvable-identity-and-wallet target requires duplicate, recovery, merge, and consent acceptance tests across products.
5. Wallet, settlement, enforcement, and PRO capabilities have different operational maturity and must be capability-manifested rather than advertised as uniformly available.
6. Product integrations must prove that platform credentials never reach browsers and that private creator keys never become product credentials.

## 13. Acceptance criteria

This contract is satisfied for a product integration only when tests prove:

1. the product operates with standalone Seed Signature disabled;
2. product registration and revocation are enforced;
3. creator resolution avoids silent duplicate identity/wallet creation;
4. consent and identity ambiguity fail closed;
5. signing binds creator, product, asset, content hash, and lineage;
6. supported content fingerprints are produced and versioned;
7. duplicates and conflicts are disclosed without overwrite;
8. public verification exposes only permitted attribution;
9. private keys and platform credentials do not cross custody boundaries;
10. rights-term changes are versioned and do not rewrite history;
11. wallet and exchange operations require separate signed authority;
12. settlement failure cannot create false completion or balance state;
13. detection confidence is distinguished from legal conclusion;
14. enforcement requires the configured human/legal gates;
15. unavailable optional capabilities are truthfully reported;
16. all operations preserve correlation, idempotency, audit, and rollback/recovery evidence;
17. historical signatures remain verifiable or receive an explicit unsupported disposition;
18. no Seed Signature result can grant SCIA cognition, mission authority, execution permission, or durable-memory admission.

## 14. Ratification effect

After founder ratification, this document becomes the governing boundary between the SEED ecosystem and the standalone Seed Signature platform. Product-specific engineering specifications may narrow enabled capabilities but may not weaken identity, attribution, consent, custody, versioning, lineage, or truthful-failure requirements.

Ratification does not activate a production integration, migrate Platform A, configure a trust store, move funds, enable enforcement, or grant any product access to existing creator records. Each product integration remains a separately approved engineering and deployment unit.
