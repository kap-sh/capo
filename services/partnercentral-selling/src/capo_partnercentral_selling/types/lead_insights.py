"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#LeadInsights``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.channel_recommendation


class LeadInsights(TypedDict, closed=True):
    lead_readiness_score: NotRequired["str"]
    """<p>A score that indicates the lead's readiness for engagement. Valid values are <code>Low</code>, <code>Medium</code>, and <code>High</code>. Use this score to prioritize leads based on their likelihood of conversion.</p>"""
    channel_recommendation: NotRequired[
        "capo_partnercentral_selling.types.channel_recommendation.ChannelRecommendation"
    ]
    """<p>The outreach channel most commonly recommended for leads that share this lead's country, geography, region, and company segment. It includes the days and the Coordinated Universal Time (UTC) hours when that channel is best used. This is guidance for the group of similar leads. It doesn't describe this lead's own contact history. Present only when a recommendation is available for the lead.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: LeadInsights) -> dict:
    out: dict = {}
    if "lead_readiness_score" in value:
        out["LeadReadinessScore"] = value["lead_readiness_score"]
    if "channel_recommendation" in value:
        import capo_partnercentral_selling.types.channel_recommendation

        out["ChannelRecommendation"] = (
            capo_partnercentral_selling.types.channel_recommendation._serialize_aws_json_1_0(
                value["channel_recommendation"]
            )
        )
    return out


def _deserialize_aws_json_1_0(data: dict) -> LeadInsights:
    out: LeadInsights = {}  # type: ignore[typeddict-item]
    if data.get("LeadReadinessScore") is not None:
        out["lead_readiness_score"] = data["LeadReadinessScore"]
    if data.get("ChannelRecommendation") is not None:
        import capo_partnercentral_selling.types.channel_recommendation

        out["channel_recommendation"] = (
            capo_partnercentral_selling.types.channel_recommendation._deserialize_aws_json_1_0(
                data["ChannelRecommendation"]
            )
        )
    return out
