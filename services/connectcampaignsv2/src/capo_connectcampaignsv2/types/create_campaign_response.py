"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#CreateCampaignResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.campaign_arn
    import capo_connectcampaignsv2.types.campaign_id
    import capo_connectcampaignsv2.types.tag_map


class CreateCampaignResponse(TypedDict, closed=True):
    id: NotRequired["capo_connectcampaignsv2.types.campaign_id.CampaignId"]
    arn: NotRequired["capo_connectcampaignsv2.types.campaign_arn.CampaignArn"]
    tags: NotRequired["capo_connectcampaignsv2.types.tag_map.TagMap"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateCampaignResponse:
    out: CreateCampaignResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("tags") is not None:
        import capo_connectcampaignsv2.types.tag_map

        out["tags"] = capo_connectcampaignsv2.types.tag_map._deserialize_json(
            data["tags"]
        )
    return out
