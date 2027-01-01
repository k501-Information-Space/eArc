#!/usr/bin/env python3
"""Deterministic, standard-library-only K501 MD/JSON pair validator.

Checks bounded structure and declared metadata. It does not claim full
natural-language semantic equivalence or byte-integrity verification.
"""
# Legacy missing license declarations are surfaced as OPEN warnings; registered
# license or grantor mismatches remain hard validation errors.
from pathlib import Path
import argparse, json, re, sys

REQUIRED = ("schema", "artifact_id", "version", "status", "operator_time_anchor")

def norm(value):
    return re.sub(r"[^A-Z0-9]+", "_", str(value).upper()).strip("_")

def md_field(text, label):
    pattern = rf"(?im)^\s*\*{{0,2}}{re.escape(label)}:\*{{0,2}}\s*`([^`]+)`"
    match = re.search(pattern, text)
    if match:
        return match.group(1).strip()
    pattern = rf"(?i)(?:^|[·|])\s*{re.escape(label)}:\s*`([^`]+)`"
    match = re.search(pattern, text)
    return match.group(1).strip() if match else None

def md_anchor(text):
    for label in ("Operator time anchor", "Time anchor"):
        value = md_field(text, label)
        if value and re.fullmatch(r"\d{10}", value):
            return int(value)
    match = re.search(r"(?im)^\s*(?:\*\*)?(?:Operator )?Time anchor:\*\*?\s*`?(\d{10})", text)
    return int(match.group(1)) if match else None

def json_anchor(obj):
    if isinstance(obj.get("operator_time_anchor"), int):
        return obj["operator_time_anchor"]
    nested = obj.get("created_from_time_anchor")
    if isinstance(nested, dict) and isinstance(nested.get("unix_epoch"), int):
        return nested["unix_epoch"]
    return None

def json_license(obj):
    if isinstance(obj.get("license"), str):
        return obj["license"]
    licensing = obj.get("licensing", {})
    if isinstance(licensing, dict):
        for key in ("documentation", "architecture", "software_and_code"):
            item = licensing.get(key)
            if isinstance(item, dict) and isinstance(item.get("spdx"), str):
                return item["spdx"]
    return None

def json_grantor(obj):
    for path in (("grantor",), ("origin", "name"), ("originator", "name")):
        cur = obj
        for key in path:
            cur = cur.get(key) if isinstance(cur, dict) else None
        if isinstance(cur, str):
            return cur
    return None

def load_rights(root):
    path = root / "RIGHTS_REGISTER.json"
    if not path.exists():
        return {}, ["RIGHTS_REGISTER_MISSING"]
    data = json.loads(path.read_text(encoding="utf-8"))
    mapped, errors = {}, []
    for grant in data.get("grants", []):
        for item in grant.get("paths", []):
            if item in mapped:
                errors.append("RIGHTS_DUPLICATE_PATH:" + item)
            mapped[item] = grant
    return mapped, errors

def check_schema(obj):
    errors = []
    for key in REQUIRED:
        if key not in obj:
            errors.append("JSON_REQUIRED_MISSING:" + key)
    if not isinstance(obj.get("schema"), str): errors.append("JSON_SCHEMA_TYPE")
    if not isinstance(obj.get("artifact_id"), str) or not obj.get("artifact_id"): errors.append("JSON_ARTIFACT_ID_TYPE")
    if not isinstance(obj.get("version"), str) or not obj.get("version"): errors.append("JSON_VERSION_TYPE")
    if not (isinstance(obj.get("status"), str) or
            isinstance(obj.get("status"), list) and all(isinstance(x, str) for x in obj["status"])):
        errors.append("JSON_STATUS_TYPE")
    if not isinstance(json_anchor(obj), int): errors.append("JSON_TIME_ANCHOR_TYPE")
    return errors

