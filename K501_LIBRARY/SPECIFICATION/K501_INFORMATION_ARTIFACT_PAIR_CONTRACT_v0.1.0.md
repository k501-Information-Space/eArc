# K501 Information Artifact Pair Contract

**Artifact ID:** `K501-INFORMATION-ARTIFACT-PAIR-CONTRACT-1798808356`  
**Version:** `0.1.0-draft`  
**State:** `CANDIDATE / NON_CANONICAL / OPEN`  
**Operator time anchor:** `1798808356` — 2027-01-01T12:59:16Z / 2027-01-01T13:59:16+01:00  
**Human project-origin attribution:** Patrick Robert Miller (Iinkognit0)

## 1. Normative basis

On 2027-01-01, the operator explicitly confirmed the K501 principle:

`ONE_INFORMATION_OBJECT → HUMAN_READABLE_MD + MACHINE_READABLE_JSON`

Markdown and JSON are complementary representations of one logically identical information artifact. They are not two independent competing sources of truth. This contract records the current universal formulation. Historical paired Gateway/Index practice is separate evidence; the exact universal wording must not be retroactively dated without a source that proves it.

## 2. Scope

The rule applies to K501 information artifacts and records, including Gateway, Namespace Index, Entry Point, Operating Memory, State Anchor, State Snapshot, architecture specifications, definitions, DeepRead reports, reconstruction indexes, registers and other information records.

Executable source code and binary payloads are not information artifacts solely because they are files. Descriptive information records about them remain in scope.

No single-format exception is implicit. Any exception requires an explicit source-scoped record identifying its reason, authority, scope and status.

## 3. Pair identity

Both representations share one `artifact_id`, version, status, time anchor, scope, origin/provenance, source references, relationships, authority boundary, rights/license claims, conflicts and open items.

Representation-specific differences are limited to format and presentation structure. The Markdown and JSON files are not expected to be byte-identical. They are required to be semantically equivalent with respect to the same underlying information object.

Neither representation may silently introduce a different state, omit a material claim, alter a relationship or resolve an open conflict.

## 4. Validation gates

A pair is evaluated through separate gates:

1. `PAIR_IDENTITY` — shared artifact identity and version.
2. `PAIR_METADATA_CONSISTENCY` — shared status, time, scope, origin, authority and rights metadata.
3. `PAIR_SEMANTIC_CONSISTENCY` — material facts, relationships, constraints and open items correspond.
4. `PAIR_REFERENCE_INTEGRITY` — references resolve within their declared source scope.
5. `PAIR_HASH_INTEGRITY` — exact bytes of each representation are independently hashed and tied to a source revision.

A PASS requires evidence for every required gate. JSON syntax validation alone does not establish schema conformance or semantic equivalence. Markdown readability alone does not establish completeness. A digest establishes measured byte identity only, not meaning, authorship, authority or rights.

## 5. Legacy records and successors

Existing single-format records are legacy pair gaps. Their historical state is preserved; they are not silently rewritten or retrospectively declared invalid.

New K501 information-artifact successors must be emitted as MD/JSON pairs. A missing companion is recorded as `MISSING_MD` or `MISSING_JSON`; the pair remains OPEN until supplied and validated.

A material disagreement is `PAIR_MISMATCH / OPEN`. Neither representation is silently preferred. Corrections are versioned or recorded as explicit companion additions while preserving source identity and history.

## 6. Implementation status

- Pair contract: `0.1.0-draft / CANDIDATE / NON_CANONICAL / OPEN`.
- Executable JSON Schema: `NOT_DEFINED`.
- Pair validator: `NOT_IMPLEMENTED`.
- Semantic equivalence validation: `NOT_IMPLEMENTED`.
- Canonicality: `NOT_ESTABLISHED`.

This document defines the required checks; it does not claim that a validator or any global pair audit has already passed.

## 7. Rights and origin

This descriptive contract is registered as an exact-object CC BY 4.0 artifact. Human project-origin attribution: **Patrick Robert Miller (Iinkognit0)**. AI assistance does not replace this attribution. No folder-wide license is implied.

K501 :: PROOF_BEFORE_STATE  
K501 :: RECONSTRUCT_BEFORE_EXTEND  
K501 :: APPEND_ONLY  
K501 :: NO_DRIFT  
K501 :: TRACEABILITY_REQUIRED  
K501 :: UNKNOWN_BY_DEFAULT  
K501 :: OPEN_UNTIL_PASS
