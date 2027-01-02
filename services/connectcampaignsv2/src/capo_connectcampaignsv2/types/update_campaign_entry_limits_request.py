"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#UpdateCampaignEntryLimitsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.campaign_id
    import capo_connectcampaignsv2.types.entry_limits_config


class UpdateCampaignEntryLimitsRequest(TypedDict, closed=True):
    id: "capo_connectcampaignsv2.types.campaign_id.CampaignId"
    entry_limits_config: (
        "capo_connectcampaignsv2.types.entry_limits_config.EntryLimitsConfig"
    )


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateCampaignEntryLimitsRequest) -> dict:
    out: dict = {}
    import capo_connectcampaignsv2.types.entry_limits_config

    out["entryLimitsConfig"] = (
        capo_connectcampaignsv2.types.entry_limits_config._serialize_json(
            value["entry_limits_config"]
        )
    )
    return out
