"""Generated from Smithy shape ``com.amazonaws.resiliencehub#AppComponentCompliance``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehub.types.assessment_compliance
    import capo_resiliencehub.types.compliance_status
    import capo_resiliencehub.types.cost
    import capo_resiliencehub.types.entity_id
    import capo_resiliencehub.types.resiliency_score
    import capo_resiliencehub.types.string500


class AppComponentCompliance(TypedDict, closed=True):
    cost: NotRequired["capo_resiliencehub.types.cost.Cost"]
    """<p>The cost for the application.</p>"""
    app_component_name: NotRequired["capo_resiliencehub.types.entity_id.EntityId"]
    """<p>Name of the Application Component.</p>"""
    compliance: NotRequired[
        "capo_resiliencehub.types.assessment_compliance.AssessmentCompliance"
    ]
    """<p>The compliance of the Application Component against the resiliency policy.</p>"""
    message: NotRequired["capo_resiliencehub.types.string500.String500"]
    """<p>The compliance message.</p>"""
    status: NotRequired["capo_resiliencehub.types.compliance_status.ComplianceStatus"]
    """<p>Status of the action.</p>"""
    resiliency_score: NotRequired[
        "capo_resiliencehub.types.resiliency_score.ResiliencyScore"
    ]
    """<p>The current resiliency score for the application.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AppComponentCompliance:
    out: AppComponentCompliance = {}  # type: ignore[typeddict-item]
    if data.get("cost") is not None:
        import capo_resiliencehub.types.cost

        out["cost"] = capo_resiliencehub.types.cost._deserialize_json(data["cost"])
    if data.get("appComponentName") is not None:
        out["app_component_name"] = data["appComponentName"]
    if data.get("compliance") is not None:
        import capo_resiliencehub.types.assessment_compliance

        out["compliance"] = (
            capo_resiliencehub.types.assessment_compliance._deserialize_json(
                data["compliance"]
            )
        )
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("status") is not None:
        import capo_resiliencehub.types.compliance_status

        out["status"] = capo_resiliencehub.types.compliance_status._deserialize_json(
            data["status"]
        )
    if data.get("resiliencyScore") is not None:
        import capo_resiliencehub.types.resiliency_score

        out["resiliency_score"] = (
            capo_resiliencehub.types.resiliency_score._deserialize_json(
                data["resiliencyScore"]
            )
        )
    return out
