"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#OpportunitySearchInsights``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.opportunity_search_opportunity_quality
    import capo_partnercentral_selling.types.search_engagement_score


class OpportunitySearchInsights(TypedDict, closed=True):
    engagement_score: NotRequired[
        "capo_partnercentral_selling.types.search_engagement_score.SearchEngagementScore"
    ]
    """<p>The level of engagement with the opportunity. The value is <code>High</code>, <code>Medium</code>, or <code>Low</code>.</p>"""
    opportunity_quality: NotRequired[
        "capo_partnercentral_selling.types.opportunity_search_opportunity_quality.OpportunitySearchOpportunityQuality"
    ]
    """<p>The opportunity quality score. Null when the opportunity has not yet been scored.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: OpportunitySearchInsights) -> dict:
    out: dict = {}
    if "engagement_score" in value:
        import capo_partnercentral_selling.types.search_engagement_score

        out["EngagementScore"] = (
            capo_partnercentral_selling.types.search_engagement_score.serialize_aws_json_1_0(
                value["engagement_score"]
            )
        )
    if "opportunity_quality" in value:
        import capo_partnercentral_selling.types.opportunity_search_opportunity_quality

        out["OpportunityQuality"] = (
            capo_partnercentral_selling.types.opportunity_search_opportunity_quality.serialize_aws_json_1_0(
                value["opportunity_quality"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> OpportunitySearchInsights:
    out: OpportunitySearchInsights = {}  # type: ignore[typeddict-item]
    if data.get("EngagementScore") is not None:
        import capo_partnercentral_selling.types.search_engagement_score

        out["engagement_score"] = (
            capo_partnercentral_selling.types.search_engagement_score.deserialize_aws_json_1_0(
                data["EngagementScore"]
            )
        )
    if data.get("OpportunityQuality") is not None:
        import capo_partnercentral_selling.types.opportunity_search_opportunity_quality

        out["opportunity_quality"] = (
            capo_partnercentral_selling.types.opportunity_search_opportunity_quality.deserialize_aws_json_1_0(
                data["OpportunityQuality"]
            )
        )
    return out


def redact_sensitive(value: OpportunitySearchInsights) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "engagement_score" in value:
        out["engagement_score"] = "*** Sensitive Data Redacted ***"
    return out
