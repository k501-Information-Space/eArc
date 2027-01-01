# K501 Library Architecture — v0.1.0

**Artifact ID:** `K501-LIBRARY-ARCHITECTURE-1798804093`  
**Version:** `0.1.0-draft`  
**State:** `CANDIDATE / NON_CANONICAL / OPEN`  
**Operator time anchor:** `1798804093` — 2027-01-01T11:48:13Z

## 1. Architectural objective

Provide a stable, bounded reference namespace that makes core K501 definitions discoverable while preserving the distinction between the K501 Information Space, K501 Library, eArc and K501-AIONARC. The initial phase is definition-first. It does not attempt to import all source material.

## 2. Placement and authority

The namespace is located at `K501_LIBRARY/` inside `k501-Information-Space/eArc`. The containing repository declares itself neutral, with repository and canonical authority `NONE`. Consequently, this namespace is a candidate reference layer, not a canonical K501 authority.

No change is made to existing eArc directories, files or source declarations. Existing content is referenced, not moved or overwritten.

## 3. Logical layers

1. **Definitions:** controlled terms, identities and boundary statements.
2. **Specification:** human-readable architecture, interfaces and governance boundaries.
3. **Architecture model:** machine-readable representation of the namespace and its relationships.
4. **Gateway (future):** navigation entrypoint, reading order and scope warnings.
5. **Index (future):** bounded inventory with observation time and coverage limits.
6. **DeepRead Index (future):** traceable pointers and condensed projections; not source replacements and not a bulk import of private records.
7. **State (future):** scoped projections only, with source, time and authority references.
8. **Validation (future):** reproducible checks and their bounded evidence.

Only the first three layers are created in this initial commit. Future layers are intended roles, not existing files.

## 4. Identity and relationship rules

- K501 is the project/system context.
- K501 Information Space is the wider structured information domain; it is not one repository.
- K501 Library is the curated reference layer.
- eArc is a neutral development archive that can host the namespace without granting it canonical authority.
- K501-AIONARC is a separate established system identity/repository and may be referenced without being absorbed into the Library.
- A Gateway routes; an Index inventories; neither grants authority.
- DeepRead records remain at their source locations unless a separately reviewed, rights-cleared derivative/reference is admitted.

## 5. Admission contract

Every admitted item should carry, where applicable:

- exact artifact identity and version;
- source repository/path/URI and source revision;
- author/originator declaration and source context;
- acquisition/creation time anchor;
- content hash and algorithm, distinct from Git object IDs;
- rights state and exact license grant;
- privacy/security review state;
- source/derivative/evidence classification;
- known conflicts and unresolved fields.

Unknown values remain explicit. Do not infer identity from names, rights from folder membership, completeness from an index, or authority from a hash.

## 6. Licensing architecture

- Descriptive documentation objects: CC BY 4.0, exact-path registration.
- K501-authored software and code objects: MIT, exact-path registration.
- Separately identified architecture model/implementation artefacts: MIT, exact-path registration.
- Third-party material: retain its source-specific terms; no automatic relicensing.
- Unregistered objects: `RIGHTS_OPEN`.

The prose specification is documentation and is registered CC BY 4.0. The separately identified machine-readable architecture model is registered MIT. This separates the descriptive publication from the architecture artefact; neither grant creates a folder-wide license.

## 7. Human origin and AI assistance

Project-origin attribution: **Patrick Robert Miller (Iinkognit0)**. The project identifies a human originator. AI systems may assist in drafting, coding or analysis but are not substituted as the human originator or rights grantor. This namespace records the project-origin declaration; it does not independently certify legal identity, authorship of every historical input, ownership of third-party material or chain of title.

## 8. Preserved conflicts

- The older eArc K501 system definition uses a canonical E-ARC description; the neutral eArc model declares no repository/canonical authority. Preserve the historical text and apply the neutral repository boundary to eArc itself.
- AIONARC README and its v3.5 system specification contain divergent publication-status statements. They remain source-scoped and unresolved here.

## 9. Non-goals

This architecture does not define a complete K501 global authority model, node federation protocol, all repository boundaries, universal state semantics, a complete DeepRead inventory, or a full eArc reconstruction. Those require separate source-grounded specifications and explicit review.

## 10. Initial validation criteria

- New paths are confined to `K501_LIBRARY/` plus the exact rights-register update.
- Existing source paths remain unchanged.
- Markdown and JSON pairs share artifact ID, version, status and materially equivalent meaning.
- All JSON parses.
- Exact file paths are registered with the intended license and named grantor.
- Git readback matches the created content.
- Hash algorithm and digest, if published, are explicitly named; Git SHA is not called SHA-256.

K501 :: APPEND_ONLY  
K501 :: NO_DRIFT  
K501 :: TRACEABILITY_REQUIRED  
K501 :: CANONICAL_IMMUTABLE  
K501 :: DERIVED_IS_NOT_CANONICAL
