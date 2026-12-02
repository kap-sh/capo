"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#SearchEngagementsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.engagement_search_summary_list
    import capo_partnercentral_selling.types.leads_next_token


class SearchEngagementsResponse(TypedDict, closed=True):
    engagement_search_summaries: NotRequired[
        "capo_partnercentral_selling.types.engagement_search_summary_list.EngagementSearchSummaryList"
    ]
    """<p>An array of summaries, one for each engagement that matches the request criteria.</p>"""
    next_token: NotRequired[
        "capo_partnercentral_selling.types.leads_next_token.LeadsNextToken"
    ]
    """<p>A pagination token used to retrieve the next set of results in subsequent calls. The response includes this token only when additional result pages are available.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: SearchEngagementsResponse) -> dict:
    out: dict = {}
    if "engagement_search_summaries" in value:
        import capo_partnercentral_selling.types.engagement_search_summary_list

        out["EngagementSearchSummaries"] = (
            capo_partnercentral_selling.types.engagement_search_summary_list.serialize_aws_json_1_0(
                value["engagement_search_summaries"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_0(data: dict) -> SearchEngagementsResponse:
    out: SearchEngagementsResponse = {}  # type: ignore[typeddict-item]
    if data.get("EngagementSearchSummaries") is not None:
        import capo_partnercentral_selling.types.engagement_search_summary_list

        out["engagement_search_summaries"] = (
            capo_partnercentral_selling.types.engagement_search_summary_list.deserialize_aws_json_1_0(
                data["EngagementSearchSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def redact_sensitive(value: SearchEngagementsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "engagement_search_summaries" in value:
        import capo_partnercentral_selling.types.engagement_search_summary_list

        out["engagement_search_summaries"] = (
            capo_partnercentral_selling.types.engagement_search_summary_list.redact_sensitive(
                value["engagement_search_summaries"]
            )
        )
    return out
