"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#UpdateCampaignCommunicationTimeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.campaign_id
    import capo_connectcampaignsv2.types.communication_time_config


class UpdateCampaignCommunicationTimeRequest(TypedDict, closed=True):
    id: "capo_connectcampaignsv2.types.campaign_id.CampaignId"
    communication_time_config: "capo_connectcampaignsv2.types.communication_time_config.CommunicationTimeConfig"


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateCampaignCommunicationTimeRequest) -> dict:
    out: dict = {}
    import capo_connectcampaignsv2.types.communication_time_config

    out["communicationTimeConfig"] = (
        capo_connectcampaignsv2.types.communication_time_config._serialize_json(
            value["communication_time_config"]
        )
    )
    return out
