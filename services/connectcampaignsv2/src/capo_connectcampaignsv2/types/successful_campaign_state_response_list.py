"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#SuccessfulCampaignStateResponseList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.successful_campaign_state_response

SuccessfulCampaignStateResponseList: TypeAlias = list[
    "capo_connectcampaignsv2.types.successful_campaign_state_response.SuccessfulCampaignStateResponse"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SuccessfulCampaignStateResponseList:
    import capo_connectcampaignsv2.types.successful_campaign_state_response

    out: SuccessfulCampaignStateResponseList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connectcampaignsv2.types.successful_campaign_state_response._deserialize_json(
                item
            )
        )
    return out
