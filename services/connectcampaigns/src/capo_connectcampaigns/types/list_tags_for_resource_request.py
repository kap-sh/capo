"""Generated from Smithy shape ``com.amazonaws.connectcampaigns#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connectcampaigns.types.arn


class ListTagsForResourceRequest(TypedDict, closed=True):
    arn: "capo_connectcampaigns.types.arn.Arn"


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    return out
