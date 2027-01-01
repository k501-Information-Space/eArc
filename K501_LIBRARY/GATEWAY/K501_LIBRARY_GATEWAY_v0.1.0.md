# K501 Library Gateway

**Artifact ID:** `K501-LIBRARY-GATEWAY-1798808451`  
**Version:** `0.1.0-draft`  
**State:** `CANDIDATE / NON_CANONICAL / OPEN`  
**Time anchor:** `1798808451` — 2027-01-01T13:00:51Z / 2027-01-01T14:00:51+01:00  
**Human project-origin attribution:** Patrick Robert Miller (Iinkognit0)

## Purpose and scope

This Gateway is the navigation entrypoint for the curated `K501_LIBRARY/` namespace inside `k501-Information-Space/eArc`. It is not the eArc repository-root Gateway and does not describe the entire K501 Information Space.

## Entry points

- Human foundation: `K501_LIBRARY/README.md`
- Machine foundation: `K501_LIBRARY/README.json`
- Human Gateway: `K501_LIBRARY/GATEWAY/K501_LIBRARY_GATEWAY_v0.1.0.md`
- Machine Gateway: `K501_LIBRARY/GATEWAY/K501_LIBRARY_GATEWAY_v0.1.0.json`
- Human Index: `K501_LIBRARY/INDEX/K501_LIBRARY_INDEX_v0.1.0.md`
- Machine Index: `K501_LIBRARY/INDEX/K501_LIBRARY_INDEX_v0.1.0.json`

## Reading routes

| Route | Human target | Machine target | Purpose |
|---|---|---|---|
| `start` | `K501_LIBRARY/README.md` | `K501_LIBRARY/README.json` | Foundation, identities and scope |
| `definitions` | `DEFINITIONS/K501_CORE_TERMS_v0.1.0.md` | `DEFINITIONS/K501_CORE_TERMS_v0.1.0.json` | Controlled terms and definitions |
| `library-architecture` | `SPECIFICATION/K501_LIBRARY_ARCHITECTURE_v0.1.0.md` | `SPECIFICATION/K501_LIBRARY_ARCHITECTURE_v0.1.0.json` | Structure, admission and model |
| `aionarc-risa` | `SPECIFICATION/K501_AIONARC_RISA_ARCHITECTURE_OVERVIEW_v0.1.0.md` | `SPECIFICATION/K501_AIONARC_RISA_ARCHITECTURE_OVERVIEW_v0.1.0.json` | AIONARC/RISA architecture |
| `pair-contract` | `SPECIFICATION/K501_INFORMATION_ARTIFACT_PAIR_CONTRACT_v0.1.0.md` | `SPECIFICATION/K501_INFORMATION_ARTIFACT_PAIR_CONTRACT_v0.1.0.json` | MD/JSON pair contract |
| `index` | `INDEX/K501_LIBRARY_INDEX_v0.1.0.md` | `INDEX/K501_LIBRARY_INDEX_v0.1.0.json` | Bounded inventory |

Architecture model companions are linked from their corresponding specification routes and enumerated in the Index.

## External rights reference

The repository-level `RIGHTS_REGISTER.json` is outside `K501_LIBRARY/`. It records exact-object grants and remains subject to eArc's neutrality and rights rules.

## Authority and boundaries

- Gateway function: `NAVIGATION_ONLY`.
- eArc repository authority: `NONE`.
- eArc canonical authority: `NONE`.
- K501 Library canonicality: `NOT_ESTABLISHED`.
- This Gateway is distinct from eArc root `Gateway.md` / `Gateway.json`.
- Navigation does not prove completeness, validity, semantic equivalence, rights clearance or canonical authority.
- The Foundation README v0.1.0 records the namespace state at its own time anchor. Its future/not-created labels are historical observations, not a current inventory.
- No private conversation or unreviewed workspace bulk import is implied.

K501 :: ONE_INFORMATION_OBJECT_TWO_REPRESENTATIONS  
K501 :: PROOF_BEFORE_STATE  
K501 :: APPEND_ONLY  
K501 :: NO_DRIFT  
K501 :: TRACEABILITY_REQUIRED  
K501 :: UNKNOWN_BY_DEFAULT
