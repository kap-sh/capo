"""Generated from Smithy shape ``com.amazonaws.connectcampaigns#CampaignSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcampaigns.types.campaign_summary

CampaignSummaryList: TypeAlias = list[
    "capo_connectcampaigns.types.campaign_summary.CampaignSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CampaignSummaryList:
    import capo_connectcampaigns.types.campaign_summary

    out: CampaignSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connectcampaigns.types.campaign_summary._deserialize_json(item))
    return out