def validate_pair(md_path, json_path, root, rights, semantic_markers=None):
    errors = []
    warnings = []
    md = Path(md_path).read_text(encoding="utf-8")
    obj = json.loads(Path(json_path).read_text(encoding="utf-8"))
    errors.extend(check_schema(obj))
    md_id = md_field(md, "Artifact ID")
    md_version = md_field(md, "Version") or md_field(md, "Schema ID")
    md_status = md_field(md, "State") or md_field(md, "Status")
    md_time = md_anchor(md)
    j_status = obj.get("status")
    if isinstance(j_status, list): j_status = "_".join(j_status)
    if md_id != obj.get("artifact_id"): errors.append("PAIR_IDENTITY_MISMATCH")
    if md_version and md_version != obj.get("version"): errors.append("PAIR_VERSION_MISMATCH")
    if md_time is not None and md_time != json_anchor(obj): errors.append("PAIR_TIME_MISMATCH")
    if md_status and norm(md_status) != norm(j_status): errors.append("PAIR_STATUS_MISMATCH")
    origin = json_grantor(obj)
    if origin and origin not in md: errors.append("PAIR_ORIGINATOR_MISMATCH")
    rel_md = Path(md_path).relative_to(root).as_posix()
    rel_json = Path(json_path).relative_to(root).as_posix()
    pair_grants = {rel: rights.get(rel) for rel in (rel_md, rel_json)}
    for rel, grant in pair_grants.items():
        if not grant:
            errors.append("RIGHTS_GRANT_MISSING:" + rel)
    origin = json_grantor(obj)
    if origin and origin not in md:
        errors.append("PAIR_ORIGINATOR_MISMATCH")
    license_id = json_license(obj)
    if license_id is None:
        registered = {g.get("license") for g in pair_grants.values() if g}
        if len(registered) == 1:
            license_id = next(iter(registered))
            warnings.append("PAIR_LICENSE_NOT_DECLARED_IN_JSON")
        else:
            errors.append("RIGHTS_LICENSE_UNRESOLVED")
    if license_id == "CC-BY-4.0":
        if not re.search(r"CC\\s*BY\\s*4\\.0|CC-BY-4.0", md, re.I):
            warnings.append("PAIR_LICENSE_NOT_DECLARED_IN_MD")
    elif license_id == "MIT" and not re.search(r"\\bMIT\\b", md):
        warnings.append("PAIR_LICENSE_NOT_DECLARED_IN_MD")
    for rel, grant in pair_grants.items():
        if grant:
            if grant.get("license") != license_id:
                errors.append("RIGHTS_LICENSE_MISMATCH:" + rel)
            if origin and grant.get("grantor") != origin:
                errors.append("RIGHTS_GRANTOR_MISMATCH:" + rel)
    combined = md + "\n" + json.dumps(obj, ensure_ascii=False)
    for ref in sorted(set(re.findall(r"K501_LIBRARY/[A-Za-z0-9_./-]+\.(?:md|json)", combined))):
        if not (root / ref).is_file(): errors.append("DANGLING_REFERENCE:" + ref)
    semantic = "NOT_CONFIGURED"
    if semantic_markers is not None:
        serialized = json.dumps(obj, ensure_ascii=False)
        missing = [m for m in semantic_markers if m not in md or m not in serialized]
        if missing:
            errors.extend("SEMANTIC_MARKER_MISMATCH:" + m for m in missing)
            semantic = "FAIL"
        else: semantic = "MARKER_PARITY_PASS"
    return {"artifact_id":obj.get("artifact_id"),"errors":errors,"warnings":warnings,
            "structural_gate":"PASS" if not errors else "FAIL",
            "metadata_gate":"OPEN" if warnings else "PASS",
            "semantic_gate":semantic,"hash_gate":"DEFERRED_BY_OPERATOR"}

def discover(root):
    md_files=sorted((root/"K501_LIBRARY").rglob("*.md"))
    json_files=sorted((root/"K501_LIBRARY").rglob("*.json"))
    md_by_stem={p.with_suffix("").as_posix():p for p in md_files}
    json_by_stem={p.with_suffix("").as_posix():p for p in json_files}
    pairs,gaps=[],[]
    for stem in sorted(set(md_by_stem)|set(json_by_stem)):
        if stem not in md_by_stem: gaps.append("MISSING_MD:"+json_by_stem[stem].as_posix())
        elif stem not in json_by_stem: gaps.append("MISSING_JSON:"+md_by_stem[stem].as_posix())
        else: pairs.append((md_by_stem[stem],json_by_stem[stem]))
    return pairs,gaps

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--root",default=".")
    args=parser.parse_args()
    root=Path(args.root).resolve()
    rights,rights_errors=load_rights(root)
    pairs,gaps=discover(root)
    results=[validate_pair(md,js,root,rights) for md,js in pairs]
    errors=rights_errors+gaps+[e for result in results for e in result["errors"]]
    warnings=[{"artifact_id":r["artifact_id"],"warning":w} for r in results for w in r["warnings"]]
    report={"pair_count":len(pairs),"pair_gaps":gaps,"rights_register_errors":rights_errors,
            "results":results,"warnings":warnings,"hash_gate":"DEFERRED_BY_OPERATOR",
            "semantic_gate":"HUMAN_REVIEW_REQUIRED",
            "overall":"OPEN" if errors or warnings or any(r["semantic_gate"]=="NOT_CONFIGURED" for r in results) else "PASS"}
    print(json.dumps(report,indent=2,ensure_ascii=False))
    return 1 if errors else 0

if __name__=="__main__":
    sys.exit(main())
