"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#FindingSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_resiliencehubv2.types.arn
    import capo_resiliencehubv2.types.entity_description
    import capo_resiliencehubv2.types.failure_category
    import capo_resiliencehubv2.types.finding_severity
    import capo_resiliencehubv2.types.finding_status
    import capo_resiliencehubv2.types.policy_component
    import capo_resiliencehubv2.types.uuid


class FindingSummary(TypedDict, closed=True):
    service_arn: NotRequired["capo_resiliencehubv2.types.arn.Arn"]
    finding_id: NotRequired["capo_resiliencehubv2.types.uuid.Uuid"]
    """<p>The unique identifier of the finding.</p>"""
    name: NotRequired["str"]
    """<p>The name of the finding.</p>"""
    description: NotRequired[
        "capo_resiliencehubv2.types.entity_description.EntityDescription"
    ]
    failure_category: NotRequired[
        "capo_resiliencehubv2.types.failure_category.FailureCategory"
    ]
    """<p>The failure category of the finding.</p>"""
    severity: NotRequired["capo_resiliencehubv2.types.finding_severity.FindingSeverity"]
    """<p>The severity of the finding.</p>"""
    status: NotRequired["capo_resiliencehubv2.types.finding_status.FindingStatus"]
    """<p>The current status of the finding.</p>"""
    policy_component: NotRequired[
        "capo_resiliencehubv2.types.policy_component.PolicyComponent"
    ]
    """<p>The policy component associated with the finding.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the finding was last updated.</p>"""
    investigation_deep_link: NotRequired["str"]
    """<p>A deep link to an interactive DevOps Agent investigation seeded with this finding. This value is null until DevOps Agent creates an investigation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FindingSummary:
    out: FindingSummary = {}  # type: ignore[typeddict-item]
    if data.get("serviceArn") is not None:
        out["service_arn"] = data["serviceArn"]
    if data.get("findingId") is not None:
        out["finding_id"] = data["findingId"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("failureCategory") is not None:
        import capo_resiliencehubv2.types.failure_category

        out["failure_category"] = (
            capo_resiliencehubv2.types.failure_category._deserialize_json(
                data["failureCategory"]
            )
        )
    if data.get("severity") is not None:
        import capo_resiliencehubv2.types.finding_severity

        out["severity"] = capo_resiliencehubv2.types.finding_severity._deserialize_json(
            data["severity"]
        )
    if data.get("status") is not None:
        import capo_resiliencehubv2.types.finding_status

        out["status"] = capo_resiliencehubv2.types.finding_status._deserialize_json(
            data["status"]
        )
    if data.get("policyComponent") is not None:
        import capo_resiliencehubv2.types.policy_component

        out["policy_component"] = (
            capo_resiliencehubv2.types.policy_component._deserialize_json(
                data["policyComponent"]
            )
        )
    if data.get("updatedAt") is not None:
        import capo_resiliencehubv2.types._prelude.timestamp

        out["updated_at"] = (
            capo_resiliencehubv2.types._prelude.timestamp._deserialize_json(
                data["updatedAt"]
            )
        )
    if data.get("investigationDeepLink") is not None:
        out["investigation_deep_link"] = data["investigationDeepLink"]
    return out
