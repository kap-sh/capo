"""Generated from Smithy shape ``com.amazonaws.connectcampaigns#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connectcampaigns.types.arn
    import capo_connectcampaigns.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    arn: "capo_connectcampaigns.types.arn.Arn"
    tag_keys: "capo_connectcampaigns.types.tag_key_list.TagKeyList"


# --- restJson1 ser/de ---
def _serialize_json(value: UntagResourceRequest) -> dict:
    out: dict = {}
    return out
