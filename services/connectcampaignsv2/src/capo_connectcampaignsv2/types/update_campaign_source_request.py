"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#UpdateCampaignSourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.campaign_id
    import capo_connectcampaignsv2.types.source


class UpdateCampaignSourceRequest(TypedDict, closed=True):
    id: "capo_connectcampaignsv2.types.campaign_id.CampaignId"
    source: "capo_connectcampaignsv2.types.source.Source"


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateCampaignSourceRequest) -> dict:
    out: dict = {}
    import capo_connectcampaignsv2.types.source

    out["source"] = capo_connectcampaignsv2.types.source._serialize_json(
        value["source"]
    )
    return out
