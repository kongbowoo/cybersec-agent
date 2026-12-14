"""Evidence-only security analyst. It never performs enforcement actions."""
from contracts import Evidence

def analyze(evidence: list[Evidence]) -> dict:
    if not isinstance(evidence, list) or not evidence:
        return {"status": "insufficient_evidence", "findings": [],
                "conclusion": "Insufficient evidence"}
    ids = set()
    for item in evidence:
        item.validate()
        if item.evidence_id in ids:
            raise ValueError("duplicate evidence ID")
        ids.add(item.evidence_id)

    traffic = next((e for e in evidence if e.kind == "traffic"), None)
    intel = next((e for e in evidence if e.kind == "threat_intel"), None)
    findings = []
    ratio = None
    if traffic:
        pps = traffic.data.get("pps")
        baseline = traffic.data.get("baseline_pps")
        if type(pps) not in (int, float) or type(baseline) not in (int, float) or baseline <= 0:
            return {"status": "invalid_evidence", "findings": [],
                    "conclusion": "Baseline evidence is invalid"}
        ratio = pps / baseline
        findings.append({"type": "traffic_ratio", "value": ratio,
                         "evidence_id": traffic.evidence_id})
    if intel:
        matches = intel.data.get("matches")
        if type(matches) is not int or matches < 0:
            return {"status": "invalid_evidence", "findings": [],
                    "conclusion": "Threat intelligence evidence is invalid"}
        findings.append({"type": "intel_matches", "value": matches,
                         "evidence_id": intel.evidence_id})
    if not traffic or not intel:
        status = "partial"
        conclusion = "Partial evidence; further review required"
    elif ratio >= 5 and intel.data["matches"] > 0:
        status = "review"
        conclusion = "Multiple signals require analyst review; attack is not confirmed"
    elif ratio >= 5:
        status = "review"
        conclusion = "Traffic deviation observed; intelligence has no match; investigate further"
    else:
        status = "review"
        conclusion = "No strong signal in this limited sample; do not infer the service is safe"
    return {"status": status, "findings": findings,
            "evidence_ids": sorted(ids), "conclusion": conclusion}
