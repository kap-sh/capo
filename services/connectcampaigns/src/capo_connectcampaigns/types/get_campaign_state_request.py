"""Generated from Smithy shape ``com.amazonaws.connectcampaigns#GetCampaignStateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connectcampaigns.types.campaign_id


class GetCampaignStateRequest(TypedDict, closed=True):
    id: "capo_connectcampaigns.types.campaign_id.CampaignId"


# --- restJson1 ser/de ---
def _serialize_json(value: GetCampaignStateRequest) -> dict:
    out: dict = {}
    return out
