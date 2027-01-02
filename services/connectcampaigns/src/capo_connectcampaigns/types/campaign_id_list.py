"""Generated from Smithy shape ``com.amazonaws.connectcampaigns#CampaignIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcampaigns.types.campaign_id

CampaignIdList: TypeAlias = list["capo_connectcampaigns.types.campaign_id.CampaignId"]


# --- restJson1 ser/de ---
def _serialize_json(value: CampaignIdList) -> list:
    return list(value)
