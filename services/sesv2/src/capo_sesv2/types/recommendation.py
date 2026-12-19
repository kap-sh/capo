"""Generated from Smithy shape ``com.amazonaws.sesv2#Recommendation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.amazon_resource_name
    import capo_sesv2.types.health_vital_name
    import capo_sesv2.types.recommendation_description
    import capo_sesv2.types.recommendation_id
    import capo_sesv2.types.recommendation_impact
    import capo_sesv2.types.recommendation_status
    import capo_sesv2.types.recommendation_title
    import capo_sesv2.types.recommendation_type
    import capo_sesv2.types.timestamp


class Recommendation(TypedDict, closed=True):
    resource_arn: NotRequired[
        "capo_sesv2.types.amazon_resource_name.AmazonResourceName"
    ]
    """<p>The optional <code>ARN</code> of the resource affected by the recommendation, for example <code>arn:aws:ses:us-east-1:123456789012:identity/example.com</code>.</p>"""
    type: NotRequired["capo_sesv2.types.recommendation_type.RecommendationType"]
    """<p>The recommendation type, with values like <code>DKIM</code>, <code>SPF</code>, <code>DMARC</code>, <code>BIMI</code>, or <code>COMPLAINT</code>.</p>"""
    description: NotRequired[
        "capo_sesv2.types.recommendation_description.RecommendationDescription"
    ]
    """<p>A description of the problem or a code identifying the specific issue, such as <code>DKIM1</code> or <code>DKIM2</code>.</p>"""
    status: NotRequired["capo_sesv2.types.recommendation_status.RecommendationStatus"]
    """<p>The status of the recommendation. See <code>RecommendationStatus</code> for possible values.</p>"""
    created_timestamp: NotRequired["capo_sesv2.types.timestamp.Timestamp"]
    """<p>The first time this issue was encountered and the recommendation was generated.</p>"""
    last_updated_timestamp: NotRequired["capo_sesv2.types.timestamp.Timestamp"]
    """<p>The last time the recommendation was updated.</p>"""
    impact: NotRequired["capo_sesv2.types.recommendation_impact.RecommendationImpact"]
    """<p>How much the recommendation affects your sending. Possible values are <code>NONE</code>, <code>LOW</code>, <code>MEDIUM</code>, <code>HIGH</code>, and <code>CRITICAL</code>.</p>"""
    recommendation_id: NotRequired[
        "capo_sesv2.types.recommendation_id.RecommendationId"
    ]
    """<p>The ID of the recommendation, when available. Use an ID returned by Amazon SES to call <code>GetRecommendation</code>, <code>UpdateRecommendation</code>, and <code>ListRecommendationEvents</code>. <code>GetHealth</code> also returns IDs for recommendations associated with a health issue. The recommendation ID is the only identifier these operations accept.</p>"""
    title: NotRequired["capo_sesv2.types.recommendation_title.RecommendationTitle"]
    """<p>A one-line summary of the recommendation.</p>"""
    vital: NotRequired["capo_sesv2.types.health_vital_name.HealthVitalName"]
    """<p>The aspect of email deliverability that the recommendation concerns: <code>READINESS</code>, <code>DELIVERY</code>, or <code>ENGAGEMENT</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: Recommendation) -> dict:
    out: dict = {}
    if "resource_arn" in value:
        out["ResourceArn"] = value["resource_arn"]
    if "type" in value:
        import capo_sesv2.types.recommendation_type

        out["Type"] = capo_sesv2.types.recommendation_type.serialize_json(value["type"])
    if "description" in value:
        out["Description"] = value["description"]
    if "status" in value:
        import capo_sesv2.types.recommendation_status

        out["Status"] = capo_sesv2.types.recommendation_status.serialize_json(
            value["status"]
        )
    if "created_timestamp" in value:
        import capo_sesv2.types.timestamp

        out["CreatedTimestamp"] = capo_sesv2.types.timestamp.serialize_json(
            value["created_timestamp"]
        )
    if "last_updated_timestamp" in value:
        import capo_sesv2.types.timestamp

        out["LastUpdatedTimestamp"] = capo_sesv2.types.timestamp.serialize_json(
            value["last_updated_timestamp"]
        )
    if "impact" in value:
        import capo_sesv2.types.recommendation_impact

        out["Impact"] = capo_sesv2.types.recommendation_impact.serialize_json(
            value["impact"]
        )
    if "recommendation_id" in value:
        out["RecommendationId"] = value["recommendation_id"]
    if "title" in value:
        out["Title"] = value["title"]
    if "vital" in value:
        import capo_sesv2.types.health_vital_name

        out["Vital"] = capo_sesv2.types.health_vital_name.serialize_json(value["vital"])
    return out


def deserialize_json(data: dict) -> Recommendation:
    out: Recommendation = {}  # type: ignore[typeddict-item]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    if data.get("Type") is not None:
        import capo_sesv2.types.recommendation_type

        out["type"] = capo_sesv2.types.recommendation_type.deserialize_json(
            data["Type"]
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Status") is not None:
        import capo_sesv2.types.recommendation_status

        out["status"] = capo_sesv2.types.recommendation_status.deserialize_json(
            data["Status"]
        )
    if data.get("CreatedTimestamp") is not None:
        import capo_sesv2.types.timestamp

        out["created_timestamp"] = capo_sesv2.types.timestamp.deserialize_json(
            data["CreatedTimestamp"]
        )
    if data.get("LastUpdatedTimestamp") is not None:
        import capo_sesv2.types.timestamp

        out["last_updated_timestamp"] = capo_sesv2.types.timestamp.deserialize_json(
            data["LastUpdatedTimestamp"]
        )
    if data.get("Impact") is not None:
        import capo_sesv2.types.recommendation_impact

        out["impact"] = capo_sesv2.types.recommendation_impact.deserialize_json(
            data["Impact"]
        )
    if data.get("RecommendationId") is not None:
        out["recommendation_id"] = data["RecommendationId"]
    if data.get("Title") is not None:
        out["title"] = data["Title"]
    if data.get("Vital") is not None:
        import capo_sesv2.types.health_vital_name

        out["vital"] = capo_sesv2.types.health_vital_name.deserialize_json(
            data["Vital"]
        )
    return out
