"""Generated from Smithy shape ``com.amazonaws.trustedadvisor#OrganizationRecommendationResourceSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_trustedadvisor.types.account_id
    import capo_trustedadvisor.types.exclusion_status
    import capo_trustedadvisor.types.organization_recommendation_arn
    import capo_trustedadvisor.types.recommendation_region_code
    import capo_trustedadvisor.types.recommendation_resource_arn
    import capo_trustedadvisor.types.resource_status
    import capo_trustedadvisor.types.string_map


class OrganizationRecommendationResourceSummary(TypedDict, closed=True):
    id: "str"
    """<p>The ID of the Recommendation Resource</p>"""
    arn: "capo_trustedadvisor.types.recommendation_resource_arn.RecommendationResourceArn"
    """<p>The ARN of the Recommendation Resource</p>"""
    aws_resource_id: "str"
    """<p>The AWS resource identifier. There are certain checks that generate recommendation resources without an awsResourceId.</p>"""
    region_code: (
        "capo_trustedadvisor.types.recommendation_region_code.RecommendationRegionCode"
    )
    """<p>The AWS Region code that the Recommendation Resource is in</p>"""
    status: "capo_trustedadvisor.types.resource_status.ResourceStatus"
    """<p>The current status of the Recommendation Resource</p>"""
    metadata: "capo_trustedadvisor.types.string_map.StringMap"
    """<p>Metadata associated with the Recommendation Resource</p>"""
    last_updated_at: "datetime.datetime"
    """<p>When the Recommendation Resource was last updated</p>"""
    exclusion_status: "capo_trustedadvisor.types.exclusion_status.ExclusionStatus"
    """<p>The exclusion status of the Recommendation Resource</p>"""
    account_id: NotRequired["capo_trustedadvisor.types.account_id.AccountId"]
    """<p>The AWS account ID</p>"""
    recommendation_arn: "capo_trustedadvisor.types.organization_recommendation_arn.OrganizationRecommendationArn"
    """<p>The Recommendation ARN</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OrganizationRecommendationResourceSummary:
    out: OrganizationRecommendationResourceSummary = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("awsResourceId") is not None:
        out["aws_resource_id"] = data["awsResourceId"]
    else:
        out["aws_resource_id"] = ""
    if data.get("regionCode") is not None:
        out["region_code"] = data["regionCode"]
    else:
        out["region_code"] = ""
    if data.get("status") is not None:
        import capo_trustedadvisor.types.resource_status

        out["status"] = capo_trustedadvisor.types.resource_status._deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_trustedadvisor.types.resource_status.ResourceStatus", ""
        )
    if data.get("metadata") is not None:
        import capo_trustedadvisor.types.string_map

        out["metadata"] = capo_trustedadvisor.types.string_map._deserialize_json(
            data["metadata"]
        )
    else:
        out["metadata"] = {}
    if data.get("lastUpdatedAt") is not None:
        import datetime

        out["last_updated_at"] = datetime.datetime.fromisoformat(
            data["lastUpdatedAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["last_updated_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("exclusionStatus") is not None:
        import capo_trustedadvisor.types.exclusion_status

        out["exclusion_status"] = (
            capo_trustedadvisor.types.exclusion_status._deserialize_json(
                data["exclusionStatus"]
            )
        )
    else:
        out["exclusion_status"] = "included"
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("recommendationArn") is not None:
        out["recommendation_arn"] = data["recommendationArn"]
    else:
        out["recommendation_arn"] = ""
    return out
