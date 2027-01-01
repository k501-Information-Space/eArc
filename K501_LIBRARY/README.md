# K501 Library — Foundation and Current Namespace Map

**Artifact ID:** `K501-LIBRARY-FOUNDATION-1798804093`  
**Version:** `0.1.1-draft`  
**State:** `CANDIDATE / NON_CANONICAL / OPEN`  
**Repository:** `k501-Information-Space/eArc`  
**Namespace:** `K501_LIBRARY/`  
**Operator time anchor:** `1798809737` — 2027-01-01T13:22:17Z / 2027-01-01T14:22:17+01:00  
**Human project-origin attribution:** Patrick Robert Miller (Iinkognit0)  
**License:** CC BY 4.0

## Purpose and scope

`K501_LIBRARY/` is a bounded, structured reference namespace within the neutral eArc development archive. It contains curated definitions, specifications, architecture models, navigation entrypoints, indexes and validation records for the K501 Information Space.

This namespace is not the entirety of the K501 Information Space, not a mirror of private conversations, and not a bulk import target for every DeepRead, workspace, package, archive or personal item. Admission is selective, source-bound and rights-aware.

## Identity boundaries

- **K501** is the named project/system context. Its complete present-day formal boundary is not asserted by this introductory record.
- **K501 Information Space** is the structured information domain and its relationships, identities, provenance and state projections. It is not identical to one repository.
- **K501 Library** is the curated definitions/reference layer. It is not synonymous with eArc and does not inherit authority merely from its path.
- **eArc** is the neutral development archive. Its repository-level authority and canonical authority are `NONE`.
- **K501-AIONARC** is an established K501 system identity and a separately versioned project/repository. It is not a synonym for K501 Library or eArc.

## Current namespace map

The following states were checked against the repository tree at the audited branch head immediately before this README update. “Created” means the path exists; it does not imply semantic completion, validation closure or canonical status.

| Path | Role | Observed state |
|---|---|---|
| `DEFINITIONS/` | Controlled terms and definitions | Created |
| `SPECIFICATION/` | Human-readable architecture and boundary specifications | Created |
| `ARCHITECTURE/` | Human- and machine-readable architecture model artefacts | Created |
| `GATEWAY/` | Human- and machine-readable navigation entrypoints | Created — v0.1.0-draft |
| `INDEX/` | Bounded path inventory and navigation records | Created — v0.1.0-draft; 20 entries, explicitly non-exhaustive |
| `VALIDATION/` | Pair contract, schema, validator, tests and validation reports | Created — validation remains partially OPEN |
| `DEEPREAD_INDEX/` | Source-grounded DeepRead projections and references | Not created in this namespace |
| `STATE/` | Explicitly scoped state projections | Not created in this namespace |

This table supersedes the initial namespace map in version 0.1.0, which recorded Gateway, Index and Validation as future paths. That earlier statement was accurate only for its original observation point; it is not the current directory state.

## Navigation entrypoints

- [Library Gateway — Markdown](GATEWAY/K501_LIBRARY_GATEWAY_v0.1.0.md) / [JSON](GATEWAY/K501_LIBRARY_GATEWAY_v0.1.0.json) — navigation-only entrypoint.
- [Library Index — Markdown](INDEX/K501_LIBRARY_INDEX_v0.1.0.md) / [JSON](INDEX/K501_LIBRARY_INDEX_v0.1.0.json) — bounded 20-path snapshot; not a recursive completeness claim.
- [Information Artifact Pair Contract — Markdown](SPECIFICATION/K501_INFORMATION_ARTIFACT_PAIR_CONTRACT_v0.1.0.md) / [JSON](SPECIFICATION/K501_INFORMATION_ARTIFACT_PAIR_CONTRACT_v0.1.0.json) — MD/JSON pairing requirements.
- [Pair Validation 001 — Markdown](VALIDATION/K501_LIBRARY_PAIR_VALIDATION_001_v0.1.1.md) / [JSON](VALIDATION/K501_LIBRARY_PAIR_VALIDATION_001_v0.1.1.json) — latest recorded bounded validation report.
- [Pair schema](VALIDATION/K501_INFORMATION_ARTIFACT_PAIR_SCHEMA_v0.1.0.json), [validator](VALIDATION/validate_pairs.py), [fixture tests](VALIDATION/test_pair_validator.py).

The Gateway and Index are navigation aids. Neither grants authority, changes a gate or proves completeness. The Index remains the original bounded snapshot until a separately authorized successor is created.

## Source and derivative policy

Keep source objects, source declarations, observations, derived records, interpretations, evidence, snapshots and time anchors distinct. A summary or DeepRead projection is not a replacement for its source. A hash proves measured byte identity, not authorship, truth, authority, completeness or semantic equivalence.

No source is adopted as current or canonical solely because it is linked here. Conflicts remain explicit until reconciled by evidence and an authorized decision.

## Human origin and attribution

The project-origin attribution declared for this K501 work is **Patrick Robert Miller (Iinkognit0)**. This is a human-origin attribution, not an attribution to an AI system. AI tools may assist with drafting, analysis or implementation; such assistance does not replace or erase the named human origin attribution.

The repository preserves this as an explicit project-origin declaration. This document does not independently verify civil identity, legal capacity, ownership or chain of title; those are distinct evidentiary/legal questions.

## Licensing

- Descriptive K501 documentation created for this namespace is individually registered under **CC BY 4.0**.
- K501-authored software, source code and separately identified architecture model/implementation artefacts are intended for **MIT** licensing, individually registered by exact path.
- This is not a folder-wide grant. Unregistered objects remain `RIGHTS_OPEN`; third-party terms and source-specific rights prevail.
- Required attribution for the CC BY 4.0 documents: **Patrick Robert Miller (Iinkognit0)**. Indicate modifications where reasonably practicable.
- The initial machine-readable architecture model is separately registered under MIT. This does not license unrelated existing eArc code, imported material or future files.

See the repository's `LICENSE`, `LICENSE-CONTENT` and `RIGHTS_REGISTER.json` for the operative instruments and exact object grants.

## Known source-level conflicts / open items

1. `spec/system/K501_System_Definition.md` describes E-ARC as a canonical reference space. The current eArc neutral archive model and root README declare repository and canonical authority `NONE`. These are source-context statements in tension; this namespace adopts the current neutral eArc repository boundary and preserves the older statement as historical source content.
2. The K501-AIONARC repository README identifies v3.5.0 as a published stable release; `specifications/SYSTEM_SPECIFICATION_v3.5.json` contains `public_release_status: NOT_PUBLISHED` and `GITHUB_AND_ZENODO_GATES_OPEN`. The two records have different content/status contexts; the discrepancy is preserved, not silently resolved.
3. The exact global boundary and governance relationship between K501 Information Space and all K501 nodes/repositories remains OPEN unless supported by a separately identified authority record.

## Authority and lifecycle

This namespace is a candidate reference structure inside eArc. It does not create eArc authority, does not establish a K501 canonical gate, and does not change the status of any existing source. All documents remain subject to their own version, provenance, rights and validation records. The latest pair-validation report is still `OPEN`; structural success is not semantic equivalence or canonical admission.

K501 :: PROOF_BEFORE_STATE  
K501 :: RECONSTRUCT_BEFORE_EXTEND  
K501 :: OBSERVE_BEFORE_MUTATE  
K501 :: APPEND_ONLY  
K501 :: NO_DRIFT  
K501 :: NO_PHANTOM  
K501 :: TRACEABILITY_REQUIRED  
K501 :: UNKNOWN_BY_DEFAULT
