"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.resource_arn


class ListTagsForResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_amplifygen3.types.resource_arn.ResourceArn"
    """<p>The Amazon Resource Name (ARN) of the resource to list the tags for.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    return out
