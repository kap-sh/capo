"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#UpdateCampaignCommunicationLimitsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.campaign_id
    import capo_connectcampaignsv2.types.communication_limits_config


class UpdateCampaignCommunicationLimitsRequest(TypedDict, closed=True):
    id: "capo_connectcampaignsv2.types.campaign_id.CampaignId"
    communication_limits_override: "capo_connectcampaignsv2.types.communication_limits_config.CommunicationLimitsConfig"


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateCampaignCommunicationLimitsRequest) -> dict:
    out: dict = {}
    import capo_connectcampaignsv2.types.communication_limits_config

    out["communicationLimitsOverride"] = (
        capo_connectcampaignsv2.types.communication_limits_config._serialize_json(
            value["communication_limits_override"]
        )
    )
    return out
