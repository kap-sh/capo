"""Generated from Smithy shape ``com.amazonaws.sesv2#RecommendationDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.amazon_resource_name
    import capo_sesv2.types.health_vital_name
    import capo_sesv2.types.recommendation_action
    import capo_sesv2.types.recommendation_description
    import capo_sesv2.types.recommendation_id
    import capo_sesv2.types.recommendation_impact
    import capo_sesv2.types.recommendation_status
    import capo_sesv2.types.recommendation_success_condition
    import capo_sesv2.types.recommendation_title
    import capo_sesv2.types.recommendation_type
    import capo_sesv2.types.timestamp


class RecommendationDetails(TypedDict, closed=True):
    recommendation_id: "capo_sesv2.types.recommendation_id.RecommendationId"
    """<p>The ID of the recommendation.</p>"""
    title: NotRequired["capo_sesv2.types.recommendation_title.RecommendationTitle"]
    """<p>A one-line summary of the recommendation.</p>"""
    resource_arn: NotRequired[
        "capo_sesv2.types.amazon_resource_name.AmazonResourceName"
    ]
    """<p>The optional <code>ARN</code> of the resource affected by the recommendation.</p>"""
    type: NotRequired["capo_sesv2.types.recommendation_type.RecommendationType"]
    """<p>The recommendation type.</p>"""
    description: NotRequired[
        "capo_sesv2.types.recommendation_description.RecommendationDescription"
    ]
    """<p>A description of the problem and how to address it.</p>"""
    status: "capo_sesv2.types.recommendation_status.RecommendationStatus"
    """<p>The status of the recommendation.</p>"""
    impact: NotRequired["capo_sesv2.types.recommendation_impact.RecommendationImpact"]
    """<p>How much the problem affects your sending: <code>NONE</code>, <code>LOW</code>, <code>MEDIUM</code>, <code>HIGH</code>, or <code>CRITICAL</code>.</p>"""
    vital: NotRequired["capo_sesv2.types.health_vital_name.HealthVitalName"]
    """<p>The aspect of email deliverability that the recommendation concerns: <code>READINESS</code>, <code>DELIVERY</code>, or <code>ENGAGEMENT</code>.</p>"""
    success_condition: NotRequired[
        "capo_sesv2.types.recommendation_success_condition.RecommendationSuccessCondition"
    ]
    """<p>The condition that must be met for Amazon SES to mark the recommendation <code>FIXED</code>.</p>"""
    created_timestamp: NotRequired["capo_sesv2.types.timestamp.Timestamp"]
    """<p>The time when Amazon SES first found the problem.</p>"""
    last_updated_timestamp: NotRequired["capo_sesv2.types.timestamp.Timestamp"]
    """<p>The time when the recommendation last changed.</p>"""
    action: NotRequired["capo_sesv2.types.recommendation_action.RecommendationAction"]
    """<p>The optional change that Amazon SES proposes to fix the recommendation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RecommendationDetails:
    out: RecommendationDetails = {}  # type: ignore[typeddict-item]
    if data.get("RecommendationId") is not None:
        out["recommendation_id"] = data["RecommendationId"]
    else:
        out["recommendation_id"] = ""
    if data.get("Title") is not None:
        out["title"] = data["Title"]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    if data.get("Type") is not None:
        import capo_sesv2.types.recommendation_type

        out["type"] = capo_sesv2.types.recommendation_type._deserialize_json(
            data["Type"]
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Status") is not None:
        import capo_sesv2.types.recommendation_status

        out["status"] = capo_sesv2.types.recommendation_status._deserialize_json(
            data["Status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_sesv2.types.recommendation_status.RecommendationStatus", ""
        )
    if data.get("Impact") is not None:
        import capo_sesv2.types.recommendation_impact

        out["impact"] = capo_sesv2.types.recommendation_impact._deserialize_json(
            data["Impact"]
        )
    if data.get("Vital") is not None:
        import capo_sesv2.types.health_vital_name

        out["vital"] = capo_sesv2.types.health_vital_name._deserialize_json(
            data["Vital"]
        )
    if data.get("SuccessCondition") is not None:
        out["success_condition"] = data["SuccessCondition"]
    if data.get("CreatedTimestamp") is not None:
        import capo_sesv2.types.timestamp

        out["created_timestamp"] = capo_sesv2.types.timestamp._deserialize_json(
            data["CreatedTimestamp"]
        )
    if data.get("LastUpdatedTimestamp") is not None:
        import capo_sesv2.types.timestamp

        out["last_updated_timestamp"] = capo_sesv2.types.timestamp._deserialize_json(
            data["LastUpdatedTimestamp"]
        )
    if data.get("Action") is not None:
        import capo_sesv2.types.recommendation_action

        out["action"] = capo_sesv2.types.recommendation_action._deserialize_json(
            data["Action"]
        )
    return out
