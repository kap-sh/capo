"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.arn


class ListTagsForResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_resiliencehubv2.types.arn.Arn"


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    return out
