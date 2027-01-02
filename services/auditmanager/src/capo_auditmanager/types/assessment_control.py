"""Generated from Smithy shape ``com.amazonaws.auditmanager#AssessmentControl``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.control_comments
    import capo_auditmanager.types.control_description
    import capo_auditmanager.types.control_name
    import capo_auditmanager.types.control_response
    import capo_auditmanager.types.control_status
    import capo_auditmanager.types.evidence_sources
    import capo_auditmanager.types.integer
    import capo_auditmanager.types.uuid


class AssessmentControl(TypedDict, closed=True):
    id: NotRequired["capo_auditmanager.types.uuid.UUID"]
    """<p> The identifier for the control. </p>"""
    name: NotRequired["capo_auditmanager.types.control_name.ControlName"]
    """<p> The name of the control. </p>"""
    description: NotRequired[
        "capo_auditmanager.types.control_description.ControlDescription"
    ]
    """<p> The description of the control. </p>"""
    status: NotRequired["capo_auditmanager.types.control_status.ControlStatus"]
    """<p> The status of the control. </p>"""
    response: NotRequired["capo_auditmanager.types.control_response.ControlResponse"]
    """<p> The response of the control. </p>"""
    comments: NotRequired["capo_auditmanager.types.control_comments.ControlComments"]
    """<p> The list of comments that's attached to the control. </p>"""
    evidence_sources: NotRequired[
        "capo_auditmanager.types.evidence_sources.EvidenceSources"
    ]
    """<p> The list of data sources for the evidence. </p>"""
    evidence_count: "capo_auditmanager.types.integer.Integer"
    """<p> The amount of evidence that's collected for the control. </p>"""
    assessment_report_evidence_count: "capo_auditmanager.types.integer.Integer"
    """<p> The amount of evidence in the assessment report. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssessmentControl:
    out: AssessmentControl = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("status") is not None:
        import capo_auditmanager.types.control_status

        out["status"] = capo_auditmanager.types.control_status._deserialize_json(
            data["status"]
        )
    if data.get("response") is not None:
        import capo_auditmanager.types.control_response

        out["response"] = capo_auditmanager.types.control_response._deserialize_json(
            data["response"]
        )
    if data.get("comments") is not None:
        import capo_auditmanager.types.control_comments

        out["comments"] = capo_auditmanager.types.control_comments._deserialize_json(
            data["comments"]
        )
    if data.get("evidenceSources") is not None:
        import capo_auditmanager.types.evidence_sources

        out["evidence_sources"] = (
            capo_auditmanager.types.evidence_sources._deserialize_json(
                data["evidenceSources"]
            )
        )
    if data.get("evidenceCount") is not None:
        out["evidence_count"] = data["evidenceCount"]
    else:
        out["evidence_count"] = 0
    if data.get("assessmentReportEvidenceCount") is not None:
        out["assessment_report_evidence_count"] = data["assessmentReportEvidenceCount"]
    else:
        out["assessment_report_evidence_count"] = 0
    return out


def _redact_sensitive(value: AssessmentControl) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "comments" in value:
        import capo_auditmanager.types.control_comments

        out["comments"] = capo_auditmanager.types.control_comments._redact_sensitive(
            value["comments"]
        )
    return out
