"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.arn
    import capo_connectcampaignsv2.types.tag_map


class TagResourceRequest(TypedDict, closed=True):
    arn: "capo_connectcampaignsv2.types.arn.Arn"
    tags: "capo_connectcampaignsv2.types.tag_map.TagMap"


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_connectcampaignsv2.types.tag_map

    out["tags"] = capo_connectcampaignsv2.types.tag_map._serialize_json(value["tags"])
    return out
