"""Generated from Smithy shape ``com.amazonaws.connectcampaigns#GetCampaignStateBatchRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connectcampaigns.types.campaign_id_list


class GetCampaignStateBatchRequest(TypedDict, closed=True):
    campaign_ids: "capo_connectcampaigns.types.campaign_id_list.CampaignIdList"


# --- restJson1 ser/de ---
def _serialize_json(value: GetCampaignStateBatchRequest) -> dict:
    out: dict = {}
    import capo_connectcampaigns.types.campaign_id_list

    out["campaignIds"] = capo_connectcampaigns.types.campaign_id_list._serialize_json(
        value["campaign_ids"]
    )
    return out
