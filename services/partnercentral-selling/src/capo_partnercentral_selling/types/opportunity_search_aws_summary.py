"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#OpportunitySearchAwsSummary``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.cosell_motion
    import capo_partnercentral_selling.types.opportunity_origin
    import capo_partnercentral_selling.types.opportunity_search_insights


class OpportunitySearchAwsSummary(TypedDict, closed=True):
    origin: NotRequired[
        "capo_partnercentral_selling.types.opportunity_origin.OpportunityOrigin"
    ]
    """<p>Specifies whether the opportunity originated from AWS or from the partner.</p>"""
    cosell_motion: NotRequired[
        "capo_partnercentral_selling.types.cosell_motion.CosellMotion"
    ]
    """<p>The engagement classification for this opportunity. Read-only.</p>"""
    insights: NotRequired[
        "capo_partnercentral_selling.types.opportunity_search_insights.OpportunitySearchInsights"
    ]
    """<p>Curated insights returned in search results: the engagement score and quality score.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: OpportunitySearchAwsSummary) -> dict:
    out: dict = {}
    if "origin" in value:
        import capo_partnercentral_selling.types.opportunity_origin

        out["Origin"] = (
            capo_partnercentral_selling.types.opportunity_origin.serialize_aws_json_1_0(
                value["origin"]
            )
        )
    if "cosell_motion" in value:
        out["CosellMotion"] = value["cosell_motion"]
    if "insights" in value:
        import capo_partnercentral_selling.types.opportunity_search_insights

        out["Insights"] = (
            capo_partnercentral_selling.types.opportunity_search_insights.serialize_aws_json_1_0(
                value["insights"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> OpportunitySearchAwsSummary:
    out: OpportunitySearchAwsSummary = {}  # type: ignore[typeddict-item]
    if data.get("Origin") is not None:
        import capo_partnercentral_selling.types.opportunity_origin

        out["origin"] = (
            capo_partnercentral_selling.types.opportunity_origin.deserialize_aws_json_1_0(
                data["Origin"]
            )
        )
    if data.get("CosellMotion") is not None:
        out["cosell_motion"] = data["CosellMotion"]
    if data.get("Insights") is not None:
        import capo_partnercentral_selling.types.opportunity_search_insights

        out["insights"] = (
            capo_partnercentral_selling.types.opportunity_search_insights.deserialize_aws_json_1_0(
                data["Insights"]
            )
        )
    return out


def redact_sensitive(value: OpportunitySearchAwsSummary) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "cosell_motion" in value:
        out["cosell_motion"] = "*** Sensitive Data Redacted ***"
    if "insights" in value:
        import capo_partnercentral_selling.types.opportunity_search_insights

        out["insights"] = (
            capo_partnercentral_selling.types.opportunity_search_insights.redact_sensitive(
                value["insights"]
            )
        )
    return out
