"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ivs_realtime.types.resource_arn


class ListTagsForResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_ivs_realtime.types.resource_arn.ResourceArn"
    """<p>The ARN of the resource to be retrieved. The ARN must be URL-encoded.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    return out
