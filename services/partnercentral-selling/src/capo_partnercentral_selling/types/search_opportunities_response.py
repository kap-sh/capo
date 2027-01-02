"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#SearchOpportunitiesResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.opportunity_search_summaries


class SearchOpportunitiesResponse(TypedDict, closed=True):
    opportunity_search_summaries: "capo_partnercentral_selling.types.opportunity_search_summaries.OpportunitySearchSummaries"
    """<p>An array of curated summary views, one for each opportunity that matches the request criteria.</p>"""
    next_token: NotRequired["str"]
    """<p>A pagination token for retrieving the next set of results. Pass this token in a subsequent call to get the next page. The response includes this token only when additional result pages are available.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> SearchOpportunitiesResponse:
    out: SearchOpportunitiesResponse = {}  # type: ignore[typeddict-item]
    if data.get("OpportunitySearchSummaries") is not None:
        import capo_partnercentral_selling.types.opportunity_search_summaries

        out["opportunity_search_summaries"] = (
            capo_partnercentral_selling.types.opportunity_search_summaries._deserialize_aws_json_1_0(
                data["OpportunitySearchSummaries"]
            )
        )
    else:
        out["opportunity_search_summaries"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def _redact_sensitive(value: SearchOpportunitiesResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "opportunity_search_summaries" in value:
        import capo_partnercentral_selling.types.opportunity_search_summaries

        out["opportunity_search_summaries"] = (
            capo_partnercentral_selling.types.opportunity_search_summaries._redact_sensitive(
                value["opportunity_search_summaries"]
            )
        )
    return out
