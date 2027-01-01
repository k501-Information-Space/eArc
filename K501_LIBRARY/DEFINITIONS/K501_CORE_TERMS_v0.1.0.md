# K501 Core Terms — v0.1.0

**Artifact ID:** `K501-CORE-TERMS-1798804093`  
**Version:** `0.1.0-draft`  
**State:** `CANDIDATE / NON_CANONICAL / OPEN`  
**Operator time anchor:** `1798804093` — 2027-01-01T11:48:13Z

## 1. K501

**Definition (working):** K501 is the named project/system context for a family of information-structuring, provenance, state and implementation work. The exact global system boundary is not fully established by this glossary.

**Boundary:** A repository, package, implementation, specification or conversation may be associated with K501 without being identical to K501 as a whole. A source's own status declaration remains scoped to its originating context.

## 2. K501 Information Space

**Definition (working):** K501 Information Space is the structured information domain in which source objects, identities, provenance, relationships, derived representations and state projections can be represented and reconstructed.

**Boundary:** It is not synonymous with a GitHub repository, the eArc archive, the K501 Library, or one local workspace. The exact complete membership and global authority model remain OPEN.

## 3. K501 Library

**Definition (working):** K501 Library is the curated, navigable reference layer for controlled definitions, specifications, source references, indexes and explicitly scoped state/validation projections.

**Boundary:** It is selective, not a dump of all available material. Private conversations, personal material, raw workspaces, unrelated DeepReads and large source packages are not admitted by default. Each proposed admission requires identity, provenance, rights and privacy assessment.

**Authority:** The existence of a Library path or Gateway link does not itself establish canonical authority. The initial `K501_LIBRARY/` namespace in eArc is a candidate, non-canonical namespace.

## 4. eArc

**Definition (source-grounded):** The repository `k501-Information-Space/eArc` identifies itself as a `NEUTRAL_DEVELOPMENT_ARCHIVE`, with `repository_authority: NONE` and `canonical_authority: NONE`.

**Function:** Preserve development artefacts and provenance without canonizing, approving, endorsing or selecting them.

**Boundary:** eArc is not the K501 Library, not the complete K501 Information Space, and not a canonical K501 authority.

## 5. K501-AIONARC

**Definition (source-grounded):** `K501-AIONARC` is an established K501 system/project identity represented by a separate GitHub repository and versioned specifications/releases.

**Boundary:** Its integrated pipeline/runtime release identity is distinct from the embedded component identities. AIONARC is not interchangeable with K501 Library or eArc. Version, release and gate statements must retain their exact source context.

## 6. Gateway

**Definition:** A Gateway is a bounded navigation entrypoint that identifies reading order, routes and scope boundaries.

**Non-function:** A Gateway is not proof of completeness, validity, truth, currentness, rights clearance or canonical authority.

## 7. Index

**Definition:** An Index is a bounded inventory/navigation representation over an explicitly stated scope and observation time.

**Non-function:** An Index is not automatically a recursive or complete inventory. Its scope, method, exclusions and time anchor must be explicit.

## 8. DeepRead Index

**Definition (working):** A DeepRead Index is a source-grounded, traceable projection that points to selected DeepRead records and summarizes their declared scope and findings.

**Boundary:** It is not a substitute for the underlying source or full DeepRead. It does not imply that every DeepRead or private record is copied into eArc. Coverage claims require explicit inventory evidence.

## 9. Source object

An exact object received from or identified in an originating context. Preserve source identity, path/URI, version, timestamps, author/source claims and available integrity data. A filename alone is not identity.

## 10. Derivative

An object produced from a source by extraction, conversion, normalization, summarization, chunking, embedding or other transformation. It must reference its parent source and method. It does not replace the source.

## 11. Evidence

A bounded record of an observation, test, execution or verification, including method, inputs, outputs, time anchor and scope. Evidence supports only the claims covered by its method and inputs.

## 12. Snapshot

A time-scoped representation of a defined set of objects or state. A snapshot is not the live system and must not be silently treated as current.

## 13. Time anchor

A timestamp or monotonic/time identifier attached to a declaration, observation, event or record. The clock basis, timezone and conversion must be retained where available. A time anchor does not prove the event's content or authority.

## 14. Canonicality and authority

**Canonicality** is a source- and authority-scoped status, not a property inferred from filenames, hashes, directory names, GitHub presence or index position.

**Authority** identifies the decision context empowered to make a declaration. eArc declares no repository or canonical authority. The K501 Library namespace introduced here has no established canonical authority.

## 15. Rights and attribution

Rights are assigned to exact objects or explicitly bounded items in the rights register. No folder-wide grant is implied. Descriptive documentation is registered under CC BY 4.0; K501-authored software/code and separately identified architecture model/implementation artefacts are registered under MIT. Third-party terms prevail.

Human project-origin attribution: **Patrick Robert Miller (Iinkognit0)**. AI-assisted drafting or implementation does not replace that human-origin attribution. The attribution is a project-origin declaration; independent civil-identity and chain-of-title verification are outside this glossary's scope.

## 16. Preserved conflicts

- Historical `spec/system/K501_System_Definition.md` describes E-ARC as a canonical reference space; the current eArc model declares no repository/canonical authority. Preserve the statements as source-context conflict.
- AIONARC README and v3.5 system specification contain divergent publication-status statements. Preserve the discrepancy and exact source references; do not collapse them into one inferred state.

K501 :: STRUCTURE_PRECEDES_MEANING  
K501 :: UNKNOWN_BY_DEFAULT  
K501 :: NO_INTERPRETATION  
K501 :: TRACEABILITY_REQUIRED
