"""Generated from Smithy shape ``com.amazonaws.continuum#ListTagsForResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.taggable_resource_arn


class ListTagsForResourceInput(TypedDict, closed=True):
    resource_arn: "capo_continuum.types.taggable_resource_arn.TaggableResourceArn"
    """<p>The ARN of the resource whose tags to return.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsForResourceInput) -> dict:
    out: dict = {}
    return out
