"""Generated from Smithy shape ``com.amazonaws.connectcampaigns#ListCampaignsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcampaigns.types.campaign_summary_list
    import capo_connectcampaigns.types.next_token


class ListCampaignsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_connectcampaigns.types.next_token.NextToken"]
    campaign_summary_list: NotRequired[
        "capo_connectcampaigns.types.campaign_summary_list.CampaignSummaryList"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCampaignsResponse:
    out: ListCampaignsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("campaignSummaryList") is not None:
        import capo_connectcampaigns.types.campaign_summary_list

        out["campaign_summary_list"] = (
            capo_connectcampaigns.types.campaign_summary_list._deserialize_json(
                data["campaignSummaryList"]
            )
        )
    return out
