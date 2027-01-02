"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#FailedCampaignStateResponseList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.failed_campaign_state_response

FailedCampaignStateResponseList: TypeAlias = list[
    "capo_connectcampaignsv2.types.failed_campaign_state_response.FailedCampaignStateResponse"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FailedCampaignStateResponseList:
    import capo_connectcampaignsv2.types.failed_campaign_state_response

    out: FailedCampaignStateResponseList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connectcampaignsv2.types.failed_campaign_state_response._deserialize_json(
                item
            )
        )
    return out
