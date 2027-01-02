"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#ListCampaignsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.campaign_filters
    import capo_connectcampaignsv2.types.max_results
    import capo_connectcampaignsv2.types.next_token


class ListCampaignsRequest(TypedDict, closed=True):
    max_results: NotRequired["capo_connectcampaignsv2.types.max_results.MaxResults"]
    next_token: NotRequired["capo_connectcampaignsv2.types.next_token.NextToken"]
    filters: NotRequired[
        "capo_connectcampaignsv2.types.campaign_filters.CampaignFilters"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: ListCampaignsRequest) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "filters" in value:
        import capo_connectcampaignsv2.types.campaign_filters

        out["filters"] = capo_connectcampaignsv2.types.campaign_filters._serialize_json(
            value["filters"]
        )
    return out
