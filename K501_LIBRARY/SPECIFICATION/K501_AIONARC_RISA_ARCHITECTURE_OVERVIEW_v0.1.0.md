# K501-AIONARC / RISA — Architecture Overview

Artifact ID: `K501-AIONARC-RISA-ARCHITECTURE-OVERVIEW-1798805476` · Version: `0.1.0-draft` · State: `CANDIDATE/NON_CANONICAL/OPEN`  
Time anchor: `1798805476` · 2027-01-01T12:11:16Z  
Human origin: **Patrick Robert Miller (Iinkognit0)**

## Source boundary
This is descriptive documentation of the established K501-AIONARC architecture and RISA F0–F9 workstream, not a replacement for source specifications or implementation evidence. Source frame `K501-AIONARC-ARCHITECTURE-STATE-FRAME-001 / 1.0.0` is frozen by operator declaration; implementation conformance and F0–F9 acceptance remain OPEN; canonical Library admission is NOT_REGISTERED in that source frame.

## Four planes
1. DATA_AND_EVIDENCE — acquire, preserve, type and qualify source evidence; construct state and derived outputs.
2. REGISTRY_AND_CONTROL — catalogue identities, artifacts, observations, reads, integrity, provenance/rights and routes.
3. EXECUTION_AND_PERSISTENCE — record exact execution, validate candidates and confirm durable admission.
4. HISTORY_AND_RECONSTRUCTION — preserve versions and reproduce source, structural, derived and claim-level representations.

## A0–A8
A0 Source Adapters. A1 QAL Archive (immutable frames/ordered PackBlocks; no payload interpretation). A2 Structural Frame Status (sealed QH56 header bytes). A3 Typed Record Layer with provenance. A4 QH256 EvidenceDelta mapping or explicit non-mapping. A5 pure deterministic QH_STATE_KERNEL state/transition candidate. A6 QVR1/QPF1 validation and admission eligibility. A7 independent GSA projection and GIC evaluation. A8 explicit R0/R1/R2/R3 reconstruction result. This responsibility map does not prove implementation or validation.

## Seven registers
- DIRECTORY_REGISTER: source-scoped paths/locators and listing observations; not stable identity.
- OBJECT_IDENTITY_REGISTER: stable IDs and evidence-backed identity/distinction relations.
- ARTIFACT_REGISTER: artifact families, immutable versions, formats and schemas.
- DEEPREAD_REGISTER: read events, requested/completed extent, coverage, warnings and unread ranges; not source bytes.
- INTEGRITY_REGISTER: digest scope and verification events; not meaning or identity assignment.
- PROVENANCE_AND_RIGHTS_REGISTER: provenance relations plus separate object-specific RIGHTS records; access alone does not imply redistribution permission.
- ROUTE_REGISTRY: routes, target refs, locator resolution and freshness; not content validity or authorization.

Records are append-only; corrections/status changes are new records referencing predecessors. Current views are derived projections.

## Directed 7×7 matrix
Rows are record owners; columns are referenced registers. SELF = owns records; REF = explicit reference; NONE = no mandatory direct edge, not prohibited. The JSON matrix contains 49 cells: 7 SELF, 13 REF, 29 NONE. DeepRead and Integrity remain separate. A graph validator must check reference existence, scope, direction, cardinality and cycles; JSON parsing alone is insufficient.

## RISA F0–F9
F0 overall architecture/A0–A8; F1 identity/types/digests/time/crosswalks; F2 deterministic frame bundle to QAL/QH56; F3 QH256 mapping/kernel interface; F4 runtime/QVR1/QPF1/Proof Before State; F5 durable append-only state-stream persistence; F6 seven registers/relationship graph; F7 GSA/GIC; F8 eArc/historical reconstruction; F9 integrated conformance/version harmonization. F0–F9 and seven registers are separate axes; no one-to-one mapping is defined or inferred. All gates remain OPEN.

## Schema, version and legal boundaries
REGISTER_SCOPE_JSON entries are scope descriptors, not executable schemas. F6_REGISTER_CONTRACT_GRAPH_001 and F6_REGISTRY_ENGINE_002 are distinct experimental candidates; canonical schema adoption and graph-validator acceptance remain OPEN. Component versions remain distinct: QH256/2.0; QH_STATE_KERNEL V1.0.3; K501-AIONARC v3.5.0; Pipeline 3.0.0-alpha.1; Proof/Evidence Runtime 0.1.0-alpha.1; RISA Integrated Architecture 0.1.0-draft; F1 Shared Identity Type 0.2.0-draft.

Descriptive document: CC BY 4.0. Software/code and separately identified software-architecture artefacts: MIT, exact-object registration. Equations/algorithms remain subject to source-specific legal review; third-party terms prevail. Human project-origin attribution: **Patrick Robert Miller (Iinkognit0)**. AI assistance does not replace or erase that attribution. No independent identity or chain-of-title verification is claimed.
