"""Generated from Smithy shape ``com.amazonaws.auditmanager#ControlInsightsMetadataByAssessmentItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.control_domain_id
    import capo_auditmanager.types.evidence_insights
    import capo_auditmanager.types.non_empty_string
    import capo_auditmanager.types.string
    import capo_auditmanager.types.timestamp


class ControlInsightsMetadataByAssessmentItem(TypedDict, closed=True):
    name: NotRequired["capo_auditmanager.types.string.String"]
    """<p>The name of the assessment control. </p>"""
    id: NotRequired["capo_auditmanager.types.control_domain_id.ControlDomainId"]
    """<p>The unique identifier for the assessment control. </p>"""
    evidence_insights: NotRequired[
        "capo_auditmanager.types.evidence_insights.EvidenceInsights"
    ]
    """<p>A breakdown of the compliance check status for the evidence that’s associated with the assessment control. </p>"""
    control_set_name: NotRequired[
        "capo_auditmanager.types.non_empty_string.NonEmptyString"
    ]
    """<p>The name of the control set that the assessment control belongs to. </p>"""
    last_updated: NotRequired["capo_auditmanager.types.timestamp.Timestamp"]
    """<p>The time when the assessment control insights were last updated. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ControlInsightsMetadataByAssessmentItem:
    out: ControlInsightsMetadataByAssessmentItem = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("evidenceInsights") is not None:
        import capo_auditmanager.types.evidence_insights

        out["evidence_insights"] = (
            capo_auditmanager.types.evidence_insights._deserialize_json(
                data["evidenceInsights"]
            )
        )
    if data.get("controlSetName") is not None:
        out["control_set_name"] = data["controlSetName"]
    if data.get("lastUpdated") is not None:
        import capo_auditmanager.types.timestamp

        out["last_updated"] = capo_auditmanager.types.timestamp._deserialize_json(
            data["lastUpdated"]
        )
    return out
