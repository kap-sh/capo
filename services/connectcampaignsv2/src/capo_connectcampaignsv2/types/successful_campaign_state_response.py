"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#SuccessfulCampaignStateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.campaign_id
    import capo_connectcampaignsv2.types.campaign_state


class SuccessfulCampaignStateResponse(TypedDict, closed=True):
    campaign_id: NotRequired["capo_connectcampaignsv2.types.campaign_id.CampaignId"]
    state: NotRequired["capo_connectcampaignsv2.types.campaign_state.CampaignState"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SuccessfulCampaignStateResponse:
    out: SuccessfulCampaignStateResponse = {}  # type: ignore[typeddict-item]
    if data.get("campaignId") is not None:
        out["campaign_id"] = data["campaignId"]
    if data.get("state") is not None:
        out["state"] = data["state"]
    return out
