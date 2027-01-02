"""Generated from Smithy shape ``com.amazonaws.personalize#Campaigns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_personalize.types.campaign_summary

Campaigns: TypeAlias = list["capo_personalize.types.campaign_summary.CampaignSummary"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Campaigns:
    import capo_personalize.types.campaign_summary

    out: Campaigns = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_personalize.types.campaign_summary._deserialize_aws_json_1_1(item)
        )
    return out
