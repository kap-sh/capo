"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#AwsEnrichmentInsights``."""

from typing_extensions import NotRequired, TypedDict


class AwsEnrichmentInsights(TypedDict, closed=True):
    marketplace_engagement_score: NotRequired["str"]
    """<p>The level of engagement of the customer with AWS Marketplace. Valid values are <code>High</code>, <code>Medium</code>, and <code>Low</code>.</p>"""
    solution_category: NotRequired["str"]
    """<p>The category of the solution that AWS recommends for the customer.</p>"""
    solution_score: NotRequired["str"]
    """<p>The likelihood that the customer adopts the recommended solution. Valid values are <code>High</code>, <code>Medium</code>, and <code>Low</code>.</p>"""
    solution_sub_category: NotRequired["str"]
    """<p>The sub-category of the solution that AWS recommends for the customer.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> AwsEnrichmentInsights:
    out: AwsEnrichmentInsights = {}  # type: ignore[typeddict-item]
    if data.get("MarketplaceEngagementScore") is not None:
        out["marketplace_engagement_score"] = data["MarketplaceEngagementScore"]
    if data.get("SolutionCategory") is not None:
        out["solution_category"] = data["SolutionCategory"]
    if data.get("SolutionScore") is not None:
        out["solution_score"] = data["SolutionScore"]
    if data.get("SolutionSubCategory") is not None:
        out["solution_sub_category"] = data["SolutionSubCategory"]
    return out
