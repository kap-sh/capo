"""Generated from Smithy shape ``com.amazonaws.securityir#GetFindingMetricsResponse``."""

from typing_extensions import NotRequired, TypedDict


class GetFindingMetricsResponse(TypedDict, closed=True):
    findings_ingested_security_hub: "int"
    """<p>The number of findings ingested from AWS Security Hub during the requested date range.</p>"""
    findings_ingested_guard_duty: "int"
    """<p>The number of findings ingested from Amazon GuardDuty during the requested date range.</p>"""
    findings_triaged: "int"
    """<p>The number of findings triaged during the requested date range.</p>"""
    findings_triaged_false_positive: "int"
    """<p>The number of triaged findings that were closed as false positives during the requested date range.</p>"""
    total_findings_investigated: NotRequired["int"]
    """The total number of findings attached to an investigation during the requested date range, before deduplicating to origin findings. This is the wide end of the investigation flow; `findingsInvestigated` is the deduplicated (origin-finding) subset. Optional (additive): older producers deployed before the Clio service change will omit it."""
    findings_investigated: "int"
    """<p>The number of findings investigated during the requested date range.</p>"""
    findings_investigated_false_positive: "int"
    """<p>The number of investigated findings that were closed as false positives during the requested date range.</p>"""
    findings_escalated: "int"
    """<p>The number of findings escalated during the requested date range.</p>"""
    findings_escalated_false_positive: "int"
    """<p>The number of escalated findings that were closed as false positives during the requested date range.</p>"""
    findings_true_positive: "int"
    """<p>The number of findings confirmed as true positives during the requested date range.</p>"""
    findings_triaged_in_progress: NotRequired["int"]
    """The number of findings whose triage was in progress during the requested date range. These are findings that have been triaged but do not yet have a triage outcome: they have not been sent to investigation, classified as posture, or closed as a triage false positive. Optional (additive): older producers deployed before the Clio service change will omit it."""
    findings_investigated_in_progress: "int"
    """<p>The number of findings whose investigation was in progress during the requested date range.</p>"""
    findings_escalated_in_progress: "int"
    """<p>The number of findings whose escalation was in progress during the requested date range.</p>"""
    posture_findings: NotRequired["int"]
    """The number of findings triaged as posture or low-fidelity during the requested date range. These are findings that were triaged out as posture/low-fidelity (triage result "Other") rather than progressing to an investigation. Optional (additive): older producers deployed before the Clio service change will omit it."""


# --- restJson1 ser/de ---
def serialize_json(value: GetFindingMetricsResponse) -> dict:
    out: dict = {}
    out["findingsIngestedSecurityHub"] = value["findings_ingested_security_hub"]
    out["findingsIngestedGuardDuty"] = value["findings_ingested_guard_duty"]
    out["findingsTriaged"] = value["findings_triaged"]
    out["findingsTriagedFalsePositive"] = value["findings_triaged_false_positive"]
    if "total_findings_investigated" in value:
        out["totalFindingsInvestigated"] = value["total_findings_investigated"]
    out["findingsInvestigated"] = value["findings_investigated"]
    out["findingsInvestigatedFalsePositive"] = value[
        "findings_investigated_false_positive"
    ]
    out["findingsEscalated"] = value["findings_escalated"]
    out["findingsEscalatedFalsePositive"] = value["findings_escalated_false_positive"]
    out["findingsTruePositive"] = value["findings_true_positive"]
    if "findings_triaged_in_progress" in value:
        out["findingsTriagedInProgress"] = value["findings_triaged_in_progress"]
    out["findingsInvestigatedInProgress"] = value["findings_investigated_in_progress"]
    out["findingsEscalatedInProgress"] = value["findings_escalated_in_progress"]
    if "posture_findings" in value:
        out["postureFindings"] = value["posture_findings"]
    return out


def deserialize_json(data: dict) -> GetFindingMetricsResponse:
    out: GetFindingMetricsResponse = {}  # type: ignore[typeddict-item]
    if data.get("findingsIngestedSecurityHub") is not None:
        out["findings_ingested_security_hub"] = data["findingsIngestedSecurityHub"]
    else:
        out["findings_ingested_security_hub"] = 0
    if data.get("findingsIngestedGuardDuty") is not None:
        out["findings_ingested_guard_duty"] = data["findingsIngestedGuardDuty"]
    else:
        out["findings_ingested_guard_duty"] = 0
    if data.get("findingsTriaged") is not None:
        out["findings_triaged"] = data["findingsTriaged"]
    else:
        out["findings_triaged"] = 0
    if data.get("findingsTriagedFalsePositive") is not None:
        out["findings_triaged_false_positive"] = data["findingsTriagedFalsePositive"]
    else:
        out["findings_triaged_false_positive"] = 0
    if data.get("totalFindingsInvestigated") is not None:
        out["total_findings_investigated"] = data["totalFindingsInvestigated"]
    if data.get("findingsInvestigated") is not None:
        out["findings_investigated"] = data["findingsInvestigated"]
    else:
        out["findings_investigated"] = 0
    if data.get("findingsInvestigatedFalsePositive") is not None:
        out["findings_investigated_false_positive"] = data[
            "findingsInvestigatedFalsePositive"
        ]
    else:
        out["findings_investigated_false_positive"] = 0
    if data.get("findingsEscalated") is not None:
        out["findings_escalated"] = data["findingsEscalated"]
    else:
        out["findings_escalated"] = 0
    if data.get("findingsEscalatedFalsePositive") is not None:
        out["findings_escalated_false_positive"] = data[
            "findingsEscalatedFalsePositive"
        ]
    else:
        out["findings_escalated_false_positive"] = 0
    if data.get("findingsTruePositive") is not None:
        out["findings_true_positive"] = data["findingsTruePositive"]
    else:
        out["findings_true_positive"] = 0
    if data.get("findingsTriagedInProgress") is not None:
        out["findings_triaged_in_progress"] = data["findingsTriagedInProgress"]
    if data.get("findingsInvestigatedInProgress") is not None:
        out["findings_investigated_in_progress"] = data[
            "findingsInvestigatedInProgress"
        ]
    else:
        out["findings_investigated_in_progress"] = 0
    if data.get("findingsEscalatedInProgress") is not None:
        out["findings_escalated_in_progress"] = data["findingsEscalatedInProgress"]
    else:
        out["findings_escalated_in_progress"] = 0
    if data.get("postureFindings") is not None:
        out["posture_findings"] = data["postureFindings"]
    return out
