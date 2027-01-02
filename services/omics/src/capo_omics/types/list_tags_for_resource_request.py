"""Generated from Smithy shape ``com.amazonaws.omics#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_omics.types.tag_arn


class ListTagsForResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_omics.types.tag_arn.TagArn"
    """<p>The resource's ARN.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    return out
